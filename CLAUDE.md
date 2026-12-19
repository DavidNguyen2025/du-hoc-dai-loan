# Quy tắc dự án: Website du học Đài Loan

## Bài viết luôn có 3 ngôn ngữ (yêu cầu của chủ dự án, 19/12/2026)
Mọi bài viết mới (và mọi chỉnh sửa nội dung bài) phải làm đủ **3 bản**:
1. **Tiếng Việt**: thêm vào `ARTICLES` trong `tools/site_data.py`
2. **Tiếng Anh**: thêm vào `tools/articles_en.py`, cùng `slug`
3. **Tiếng Trung phồn thể** (từ ngữ Đài Loan: 臺灣, 學測, 華語…): thêm vào `tools/articles_zh.py`, cùng `slug`

- Dịch cả tiêu đề, mô tả SEO, chú thích ảnh và alt ảnh, FAQ.
- Ảnh dùng chung cho cả 3 bản, phải giữ dòng ghi nguồn ảnh.
- Sau khi thêm: chạy `python tools/build.py` (build báo lỗi nếu thiếu bản dịch), rồi `python tools/check_site.py` (link hỏng, chữ tiếng Việt sót trong bản en/zh).
- Chữ giao diện mới thêm vào `lang_vi.py` thì cũng phải thêm vào `lang_en.py` và `lang_zh.py`. Chữ do JavaScript sinh ra nằm trong bảng `T` ở đầu `site/assets/js/main.js`.
- Nhắc chủ dự án nhờ người bản ngữ đọc lại bản dịch trước khi đăng.

## Danh bạ công ty / trung tâm tư vấn du học (yêu cầu của chủ dự án, 19/12/2026)
- **Chỉ đăng đơn vị có website.** Đơn vị không có link thì KHÔNG hiển thị trên web (build.py tự lọc theo cột website trong `site_data.COMPANIES`). Có thể giữ trong dữ liệu để bổ sung link sau.

Xem thêm `README.md`.
