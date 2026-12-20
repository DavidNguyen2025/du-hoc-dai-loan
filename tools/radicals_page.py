"""Trang học bộ thủ tiếng Việt, tái sử dụng khung giao diện website."""
import html
from radicals import get_radicals, GROUPS

def entry(lang, prefix):
    texts = {
        'vi': ('Tiếng Trung phồn thể', 'Học 214 bộ thủ bằng liên tưởng', 'Nghĩa Việt, Pinyin và cảnh ghi nhớ theo không gian, thời gian, đời sống.', 'Khám phá bộ thủ'),
        'en': ('Traditional Chinese', 'Learn 214 radicals through visual associations', 'Vietnamese learning resource with Pinyin, meanings and memory scenes.', 'Open Vietnamese resource'),
        'zh': ('繁體中文', '透過情境聯想學習 214 部首', '越南語教材：拼音、越南語釋義，以及空間、時間和生活情境記憶法。', '開啟越南語教材'),
    }
    kicker, title, desc, action = texts[lang]
    return f'<section class="section section--soft"><div class="container"><span class="kicker">{kicker}</span><h2>{title}</h2><p>{desc}</p><a class="btn" href="{prefix}hoc-bo-thu.html" hreflang="vi">{action}</a></div></section>'

def render(build):
    rows = get_radicals()
    esc = html.escape
    cards = []
    for r in rows:
        variants = f'<p>Dạng thường gặp: <span lang="zh-Hant">{esc(r["variants"])}</span></p>' if r['variants'] else ''
        note = f'<p class="rad-note"><strong>Phân biệt:</strong> {esc(r["note"])}</p>' if r['note'] else ''
        cards.append(f'''<article class="rad-card" data-id="{r['id']}" data-group="{r['group']}" data-strokes="{r['strokes']}">
          <div class="rad-card-top"><span>#{r['id']:03} · {r['strokes']} nét</span><span class="rad-tag">{GROUPS[r['group']]}</span></div>
          <div class="rad-heading"><span class="rad-char" lang="zh-Hant">{r['char']}</span><div><h2>{esc(r['name'])}</h2><p><span lang="zh-Latn">{r['pinyin']}</span> · {esc(r['meaning'])}</p></div></div>
          {variants}<p class="rad-mnemonic"><strong>Cảnh ghi nhớ</strong><br>{esc(r['mnemonic'])}</p>{note}
          <button type="button" class="rad-known" data-known="{r['id']}" aria-pressed="false" hidden>Đánh dấu đã nhớ · {r['char']}</button>
        </article>''')
    groups = ''.join(f'<option value="{key}">{value}</option>' for key,value in GROUPS.items())
    strokes = ''.join(f'<option value="{n}">{n} nét</option>' for n in range(1,18))
    path = 'hoc-bo-thu.html'
    title = 'Học 214 bộ thủ phồn thể bằng liên tưởng'
    # Đây là học liệu Việt ngữ, không khai báo bản dịch chưa tồn tại.
    out = build.head('', path, title, 'Tra cứu 214 bộ Khang Hy: Pinyin, nghĩa Việt, dạng thường gặp và mẹo nhớ theo không gian, thời gian, đời sống.', 'nthu-campus', [], alternates=False,
                     extra='<link rel="stylesheet" href="assets/css/radicals.css">')
    out += build.header('', '', 'index.html').replace('<body>', '<body class="radicals-page">', 1)
    out += f'''<section class="rad-hero"><div class="container">
      <nav aria-label="Đường dẫn"><a href="index.html">Trang chủ</a> / Tiếng Trung phồn thể</nav>
      <p class="rad-eyebrow">BƯỚC ĐẦU TIÊN · TIẾNG TRUNG DU HỌC ĐÀI LOAN</p>
      <h1>214 bộ thủ.<br><span>Nhớ bằng một khung cảnh.</span></h1>
      <p class="rad-lead">Đưa từng bộ vào căn phòng, con đường hay một thời điểm trong ngày. Nhìn hình, hiểu nghĩa và tự kể lại để nhớ lâu hơn.</p>
      <div class="rad-hero-links"><a class="btn" href="#rad-library">Bắt đầu học</a><a class="btn btn--outline" href="#rad-help">Hướng dẫn sử dụng</a></div>
      <div class="rad-stats"><span><strong>214</strong> bộ Khang Hy</span><span><strong>6</strong> nhóm liên tưởng</span><span><strong id="rad-progress">0 / 214</strong> bộ tự đánh dấu đã nhớ</span></div>
    </div></section>
    <section class="section"><div class="container rad-layout">
      <aside class="rad-guide" id="rad-help"><p class="rad-eyebrow">PHƯƠNG PHÁP HỌC</p><h2>Tạo một hành trình trong trí nhớ</h2>
        <ol><li><strong>Chọn nơi chốn:</strong> bàn học, cửa nhà, sân trường hoặc bến xe.</li><li><strong>Chọn thời điểm:</strong> sáng, trưa, chiều hoặc tối.</li><li><strong>Đặt hình vào cảnh:</strong> 山 là ba đỉnh núi; 日 là nắng trưa ngoài cửa; 月 là trăng khi đêm xuống.</li><li><strong>Che nghĩa và tự nhớ:</strong> nói tên, nghĩa và kể lại cảnh trước khi xem đáp án.</li></ol>
        <p>Mỗi lần có thể học 5–10 bộ rồi ôn lại vào hôm sau. Đây là gợi ý nhịp học, không phải cam kết ghi nhớ.</p>
        <details><summary>Hướng dẫn sử dụng</summary><p>Tìm bằng chữ, Pinyin có/không dấu, tên Hán Việt, nghĩa Việt, dạng biến thể hoặc số thứ tự 1–214. Kết hợp bộ lọc chủ đề, số nét và trạng thái; “Xóa bộ lọc” đưa về toàn bộ danh sách.</p><p>“Tự kiểm tra” dùng các bộ đang lọc. Chọn “Hiện nghĩa & mẹo nhớ” để xem đáp án, “Trước/Sau” để chuyển bộ. Đánh dấu đã nhớ là tự đánh giá, không phải điểm kiểm tra.</p><p>Tiến độ được lưu riêng trong trình duyệt, không đồng bộ tài khoản. Có thể bỏ dấu từng bộ hoặc dùng “Xóa tiến độ” và xác nhận. Nếu trình duyệt chặn lưu trữ, tiến độ chỉ còn trong phiên đang mở. Không có kết quả thì xóa bộ lọc.</p><p>Trang không có audio hoặc hướng dẫn thứ tự viết nét; số nét là số nét của dạng bộ gốc trong danh mục Khang Hy. Nút ngôn ngữ trên đầu trang dẫn tới trang chủ tương ứng; học liệu này viết cho người Việt.</p></details>
        <details><summary>Hiểu đúng bộ thủ và mẹo nhớ</summary><p>Đây là bộ 214 bộ Khang Hy dùng để học và tra cứu; từ điển hiện đại có thể tổ chức khác. Chủ đề được nhóm để dễ học, không phải phân loại ngôn ngữ học. Không cần thuộc hết 214 bộ trước khi học từ.</p><p>Mẹo nhớ là liên tưởng tự biên soạn, không phải từ nguyên. Bộ thủ hỗ trợ nhận diện; không bảo đảm suy ra nghĩa hoặc phát âm của mọi chữ. Pinyin ở đây là âm tham khảo của bộ, không phải âm của mọi chữ chứa bộ đó.</p></details>
        <details><summary>Nguồn đối chiếu</summary><p>Thứ tự và dạng bộ đối chiếu <a href="https://www.unicode.org/charts/PDF/U2F00.pdf" target="_blank" rel="noopener">Unicode Kangxi Radicals</a>. Có thể tra thêm âm và nghĩa tại <a href="https://xiaoma.info/bushou.php?ext=1" target="_blank" rel="noopener">Xiaoma Cidian</a> và <a href="https://dict.revised.moe.edu.tw/" target="_blank" rel="noopener">Từ điển Bộ Giáo dục Đài Loan</a>. Nghĩa Việt được biên soạn ngắn theo ngữ cảnh bộ; các bộ đa âm có chú thích khi cần.</p></details>
      </aside>
      <div id="rad-library"><h2>Thư viện bộ thủ</h2><p>Học theo chủ đề hoặc tra theo thứ tự Khang Hy.</p>
        <noscript><p>JavaScript đang tắt. Bạn vẫn đọc được toàn bộ 214 bộ bên dưới; bật JavaScript để tìm kiếm, lọc và lưu tiến độ.</p></noscript>
        <div class="rad-tools" id="rad-tools" hidden>
          <label class="rad-search">Tìm bộ thủ<input id="rad-search" type="search" maxlength="100" placeholder="Ví dụ: 水, thuy, shui, nước, 85…"></label>
          <label>Chủ đề<select id="rad-group"><option value="">Tất cả chủ đề</option>{groups}</select></label>
          <label>Số nét<select id="rad-strokes"><option value="">Tất cả số nét</option>{strokes}</select></label>
          <label>Trạng thái<select id="rad-state"><option value="">Tất cả</option><option value="new">Chưa nhớ</option><option value="known">Đã nhớ</option></select></label>
          <div class="rad-actions"><button type="button" id="rad-clear">Xóa bộ lọc</button><button type="button" id="rad-study" aria-expanded="false" aria-controls="rad-flash">Tự kiểm tra</button><button type="button" id="rad-reset">Xóa tiến độ</button></div>
        </div>
        <p id="rad-storage" role="status"></p><p id="rad-count" role="status">Hiển thị 214 / 214 bộ</p>
        <section class="rad-flash" id="rad-flash" aria-label="Thẻ tự kiểm tra" hidden>
          <p id="rad-flash-position" aria-live="polite"></p><div id="rad-flash-char" class="rad-char" lang="zh-Hant"></div>
          <button type="button" id="rad-reveal" aria-expanded="false" aria-controls="rad-answer">Hiện nghĩa & mẹo nhớ</button><div id="rad-answer" hidden></div>
          <div class="rad-actions"><button type="button" id="rad-prev">← Trước</button><button type="button" id="rad-next">Sau →</button><button type="button" id="rad-close">Đóng tự kiểm tra</button></div>
        </section>
        <p id="rad-empty" class="rad-empty" hidden>Không tìm thấy bộ phù hợp. Thử từ ngắn hơn hoặc chọn “Xóa bộ lọc”.</p>
        <div class="rad-grid">{''.join(cards)}</div>
      </div>
    </div></section>'''
    out += '<script src="assets/js/radicals.js" defer></script>' + build.footer('')
    build.write(path, out)
