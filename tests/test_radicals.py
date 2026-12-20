"""Kiểm tra dữ liệu và hành vi học bộ thủ trên Chromium thật."""
import functools
import hashlib
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
import threading
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from radicals import get_radicals, GROUPS
from radicals_media import media_rows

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

    def test_complete_media(self):
        rows = media_rows()
        self.assertEqual(len(rows),214)
        audio = ROOT / 'site/assets/audio/radicals'
        manifest = json.loads((audio / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(len(manifest['items']),214)
        for row, item in zip(rows,manifest['items']):
            path = ROOT / 'site/assets/img/radicals' / f"{row['id']:03}.svg"
            svg = ET.fromstring(path.read_text(encoding='utf-8'))
            self.assertEqual(svg.get('viewBox'), '0 0 480 300')
            self.assertIn(row['mnemonic'],path.read_text(encoding='utf-8'))
            self.assertEqual(item['id'],row['id'])
            self.assertEqual(item['pinyin'],row['pinyin'])
            data = (audio / item['file']).read_bytes()
            self.assertGreater(len(data),1000)
            self.assertEqual(hashlib.sha256(data).hexdigest(), item['sha256'])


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
            self.assertEqual(p.locator('.rad-illustration img').count(),214)
            self.assertEqual(p.locator('audio[controls]').count(),214)
            self.assertEqual(p.locator('[data-morph]:visible').count(),0)

    def test_audio_playback_and_flash(self):
        p = self.page
        p.locator('#rad-search').fill('46')
        p.locator('[data-audio="46"][data-rate="1"]').click()
        p.wait_for_function("document.querySelector('#rad-audio-host audio')?.readyState >= 2")
        self.assertEqual(p.locator('#rad-audio-host audio').evaluate('(a)=>a.playbackRate'),1)
        self.assertFalse(p.locator('#rad-audio-stop').is_disabled())
        p.locator('#rad-audio-stop').click()
        self.assertEqual(p.locator('#rad-audio-host audio').count(),0)
        p.locator('[data-audio="46"][data-rate="0.75"]').click()
        p.wait_for_function("document.querySelector('#rad-audio-host audio')?.readyState >= 2")
        self.assertEqual(p.locator('#rad-audio-host audio').evaluate('(a)=>a.playbackRate'),0.75)
        p.locator('#rad-search').fill('74')
        self.assertEqual(p.locator('#rad-audio-host audio').count(),0)
        p.locator('#rad-study').click()
        self.assertTrue(p.locator('#rad-answer').is_hidden())
        p.locator('#rad-flash-audio [data-rate="1"]').click()
        p.wait_for_function("document.querySelector('#rad-audio-host audio')?.readyState >= 2")
        p.locator('#rad-reveal').click()
        # Ảnh có thể đang được thay bằng hoạt ảnh tự chạy; khung hình phải hiện.
        self.assertTrue(p.locator('#rad-answer .rad-illustration').is_visible())
        self.assertIn('074.svg', p.locator('#rad-answer .rad-illustration img').get_attribute('src'))
        p.locator('#rad-close').click()
        self.assertEqual(p.locator('#rad-audio-host audio').count(),0)

    def test_audio_network_error_and_retry(self):
        p = self.page
        p.route('**/assets/audio/radicals/*.mp3', lambda route: route.fulfill(status=404,body='missing'))
        p.locator('#rad-search').fill('46')
        p.locator('[data-audio="46"][data-rate="1"]').click()
        p.wait_for_function("document.getElementById('rad-audio-status').textContent.includes('Không')")
        self.assertTrue(p.locator('#rad-audio-stop').is_disabled())
        self.assertEqual(p.locator('[data-audio="46"][data-rate="1"]').get_attribute('aria-pressed'),'false')
        p.unroute('**/assets/audio/radicals/*.mp3')
        p.locator('[data-audio="46"][data-rate="1"]').click()
        p.wait_for_function("document.querySelector('#rad-audio-host audio')?.readyState >= 2")

    def test_audio_timeout_and_browser_permission(self):
        p = self.page
        p.add_init_script('HTMLMediaElement.prototype.play=function(){return new Promise(()=>{});}')
        p.reload()
        p.clock.install()
        p.locator('#rad-search').fill('46')
        p.locator('[data-audio="46"][data-rate="1"]').click()
        self.assertEqual(p.locator('[data-audio="46"][data-rate="1"]').get_attribute('aria-busy'),'true')
        p.clock.fast_forward(15001)
        self.assertIn('quá 15 giây',p.locator('#rad-audio-status').inner_text())
        self.assertTrue(p.locator('#rad-audio-stop').is_disabled())
        p.evaluate("() => { HTMLMediaElement.prototype.play=function(){return Promise.reject(new DOMException('blocked','NotAllowedError'));}; }")
        p.locator('[data-audio="46"][data-rate="1"]').click()
        p.wait_for_function("document.getElementById('rad-audio-status').textContent.includes('chặn')")
        self.assertEqual(p.locator('#rad-audio-host audio').count(),0)

    def test_decode_all_audio_and_images(self):
        result = self.page.evaluate('''async () => {
            const context = new AudioContext();
            const errors = [];
            for(let start=1;start<=214;start+=8){
                await Promise.all(Array.from({length:Math.min(8,215-start)},async (_,i)=>{
                    const id=String(start+i).padStart(3,'0');
                    const response=await fetch(`assets/audio/radicals/${id}.mp3`);
                    if(!response.ok){errors.push(id+':http');return;}
                    try{
                        const decoded=await context.decodeAudioData(await response.arrayBuffer());
                        if(decoded.duration < .2 || decoded.duration > 8) errors.push(id+':duration');
                    }catch{errors.push(id+':decode');}
                    const img=new Image();img.src=`assets/img/radicals/${id}.svg`;
                    try{await img.decode();}catch{errors.push(id+':image');}
                }));
            }
            await context.close();
            return errors;
        }''')
        self.assertEqual(result,[])

    def test_morph_animation(self):
        p = self.page
        p.locator('#rad-search').fill('46')
        card = p.locator('.rad-card[data-id="46"]')
        button = card.locator('[data-morph]')
        self.assertEqual(button.get_attribute('data-morph'), '山')
        # Hình hiện trên màn hình thì tự chạy, không đọc từng bước cho trình đọc màn hình.
        card.locator('figure').scroll_into_view_if_needed()
        p.wait_for_selector('.rad-card[data-id="46"] canvas', timeout=3000)
        self.assertEqual(button.get_attribute('aria-pressed'), 'true')
        self.assertEqual(card.locator('.rad-morph-status').get_attribute('aria-live'), 'off')
        self.assertEqual(card.locator('img').evaluate('(i)=>i.style.visibility'), 'hidden')
        # Bấm lại khi đang chạy thì dừng và trả về hình gốc.
        button.click()
        self.assertEqual(card.locator('canvas').count(), 0)
        self.assertEqual(button.inner_text(), 'Xem hình biến thành bộ')
        # Đã tự chạy một lần thì không tự chạy lại sau khi dừng.
        p.wait_for_timeout(900)
        self.assertEqual(card.locator('canvas').count(), 0)
        # Bấm tay: đi qua đủ 4 bước (khoảng 6 giây) rồi có nút xem lại; trạng thái được đọc.
        button.click()
        self.assertIsNone(card.locator('.rad-morph-status').get_attribute('aria-live'))
        p.wait_for_function("document.querySelector('.rad-card[data-id=\"46\"] .rad-morph-status').textContent.startsWith('Bước 3/4')", timeout=8000)
        p.wait_for_function("document.querySelector('.rad-card[data-id=\"46\"] [data-morph]').textContent === 'Xem lại biến hình'", timeout=8000)
        self.assertIn('Đã biến thành bộ 山', card.locator('.rad-morph-status').inner_text())
        card.screenshot(path=str(ROOT/'_downloads/radicals-morph-end.png'), animations='disabled')
        # Đổi bộ lọc thì hủy hoạt ảnh.
        p.locator('#rad-search').fill('4')
        self.assertEqual(card.locator('canvas').count(), 0)
        # Giảm chuyển động (Windows tắt hiệu ứng): bấm tay vẫn chạy đủ các bước; lỗi hình: báo lỗi, không còn canvas.
        p.emulate_media(reduced_motion='reduce')
        p.locator('#rad-search').fill('85')
        p.locator('.rad-card[data-id="85"] [data-morph]').click()
        p.wait_for_function("document.querySelector('.rad-card[data-id=\"85\"] .rad-morph-status').textContent.startsWith('Bước 2/4')", timeout=3000)
        p.wait_for_function("document.querySelector('.rad-card[data-id=\"85\"] .rad-morph-status').textContent.startsWith('Bước 3/4')", timeout=4000)
        p.evaluate("() => { HTMLImageElement.prototype.decode = () => Promise.reject(new Error('x')); }")
        p.locator('#rad-search').fill('74')
        p.locator('.rad-card[data-id="74"] [data-morph]').click()
        p.wait_for_function("document.querySelector('.rad-card[data-id=\"74\"] .rad-morph-status').textContent.includes('Không tạo được')")
        self.assertEqual(p.locator('canvas').count(), 0)
        self.assertEqual(p.locator('.rad-card[data-id="74"] img').evaluate('(i)=>i.style.visibility'), '')

    def test_morph_in_flash_answer(self):
        p = self.page
        p.locator('#rad-search').fill('74')
        p.locator('#rad-study').click()
        p.locator('#rad-reveal').click()
        # Hiện đáp án thì hình tự biến đổi.
        p.wait_for_selector('#rad-answer canvas', timeout=3000)
        p.locator('#rad-close').click()
        self.assertEqual(p.locator('#rad-answer canvas').count(), 0)

    def test_morph_autoplay_on_scroll(self):
        p = self.page
        p.locator('.rad-card[data-id="10"] figure').scroll_into_view_if_needed()
        p.wait_for_function("document.querySelectorAll('.rad-grid canvas').length === 1", timeout=3000)
        first = p.locator('.rad-grid canvas').evaluate("(c) => Number(c.closest('.rad-card').dataset.id)")
        self.assertLess(first, 30)
        # Cuộn đi xa: hình cũ dừng, hình đang hiện mới tự chạy; mỗi lúc chỉ một canvas.
        p.locator('.rad-card[data-id="200"] figure').scroll_into_view_if_needed()
        p.wait_for_function("(() => { const c = document.querySelector('.rad-grid canvas'); return c && Number(c.closest('.rad-card').dataset.id) > 180; })()", timeout=3000)
        self.assertEqual(p.locator('canvas').count(), 1)
        # Chọn "Chỉ chạy khi bấm": hình tự chạy dừng, không chạy hình mới; lựa chọn được nhớ sau khi tải lại.
        p.locator('#rad-morph-mode').select_option('click')
        self.assertEqual(p.locator('canvas').count(), 0)
        p.reload()
        p.wait_for_selector('#rad-tools:not([hidden])')
        self.assertEqual(p.locator('#rad-morph-mode').input_value(), 'click')
        p.locator('.rad-card[data-id="10"] figure').scroll_into_view_if_needed()
        p.wait_for_timeout(1500)
        self.assertEqual(p.locator('canvas').count(), 0)
        p.locator('#rad-morph-mode').select_option('auto')
        p.wait_for_selector('.rad-grid canvas', timeout=3000)

    def test_morph_gentle_when_reduced_motion(self):
        # Máy tắt hiệu ứng (Windows "Animation effects" = Off): vẫn tự chạy, bản nhẹ không có điểm ảnh bay.
        with self.browser.new_context(reduced_motion='reduce', viewport={'width': 1440, 'height': 1000}) as context:
            q = context.new_page()
            q.goto(self.url)
            q.wait_for_selector('#rad-tools:not([hidden])')
            q.locator('#rad-search').fill('46')
            q.locator('.rad-card[data-id="46"] figure').scroll_into_view_if_needed()
            status = "document.querySelector('.rad-card[data-id=\"46\"] .rad-morph-status').textContent"
            q.wait_for_function(f"{status}.startsWith('Bước 3/4: mảng mực mờ dần')", timeout=6000)
            q.locator('.rad-card[data-id="46"] figure').screenshot(path=str(ROOT/'_downloads/radicals-morph-gentle.png'))
            q.wait_for_function(f"{status}.startsWith('Đã biến thành bộ')", timeout=6000)
            # Bấm tay: bản đầy đủ với điểm ảnh bay thành nét.
            q.locator('.rad-card[data-id="46"] [data-morph]').click()
            q.wait_for_function(f"{status}.startsWith('Bước 3/4: từng phần')", timeout=6000)

    def test_media_screenshots(self):
        p = self.page
        p.locator('#rad-search').fill('46')
        card=p.locator('.rad-card[data-id="46"]')
        card.scroll_into_view_if_needed()
        card.locator('img').evaluate('(i)=>i.decode()')
        card.screenshot(path=str(ROOT/'_downloads/radicals-illustration-desktop.png'),animations='disabled')
        p.set_viewport_size({'width':390,'height':950})
        card.scroll_into_view_if_needed()
        p.screenshot(path=str(ROOT/'_downloads/radicals-illustration-mobile.png'),animations='disabled')
        self.assertTrue(p.evaluate('document.documentElement.scrollWidth <= innerWidth'))


if __name__ == '__main__':
    unittest.main()
