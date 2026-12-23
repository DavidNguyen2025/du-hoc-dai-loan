"""Trang học bộ thủ tiếng Việt, tái sử dụng khung giao diện website."""
import hashlib
import html
from radicals import get_radicals, GROUPS
from radicals_media import build_illustrations
from radicals_common import WEEKS, COMMON_IDS

def entry(lang, prefix):
    texts = {
        'vi': ('Tiếng Trung phồn thể', 'Học 214 bộ thủ bằng liên tưởng', 'Hình minh họa, tiếng đọc, nghĩa Việt và cảnh ghi nhớ theo không gian, thời gian, đời sống.', 'Khám phá bộ thủ'),
        'en': ('Traditional Chinese', 'Learn 214 radicals through visual associations', 'Vietnamese resource with illustrations, Mandarin audio, meanings and memory scenes.', 'Open Vietnamese resource'),
        'zh': ('繁體中文', '透過情境聯想學習 214 部首', '越南語教材：情境插圖、華語發音、越南語釋義，以及空間、時間和生活情境記憶法。', '開啟越南語教材'),
    }
    kicker, title, desc, action = texts[lang]
    return f'<section class="section section--soft"><div class="container"><span class="kicker">{kicker}</span><h2>{title}</h2><p>{desc}</p><a class="btn" href="{prefix}hoc-bo-thu.html" hreflang="vi">{action}</a></div></section>'

def render(build):
    rows = get_radicals()
    build_illustrations(build.OUT)
    COMMON_SET = set(COMMON_IDS)
    esc = html.escape
    cards = []
    for r in rows:
        variants = f'<p>Dạng thường gặp: <span lang="zh-Hant">{esc(r["variants"])}</span></p>' if r['variants'] else ''
        note = f'<p class="rad-note"><strong>Phân biệt:</strong> {esc(r["note"])}</p>' if r['note'] else ''
        cards.append(f'''<article class="rad-card" id="bo-{r['id']:03}" data-id="{r['id']}" data-common="{1 if r['id'] in COMMON_SET else 0}" data-group="{r['group']}" data-strokes="{r['strokes']}">
          <div class="rad-card-top"><span>#{r['id']:03} · {r['strokes']} nét</span><span class="rad-tag">{'★ Thông dụng · ' if r['id'] in COMMON_SET else ''}{GROUPS[r['group']]}</span></div>
          <div class="rad-heading"><span class="rad-char" lang="zh-Hant">{r['char']}</span><div><h2>{esc(r['name'])}</h2><p><span lang="zh-Latn">{r['pinyin']}</span> · {esc(r['meaning'])}</p></div></div>
          <figure class="rad-illustration"><img src="assets/img/radicals/{r['id']:03}.svg" alt="Liên tưởng bộ {esc(r['name'])}: {esc(r['mnemonic'])}" width="480" height="300" loading="lazy" decoding="async"><figcaption>Hình gợi nhớ · {esc(r['meaning'])}</figcaption><button type="button" class="rad-morph-play" data-morph="{r['char']}" aria-pressed="false" hidden>Xem hình biến thành bộ</button><span class="rad-morph-status" role="status"></span></figure>
          {audio_buttons(r)}
          <noscript><audio controls preload="none" aria-label="Nghe âm {r['pinyin']}"><source src="assets/audio/radicals/{r['id']:03}.mp3" type="audio/mpeg"></audio></noscript>
          {variants}<p class="rad-mnemonic"><strong>Cảnh ghi nhớ</strong><br>{esc(r['mnemonic'])}</p>{note}
          <button type="button" class="rad-known" data-known="{r['id']}" aria-pressed="false" hidden>Đánh dấu đã nhớ · {r['char']}</button>
        </article>''')
    groups = ''.join(f'<option value="{key}">{value}</option>' for key,value in GROUPS.items())
    strokes = ''.join(f'<option value="{n}">{n} nét</option>' for n in range(1,18))
    path = 'hoc-bo-thu.html'
    title = 'Học 214 bộ thủ phồn thể bằng liên tưởng'
    # Đây là học liệu Việt ngữ, không khai báo bản dịch chưa tồn tại.
    out = build.head('', path, title, 'Học 214 bộ Khang Hy với hình minh họa, tiếng đọc Hoa ngữ Đài Loan, Pinyin, nghĩa Việt và mẹo nhớ theo không gian, thời gian, đời sống.', 'nthu-campus', [], alternates=False,
                     extra=f'<link rel="stylesheet" href="{versioned(build, "assets/css/radicals.css")}">')
    out += build.header('', 'learn', 'hoc-tap/index.html').replace('<body>', '<body class="radicals-page">', 1)
    out += f'''<section class="rad-hero"><div class="container">
      <nav aria-label="Đường dẫn"><a href="index.html">Trang chủ</a> / <a href="hoc-tap/index.html">Học tập</a> / Tiếng Trung phồn thể</nav>
      <p class="rad-eyebrow">BƯỚC ĐẦU TIÊN · TIẾNG TRUNG DU HỌC ĐÀI LOAN</p>
      <h1>214 bộ thủ.<br><span>Nhớ bằng một khung cảnh.</span></h1>
      <p class="rad-lead">Đưa từng bộ vào căn phòng, con đường hay một thời điểm trong ngày. Xem hình minh họa, nghe tiếng đọc và tự kể lại để nhớ lâu hơn.</p>
      <div class="rad-hero-links"><a class="btn" href="#rad-library">Bắt đầu học</a><a class="btn btn--outline" href="hoc-tap/bo-thu-thong-dung.html">50 bộ thủ thông dụng</a><a class="btn btn--outline" href="#rad-help">Hướng dẫn sử dụng</a></div>
      <div class="rad-stats"><span><strong>214</strong> bộ Khang Hy</span><span><strong>6</strong> nhóm liên tưởng</span><span><strong id="rad-progress">0 / 214</strong> bộ tự đánh dấu đã nhớ</span></div>
    </div></section>
    <section class="section" aria-labelledby="rad-why-title"><div class="container">
      <p class="rad-eyebrow">HIỂU NỀN TẢNG TRƯỚC KHI GHI NHỚ</p>
      <h2 id="rad-why-title">Vì sao nên làm quen với bộ thủ trước?</h2>
      <p class="rad-why-lead">Người mới học tiếng Trung thường không biết bắt đầu từ đâu, nên chọn cách quen thuộc nhất: <strong>học thuộc từng chữ một</strong>, chép đi chép lại cho đến khi nhớ. Lúc đầu cách này có vẻ nhanh, nhưng <strong>không phải cách học đường dài</strong>. Mỗi chữ được nhớ như một khối nét rời rạc, không có gì để móc vào nhau; học được vài chục chữ thì bắt đầu lẫn những chữ na ná, vài tuần không ôn là quên.</p>
      <div class="rad-compare">
        <article class="rad-compare-bad"><h3>Học thuộc từng chữ riêng lẻ</h3><ul><li>Mỗi chữ là một hình mới phải nhớ từ con số không.</li><li>Không có điểm nhớ, chỉ trông vào lặp lại.</li><li>Càng nhiều chữ càng dễ lẫn, dễ quên.</li><li>Gặp chữ lạ thì không biết đoán, không biết tra.</li></ul></article>
        <article class="rad-compare-good"><h3>Học qua bộ thủ và ngữ cảnh</h3><ul><li>Chữ mới được ghép từ những bộ đã quen.</li><li>Mỗi bộ là một điểm nhớ, gợi nghĩa hoặc gợi âm.</li><li>Chữ đặt trong từ, câu, tình huống cụ thể nên có liên tưởng.</li><li>Gặp chữ lạ vẫn tách được thành phần để đoán và tra.</li></ul></article>
      </div>
      <p>Nhớ chữ lâu cần ba thứ: <strong>liên tưởng đến ngữ cảnh</strong> (chữ dùng trong từ nào, câu nào, tình huống nào), <strong>có điểm để nhớ</strong>, và <strong>biết chữ được tạo nên từ những bộ nào</strong>. Ví dụ <span lang="zh-Hant">媽</span> (mẹ) gồm bộ Nữ <span lang="zh-Hant">女</span> gợi nghĩa “người phụ nữ” và <span lang="zh-Hant">馬</span> (mǎ) gợi âm đọc <span lang="zh-Latn">mā</span>; gắn vào câu quen thuộc <span lang="zh-Hant">媽媽好</span> thì chữ có nghĩa, có âm, có ngữ cảnh. Chữ <span lang="zh-Hant">休</span> (nghỉ) gồm người <span lang="zh-Hant">亻</span> bên cạnh cây <span lang="zh-Hant">木</span>: hình dung người tựa gốc cây nghỉ ngơi là khó quên.</p>
      <p><strong>Vì vậy nên làm quen bộ thủ trước.</strong> Bộ thủ là những “viên gạch” tạo nên hàng nghìn chữ Hán. Biết trước các viên gạch thì mỗi chữ mới không còn là một hình lạ, mà là sự kết hợp của những phần bạn đã biết. Bộ thủ cũng là thành phần dùng để phân loại và tra cứu chữ trong từ điển.</p>
      <div class="rad-reasons">
        <article><h3>Nhìn chữ có cấu trúc</h3><p>Nhận ra thành phần quen thuộc giúp bạn chia chữ thành những phần dễ quan sát. Chẳng hạn, <span lang="zh-Hant">氵</span> là dạng thường gặp của bộ Thủy <span lang="zh-Hant">水</span>, xuất hiện trong <span lang="zh-Hant">河</span> (sông) và <span lang="zh-Hant">海</span> (biển).</p></article>
        <article><h3>Có gợi ý để nhớ nghĩa</h3><p>Trong nhiều chữ, bộ thủ gợi một nhóm nghĩa: <span lang="zh-Hant">氵</span> thường liên quan đến nước, <span lang="zh-Hant">木</span> đến cây hoặc gỗ. Đây là điểm tựa liên tưởng; vẫn cần tra nghĩa của từng chữ trong từ cụ thể.</p></article>
        <article><h3>Tra chữ chưa biết cách đọc</h3><p>Khi chưa biết Pinyin, bạn có thể tra theo bộ thủ rồi số nét còn lại trong từ điển có hỗ trợ. Ví dụ, với <span lang="zh-Hant">河</span>, tìm ở bộ <span lang="zh-Hant">水</span> (dạng <span lang="zh-Hant">氵</span>), phần còn lại <span lang="zh-Hant">可</span> có 5 nét.</p></article>
        <article><h3>Có điểm tựa khi học chữ phồn thể</h3><p>Chữ phồn thể được dùng tại Đài Loan. Quen các thành phần như <span lang="zh-Hant">言</span> trong <span lang="zh-Hant">語</span> (ngôn ngữ), <span lang="zh-Hant">金</span> trong <span lang="zh-Hant">銀</span> (bạc) giúp bạn quan sát và ôn lại chữ theo nhóm.</p></article>
      </div>
      <p class="rad-learning-note"><strong>Học trước để có nền, rồi học song song.</strong> Không cần thuộc hết 214 bộ mới bắt đầu tiếng Trung. Hãy làm quen vài bộ thông dụng như <span lang="zh-Hant">人、口、手、心、水、木</span>, đồng thời học Pinyin, thanh điệu, từ vựng và câu giao tiếp. Bộ thủ không cho biết chắc nghĩa hay cách đọc của mọi chữ và không thay thế luyện nghe, nói, đọc, viết.</p>
    </div></section>
    <section class="section"><div class="container rad-layout">
      <aside class="rad-guide" id="rad-help"><p class="rad-eyebrow">PHƯƠNG PHÁP HỌC</p><h2>Tạo một hành trình trong trí nhớ</h2>
        <ol><li><strong>Chọn nơi chốn:</strong> bàn học, cửa nhà, sân trường hoặc bến xe.</li><li><strong>Chọn thời điểm:</strong> sáng, trưa, chiều hoặc tối.</li><li><strong>Đặt hình vào cảnh:</strong> 山 là ba đỉnh núi; 日 là nắng trưa ngoài cửa; 月 là trăng khi đêm xuống.</li><li><strong>Che nghĩa và tự nhớ:</strong> nói tên, nghĩa và kể lại cảnh trước khi xem đáp án.</li></ol>
        <p>Mỗi lần có thể học 5–10 bộ rồi ôn lại vào hôm sau. Đây là gợi ý nhịp học, không phải cam kết ghi nhớ.</p>
        <details><summary>Hướng dẫn sử dụng</summary><p>Tìm bằng chữ, Pinyin có/không dấu, tên Hán Việt, nghĩa Việt, dạng biến thể hoặc số thứ tự 1–214. Kết hợp bộ lọc chủ đề, số nét và trạng thái; “Xóa bộ lọc” đưa về toàn bộ danh sách.</p><p>“Tự kiểm tra” dùng các bộ đang lọc. Chọn “Hiện nghĩa & mẹo nhớ” để xem đáp án và hình minh họa, “Trước/Sau” để chuyển bộ. Có thể nghe âm ngay khi đang che nghĩa. Đánh dấu đã nhớ là tự đánh giá, không phải điểm kiểm tra.</p><p>Tiến độ được lưu riêng trong trình duyệt, không đồng bộ tài khoản. Có thể bỏ dấu từng bộ hoặc dùng “Xóa tiến độ” và xác nhận. Nếu trình duyệt chặn lưu trữ, tiến độ chỉ còn trong phiên đang mở. Không có kết quả thì xóa bộ lọc.</p><p>Số nét là số nét của dạng bộ gốc Khang Hy, chưa có hoạt họa thứ tự viết nét. Nút ngôn ngữ trên đầu trang dẫn tới trang chủ tương ứng; học liệu này viết cho người Việt.</p></details>
        <details><summary>Cách xem hình và nghe tiếng đọc</summary><p>Mỗi bộ có hình liên tưởng với vật chính ở giữa, vật phụ và mốc ngày/đêm. Đọc câu chuyện ngay dưới hình để nối vật thật với hình bộ thủ. Hình là ký hiệu hỗ trợ nhớ, không phải minh chứng về nguồn gốc chữ.</p><p>Mỗi hình tự chạy hoạt ảnh một lần khi cuộn tới (và khi hiện đáp án tự kiểm tra), khoảng 6 giây gồm 4 bước: hình vật thật → giản lược thành mảng mực → từng phần của hình dịch dần thành nét → thành bộ kèm Pinyin. Mỗi lúc chỉ một hình chạy. Bấm “Dừng hoạt ảnh” để dừng, “Xem lại biến hình” hoặc “Xem hình biến thành bộ” để phát lại. Đây là hiệu ứng liên tưởng, không phải thứ tự viết nét hay nguồn gốc chữ. Nếu máy tắt hiệu ứng chuyển động (ví dụ Windows tắt “Animation effects”), hình tự chạy bản nhẹ: mảng mực mờ dần và nét chữ hiện dần tại chỗ, không có điểm ảnh bay; bấm nút dưới hình để xem bản đầy đủ. Muốn hình đứng yên đến khi bấm, chọn “Hoạt ảnh hình: Chỉ chạy khi bấm” (trình duyệt sẽ nhớ lựa chọn); bộ hiếm có thể hiển thị khác tùy phông chữ của máy.</p><p>Bấm “Nghe âm” để nghe Pinyin bằng giọng tổng hợp Hoa ngữ Đài Loan. “Nghe chậm” phát ở tốc độ 75%, giữ cao độ khi trình duyệt hỗ trợ. “Dừng đọc” tắt âm hiện tại. Âm cũng dừng khi chuyển thẻ, đổi bộ lọc hoặc rời trang; chỉ một âm được phát mỗi lúc, không tự phát.</p><p>Âm thanh tải khi bấm nên cần mạng nếu chưa được trình duyệt lưu. Nếu báo lỗi hoặc quá 15 giây, kiểm tra mạng và thử lại; kiểm tra âm lượng/chế độ im lặng trên thiết bị nếu không nghe thấy. Không cần microphone hay cài giọng đọc. Khi tắt JavaScript, dùng thanh phát âm thanh bên dưới mỗi hình.</p><p>Âm là giọng tổng hợp tham khảo, chưa được giáo viên kiểm duyệt toàn bộ; Pinyin thể hiện âm đang luyện. Các bộ đa âm còn có cách đọc khác tùy ngữ cảnh.</p></details>
        <details><summary>Hiểu đúng bộ thủ và mẹo nhớ</summary><p>Đây là bộ 214 bộ Khang Hy dùng để học và tra cứu; từ điển hiện đại có thể tổ chức khác. Chủ đề được nhóm để dễ học, không phải phân loại ngôn ngữ học. Không cần thuộc hết 214 bộ trước khi học từ.</p><p>Mẹo nhớ là liên tưởng tự biên soạn, không phải từ nguyên. Bộ thủ hỗ trợ nhận diện; không bảo đảm suy ra nghĩa hoặc phát âm của mọi chữ. Pinyin ở đây là âm tham khảo của bộ, không phải âm của mọi chữ chứa bộ đó.</p></details>
        <details><summary>Nguồn đối chiếu</summary><p>Thứ tự và dạng bộ đối chiếu <a href="https://www.unicode.org/charts/PDF/U2F00.pdf" target="_blank" rel="noopener">Unicode Kangxi Radicals</a>. Có thể tra thêm âm và nghĩa tại <a href="https://xiaoma.info/bushou.php?ext=1" target="_blank" rel="noopener">Xiaoma Cidian</a> và <a href="https://dict.revised.moe.edu.tw/" target="_blank" rel="noopener">Từ điển Bộ Giáo dục Đài Loan</a>. Nghĩa Việt được biên soạn ngắn theo ngữ cảnh bộ; các bộ đa âm có chú thích khi cần.</p></details>
      </aside>
      <div id="rad-library"><h2>Thư viện bộ thủ</h2><p>Học theo chủ đề hoặc tra theo thứ tự Khang Hy.</p>
        <noscript><p>JavaScript đang tắt. Bạn vẫn đọc được toàn bộ 214 bộ, xem hình và nghe bằng thanh âm thanh; bật JavaScript để tìm kiếm, lọc, nghe chậm và lưu tiến độ.</p></noscript>
        <div class="rad-tools" id="rad-tools" hidden>
          <label class="rad-search">Tìm bộ thủ<input id="rad-search" type="search" maxlength="100" placeholder="Ví dụ: 水, thuy, shui, nước, 85…"></label>
          <label>Chủ đề<select id="rad-group"><option value="">Tất cả chủ đề</option><option value="common">★ 50 bộ thông dụng</option>{groups}</select></label>
          <label>Số nét<select id="rad-strokes"><option value="">Tất cả số nét</option>{strokes}</select></label>
          <label>Trạng thái<select id="rad-state"><option value="">Tất cả</option><option value="new">Chưa nhớ</option><option value="known">Đã nhớ</option></select></label>
          <label>Hoạt ảnh hình<select id="rad-morph-mode"><option value="auto">Tự chạy khi cuộn tới</option><option value="click">Chỉ chạy khi bấm</option></select></label>
          <div class="rad-actions"><button type="button" id="rad-clear">Xóa bộ lọc</button><button type="button" id="rad-study" aria-expanded="false" aria-controls="rad-flash">Tự kiểm tra</button><button type="button" id="rad-reset">Xóa tiến độ</button></div>
        </div>
        <div class="rad-audio-bar" id="rad-audio-bar" hidden><span class="rad-audio-icon" aria-hidden="true">♪</span><p id="rad-audio-status" role="status">Chọn “Nghe âm” trên một bộ để nghe phát âm tiếng Hoa Đài Loan.</p><button type="button" id="rad-audio-stop" disabled>Dừng đọc</button></div><div id="rad-audio-host" hidden></div>
        <p id="rad-storage" role="status"></p><p id="rad-count" role="status">Hiển thị 214 / 214 bộ</p>
        <section class="rad-flash" id="rad-flash" aria-label="Thẻ tự kiểm tra" hidden>
          <p id="rad-flash-position" aria-live="polite"></p><div id="rad-flash-char" class="rad-char" lang="zh-Hant"></div>
          <div class="rad-audio-actions" id="rad-flash-audio"></div>
          <button type="button" id="rad-reveal" aria-expanded="false" aria-controls="rad-answer">Hiện nghĩa & mẹo nhớ</button><div id="rad-answer" hidden></div>
          <div class="rad-actions"><button type="button" id="rad-prev">← Trước</button><button type="button" id="rad-next">Sau →</button><button type="button" id="rad-close">Đóng tự kiểm tra</button></div>
        </section>
        <p id="rad-empty" class="rad-empty" hidden>Không tìm thấy bộ phù hợp. Thử từ ngắn hơn hoặc chọn “Xóa bộ lọc”.</p>
        <div class="rad-grid">{''.join(cards)}</div>
      </div>
    </div></section>'''
    out += f'<script src="{versioned(build, "assets/js/radicals.js")}" defer></script>' + build.footer('')
    build.write(path, out)

def versioned(build, rel):
    """Thêm ?v=<mã nội dung> để trình duyệt tải bản mới ngay sau mỗi lần cập nhật CSS/JS."""
    digest = hashlib.sha256((build.OUT / rel).read_bytes()).hexdigest()[:10]
    return f'{rel}?v={digest}'

def audio_buttons(row):
    speaker = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 9h4l5-4v14l-5-4H3zM16 8q5 4 0 8M18 4q9 8 0 16"/></svg>'
    return f'''<div class="rad-audio-actions">
      <button type="button" data-audio="{row['id']}" data-rate="1" aria-label="Nghe âm bộ {row['name']}, {row['pinyin']}" aria-pressed="false" hidden>{speaker}<span>Nghe âm</span></button>
      <button type="button" data-audio="{row['id']}" data-rate="0.75" aria-label="Nghe chậm bộ {row['name']}, {row['pinyin']}" aria-pressed="false" hidden>{speaker}<span>Nghe chậm</span></button>
    </div>'''

COMMON_PATH = 'hoc-tap/bo-thu-thong-dung.html'

def render_common(build):
    """Trang 50 bộ thủ thông dụng (tiếng Việt), lộ trình 5 tuần, mỗi bộ 3 chữ ví dụ."""
    esc = html.escape
    rows = {r['id']: r for r in get_radicals()}
    p = '../'
    weeks_html, toc = [], []
    for wi, (week, theme, items) in enumerate(WEEKS, 1):
        cards = []
        for rid, examples in items:
            r = rows[rid]
            variants = f'<span class="cr-variant" lang="zh-Hant" title="Dạng thường gặp">{esc(r["variants"])}</span>' if r['variants'] else ''
            ex = ''.join(f'<li><span class="cr-ex-char" lang="zh-Hant">{c}</span><span class="cr-ex-text"><span lang="zh-Latn">{py}</span><span class="cr-mean">{esc(m)}</span></span></li>' for c, py, m in examples)
            cards.append(f'''<article class="cr-card">
          <div class="cr-head"><span class="cr-char" lang="zh-Hant">{r['char']}</span>{variants}
            <div><h3>Bộ {esc(r['name'])}</h3><p><span lang="zh-Latn">{r['pinyin']}</span> · <span class="cr-mean">{esc(r['meaning'])}</span></p></div></div>
          <ul class="cr-ex" aria-label="Chữ ví dụ có bộ {esc(r['name'])}">{ex}</ul>
          <a class="cr-more" href="{p}hoc-bo-thu.html#bo-{rid:03}">Xem hình, nghe âm · #{rid:03}</a>
        </article>''')
        toc.append(f'<li><a href="#tuan-{wi}"><strong>{week}</strong> {esc(theme)}</a></li>')
        weeks_html.append(f'''<section class="cr-week" id="tuan-{wi}" aria-labelledby="tuan-{wi}-h"><p class="rad-eyebrow">{week.upper()} · 10 BỘ</p><h2 id="tuan-{wi}-h">{esc(theme)}</h2>
        <div class="cr-grid">{''.join(cards)}</div></section>''')
    title = '50 bộ thủ thông dụng nhất: lộ trình 5 tuần kèm chữ ví dụ'
    desc = '50 bộ thủ tiếng Trung phồn thể thông dụng nhất, chia lộ trình 5 tuần, mỗi bộ có dạng thường gặp, Pinyin, nghĩa Việt và 3 chữ ví dụ dùng hằng ngày ở Đài Loan.'
    css = f'{p}{versioned(build, "assets/css/radicals.css")}'
    out = build.head(p, COMMON_PATH, title, desc, 'jiufen', [], alternates=False, extra=f'<link rel="stylesheet" href="{css}">')
    out += build.header(p, 'learn', 'hoc-tap/index.html').replace('<body>', '<body class="radicals-page">', 1)
    out += f'''<section class="rad-hero"><div class="container">
      <nav aria-label="Đường dẫn"><a href="{p}index.html">Trang chủ</a> / <a href="index.html">Học tập</a> / 50 bộ thủ thông dụng</nav>
      <p class="rad-eyebrow">HỌC ÍT, DÙNG NHIỀU · TIẾNG TRUNG PHỒN THỂ</p>
      <h1>50 bộ thủ thông dụng.<br><span>5 tuần, mỗi tuần 10 bộ.</span></h1>
      <p class="rad-lead">Không cần thuộc hết 214 bộ ngay từ đầu. Bắt đầu với 50 bộ xuất hiện nhiều trong chữ thường gặp: mỗi bộ có dạng hay gặp khi đứng trong chữ, nghĩa Việt và 3 chữ ví dụ dùng hằng ngày ở Đài Loan.</p>
      <div class="rad-hero-links"><a class="btn" href="#tuan-1">Bắt đầu tuần 1</a><button type="button" class="btn btn--outline" id="cr-quiz" aria-pressed="false" hidden>Che nghĩa để tự kiểm tra</button><a class="btn btn--outline" href="{p}hoc-bo-thu.html">Xem đủ 214 bộ</a></div>
      <ol class="cr-toc">{''.join(toc)}</ol>
    </div></section>
    <section class="section"><div class="container" id="cr-root">
      <div class="rad-learning-note"><p><strong>Cách học gợi ý:</strong> mỗi ngày 2 bộ. Nhìn bộ và dạng thường gặp, đọc 3 chữ ví dụ, rồi tự tìm bộ đó trong chữ. Cuối tuần bấm “Che nghĩa để tự kiểm tra” và ôn lại 10 bộ; chạm vào một thẻ để xem nghĩa. Muốn xem hình liên tưởng và nghe phát âm, bấm “Xem hình, nghe âm” trên từng thẻ.</p></div>
      {''.join(weeks_html)}
      <p class="cr-source"><small>Danh sách do ban biên tập Du Học Khai Trí chọn lọc, ưu tiên các bộ xuất hiện nhiều trong chữ thông dụng và từ vựng giao tiếp; đây không phải bảng tần suất chính thức. Bộ của mỗi chữ ví dụ và Pinyin đã được đối chiếu với cơ sở dữ liệu Unihan của Unicode (kRSUnicode, kMandarin). Nhiều chữ có hơn một cách đọc, ở đây ghi cách đọc theo nghĩa nêu bên cạnh.</small></p>
    </div></section>
    <script>(function(){{var b=document.getElementById('cr-quiz'),r=document.getElementById('cr-root');if(!b||!r)return;b.hidden=false;
      b.addEventListener('click',function(){{var on=r.classList.toggle('cr-quiz');b.setAttribute('aria-pressed',on);b.textContent=on?'Hiện lại nghĩa':'Che nghĩa để tự kiểm tra';r.querySelectorAll('.cr-card.cr-show').forEach(function(c){{c.classList.remove('cr-show')}});}});
      r.addEventListener('click',function(e){{if(!r.classList.contains('cr-quiz')||e.target.closest('a'))return;var c=e.target.closest('.cr-card');if(c)c.classList.toggle('cr-show');}});}})();</script>'''
    out += build.footer(p)
    build.write(COMMON_PATH, out)
