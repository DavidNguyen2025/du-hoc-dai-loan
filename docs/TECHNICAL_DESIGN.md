# Thiết kế mục học bộ thủ

## Kiến trúc và dữ liệu

- `tools/radicals.py`: nguồn 214 dòng tự biên soạn, hàm `get_radicals()` trả về danh sách dict: `id`, `char`, `pinyin`, `name`, `meaning`, `mnemonic`, `group`, `strokes`, `variants`, `note`. Thứ tự tăng dần 1–214. Nhóm sư phạm có thể khác nghĩa từ điển.
- `tools/radicals_page.py`: `render(build)` tạo trang HTML đã escape toàn bộ trường dữ liệu, sử dụng head/header/footer chung. `entry(lang, prefix)` tạo liên kết từ ba trang chủ, nhãn EN/ZH nêu rõ học liệu Việt ngữ.
- `tools/build.py`: sau khi tạo ba bản website, chuyển về VI, sinh học liệu và thêm một URL sitemap. Trang không khai báo hreflang cho bản dịch không tồn tại. Menu ngôn ngữ của học liệu dẫn về trang chủ tương ứng.
- `site/assets/css/radicals.css`: dùng biến màu/design system có sẵn; grid 2 cột, 1 cột trên mobile; dark mode, focus rõ, không animation riêng.
- `site/assets/js/radicals.js`: đồng bộ bộ lọc, flashcard và Set dấu nhớ. Không dependency mới, không request API.

Python 3.13.7 và Node.js 24.22.2 là môi trường kiểm tra tại thời điểm phát triển. Build chung cần Pillow sẵn có của dự án; kiểm tra trình duyệt dùng Playwright Python và Chromium.

## Luồng khởi tạo đến kết thúc

1. Build đọc dữ liệu, yêu cầu đủ 214 bộ, kiểm tra chữ theo thứ tự NFKC của Kangxi Unicode. #174 dùng 青 thay 靑 có chủ đích. Số nét dùng các ranh giới nhóm 1–17 nét của danh mục; không tự đếm nét biến thể.
2. Render sẵn toàn bộ nội dung và hướng dẫn. Người dùng không có JavaScript vẫn đọc được nội dung.
3. JavaScript lập chỉ mục tìm kiếm từ nội dung tĩnh, đọc localStorage trong try/catch; chỉ chấp nhận mảng ID integer có trong 214 bộ.
4. Hiện công cụ và nút đánh dấu; đồng bộ tổng nhớ, lọc theo điều kiện hiện tại.
5. Input/change → chuẩn hóa tiếng Việt/Pinyin bỏ dấu → tìm chuỗi con hoặc khớp số ID → kết hợp AND các bộ lọc → cập nhật hidden và số kết quả. Thẻ tự kiểm tra quay về đầu khi đổi bộ lọc; nếu kết quả rỗng thì đóng và vô hiệu nút mở.
6. Mở tự kiểm tra → thẻ đầu/ẩn đáp án → hiện đáp án → chuyển trước/sau (không vòng) hoặc đánh dấu. Đáp án được clone từ DOM tĩnh đã escape, không dựng HTML từ input.
7. Đánh dấu → đổi Set → ghi localStorage → cập nhật nút/tổng. Nếu lọc theo trạng thái thì tính lại danh sách; nếu không thì giữ nguyên thẻ đang học.
8. Xóa tiến độ cần `confirm`; hủy không đổi gì. Rời trang không có kết nối hay tài nguyên cần hủy; dữ liệu đã lưu được đọc lại khi mở trang.

```mermaid
flowchart TD
    A[HTML đủ 214 bộ] --> B{JavaScript hoạt động?}
    B -->|Không| C[Đọc học liệu tĩnh]
    B -->|Có| D[Đọc và kiểm tra tiến độ]
    D --> E[Lọc và hiển thị]
    E --> F{Có kết quả?}
    F -->|Không| G[Trạng thái trống]
    F -->|Có| H[Đọc hoặc tự kiểm tra]
    H --> I[Đánh dấu / bỏ dấu]
    I --> J{Ghi localStorage được?}
    J -->|Có| E
    J -->|Không| K[Thông báo chỉ giữ trong phiên]
    K --> E
```

Mọi thao tác diễn ra trên main thread qua callback sự kiện đồng bộ; không task nền, timer, retry, sampling hay network callback riêng. Các bộ lọc chỉ duyệt 214 phần tử. Website chung vẫn có tài nguyên font ngoài và hành vi chung trong `main.js`; chưa hỗ trợ offline bằng service worker.

## Trạng thái và edge cases

- Thẻ: đóng → mở/ẩn nghĩa → hiện nghĩa; đổi thẻ quay lại ẩn nghĩa; đóng trả focus về nút mở.
- Danh sách rỗng vô hiệu tự kiểm tra. Không chuyển vượt biên. Các nút có type, tên và trạng thái disabled/aria-pressed hoặc aria-expanded tương ứng.
- Dữ liệu lưu hỏng hoặc chặn truy cập: cảnh báo; dùng Set trong RAM. Không làm mất khả năng đọc/lọc.
- ID lạ và kiểu dữ liệu không đúng bị loại. Không dùng user input trong `innerHTML`, không credential/PII trong tiến độ.
- Tiến độ chỉ là tự đánh giá, không có lịch spaced repetition hay xác nhận năng lực.
- Bộ hiếm dựa vào font hệ thống. Pinyin là âm tham khảo, một số bộ đa âm được ghi chú. Mẹo không phải giải thích chiết tự/từ nguyên.

## Kiểm tra tái lập

```powershell
python -X utf8 tools/build.py
python -X utf8 tools/check_site.py
node --check site/assets/js/radicals.js
python -X utf8 -m unittest discover -s tests -p test_radicals.py -v
```

Test browser cần `python -m pip install playwright` và `python -m playwright install chromium` nếu máy chưa có. Bộ test tự mở HTTP server ở cổng trống, tự đóng server/browser và lưu ảnh desktop/mobile vào `_downloads/`. Test thiếu Playwright báo skip; build không cần Playwright. Bằng chứng thực thi cụ thể xem kết quả lệnh, không suy ra chất lượng sư phạm từ test tự động.

Kết quả kiểm tra ngày 20/12/2026: build thành công; 5 test unittest/Chromium đạt (gồm nhiều tình huống tìm/lọc, thẻ, tiến độ, storage lỗi, không JavaScript và responsive 320/390/1440px); JavaScript syntax và `git diff --check` đạt. Kiểm tra 487 trang: 0 link hỏng; 2 cảnh báo tên công ty tiếng Việt có sẵn trong danh bạ EN/ZH. Đã xem ảnh desktop/mobile và thẻ bộ hiếm trên dark mode. Chưa có thẩm định của giáo viên hoặc kiểm thử trên điện thoại vật lý.
