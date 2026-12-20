"""Kiểm tra dữ liệu và hành vi học bộ thủ trên Chromium thật."""
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
import threading
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from radicals import get_radicals, GROUPS

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


class DataTests(unittest.TestCase):
    def test_complete_content(self):
        rows = get_radicals()
        self.assertEqual([r['id'] for r in rows], list(range(1, 215)))
        self.assertEqual(len({r['char'] for r in rows}), 214)
        self.assertEqual(len({r['mnemonic'] for r in rows}), 214)
        for r in rows:
            for field in ('pinyin','name','meaning','mnemonic'):
                self.assertTrue(r[field].strip(), (r['id'], field))
            self.assertIn(r['group'], GROUPS)
            self.assertIn(r['strokes'], range(1,18))
        self.assertIn('阝', rows[162]['variants'])
        self.assertIn('阝', rows[169]['variants'])


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@unittest.skipUnless(sync_playwright, 'Cần cài Playwright Python và Chromium')
class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(QuietHandler, directory=str(ROOT / 'site')))
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f'http://127.0.0.1:{cls.server.server_port}/hoc-bo-thu.html'
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def setUp(self):
        self.context = self.browser.new_context(viewport={'width': 1440, 'height': 1000})
        self.page = self.context.new_page()
        self.errors = []
        self.page.on('pageerror', lambda error: self.errors.append(str(error)))
        self.page.goto(self.url)
        self.page.wait_for_selector('#rad-tools:not([hidden])')

    def tearDown(self):
        self.assertEqual(self.errors, [])
        self.context.close()

    def test_search_filter_and_flash(self):
        p = self.page
        self.assertEqual(p.locator('.rad-card:visible').count(), 214)
        p.locator('#rad-search').fill('thuy')
        self.assertTrue(p.locator('.rad-card[data-id="85"]').is_visible())
        p.locator('#rad-search').fill('85')
        self.assertEqual(p.locator('.rad-card:visible').count(), 1)
        p.locator('#rad-study').click()
        self.assertTrue(p.locator('#rad-answer').is_hidden())
        self.assertTrue(p.locator('#rad-prev').is_disabled())
        self.assertTrue(p.locator('#rad-next').is_disabled())
        p.locator('#rad-reveal').click()
        self.assertIn('nước', p.locator('#rad-answer').inner_text())
        p.locator('#rad-answer [data-known]').click()
        p.reload()
        self.assertEqual(p.locator('#rad-progress').inner_text(), '1 / 214')
        p.locator('#rad-state').select_option('known')
        self.assertEqual(p.locator('.rad-card:visible').count(), 1)
        p.locator('#rad-group').select_option('culture')
        self.assertTrue(p.locator('#rad-study').is_disabled())
        self.assertTrue(p.locator('#rad-empty').is_visible())
        p.locator('#rad-clear').click()
        self.assertEqual(p.locator('.rad-card:visible').count(), 214)
        p.locator('#rad-strokes').select_option('1')
        self.assertEqual(p.locator('.rad-card:visible').count(), 6)
        p.locator('#rad-group').select_option('space')
        self.assertEqual(p.locator('.rad-card:visible').count(), 5)
        p.locator('#rad-clear').click()
        p.locator('#rad-search').fill('<script>alert(1)</script>')
        self.assertTrue(p.locator('#rad-empty').is_visible())
        p.locator('#rad-clear').click()
        p.locator('#rad-study').click()
        p.locator('#rad-next').click()
        self.assertIn('Thẻ 2 /', p.locator('#rad-flash-position').inner_text())
        p.locator('#rad-prev').click()
        p.locator('#rad-close').click()
        self.assertTrue(p.locator('#rad-study').evaluate('(el) => el === document.activeElement'))
        p.once('dialog', lambda d: d.dismiss())
        p.locator('#rad-reset').click()
        self.assertEqual(p.locator('#rad-progress').inner_text(), '1 / 214')
        p.once('dialog', lambda d: d.accept())
        p.locator('#rad-reset').click()
        self.assertEqual(p.locator('#rad-progress').inner_text(), '0 / 214')

    def test_storage_failure_and_corruption(self):
        p = self.page
        p.evaluate("localStorage.setItem('formosa.radicals.known.v1', '{broken')")
        p.reload()
        self.assertIn('Không thể lưu', p.locator('#rad-storage').inner_text())
        p.locator('[data-known="1"]').click()
        p.reload()
        self.assertEqual(p.locator('#rad-progress').inner_text(), '1 / 214')
        p.add_init_script("Object.defineProperty(window, 'localStorage', {get(){throw new Error('blocked')}})")
        p.reload()
        p.locator('[data-known="2"]').click()
        self.assertEqual(p.locator('#rad-progress').inner_text(), '1 / 214')
        self.assertIn('phiên đang mở', p.locator('#rad-storage').inner_text())

    def test_layout_and_screenshots(self):
        p = self.page
        for width, name in [(1440,'desktop'),(390,'mobile'),(320,'small-mobile')]:
            p.set_viewport_size({'width':width,'height':900})
            self.assertTrue(p.evaluate('document.documentElement.scrollWidth <= innerWidth'), name)
            p.screenshot(path=str(ROOT / '_downloads' / f'radicals-{name}.png'), animations='disabled')
        p.locator('.menu-toggle').click()
        self.assertEqual(p.locator('.menu-toggle').get_attribute('aria-expanded'), 'true')
        p.locator('.menu-toggle').click()
        self.assertEqual(p.locator('.menu-toggle').get_attribute('aria-expanded'), 'false')
        p.evaluate("document.documentElement.dataset.theme = 'dark'")
        p.screenshot(path=str(ROOT / '_downloads' / 'radicals-dark.png'), animations='disabled')
        p.locator('#rad-search').fill('214')
        self.assertTrue(p.locator('.rad-card[data-id="214"]').is_visible())
        p.locator('.rad-card[data-id="214"]').scroll_into_view_if_needed()
        p.screenshot(path=str(ROOT / '_downloads' / 'radicals-card-mobile.png'), animations='disabled')

    def test_no_javascript(self):
        with self.browser.new_context(java_script_enabled=False) as context:
            p = context.new_page()
            p.goto(self.url)
            self.assertEqual(p.locator('.rad-card:visible').count(),214)
            self.assertTrue(p.locator('#rad-tools').is_hidden())


if __name__ == '__main__':
    unittest.main()
