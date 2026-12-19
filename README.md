# Du Học Formosa – Website du học Đài Loan

Website tĩnh (HTML/CSS/JS thuần, không framework), tạo bằng `tools/build.py`.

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