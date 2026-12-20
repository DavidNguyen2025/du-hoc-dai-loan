# Thiết kế mục học bộ thủ

## Kiến trúc và dữ liệu

`render(build)` sinh thêm section tĩnh `aria-labelledby="rad-why-title"` trước thư viện, giải thích bốn lợi ích làm quen bộ thủ sớm và giới hạn suy luận nghĩa/âm. Các ví dụ chữ Hán có `lang="zh-Hant"`. CSS `rad-reasons` chia hai cột, chuyển một cột ở chiều rộng tối đa 580px và dùng màu của theme chung. Nội dung hiển thị ngay khi tải HTML, không có input, state, lưu trữ hoặc network mới; luồng tìm kiếm/tự kiểm tra giữ nguyên.

- `tools/radicals.py`: nguồn 214 dòng tự biên soạn, hàm `get_radicals()` trả về danh sách dict: `id`, `char`, `pinyin`, `name`, `meaning`, `mnemonic`, `group`, `strokes`, `variants`, `note`. Thứ tự tăng dần 1–214. Nhóm sư phạm có thể khác nghĩa từ điển.
- `tools/radicals_page.py`: `render(build)` tạo trang HTML đã escape toàn bộ trường dữ liệu, sử dụng head/header/footer chung. `entry(lang, prefix)` tạo liên kết từ ba trang chủ, nhãn EN/ZH nêu rõ học liệu Việt ngữ.
- `tools/build.py`: sau khi tạo ba bản website, chuyển về VI, sinh học liệu và thêm một URL sitemap. Trang không khai báo hreflang cho bản dịch không tồn tại. Menu ngôn ngữ của học liệu dẫn về trang chủ tương ứng.
- `site/assets/css/radicals.css`: dùng biến màu/design system có sẵn; grid 2 cột, 1 cột trên mobile; dark mode, focus rõ, không animation riêng.
- `site/assets/js/radicals.js`: đồng bộ bộ lọc, flashcard và Set dấu nhớ. Không dependency mới, không request API.
- `tools/radicals_media.py`: thư viện nét SVG tự vẽ (tọa độ 100×100), 214 mô tả cảnh ghép vật chính/vật phụ; `build_illustrations(site)` sinh `assets/img/radicals/001.svg` đến `214.svg` (viewBox 480×300). Dấu ngày/đêm suy từ câu chuyện; kèm tên và desc đã escape. Ảnh là liên tưởng, không phải mô hình từ nguyên; không sử dụng ảnh bên thứ ba.
- `tools/generate_radicals_audio.py`: tác vụ tạo media độc lập dùng `edge-tts==7.4.2`, giọng `zh-TW-HsiaoChenNeural`, rate `-15%`. Gộp 174 âm Pinyin rồi chép thành 214 MP3 ID ổn định; `manifest.json` lưu text tổng hợp, Pinyin và SHA-256. Bộ cổ/đa âm có `SOUND_OVERRIDES` dùng chữ đồng âm. Mạng chỉ cần khi tạo lại hoặc người học tải MP3 từ website; không gửi dữ liệu học tới TTS.

Python 3.13.7 và Node.js 24.22.2 là môi trường kiểm tra tại thời điểm phát triển. Build chung cần Pillow sẵn có của dự án; kiểm tra trình duyệt dùng Playwright Python và Chromium.

## Luồng khởi tạo đến kết thúc

1. Build đọc dữ liệu, yêu cầu đủ 214 bộ, kiểm tra chữ theo thứ tự NFKC của Kangxi Unicode. #174 dùng 青 thay 靑 có chủ đích. Số nét dùng các ranh giới nhóm 1–17 nét của danh mục; không tự đếm nét biến thể.
2. Render sẵn toàn bộ nội dung và hướng dẫn. Người dùng không có JavaScript vẫn đọc được nội dung.
3. JavaScript lập chỉ mục tìm kiếm từ nội dung tĩnh, đọc localStorage trong try/catch; chỉ chấp nhận mảng ID integer có trong 214 bộ.
4. Hiện công cụ và nút đánh dấu; đồng bộ tổng nhớ, lọc theo điều kiện hiện tại.
5. Input/change → chuẩn hóa tiếng Việt/Pinyin bỏ dấu → tìm chuỗi con hoặc khớp số ID → kết hợp AND các bộ lọc → cập nhật hidden và số kết quả. Thẻ tự kiểm tra quay về đầu khi đổi bộ lọc; nếu kết quả rỗng thì đóng và vô hiệu nút mở.
6. Mở tự kiểm tra → thẻ đầu/ẩn đáp án → hiện đáp án → chuyển trước/sau (không vòng) hoặc đánh dấu. Đáp án được clone từ DOM tĩnh đã escape, không dựng HTML từ input.
7. Đánh dấu → đổi Set → ghi localStorage → cập nhật nút/tổng. Nếu lọc theo trạng thái thì tính lại danh sách; nếu không thì giữ nguyên thẻ đang học.
8. Xóa tiến độ cần `confirm`; hủy không đổi gì. Rời trang dừng audio và hủy timer; dữ liệu đã lưu được đọc lại khi mở trang.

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

Các bộ lọc duyệt 214 phần tử trên main thread. Audio chạy bất đồng bộ theo event media, có timer timeout 15 giây; không sampling hay worker. Website chung vẫn có tài nguyên font ngoài và hành vi chung trong `main.js`; chưa hỗ trợ offline bằng service worker.

## Luồng hình ảnh và phát âm

- HTML có img lazy/async với width/height cố định để tránh nhảy bố cục. Mọi hình đọc được khi tắt JavaScript; lúc tự kiểm tra, ảnh nằm trong vùng đáp án hidden nên không lộ gợi ý trước khi mở.
- Nút nghe nhận `data-audio` (ID 1–214) và `data-rate` (1 hoặc 0.75), được kiểm tra trước khi tạo URL nội bộ cố định; người dùng không nhập URL hay text cho TTS. Nút có tên đọc màn hình, aria-pressed, aria-busy và trạng thái live. Trong thẻ che nghĩa có bản sao nút nghe độc lập.
- Chỉ một HTMLAudioElement được quản lý. Nhấn nghe → dừng/xóa src đối tượng cũ → tạo đối tượng mới → preload none, rate và preservesPitch → gắn callback playing/waiting/ended/error → đặt URL → play(). Không autoplay. Bấm lại cùng nút dừng phát; đổi tốc độ phát lại từ đầu.
- State: idle → loading → playing → ended/idle; waiting quay về loading. Loading hoặc buffering quá 15000ms dừng và báo thử lại. Error/NotAllowedError trả UI về idle với hướng xử lý. Không retry tự động; bấm nghe là một yêu cầu mới.
- Token phiên `audioVersion` và kiểm tra object hiện hành bỏ qua callback/promise của âm cũ. `stopAudio()` hủy timer, pause, gỡ src, load để hủy request, giải phóng DOM. Chuyển thẻ/đổi filter/đóng thẻ/pagehide/visibility hidden đều dừng. Đánh dấu nhớ không dừng, trừ khi làm đổi danh sách đang lọc.
- Khi không có JavaScript: mỗi bộ có audio controls chuẩn trong noscript, preload none. Không áp dụng giới hạn một âm/timeout riêng của JS; controls và lỗi do trình duyệt quản lý.
- Tạo lại MP3: concurrency 4, 30 giây/lần gọi, tối đa 3 lần, backoff 2/4 giây; cache theo SHA-256 của voice/rate/text trong `_downloads/`. Viết file tạm rồi replace; hủy không để file nửa chừng. Chạy lại tận dụng cache; `--force` tạo lại. Kiểm tra file tối thiểu 1000 byte; test browser decode toàn bộ MP3 để kiểm tra định dạng/duration.

```powershell
python -m pip install -r tools/requirements-media.txt
python -X utf8 tools/generate_radicals_audio.py
python -X utf8 tools/build.py
```

Giọng tổng hợp có thể đọc khác ngữ cảnh ở bộ đa âm; Pinyin và text tổng hợp được lưu minh bạch để giáo viên soát. Kiểm tra decode/phát thành công không chứng minh âm ngữ học đúng. Chưa thẩm định giáo viên toàn bộ và chưa thử trên điện thoại vật lý.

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

Bản bổ sung hình/âm thanh: 11 test đạt. Chromium đã decode đủ 214 SVG và 214 MP3, kiểm tra checksum manifest, phát ở tốc độ 1/0.75, dừng khi đổi bộ, nghe trong thẻ che nghĩa, lỗi 404/thử lại, timeout 15 giây, NotAllowedError, và audio controls khi tắt JS. Đã xem ảnh thẻ Sơn có hình/âm trên desktop/mobile. Tạo lại MP3 từ cache hoàn tất thành công; chưa nghe/thẩm định ngôn ngữ học toàn bộ âm bằng người có chuyên môn.


### Hoạt ảnh hình minh họa → bộ thủ

| Control/feature | Location/module | User action or trigger | Input/default/validation | Processing rule | Output/state/feedback | Error/disabled conditions |
|---|---|---|---|---|---|---|
| Xem hình biến thành bộ / Xem lại biến hình | Mỗi hình trong thư viện và đáp án tự kiểm tra | Tự chạy một lần khi hình hiện ≥60% trên màn hình khoảng 0,5 giây, hoặc khi hiện đáp án tự kiểm tra; bấm để phát lại | Hình SVG, chữ bộ và Pinyin hiện tại; khoảng 6 giây, 4 bước | Lấy mẫu vật chính thành tối đa 3.200 điểm ảnh; xếp điểm của hình và của chữ theo đường cong Hilbert để phần gần nhau đi cùng nhau; bước 1 hình thật, bước 2 đổi màu thành mảng mực và làm mờ cảnh nền, bước 3 điểm ảnh di chuyển theo từng đợt trên đường cong nhẹ, bước 4 hiện chữ rõ kèm Pinyin | Thanh 4 bước trên hình; dòng trạng thái đọc từng bước; thông báo kết thúc | Cần JavaScript, Canvas, hình tải thành công và font có chữ; lỗi có thể thử lại |
| Dừng hoạt ảnh | Nút phát khi đang chạy | Bấm để dừng | Không cần nhập | Hủy animation frame và bỏ canvas | Trở về hình ban đầu | Chỉ hiện khi đang phát/chuẩn bị |

Luồng: bấm phát → tải hình và chờ font → lấy mẫu vật chính và chữ → 4 bước (hình vật → giản lược → biến thành nét → thành bộ) bằng requestAnimationFrame → giữ chữ kết quả → bấm xem lại. Đo với CPU giả lập chậm 4 lần, màn hình 390px ×3: khoảng 42–60 khung hình/giây. Chỉ một hoạt ảnh tồn tại mỗi lúc; đổi bộ lọc, chuyển/đóng thẻ, ẩn hoặc rời trang sẽ hủy và trả về hình. Thiết bị bật `prefers-reduced-motion` (gồm Windows tắt “Animation effects”, khá phổ biến) vẫn tự chạy nhưng bản nhẹ: bước 3 không có điểm ảnh bay, mảng mực mờ dần và nét chữ hiện dần tại chỗ; bấm nút luôn chạy bản đầy đủ. Ô chọn “Hoạt ảnh hình” trên thanh công cụ (`#rad-morph-mode`: “Tự chạy khi cuộn tới” mặc định / “Chỉ chạy khi bấm”) lưu ở `localStorage` khóa `formosa.radicals.morph-mode.v1`; storage bị chặn thì lựa chọn chỉ áp dụng trong phiên. Mỗi hình trong thư viện tự chạy một lần mỗi lần mở trang khi cuộn tới (IntersectionObserver); hình tự chạy bị cuộn khỏi màn hình thì dừng để hình kế tiếp chạy; không bao giờ cắt ngang hoạt ảnh người dùng bấm. Khi tự chạy, dòng trạng thái đặt `aria-live="off"` để trình đọc màn hình không đọc liên tục lúc cuộn. Không thêm thư viện hay gọi dịch vụ mạng mới. `radicals.css` và `radicals.js` được gắn `?v=<10 ký tự SHA-256>` lúc build để trình duyệt tải bản mới ngay sau mỗi lần cập nhật (GitHub Pages cho cache 10 phút). Không JavaScript vẫn xem hình tĩnh. Đây là hiệu ứng liên tưởng bằng các điểm ảnh, không phải diễn tiến từ nguyên hay hướng dẫn thứ tự nét; dạng chữ hiếm phụ thuộc font máy.

Kết quả kiểm tra hoạt ảnh ngày 20/12/2026: build thành công; 13 test đạt (thêm phát/dừng/xem lại, hủy khi đổi bộ lọc và khi đóng thẻ tự kiểm tra, `prefers-reduced-motion`, lỗi tải hình, nút ẩn khi tắt JS). `check_site.py`: 0 link hỏng. Đã xem ảnh kết quả bộ Sơn trên desktop. Bản tự chạy khi cuộn tới: 14 test đạt (thêm tự chạy khi cuộn, dừng khi cuộn đi và chuyển sang hình mới, không tự chạy khi bật giảm chuyển động, tự chạy khi hiện đáp án). Trang thật đã chạy đúng trên Chromium và WebKit, desktop và mobile. Chưa kiểm tra trên điện thoại vật lý.
