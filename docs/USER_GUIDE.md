# Học 214 bộ thủ phồn thể

Học liệu dành cho học sinh Việt Nam chuẩn bị học tiếng Trung tại Đài Loan. Mở **Học 214 bộ thủ bằng liên tưởng** trên trang chủ hoặc `hoc-bo-thu.html`. Không cần đăng nhập. Nội dung tiếng Việt, chữ phồn thể và Pinyin, kèm 214 hình minh họa vector và 214 MP3 giọng tổng hợp Hoa ngữ Đài Loan; chưa có hoạt họa viết nét.

## Lần đầu sử dụng

Đọc mục **Vì sao nên làm quen với bộ thủ trước?** ngay trước thư viện: mở đầu bằng so sánh “học thuộc từng chữ riêng lẻ” (dễ lẫn, dễ quên, không bền) với “học qua bộ thủ và ngữ cảnh” (có điểm nhớ, biết chữ ghép từ bộ nào; ví dụ 媽 = 女 + 馬, 休 = 亻 + 木), rồi bốn lý do kèm ví dụ 水/氵, 河, 海, 語, 銀. Bắt đầu từ vài bộ thông dụng, kết hợp Pinyin, thanh điệu và từ vựng; không cần thuộc hết 214 bộ. Bộ thủ chỉ gợi ý, không bảo đảm suy ra nghĩa hay âm đọc.

| Control/feature | Location/module | User action or trigger | Input/default/validation | Processing rule | Output/state/feedback | Error/disabled conditions |
| --- | --- | --- | --- | --- | --- | --- |
| Lý do học bộ thủ sớm | Trước thư viện, `hoc-bo-thu.html` | Đọc khi mở trang | Không cần nhập | Hiển thị bốn lý do, ví dụ và gợi ý học song song | Hai cột trên desktop, một cột trên mobile | Đọc được khi tắt JavaScript; không cần tài khoản |

1. Chạy `python -m http.server 8765 -d site`, mở `http://localhost:8765/hoc-bo-thu.html`.
2. Đọc hướng dẫn, chọn một nơi quen thuộc và một thời điểm trong ngày.
3. Tìm `山`: xem hình ba đỉnh núi, đọc Sơn / shān / núi; bấm **Nghe âm** hoặc **Nghe chậm**, nhắc lại và tưởng tượng nhìn núi từ sân trường buổi sáng.
4. Xóa bộ lọc, chọn một nhóm. Bấm **Tự kiểm tra**, tự đoán nghĩa rồi bấm **Hiện nghĩa & mẹo nhớ**.
5. Đánh dấu bộ đã nhớ; ngày hôm sau chọn trạng thái **Đã nhớ** để ôn. Có thể bỏ dấu nếu chưa nhớ chắc.

## Danh mục tính năng và điều khiển

| Control/feature | Location/module | User action or trigger | Input/default/validation | Processing rule | Output/state/feedback | Error/disabled conditions |
|---|---|---|---|---|---|---|
| Bắt đầu học | Đầu trang | Bấm liên kết | Không cần nhập | Đi đến thư viện | Hiện khu vực học | Luôn dùng được |
| Hướng dẫn sử dụng; các mục mở rộng | Đầu trang/cột hướng dẫn | Bấm hoặc Enter/Space | Không cần nhập | Cuộn đến hướng dẫn; mở/đóng chi tiết | Cách học, giới hạn, nguồn | Không cần JavaScript |
| Tìm bộ thủ | Thanh công cụ | Nhập chữ, âm, tên, nghĩa, biến thể hoặc số | Tối đa 100 ký tự; mặc định trống | Bỏ dấu/không phân biệt hoa thường; số nguyên tìm đúng ID 1–214 | Cập nhật danh sách và số lượng ngay | Không khớp: hiện trạng thái trống; có thể xóa tìm kiếm |
| Chủ đề | Thanh công cụ | Chọn 1 trong 6 nhóm | Mặc định tất cả | Kết hợp AND với tìm kiếm, số nét và trạng thái | Chỉ hiện nhóm đã chọn | Nhóm là công cụ sư phạm, không phải phân loại từ nguyên |
| Số nét | Thanh công cụ | Chọn 1–17 nét | Mặc định tất cả | Dùng số nét dạng bộ gốc theo Khang Hy | Lọc danh sách | Không dùng số nét của biến thể |
| Trạng thái | Thanh công cụ | Chọn tất cả/chưa nhớ/đã nhớ | Mặc định tất cả | Đối chiếu dấu tự đánh giá | Lọc danh sách; cập nhật sau đánh dấu | Đã nhớ có thể trống lúc đầu |
| Xóa bộ lọc | Thanh công cụ | Bấm | Không xóa tiến độ | Đưa 4 điều kiện về mặc định | Hiện 214 bộ, focus ô tìm kiếm | Luôn có khi JavaScript chạy |
| Tự kiểm tra | Thanh công cụ | Bấm | Dùng kết quả đang lọc | Mở thẻ đầu tiên; ẩn đáp án | Chữ lớn, vị trí thẻ và số bộ | Vô hiệu khi không có kết quả |
| Hiện nghĩa & mẹo nhớ | Thẻ tự kiểm tra | Bấm sau khi tự đoán | Không nhập/chấm điểm | Hiện nghĩa, Pinyin, hình, biến thể, lưu ý, cảnh nhớ | Focus nút đánh dấu | Ẩn sau khi hiện; thẻ mới lại che đáp án |
| Hình minh họa | Mỗi bộ/đáp án thẻ | Quan sát hình rồi đọc câu chuyện | Không cần nhập; hình tải khi gần vùng xem | Vật chính, vật phụ, dấu ngày/đêm và chữ bộ ở góc | Hình co theo màn hình, có mô tả alt | Là biểu tượng liên tưởng, không phải hình chữ cổ; mất mạng khi chưa tải thì còn alt và câu chuyện |
| Nghe âm | Mỗi bộ, thẻ khi đang che nghĩa và đáp án | Bấm | ID 1–214; tốc độ 100% của MP3 | Tải MP3 trên website, dừng âm cũ, phát âm mới | Đang tải/đang đọc/đã đọc; bấm lại nút để dừng | Lỗi mạng/định dạng/chặn phát hoặc quá 15 giây có thông báo; có thể bấm lại |
| Nghe chậm | Cùng vị trí Nghe âm | Bấm | Tốc độ 75%, giữ cao độ khi trình duyệt hỗ trợ | Phát cùng MP3 với playbackRate 0.75 | Nút và thông báo thể hiện trạng thái | Cần khả năng phát MP3; không cần giọng TTS trên thiết bị |
| Dừng đọc | Thanh trạng thái audio | Bấm | Không cần nhập | Dừng phát, hủy tải hiện tại và timer | Âm dừng, các nút nghe trở về trạng thái ban đầu | Vô hiệu khi không có âm đang tải/phát; chuyển thẻ/lọc/rời trang cũng dừng |
| Thanh audio khi tắt JavaScript | Bên dưới mỗi hình | Play/pause, âm lượng/thanh tua tùy trình duyệt | Không tự phát, preload none | Dùng controls audio chuẩn của trình duyệt | Trạng thái do trình duyệt hiển thị | Không có nút nghe chậm riêng; chỉ tải file khi thao tác |
| Trước / Sau | Thẻ tự kiểm tra | Bấm | Không cuộn vòng | Chuyển 1 bộ trong danh sách đang lọc | Che lại đáp án, cập nhật vị trí | Trước vô hiệu ở thẻ đầu, Sau ở thẻ cuối |
| Đóng tự kiểm tra | Thẻ tự kiểm tra | Bấm | Không cần nhập | Đóng thẻ, giữ bộ lọc | Focus nút Tự kiểm tra | Không xóa dấu đã nhớ |
| Đánh dấu đã nhớ / Bỏ đánh dấu | Mỗi bộ và đáp án thẻ | Bấm để đảo trạng thái | Một ID hợp lệ | Cập nhật Set và localStorage | Nút đổi nhãn/trạng thái, tổng đã nhớ cập nhật | Khi lọc trạng thái, bộ có thể rời danh sách; thẻ quay về đầu |
| Xóa tiến độ | Thanh công cụ | Bấm, xác nhận hộp thoại | Phải có ít nhất 1 dấu | Xóa dấu của học liệu này sau xác nhận | Tổng về 0; danh sách cập nhật | Hủy giữ nguyên; không có dấu thì vô hiệu |
| Đổi giao diện | Đầu trang chung | Bấm nút sáng/tối | Theo thiết lập website | Đổi theme chung | Màu giao diện đổi | Không ảnh hưởng tiến độ |
| Ngôn ngữ | Đầu trang chung | Chọn VI/EN/中文 | Không có bản dịch học liệu | Đi tới trang chủ ngôn ngữ tương ứng | Trang chủ được chọn | Nội dung học liệu này dùng tiếng Việt |
| Nguồn đối chiếu | Cột hướng dẫn | Mở liên kết | Cần mạng để đọc nguồn ngoài | Mở nguồn trong tab mới | Tài liệu tham khảo | Website nguồn có thể không truy cập được |

## Dữ liệu, lưu trữ và xử lý sự cố

- Đầu vào: bộ lọc và dấu nhớ; đầu ra: nội dung trên màn hình. Chưa có nhập/xuất CSV/PDF, đăng nhập hoặc đồng bộ.
- LocalStorage chỉ chứa danh sách ID bộ đã nhớ, khóa `formosa.radicals.known.v1`. Không thu âm hay gửi dữ liệu học lên máy chủ. Dấu nhớ có thể mất khi xóa dữ liệu website, dùng máy khác hoặc chế độ riêng tư.
- Trình duyệt chặn lưu trữ: hiện thông báo, vẫn học và đánh dấu trong phiên. Dữ liệu lưu sai cấu trúc được bỏ qua. Không tự coi là đã lưu thành công.
- Tắt JavaScript: vẫn đọc đủ 214 bộ, hình, hướng dẫn và nghe qua thanh audio chuẩn; bộ lọc, tự kiểm tra, tiến độ không hoạt động và được ẩn.
- Không nghe thấy: kiểm tra âm lượng, chế độ im lặng, loa/tai nghe và mạng. Âm chỉ phát sau khi bấm; chỉ một âm phát mỗi lúc khi có JavaScript. Nếu báo quá 15 giây hoặc không tải được, bấm nghe để thử lại. Không cần cấp quyền microphone, không cần cài giọng đọc; chưa có đảm bảo offline khi chưa tải file.
- Không thấy bộ nào: chọn Xóa bộ lọc. Lưu ý số tìm kiếm là ID, không phải số nét.
- Chữ hiện ô vuông: kiểm tra font hỗ trợ chữ Hán phồn thể như Microsoft JhengHei/PMingLiU hoặc Noto Serif TC. Bộ hiếm có thể phụ thuộc font trên máy; không có ảnh thay thế.
- Có thể dùng bàn phím Tab, Enter, Space. Giao diện tự xếp một cột trên điện thoại.
- Bộ thủ và liên tưởng không thay thế từ điển hoặc chứng chỉ TOCFL. Mẹo là câu chuyện sư phạm tự biên soạn, không khẳng định nguồn gốc lịch sử.

## Nguồn và kiểm duyệt

Thứ tự và dạng cơ sở đối chiếu [Unicode Kangxi Radicals](https://www.unicode.org/charts/PDF/U2F00.pdf); tham khảo âm/nghĩa tại [Xiaoma Cidian](https://xiaoma.info/bushou.php?ext=1); các âm và ngữ cảnh có thể tra tiếp tại [Từ điển Bộ Giáo dục Đài Loan](https://dict.revised.moe.edu.tw/). Dùng dạng 青 hiện hành thay cho 靑 của ánh xạ Unicode. Giữ nguyên các bộ cổ như 无, 隶 và giải thích để tránh nhầm với cách viết từ thông dụng phồn thể.

Đã kiểm tra kỹ thuật không đồng nghĩa với được giáo viên thẩm định. Trước khi dùng làm giáo trình chính thức nên nhờ giáo viên Hoa ngữ Đài Loan duyệt âm đa đọc, nghĩa cổ, cách gọi Hán Việt và toàn bộ mẹo nhớ.

Hình SVG do dự án tự vẽ, biểu diễn đồ vật và khung cảnh bằng ký hiệu đơn giản. Audio dùng giọng tổng hợp `zh-TW-HsiaoChenNeural`; các bộ hiếm có thể được tạo bằng chữ đồng âm theo Pinyin để tránh máy đọc bỏ qua dạng cổ. Đọc Pinyin trên thẻ để biết âm đang luyện, không dùng một âm duy nhất để suy ra mọi cách đọc trong từ ghép. Chưa có giáo viên kiểm duyệt toàn bộ âm.


### Hoạt ảnh hình minh họa → bộ thủ

| Control/feature | Location/module | User action or trigger | Input/default/validation | Processing rule | Output/state/feedback | Error/disabled conditions |
|---|---|---|---|---|---|---|
| Xem hình biến thành bộ / Xem lại biến hình | Mỗi hình trong thư viện và đáp án tự kiểm tra | Tự chạy một lần khi hình hiện ≥60% trên màn hình khoảng 0,5 giây, hoặc khi hiện đáp án tự kiểm tra; bấm để phát lại | Hình SVG, chữ bộ và Pinyin hiện tại; khoảng 6 giây, 4 bước | Lấy mẫu vật chính thành tối đa 3.200 điểm ảnh; xếp điểm của hình và của chữ theo đường cong Hilbert để phần gần nhau đi cùng nhau; bước 1 hình thật, bước 2 đổi màu thành mảng mực và làm mờ cảnh nền, bước 3 điểm ảnh di chuyển theo từng đợt trên đường cong nhẹ, bước 4 hiện chữ rõ kèm Pinyin | Thanh 4 bước trên hình; dòng trạng thái đọc từng bước; thông báo kết thúc | Cần JavaScript, Canvas, hình tải thành công và font có chữ; lỗi có thể thử lại |
| Dừng hoạt ảnh | Nút phát khi đang chạy | Bấm để dừng | Không cần nhập | Hủy animation frame và bỏ canvas | Trở về hình ban đầu | Chỉ hiện khi đang phát/chuẩn bị |

Luồng: bấm phát → tải hình và chờ font → lấy mẫu vật chính và chữ → 4 bước (hình vật → giản lược → biến thành nét → thành bộ) bằng requestAnimationFrame → giữ chữ kết quả → bấm xem lại. Đo với CPU giả lập chậm 4 lần, màn hình 390px ×3: khoảng 42–60 khung hình/giây. Chỉ một hoạt ảnh tồn tại mỗi lúc; đổi bộ lọc, chuyển/đóng thẻ, ẩn hoặc rời trang sẽ hủy và trả về hình. Thiết bị bật `prefers-reduced-motion` (gồm Windows tắt “Animation effects”, khá phổ biến) vẫn tự chạy nhưng bản nhẹ: bước 3 không có điểm ảnh bay, mảng mực mờ dần và nét chữ hiện dần tại chỗ; bấm nút luôn chạy bản đầy đủ. Ô chọn “Hoạt ảnh hình” trên thanh công cụ (`#rad-morph-mode`: “Tự chạy khi cuộn tới” mặc định / “Chỉ chạy khi bấm”) lưu ở `localStorage` khóa `formosa.radicals.morph-mode.v1`; storage bị chặn thì lựa chọn chỉ áp dụng trong phiên. Mỗi hình trong thư viện tự chạy một lần mỗi lần mở trang khi cuộn tới (IntersectionObserver); hình tự chạy bị cuộn khỏi màn hình thì dừng để hình kế tiếp chạy; không bao giờ cắt ngang hoạt ảnh người dùng bấm. Khi tự chạy, dòng trạng thái đặt `aria-live="off"` để trình đọc màn hình không đọc liên tục lúc cuộn. Không thêm thư viện hay gọi dịch vụ mạng mới. `radicals.css` và `radicals.js` được gắn `?v=<10 ký tự SHA-256>` lúc build để trình duyệt tải bản mới ngay sau mỗi lần cập nhật (GitHub Pages cho cache 10 phút). Không JavaScript vẫn xem hình tĩnh. Đây là hiệu ứng liên tưởng bằng các điểm ảnh, không phải diễn tiến từ nguyên hay hướng dẫn thứ tự nét; dạng chữ hiếm phụ thuộc font máy.
