# Du Học Khai Trí – Website du học Đài Loan

Website tĩnh (HTML/CSS/JS thuần, không framework), tạo bằng `tools/build.py`.

## Học tiếng Trung phồn thể: 214 bộ thủ

Đầu trang học liệu giải thích lợi ích làm quen bộ thủ sớm qua bốn ví dụ: nhận diện cấu trúc, gợi nhớ nghĩa, tra chữ chưa biết âm và học phồn thể theo nhóm. Học song song với Pinyin, thanh điệu, từ vựng; không cần thuộc hết 214 bộ trước.

Mở mục **Học tập** trên menu (trang `site/hoc-tap/index.html`, có đủ 3 ngôn ngữ; trang **50 bộ thủ thông dụng** `site/hoc-tap/bo-thu-thong-dung.html`, dữ liệu ở `tools/radicals_common.py`), mục **Học 214 bộ thủ bằng liên tưởng** ở trang chủ, hoặc `site/hoc-bo-thu.html`. Đường dẫn `hoc-bo-thu.html` giữ nguyên vì video bộ thủ đã ghi địa chỉ này. Học liệu dành cho học sinh Việt Nam chuẩn bị du học Đài Loan: đủ 214 bộ Khang Hy, Pinyin, tên Hán Việt, nghĩa Việt, dạng thường gặp, chú thích dễ nhầm và mẹo nhớ qua không gian/thời gian/đời sống. Có tìm kiếm bỏ dấu, lọc chủ đề/số nét/trạng thái, thẻ tự kiểm tra và tiến độ lưu trên trình duyệt. Đây là liên tưởng hỗ trợ học, không phải từ nguyên hoặc chứng nhận TOCFL.

- Dữ liệu: `tools/radicals.py`; sinh trang: `tools/radicals_page.py`, gọi từ build chung. CSS/JS: `site/assets/css/radicals.css`, `site/assets/js/radicals.js`.
- Chạy: `python tools/build.py`, sau đó `python -m http.server 8765 -d site`; mở `http://localhost:8765/hoc-bo-thu.html`.
- Mỗi bộ có hình SVG tự vẽ và file MP3 giọng tổng hợp Hoa ngữ Đài Loan: **Nghe âm**, **Nghe chậm** (75%, giữ cao độ khi được hỗ trợ), **Dừng đọc**. Có thể nghe ngay khi che nghĩa trong thẻ tự kiểm tra; hình chỉ hiện sau khi mở đáp án.
- Không cần backend, tài khoản, cấu hình hoặc dependency runtime mới. JavaScript cần cho lọc/tự kiểm tra/lưu tiến độ; tắt JavaScript vẫn đọc, xem hình và nghe qua thanh audio chuẩn. Chưa có hoạt họa viết nét, import/export hoặc đồng bộ; font bộ hiếm phụ thuộc máy.
- Media: `tools/radicals_media.py` tạo lại 214 SVG khi build. MP3 được lưu sẵn trong `site/assets/audio/radicals/` (khoảng 2,4 MB); cần mạng để tải file khi chưa có cache trình duyệt. Không gọi dịch vụ TTS khi người học sử dụng.
- Để tạo lại MP3: `python -m pip install -r tools/requirements-media.txt`, rồi `python -X utf8 tools/generate_radicals_audio.py`. Dùng `edge-tts==7.4.2`, giọng `zh-TW-HsiaoChenNeural`; cần mạng và dịch vụ đang hoạt động. Build thông thường không cần package này. Manifest lưu Pinyin, chữ đưa vào máy đọc và checksum; các bộ cổ dùng chữ đồng âm khi cần. Âm là tham khảo, chưa được giáo viên thẩm định toàn bộ.
- Tài liệu: [Hướng dẫn và danh mục điều khiển](docs/USER_GUIDE.md), [Thiết kế và kiểm tra](docs/TECHNICAL_DESIGN.md).
- Kiểm tra: `python tools/check_site.py`, `node --check site/assets/js/radicals.js`, `python -X utf8 -m unittest discover -s tests -p test_radicals.py -v`. Test UI cần Playwright/Chromium; xem thiết kế để cài khi thiếu.
- Học liệu dùng tiếng Việt; liên kết trên trang chủ EN/ZH có nhãn chỉ rõ. Cần giáo viên Hoa ngữ duyệt nội dung trước khi dùng làm giáo trình chính thức.

## Cấu trúc
```
site/                     ← thư mục để upload lên hosting
  (gốc)                   Bản TIẾNG VIỆT (mặc định)
  en/                     Bản TIẾNG ANH – cùng cấu trúc trang như bản tiếng Việt
  zh-hant/                Bản TIẾNG TRUNG PHỒN THỂ (từ ngữ Đài Loan) – cùng cấu trúc
  index.html              Trang chủ (hero, số liệu, 8 lý do, tab các hệ, quiz chọn hệ, lộ trình, trường, gallery, cẩm nang, FAQ, form)
  truong-dai-hoc.html     18 trường – lọc theo thành phố / công lập / tư thục + tìm kiếm
  tinh-chi-phi.html       Công cụ tính chi phí (quy đổi VNĐ, biểu đồ từng khoản)
  cong-ty-tu-van.html     Danh bạ 21 công ty tư vấn (lọc + tìm kiếm, có ghi chú miễn trừ)
  cam-nang/               Trang danh sách + 8 bài viết chuẩn SEO
  lien-he.html, chinh-sach-bao-mat.html, ban-quyen-hinh-anh.html, 404.html
  sitemap.xml, robots.txt, site.webmanifest
  assets/css/style.css    Design system (CSS variables, có dark mode)
  assets/js/main.js       Tương tác
  assets/img/*.webp       18 ảnh × 2 kích thước (1600px, 800px)
tools/
  site_data.py            ← cấu hình chung (SITE) + nội dung TIẾNG VIỆT (bài viết, trường, công ty, FAQ)
  lang_vi.py              Chữ giao diện tiếng Việt (menu, nút, tiêu đề các khối…)
  lang_en.py, articles_en.py   Giao diện + 8 bài viết tiếng Anh
  lang_zh.py, articles_zh.py   Giao diện + 8 bài viết tiếng Trung phồn thể
  build.py                Template + sinh trang cho cả 3 ngôn ngữ (kiểm tra 3 bản có đủ khóa như nhau)
  check_site.py           Kiểm tra link hỏng + chữ tiếng Việt sót trong bản en/zh
  institutions.py         Dữ liệu dùng chung 3 ngôn ngữ: tên địa phương, loại hình trường, 35 viện nghiên cứu, ghi chú trường ngừng tuyển sinh
  data/universities.tsv   144 trường đại học đang hoạt động (nguồn: Bộ Giáo dục Đài Loan, năm học 2026–27) – sửa file này khi có trường đóng cửa/đổi tên
  data/raw/moe_u1_new.json  Danh bạ trường của Bộ Giáo dục (https://stats.moe.gov.tw/files/opendata/u1_new.json)
  make_uni_base.py        Ghép universities.tsv + danh bạ Bộ GD → data/uni_base.json (slug, địa chỉ, mã bưu chính, điện thoại)
  data/uni_profiles/      Bài giới thiệu ~200 từ cho từng trường, 3 ngôn ngữ (intro_vi / intro_en / intro_zh, address_en, founded…)
                          → build.py tạo trang truong/<slug>.html (và en/, zh-hant/). Trường "uncertain" ghi điểm chưa kiểm chứng.
  check_profiles.py       Kiểm tra bài giới thiệu: đủ 144 trường, đủ 3 ngôn ngữ, độ dài, địa chỉ, website
  fetch_images.py         Tải ảnh từ Wikimedia Commons → WebP + credits.json
```

## Trước khi đưa lên mạng
1. Mở `tools/site_data.py`, sửa `SITE`: `url` (tên miền thật – dùng cho canonical/sitemap/OG), `phone`, `email`, `address`, `facebook`, `zalo`.
2. Gắn form: điền `form_endpoint` (Formspree, Google Apps Script, API riêng…). Form gửi JSON bằng POST. Để trống = chế độ demo (lưu trong localStorage của trình duyệt).
3. Chạy lại: `python tools/build.py`
4. Upload toàn bộ thư mục `site/`. Cấu hình hosting dùng `404.html` làm trang lỗi.
5. Khai báo `sitemap.xml` trong Google Search Console.

## Xem thử trên máy
```
python -m http.server 8765 -d site
```
Rồi mở http://localhost:8765

## Đa ngôn ngữ
- Nút chọn ngôn ngữ (VI / EN / 中文) ở đầu trang chuyển sang đúng trang tương ứng ở ngôn ngữ kia.
- Mỗi trang có thẻ `hreflang` trỏ tới 2 bản còn lại, `sitemap.xml` liệt kê cả 51 trang kèm `hreflang` → Google hiển thị đúng bản theo ngôn ngữ người tìm.
- Địa chỉ văn phòng có 3 bản: `address`, `address_en`, `address_zh` trong `SITE`.
- Chữ do JavaScript sinh ra (kết quả quiz, công cụ tính phí, thông báo form) nằm trong bảng `T` ở đầu `site/assets/js/main.js`.
- Đường dẫn (slug) giữ nguyên tiếng Việt không dấu cho cả 3 bản để dễ quản lý, ví dụ `en/cam-nang/chi-phi-du-hoc-dai-loan.html`.

## Thêm bài viết
Thêm một dict vào `ARTICLES` trong `site_data.py` (tiếng Việt), **và bài dịch cùng `slug` vào `articles_en.py`, `articles_zh.py`**, rồi build lại (build sẽ báo lỗi nếu thiếu bản dịch). Trong phần body có thể dùng:
- `[[fig:slug-anh|alt|chú thích]]`: ảnh responsive, có credit tác giả
- `[[mosaic:...]]`: ảnh trong lưới (bọc trong `<div class="mosaic">`)
- `[[cta]]`: khối kêu gọi tư vấn
- `[[calc]]`: liên kết tới công cụ tính chi phí
- `[[unilist]]`: bảng 144 trường đại học (lọc công/tư, vùng, tìm kiếm) – từ `institutions.py`
- `[[institutes]]`: bảng viện nghiên cứu – từ `institutions.py`

Ảnh mới: thêm vào `QUERIES` trong `tools/fetch_images.py` rồi chạy (script chỉ tải ảnh chưa có, giữ nguyên ghi nguồn ảnh cũ trong `credits.json`)
`python -X utf8 -I tools/fetch_images.py _downloads/commons site/assets/img tools/credits.json`
(hoặc tự chép ảnh `slug.webp` + `slug-800.webp` vào `site/assets/img` và thêm thông tin vào `tools/credits.json`).

## Bản quyền ảnh
Toàn bộ ảnh lấy từ Wikimedia Commons theo giấy phép CC BY / CC BY-SA / CC0. Tên tác giả và giấy phép được ghi dưới từng ảnh trong bài viết và trên trang `ban-quyen-hinh-anh.html`. Phải giữ phần ghi công này khi dùng ảnh.

## Website trực tuyến (GitHub Pages)
- Địa chỉ: https://davidnguyen2025.github.io/du-hoc-dai-loan/
- Cập nhật website: sửa nội dung → `python tools/build.py` → `python tools/check_site.py` → `git add -A` → `git commit -m "..."` → `git push`.
  Workflow `.github/workflows/pages.yml` tự đưa thư mục `site/` lên sau khoảng 1 phút.
- Khi có tên miền riêng: đổi `SITE["url"]` trong `tools/site_data.py`, build lại, rồi khai báo tên miền trong GitHub → Settings → Pages → Custom domain.


### Hoạt ảnh hình minh họa → bộ thủ

| Control/feature | Location/module | User action or trigger | Input/default/validation | Processing rule | Output/state/feedback | Error/disabled conditions |
|---|---|---|---|---|---|---|
| Xem hình biến thành bộ / Xem lại biến hình | Mỗi hình trong thư viện và đáp án tự kiểm tra | Tự chạy một lần khi hình hiện ≥60% trên màn hình khoảng 0,5 giây, hoặc khi hiện đáp án tự kiểm tra; bấm để phát lại | Hình SVG, chữ bộ và Pinyin hiện tại; khoảng 6 giây, 4 bước | Lấy mẫu vật chính thành tối đa 3.200 điểm ảnh; xếp điểm của hình và của chữ theo đường cong Hilbert để phần gần nhau đi cùng nhau; bước 1 hình thật, bước 2 đổi màu thành mảng mực và làm mờ cảnh nền, bước 3 điểm ảnh di chuyển theo từng đợt trên đường cong nhẹ, bước 4 hiện chữ rõ kèm Pinyin | Thanh 4 bước trên hình; dòng trạng thái đọc từng bước; thông báo kết thúc | Cần JavaScript, Canvas, hình tải thành công và font có chữ; lỗi có thể thử lại |
| Dừng hoạt ảnh | Nút phát khi đang chạy | Bấm để dừng | Không cần nhập | Hủy animation frame và bỏ canvas | Trở về hình ban đầu | Chỉ hiện khi đang phát/chuẩn bị |

Luồng: bấm phát → tải hình và chờ font → lấy mẫu vật chính và chữ → 4 bước (hình vật → giản lược → biến thành nét → thành bộ) bằng requestAnimationFrame → giữ chữ kết quả → bấm xem lại. Đo với CPU giả lập chậm 4 lần, màn hình 390px ×3: khoảng 42–60 khung hình/giây. Chỉ một hoạt ảnh tồn tại mỗi lúc; đổi bộ lọc, chuyển/đóng thẻ, ẩn hoặc rời trang sẽ hủy và trả về hình. Thiết bị bật `prefers-reduced-motion` (gồm Windows tắt “Animation effects”, khá phổ biến) vẫn tự chạy nhưng bản nhẹ: bước 3 không có điểm ảnh bay, mảng mực mờ dần và nét chữ hiện dần tại chỗ; bấm nút luôn chạy bản đầy đủ. Ô chọn “Hoạt ảnh hình” trên thanh công cụ (`#rad-morph-mode`: “Tự chạy khi cuộn tới” mặc định / “Chỉ chạy khi bấm”) lưu ở `localStorage` khóa `formosa.radicals.morph-mode.v1`; storage bị chặn thì lựa chọn chỉ áp dụng trong phiên. Mỗi hình trong thư viện tự chạy một lần mỗi lần mở trang khi cuộn tới (IntersectionObserver); hình tự chạy bị cuộn khỏi màn hình thì dừng để hình kế tiếp chạy; không bao giờ cắt ngang hoạt ảnh người dùng bấm. Khi tự chạy, dòng trạng thái đặt `aria-live="off"` để trình đọc màn hình không đọc liên tục lúc cuộn. Không thêm thư viện hay gọi dịch vụ mạng mới. `radicals.css` và `radicals.js` được gắn `?v=<10 ký tự SHA-256>` lúc build để trình duyệt tải bản mới ngay sau mỗi lần cập nhật (GitHub Pages cho cache 10 phút). Không JavaScript vẫn xem hình tĩnh. Đây là hiệu ứng liên tưởng bằng các điểm ảnh, không phải diễn tiến từ nguyên hay hướng dẫn thứ tự nét; dạng chữ hiếm phụ thuộc font máy.

### Video giới thiệu bộ thủ

- Kịch bản: `tools/radicals_video_script.py` (lời mở đầu, `WHY` vì sao học bộ thủ trước, `METHOD` cách nhớ lâu 4 bước, nguồn gốc chữ cổ, 3 chữ ví dụ có pinyin/Hán Việt, lưu ý dễ nhầm, lời kết). Mẹo nhớ, tên, nghĩa, Pinyin lấy từ `tools/radicals.py` để khớp website.
- 21 tập, đủ 214 bộ: tập 1 nằm trong `radicals_video_script.py`; tập 2–21 mỗi tập một file `tools/radicals_video_episodes/epNN.py` (8–11 bộ/tập, theo chủ đề; tên tập ở `EPISODE_TITLES`). Kiểm tra nội dung bằng `python -X utf8 tools/check_radicals_video.py`: chữ ví dụ phải thuộc đúng bộ theo Unihan, từ phải chứa chữ, đủ 214 bộ và không trùng (cần giải nén Unihan vào `_downloads/unihan/x/`). Hán Việt không kiểm tra tự động được.
- Dựng: `python -X utf8 tools/make_radicals_video.py --episode 2` (hoặc `2-5`, `2,4`, `all`; thêm `--skip-existing` để bỏ qua tập đã có video) → `_downloads/video/bo-thu-tap-N.mp4` (1920×1080, 30 khung/giây, phụ đề in sẵn không nền, tối đa 2 dòng, câu dài tự tách đoạn; nhạc nền tự soạn), kèm `thumbnail-tap-N.jpg`. Phụ đề `.srt` để tải lên YouTube nằm riêng ở `_downloads/video/youtube/` và đặt tên khác video (để trình phát không tự nạp, chồng hai lớp chữ). Xem nhanh vài khung: thêm `--preview 5,40,62`.
- Nhạc nền: hàm `music_loop()` tự soạn một vòng ngũ cung ~50 giây bằng numpy (không dùng nhạc có bản quyền), tự nhỏ đi khi có lời đọc. Cuối lần dựng, chương trình in độ lớn giọng so với nhạc (lần dựng 20/12/2026: giọng −19,9 dB, nhạc khi có lời −35,5 dB, lúc nghỉ −32,3 dB).
- Cần `edge-tts`, `playwright` (Chromium), `numpy` và `imageio-ffmpeg` (`python -m pip install imageio-ffmpeg numpy`). Giọng Việt `vi-VN-HoaiMyNeural`, giọng Hoa `zh-TW-HsiaoChenNeural`; âm bộ thủ dùng lại MP3 của website. Giọng đọc lưu cache ở `_downloads/video-cache/`; nếu dịch vụ báo lỗi tạm thời, chương trình tự thử lại, chạy lại sẽ tiếp tục từ cache.
- Khung hình vẽ bằng `tools/radicals_video/player.html` + `player.js` (cùng hiệu ứng biến hình với website). Video không đưa vào git vì dung lượng lớn.
- Giọng tiếng Việt hay bị máy chủ ngắt kết nối; tạo trước giọng đọc song song cho nhanh: `python -X utf8 tools/prefetch_radicals_tts.py --episode 6-21` (cùng cache, bản dựng tự dùng lại). Dựng nhiều tập cùng lúc được (mỗi tập có file khóa `.lock`), ví dụ một tiến trình `--episode all`, một tiến trình đi ngược `--episode 21,20,…`; máy 32 GB RAM chạy 2 tiến trình là vừa.
- Trước khi đăng: nhờ giáo viên Hoa ngữ duyệt phần nguồn gốc chữ và Hán Việt; giọng đọc là giọng tổng hợp.

#### Bản tiếng Anh

- Dựng: thêm `--lang en`, ví dụ `python -X utf8 tools/make_radicals_video.py --lang en --episode all --skip-existing` → `_downloads/video/en/chinese-radicals-ep-NN.mp4`, `thumbnail-ep-NN.jpg`, phụ đề YouTube ở `_downloads/video/en/youtube/`. Giọng `en-US-AvaNeural`; chữ Hán vẫn đọc bằng giọng Đài Loan.
- Nội dung chỉ chứa phần dịch: tên/nghĩa/mẹo nhớ 214 bộ ở `tools/radicals_en.py`; tập 1 và phần khung chung ở `tools/radicals_video_script_en.py`; tập 2–21 ở `tools/radicals_video_episodes_en/epNN.py` (theo id bộ: `history`, `caution`, `examples=[(nghĩa chữ, nghĩa từ)]` đúng thứ tự bản Việt). Chữ Hán, pinyin, chữ ví dụ và từ lấy từ bản tiếng Việt, nên sửa ví dụ ở bản Việt thì phải sửa nghĩa tiếng Anh tương ứng (công cụ dựng báo lỗi nếu số ví dụ hoặc phần lưu ý lệch nhau).
- Bản tiếng Anh bỏ âm Hán Việt; tên bộ theo tên tiếng Anh thông dụng (Water, Heart…). Thương hiệu tiếng Anh "KhaitriTech" (chủ dự án chọn 21/12/2026; giọng đọc nói "Khai Tri Tech", xem `SPEAK_FIX`). Chưa có trang học bộ thủ tiếng Anh trên website nên video tiếng Anh không ghi đường dẫn.
- Trước khi đăng: nhờ người bản ngữ tiếng Anh đọc lại lời dẫn, và giáo viên Hoa ngữ duyệt nghĩa.
