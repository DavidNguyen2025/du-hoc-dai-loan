# -*- coding: utf-8 -*-
"""Nội dung website Du Học Khai Trí: bài viết, trường, công ty, FAQ.

Cú pháp đặc biệt trong body bài viết:
  [[fig:SLUG|alt text|chú thích]]     -> ảnh <figure> responsive kèm credit
  [[cta]]                             -> khối kêu gọi tư vấn
  [[calc]]                            -> link tới công cụ tính chi phí
"""

SITE = {
    "name": "Du Học Khai Trí",
    "tagline": "Cổng thông tin du học Đài Loan",
    # ĐỔI thành tên miền thật trước khi đưa lên mạng (dùng cho canonical, sitemap, Open Graph)
    # Hiện đang chạy trên GitHub Pages. Khi có tên miền riêng, đổi thành ví dụ "https://globyte.vn" rồi build lại.
    "url": "https://davidnguyen2025.github.io/du-hoc-dai-loan",
    "phone": "0900 000 000",          # ĐỔI: hotline thật
    "phone_raw": "+84900000000",
    "email": "tuvan@duhocdailoan.example",  # ĐỔI: email thật
    "address": "Địa chỉ văn phòng (cập nhật)",  # ĐỔI (bản tiếng Việt)
    "address_en": "Office address (to be updated)",  # ĐỔI (bản tiếng Anh)
    "address_zh": "辦公室地址（待更新）",  # ĐỔI (bản tiếng Trung phồn thể)
    "facebook": "https://www.facebook.com/",
    "zalo": "https://zalo.me/",
    # Endpoint nhận form (Formspree, Google Apps Script, API riêng...). Để trống = chế độ demo lưu trong trình duyệt.
    "form_endpoint": "",
    "locale": "vi_VN",
}

AUTHOR = "Ban biên tập Du Học Khai Trí"

# ---------------------------------------------------------------------------
# Bài viết (cẩm nang)
# ---------------------------------------------------------------------------
ARTICLES = [
{
"slug": "chi-phi-du-hoc-dai-loan",
"title": "Chi phí du học Đài Loan 2027: bảng tính chi tiết từng khoản",
"seo_title": "Chi phí du học Đài Loan 2027 – Bảng tính chi tiết học phí, ký túc, sinh hoạt",
"description": "Du học Đài Loan mất bao nhiêu tiền một năm? Bảng chi tiết học phí, ký túc xá, ăn uống, bảo hiểm theo từng hệ và thành phố, kèm công cụ tự tính chi phí.",
"category": "Chi phí",
"cat": "chi-phi",
"date": "2026-11-28",
"image": "taipei-city",
"image_alt": "Toàn cảnh thành phố Đài Bắc với tòa tháp Taipei 101",
"takeaways": [
  "Tổng chi phí năm đầu thường rơi vào khoảng 180–300 triệu đồng tùy hệ, trường và thành phố.",
  "Học phí đại học cho sinh viên quốc tế phổ biến khoảng 45.000–65.000 NT$/học kỳ.",
  "Ở ký túc xá trường giúp tiết kiệm đáng kể so với thuê phòng ngoài, nhất là tại Đài Bắc.",
  "Làm thêm hợp pháp (tối đa 20 giờ/tuần trong kỳ học) có thể bù một phần sinh hoạt phí, nhưng không nên coi là nguồn tài chính chính.",
],
"body": """
<p class="lead">Chi phí là câu hỏi đầu tiên của hầu hết phụ huynh khi cân nhắc du học Đài Loan. Tin tốt: so với Mỹ, Úc hay Nhật Bản, Đài Loan có mức học phí và sinh hoạt phí <strong>dễ chịu hơn nhiều</strong>, trong khi chất lượng đào tạo – đặc biệt các ngành kỹ thuật, bán dẫn, công nghệ – thuộc nhóm hàng đầu châu Á.</p>

<p>Bài viết này tách từng khoản chi phí theo năm, đưa ra khoảng giá tham khảo và cách tiết kiệm. Tất cả số liệu tính bằng Tân Đài tệ (NT$); bạn có thể quy đổi nhanh với tỷ giá tham khảo <strong>1 NT$ ≈ 800–830 ₫</strong> (hãy kiểm tra tỷ giá ngân hàng tại thời điểm nộp tiền).</p>

<h2 id="tong-quan">Tổng quan: một năm du học Đài Loan tốn bao nhiêu?</h2>
<table>
<thead><tr><th>Khoản chi</th><th>Mức tiết kiệm</th><th>Mức phổ biến</th><th>Ghi chú</th></tr></thead>
<tbody>
<tr><td>Học phí (đại học)</td><td>90.000 NT$</td><td>110.000–130.000 NT$</td><td>2 học kỳ/năm, tùy trường &amp; ngành</td></tr>
<tr><td>Nhà ở</td><td>20.000 NT$ (KTX)</td><td>70.000–110.000 NT$ (thuê ngoài)</td><td>Đài Bắc đắt nhất</td></tr>
<tr><td>Ăn uống</td><td>72.000 NT$</td><td>96.000–110.000 NT$</td><td>6.000–9.000 NT$/tháng</td></tr>
<tr><td>Đi lại, điện thoại</td><td>20.000 NT$</td><td>30.000 NT$</td><td>Dùng thẻ EasyCard, YouBike</td></tr>
<tr><td>Bảo hiểm</td><td colspan="2">~10.000 NT$/năm</td><td>Bảo hiểm tư nhân 6 tháng đầu, sau đó bảo hiểm y tế quốc gia (NHI)</td></tr>
</tbody>
</table>

<p>Cộng lại, một sinh viên đại học ở ký túc xá ngoài Đài Bắc chi khoảng <strong>220.000–260.000 NT$/năm</strong> (≈ 180–215 triệu đồng). Nếu học tại Đài Bắc và thuê phòng ngoài, con số có thể lên <strong>300.000–360.000 NT$/năm</strong>.</p>

[[calc]]

<h2 id="hoc-phi">Học phí theo từng hệ</h2>
[[fig:ntu-library|Thư viện chính Đại học Quốc gia Đài Loan (NTU) với kiến trúc gạch đỏ|Thư viện chính của Đại học Quốc gia Đài Loan (NTU) – một trong những trường có học phí công lập hợp lý nhưng chất lượng hàng đầu châu Á.]]
<h3>Hệ ngôn ngữ (trung tâm Hoa ngữ)</h3>
<p>Các trung tâm Hoa ngữ trực thuộc đại học thường thu theo khóa 3 tháng, phổ biến khoảng <strong>25.000–35.000 NT$/khóa</strong>. Học đủ một năm (4 khóa) tốn khoảng 100.000–140.000 NT$. Một số trung tâm nổi tiếng ở Đài Bắc có mức phí cao hơn mặt bằng chung.</p>
<h3>Hệ đại học</h3>
<p>Sinh viên quốc tế thường đóng <strong>45.000–65.000 NT$/học kỳ</strong>. Khối kỹ thuật, y dược, thiết kế thường cao hơn khối xã hội – nhân văn. Điểm thú vị là chênh lệch giữa trường công lập và tư thục ở Đài Loan <em>không lớn như ở Việt Nam</em>; nhiều trường tư còn có học bổng giảm học phí cho sinh viên quốc tế.</p>
<h3>Hệ thạc sĩ, tiến sĩ</h3>
<p>Mức học phí tương đương hoặc cao hơn đại học một chút, nhưng đây là bậc học có <strong>nhiều học bổng nhất</strong>: học bổng chính phủ, học bổng trường, và lương trợ giảng/trợ lý nghiên cứu từ giáo sư hướng dẫn.</p>

<h2 id="nha-o">Chi phí nhà ở</h2>
<p>Ký túc xá trường là lựa chọn rẻ và an toàn nhất trong năm đầu: khoảng <strong>8.000–20.000 NT$/học kỳ</strong> cho phòng 2–4 người. Nhiều trường ưu tiên sinh viên quốc tế năm nhất, vì vậy hãy đăng ký ngay khi nhận giấy báo trúng tuyển.</p>
<p>Thuê phòng bên ngoài dao động <strong>5.000–12.000 NT$/tháng</strong> (phòng đơn có vệ sinh riêng), chưa gồm điện nước. Tại trung tâm Đài Bắc, mức 10.000–15.000 NT$ là phổ biến.</p>

<h2 id="sinh-hoat">Ăn uống và sinh hoạt</h2>
[[fig:night-market|Gian hàng ăn uống nhộn nhịp ở chợ đêm Sĩ Lâm, Đài Bắc|Chợ đêm như Sĩ Lâm (Đài Bắc) là “thiên đường” ăn uống giá sinh viên – một bữa no thường chỉ 80–150 NT$.]]
<p>Đài Loan nổi tiếng với văn hóa ăn ngoài giá rẻ: căn tin trường, quán cơm hộp (便當), chợ đêm và cửa hàng tiện lợi có mặt ở khắp nơi. Một sinh viên chi tiêu hợp lý cần khoảng <strong>6.000–9.000 NT$/tháng</strong> cho ăn uống.</p>
<ul>
<li><strong>Đi lại:</strong> thẻ EasyCard dùng chung cho MRT, xe buýt, YouBike; khoảng 1.000–1.500 NT$/tháng.</li>
<li><strong>Điện thoại, internet:</strong> gói 4G/5G không giới hạn từ khoảng 400–600 NT$/tháng.</li>
<li><strong>Sách vở, đồ dùng:</strong> 3.000–6.000 NT$/năm.</li>
</ul>

<h2 id="bao-hiem">Bảo hiểm và các khoản bắt buộc</h2>
<p>Sinh viên quốc tế cần mua bảo hiểm y tế tư nhân trong thời gian chưa đủ điều kiện tham gia <strong>Bảo hiểm Y tế Quốc gia (NHI)</strong>. Sau khi cư trú đủ thời gian theo quy định, bạn bắt buộc tham gia NHI với phí khoảng vài trăm đến dưới một nghìn NT$/tháng. Ngoài ra còn phí khám sức khỏe đầu vào, phí thẻ cư trú (ARC) và một số phí hành chính nhỏ.</p>

<h2 id="tiet-kiem">7 cách tiết kiệm chi phí hiệu quả</h2>
<ol>
<li>Săn <a href="hoc-bong-du-hoc-dai-loan.html">học bổng</a> ngay từ khi nộp hồ sơ – nhiều trường giảm 25–100% học phí năm đầu.</li>
<li>Chọn trường ngoài Đài Bắc: Đài Trung, Đài Nam, Cao Hùng có chi phí sống thấp hơn 20–30%.</li>
<li>Ở ký túc xá ít nhất năm đầu.</li>
<li>Nấu ăn chung với bạn cùng phòng.</li>
<li>Dùng thẻ sinh viên để được giảm giá vé tàu, bảo tàng, rạp phim.</li>
<li>Mua đồ cũ từ các nhóm du học sinh Việt Nam khi các anh chị tốt nghiệp.</li>
<li>Làm thêm hợp pháp sau khi có giấy phép lao động – xem chi tiết ở bài <a href="cuoc-song-du-hoc-sinh-dai-loan.html">cuộc sống du học sinh</a>.</li>
</ol>

<div class="callout callout--warn"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Lưu ý:</strong> Các con số trên là khoảng tham khảo tổng hợp từ thông tin công bố của các trường và trải nghiệm phổ biến của du học sinh. Mức chính xác thay đổi theo từng trường, từng năm – hãy luôn đối chiếu với thông báo tuyển sinh chính thức của trường bạn chọn.</p></div>

[[cta]]
""",
"faq": [
  ("Du học Đài Loan cần chuẩn bị bao nhiêu tiền?", "Phổ biến khoảng 180–300 triệu đồng cho năm đầu, tùy hệ học, trường và thành phố. Ngoài ra cần một khoản chứng minh tài chính khi xin visa theo yêu cầu của cơ quan cấp thị thực."),
  ("Học phí đại học Đài Loan cho sinh viên quốc tế là bao nhiêu?", "Thông thường khoảng 45.000–65.000 Tân Đài tệ mỗi học kỳ, tương đương khoảng 37–54 triệu đồng."),
],
},
{
"slug": "cac-he-du-hoc-dai-loan",
"title": "Các hệ du học Đài Loan: chọn hệ nào phù hợp với bạn?",
"seo_title": "Các hệ du học Đài Loan 2027: Ngôn ngữ, Đại học, Thạc sĩ, Hợp tác doanh nghiệp",
"description": "So sánh chi tiết các hệ du học Đài Loan: hệ ngôn ngữ, đại học, thạc sĩ – tiến sĩ và chương trình hợp tác doanh nghiệp. Điều kiện, thời gian, chi phí và ai nên chọn.",
"category": "Chương trình",
"cat": "chuong-trinh",
"date": "2026-11-25",
"image": "ntu-fu-bell",
"image_alt": "Chuông Phó Chung và đài phun nước trong khuôn viên Đại học Quốc gia Đài Loan",
"takeaways": [
  "Có 4 nhóm chương trình chính: ngôn ngữ, đại học, sau đại học và hợp tác doanh nghiệp (chuyên ban quốc tế).",
  "Chưa biết tiếng Trung? Lộ trình phổ biến là học tiếng 6–12 tháng rồi chuyển tiếp lên đại học.",
  "Thạc sĩ, tiến sĩ có nhiều chương trình dạy bằng tiếng Anh và học bổng toàn phần.",
  "Chương trình hợp tác doanh nghiệp cần được kiểm tra kỹ hợp đồng, điều kiện thực tập và tính pháp lý.",
],
"body": """
<p class="lead">Đài Loan có hệ thống giáo dục đại học dày đặc với hơn 150 trường đại học và cao đẳng, cùng nhiều “cửa vào” khác nhau cho du học sinh. Chọn đúng hệ ngay từ đầu giúp bạn tiết kiệm thời gian, chi phí và tránh rủi ro.</p>

<h2 id="he-ngon-ngu">1. Hệ ngôn ngữ (Hoa ngữ)</h2>
[[fig:nccu-library|Không gian học tập bên trong thư viện Đại học Chính trị Quốc gia (NCCU)|Phần lớn trung tâm Hoa ngữ trực thuộc các đại học, vì vậy học viên được dùng thư viện và cơ sở vật chất của trường.]]
<p>Đây là hệ học tiếng Trung phồn thể tại trung tâm Hoa ngữ của các trường đại học, kéo dài từ <strong>3 tháng đến 1–2 năm</strong>. Lớp nhỏ, học 15 giờ/tuần trở lên, có lớp văn hóa và hoạt động ngoại khóa.</p>
<ul>
<li><strong>Phù hợp:</strong> học sinh chưa biết tiếng Trung, người muốn trải nghiệm trước khi học dài hạn, người cần TOCFL để xin việc.</li>
<li><strong>Điều kiện:</strong> tốt nghiệp THPT trở lên, hồ sơ tài chính, không yêu cầu tiếng Trung đầu vào.</li>
<li><strong>Lợi thế:</strong> có thể xin <a href="hoc-bong-du-hoc-dai-loan.html">học bổng Hoa ngữ (HES)</a> của Bộ Giáo dục Đài Loan.</li>
</ul>

<h2 id="he-dai-hoc">2. Hệ đại học (cử nhân)</h2>
<p>Chương trình 4 năm (một số ngành như y, nha, kiến trúc dài hơn). Bạn có thể học bằng <strong>tiếng Trung</strong> (phổ biến nhất, nhiều ngành, học phí như nhau) hoặc tiếng Anh (ít ngành hơn, cạnh tranh hơn).</p>
<ul>
<li><strong>Điều kiện:</strong> tốt nghiệp THPT, học bạ khá; TOCFL theo yêu cầu từng trường (thường từ cấp 3 trở lên với chương trình tiếng Trung) hoặc IELTS/TOEFL với chương trình tiếng Anh.</li>
<li><strong>Kỳ nhập học:</strong> tháng 9 (chính) và tháng 2 (một số trường).</li>
<li><strong>Hệ 1+4:</strong> nhiều trường nhận học sinh chưa có tiếng, cho học 1 năm dự bị tiếng Trung rồi vào thẳng năm nhất.</li>
</ul>

<h2 id="he-sau-dai-hoc">3. Hệ thạc sĩ và tiến sĩ</h2>
[[fig:graduation|Lễ tốt nghiệp của sinh viên tại Đại học Chính trị Quốc gia Đài Loan|Lễ tốt nghiệp tại Đại học Chính trị Quốc gia (NCCU). Bậc sau đại học là nơi du học sinh Việt Nam giành nhiều học bổng nhất.]]
<p>Thạc sĩ thường 2 năm, tiến sĩ 3–7 năm. Rất nhiều chương trình, đặc biệt khối kỹ thuật – khoa học – quản trị, <strong>dạy hoàn toàn bằng tiếng Anh</strong>. Sinh viên làm việc trong phòng thí nghiệm có thể nhận trợ cấp từ dự án của giáo sư.</p>
<ul>
<li><strong>Điều kiện:</strong> bằng cử nhân (thạc sĩ), kế hoạch nghiên cứu, 2 thư giới thiệu, chứng chỉ ngoại ngữ.</li>
<li><strong>Mẹo:</strong> liên hệ trước với giáo sư có hướng nghiên cứu phù hợp – đây là cách tăng mạnh cơ hội trúng tuyển và nhận hỗ trợ tài chính.</li>
</ul>

<h2 id="hop-tac-doanh-nghiep">4. Chương trình hợp tác doanh nghiệp (chuyên ban quốc tế)</h2>
<p>Thường được gọi là hệ “vừa học vừa làm”. Đây là các lớp chuyên ban do trường thiết kế cùng doanh nghiệp, theo quy định của Bộ Giáo dục Đài Loan: sinh viên học lý thuyết tại trường và thực tập tại doanh nghiệp đối tác theo lịch, có trả lương theo quy định.</p>
<div class="callout callout--red"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Cần thận trọng:</strong> Đây là hệ phát sinh nhiều tranh chấp nhất. Trước khi đóng phí, hãy yêu cầu xem văn bản phê duyệt chương trình của trường, hợp đồng thực tập, mức lương, giờ làm, chi phí ăn ở – và tự liên hệ phòng quốc tế của trường để xác minh. Xem thêm <a href="cach-chon-cong-ty-tu-van-du-hoc-dai-loan.html">cách chọn công ty tư vấn uy tín</a>.</p></div>

<h2 id="so-sanh">Bảng so sánh nhanh</h2>
<table>
<thead><tr><th>Hệ</th><th>Thời gian</th><th>Yêu cầu tiếng</th><th>Học bổng</th><th>Phù hợp</th></tr></thead>
<tbody>
<tr><td>Ngôn ngữ</td><td>3 tháng – 2 năm</td><td>Không</td><td>HES, học bổng trung tâm</td><td>Người mới bắt đầu</td></tr>
<tr><td>Đại học</td><td>4 năm</td><td>TOCFL / IELTS</td><td>Học bổng trường, MOE</td><td>Học sinh tốt nghiệp THPT</td></tr>
<tr><td>Thạc sĩ – Tiến sĩ</td><td>2–7 năm</td><td>IELTS / TOCFL</td><td>Nhiều, có toàn phần</td><td>Sinh viên đã có bằng</td></tr>
<tr><td>Hợp tác doanh nghiệp</td><td>4 năm (thường có năm dự bị)</td><td>Học tiếng năm đầu</td><td>Hạn chế</td><td>Ngân sách thấp, chịu khó</td></tr>
</tbody>
</table>

[[cta]]
""",
"faq": [
  ("Không biết tiếng Trung có du học Đài Loan được không?", "Được. Bạn có thể học hệ ngôn ngữ, hệ 1+4 có năm dự bị tiếng, hoặc chọn chương trình dạy bằng tiếng Anh (phổ biến ở bậc thạc sĩ)."),
  ("Hệ vừa học vừa làm Đài Loan có an toàn không?", "Chương trình hợp tác doanh nghiệp hợp pháp có văn bản phê duyệt của trường và Bộ Giáo dục Đài Loan. Hãy xác minh trực tiếp với trường và đọc kỹ hợp đồng trước khi đóng bất kỳ khoản phí nào."),
],
},
{
"slug": "hoc-bong-du-hoc-dai-loan",
"title": "Học bổng du học Đài Loan: Taiwan Scholarship, HES và học bổng trường",
"seo_title": "Học bổng du học Đài Loan 2027: Taiwan Scholarship, Hoa ngữ HES, học bổng trường",
"description": "Tổng hợp các loại học bổng du học Đài Loan cho sinh viên Việt Nam: Taiwan Scholarship của Bộ Giáo dục, học bổng Hoa ngữ HES, học bổng trường. Giá trị, điều kiện và thời gian nộp.",
"category": "Học bổng",
"cat": "hoc-bong",
"date": "2026-11-20",
"image": "nthu-campus",
"image_alt": "Con đường rợp bóng cây trong khuôn viên Đại học Thanh Hoa (NTHU), Tân Trúc",
"takeaways": [
  "Taiwan Scholarship (Bộ Giáo dục Đài Loan) hỗ trợ học phí và sinh hoạt phí hằng tháng cho bậc đại học và sau đại học.",
  "Học bổng Hoa ngữ (HES) dành cho người muốn học tiếng Trung từ 2 tháng đến 1 năm.",
  "Học bổng của chính các trường là nguồn phổ biến nhất, thường giảm 25–100% học phí.",
  "Hồ sơ chính phủ thường nộp qua Văn phòng Kinh tế và Văn hóa Đài Bắc vào khoảng tháng 2–3 hằng năm.",
],
"body": """
<p class="lead">Đài Loan là một trong những điểm đến có chính sách học bổng hào phóng nhất châu Á cho sinh viên Việt Nam. Với sự chuẩn bị tốt, bạn hoàn toàn có thể giảm phần lớn – thậm chí toàn bộ – chi phí học tập.</p>

<h2 id="taiwan-scholarship">Taiwan Scholarship (Bộ Giáo dục Đài Loan)</h2>
[[fig:ntu-fu-bell|Chuông Phó Chung và tòa nhà hành chính của Đại học Quốc gia Đài Loan|Khuôn viên Đại học Quốc gia Đài Loan (NTU) – một trong các trường được nhiều ứng viên Taiwan Scholarship lựa chọn.]]
<p>Đây là học bổng danh giá nhất, do Bộ Giáo dục Đài Loan (MOE) cấp cho sinh viên quốc tế học <strong>đại học, thạc sĩ, tiến sĩ</strong> (thường có thể kèm 1 năm học tiếng trước đó).</p>
<ul>
<li><strong>Giá trị tham khảo:</strong> hỗ trợ học phí và các khoản phí cơ bản (có mức trần mỗi học kỳ) cùng sinh hoạt phí hằng tháng – khoảng <strong>15.000 NT$/tháng</strong> cho bậc đại học và <strong>20.000 NT$/tháng</strong> cho thạc sĩ, tiến sĩ.</li>
<li><strong>Điều kiện chung:</strong> thành tích học tập tốt, không mang quốc tịch Đài Loan, chưa từng nhận học bổng này, đáp ứng yêu cầu đầu vào của trường.</li>
<li><strong>Nộp ở đâu:</strong> Văn phòng Kinh tế và Văn hóa Đài Bắc tại Hà Nội hoặc TP.HCM; đồng thời phải tự nộp hồ sơ xin nhập học vào trường.</li>
</ul>

<h2 id="hes">Học bổng Hoa ngữ (Huayu Enrichment Scholarship – HES)</h2>
<p>Dành cho người muốn học tiếng Trung tại các trung tâm Hoa ngữ được công nhận. Thời gian học bổng từ <strong>2 tháng (khóa hè) đến 1 năm</strong>, sinh hoạt phí khoảng <strong>25.000 NT$/tháng</strong>; học viên tự chi trả học phí khóa tiếng.</p>
<p>HES là “bàn đạp” tuyệt vời: bạn vừa học tiếng, vừa tìm hiểu trường, vừa chuẩn bị hồ sơ đại học hoặc thạc sĩ ngay tại Đài Loan.</p>

<h2 id="hoc-bong-truong">Học bổng của các trường đại học</h2>
<p>Gần như mọi trường đại học Đài Loan đều có quỹ học bổng riêng cho sinh viên quốc tế, phổ biến dưới các dạng:</p>
<ul>
<li>Miễn/giảm học phí 25%, 50% hoặc 100% (thường xét lại theo từng học kỳ dựa trên điểm GPA).</li>
<li>Trợ cấp sinh hoạt hằng tháng, đặc biệt cho sinh viên thạc sĩ, tiến sĩ.</li>
<li>Miễn phí ký túc xá năm đầu.</li>
<li>Học bổng dành riêng cho sinh viên đạt TOCFL cao.</li>
</ul>
<p>Thông thường bạn chỉ cần tick vào ô “xin học bổng” trong hồ sơ nhập học và bổ sung thư động lực. Tham khảo danh sách <a href="top-truong-dai-hoc-dai-loan.html">trường đại học hàng đầu Đài Loan</a> để chọn nơi nộp.</p>

<h2 id="tro-giang">Trợ lý nghiên cứu, trợ giảng</h2>
<p>Ở bậc sau đại học, sinh viên có thể làm trợ lý nghiên cứu (RA) cho dự án của giáo sư hoặc trợ giảng (TA). Khoản thu nhập này thường đủ trang trải phần lớn sinh hoạt phí.</p>

<h2 id="lich-nop">Lịch nộp hồ sơ tham khảo</h2>
<table>
<thead><tr><th>Thời gian</th><th>Việc cần làm</th></tr></thead>
<tbody>
<tr><td>Tháng 9 – 12 (năm trước)</td><td>Thi TOCFL/IELTS, chọn trường, liên hệ giáo sư, xin thư giới thiệu</td></tr>
<tr><td>Tháng 1 – 3</td><td>Nộp hồ sơ nhập học các trường; nộp hồ sơ Taiwan Scholarship / HES</td></tr>
<tr><td>Tháng 4 – 6</td><td>Nhận kết quả nhập học và học bổng</td></tr>
<tr><td>Tháng 6 – 8</td><td>Xin visa, chuẩn bị nhập học tháng 9</td></tr>
</tbody>
</table>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Thông báo học bổng được Văn phòng Kinh tế và Văn hóa Đài Bắc tại Việt Nam đăng trên trang roc-taiwan.org. Giá trị và điều kiện có thể thay đổi theo năm – luôn đọc thông báo mới nhất.</p></div>

[[cta]]
""",
"faq": [
  ("Học bổng Taiwan Scholarship trị giá bao nhiêu?", "Học bổng hỗ trợ học phí (có mức trần) và sinh hoạt phí hằng tháng, tham khảo khoảng 15.000 NT$/tháng cho đại học và 20.000 NT$/tháng cho thạc sĩ, tiến sĩ. Mức cụ thể theo thông báo từng năm."),
  ("Khi nào nộp hồ sơ học bổng Đài Loan?", "Học bổng chính phủ thường nhận hồ sơ khoảng tháng 2–3 hằng năm qua Văn phòng Kinh tế và Văn hóa Đài Bắc; học bổng trường nộp cùng hồ sơ nhập học."),
],
},
{
"slug": "ho-so-xin-visa-du-hoc-dai-loan",
"title": "Hồ sơ xin visa du học Đài Loan: checklist đầy đủ và quy trình",
"seo_title": "Hồ sơ xin visa du học Đài Loan 2027 – Checklist giấy tờ & quy trình từng bước",
"description": "Checklist hồ sơ xin visa du học Đài Loan: giấy tờ cá nhân, hợp pháp hóa bằng cấp, chứng minh tài chính, khám sức khỏe, phỏng vấn. Quy trình và mẹo tránh bị từ chối.",
"category": "Visa & Hồ sơ",
"cat": "visa",
"date": "2026-11-18",
"image": "airport",
"image_alt": "Khu vực khởi hành nhà ga 2 sân bay quốc tế Đào Viên, Đài Loan",
"takeaways": [
  "Visa du học Đài Loan do Văn phòng Kinh tế và Văn hóa Đài Bắc tại Hà Nội và TP.HCM xét cấp.",
  "Bằng cấp, học bạ thường phải được chứng thực/hợp pháp hóa lãnh sự theo yêu cầu.",
  "Chứng minh tài chính và giấy khám sức khỏe theo mẫu là hai phần hay bị thiếu sót nhất.",
  "Nên bắt đầu chuẩn bị ít nhất 2–3 tháng trước ngày nhập học.",
],
"body": """
<p class="lead">Sau khi nhận giấy báo trúng tuyển, bước tiếp theo là xin thị thực (visa). Quy trình không quá phức tạp nhưng đòi hỏi giấy tờ chính xác và đúng mẫu. Một sai sót nhỏ có thể khiến hồ sơ bị trả lại và lỡ kỳ nhập học.</p>

<h2 id="co-quan">Nộp hồ sơ ở đâu?</h2>
<p>Việt Nam và Đài Loan không có quan hệ ngoại giao chính thức, vì vậy thị thực do <strong>Văn phòng Kinh tế và Văn hóa Đài Bắc</strong> (TECO) cấp:</p>
<ul>
<li><strong>Tại Hà Nội:</strong> tiếp nhận hồ sơ của các tỉnh, thành phía Bắc theo phân vùng.</li>
<li><strong>Tại TP.HCM:</strong> tiếp nhận hồ sơ của các tỉnh, thành phía Nam theo phân vùng.</li>
</ul>
<p>Hãy kiểm tra phân vùng, lịch hẹn và danh mục hồ sơ mới nhất trên website chính thức roc-taiwan.org trước khi nộp.</p>

<h2 id="checklist">Checklist giấy tờ cơ bản</h2>
[[fig:taipei-mrt|Tàu điện MRT tuyến Đạm Thủy tại sân ga ở Đài Bắc|Hệ thống MRT hiện đại là một trong những điều đầu tiên du học sinh làm quen khi đặt chân đến Đài Bắc.]]
<ol>
<li><strong>Đơn xin thị thực</strong> điền trực tuyến, in và ký.</li>
<li><strong>Hộ chiếu</strong> còn hạn tối thiểu 6 tháng, kèm bản sao.</li>
<li><strong>Ảnh</strong> 4x6 nền trắng, chụp trong vòng 6 tháng.</li>
<li><strong>Giấy báo nhập học</strong> (thư mời) của trường.</li>
<li><strong>Bằng tốt nghiệp và học bạ/bảng điểm</strong> đã chứng thực, hợp pháp hóa theo yêu cầu.</li>
<li><strong>Chứng minh tài chính</strong>: sổ tiết kiệm, xác nhận số dư, hoặc giấy tờ học bổng.</li>
<li><strong>Giấy khám sức khỏe</strong> theo mẫu, tại bệnh viện được chỉ định.</li>
<li><strong>Chứng chỉ ngôn ngữ</strong> (TOCFL, IELTS…) nếu chương trình yêu cầu.</li>
<li>Một số trường hợp: lý lịch tư pháp, giấy tờ hộ tịch, bản kế hoạch học tập.</li>
</ol>

<h2 id="quy-trinh">Quy trình 5 bước</h2>
<ol>
<li><strong>Chuẩn bị và hợp pháp hóa giấy tờ</strong> (2–4 tuần).</li>
<li><strong>Khám sức khỏe</strong> tại cơ sở được chỉ định (khoảng 1 tuần có kết quả).</li>
<li><strong>Điền đơn trực tuyến</strong> và đặt lịch nộp.</li>
<li><strong>Nộp hồ sơ, phỏng vấn</strong> (nếu được yêu cầu) – có thể hỏi về kế hoạch học tập, tài chính, khả năng ngôn ngữ.</li>
<li><strong>Nhận kết quả</strong> và chuẩn bị bay. Khi đến Đài Loan, làm thẻ cư trú (ARC) theo hướng dẫn của trường.</li>
</ol>

<div class="callout callout--warn"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Tránh bị từ chối:</strong> không khai sai thông tin, không dùng sổ tiết kiệm “vay ngắn hạn” thiếu giải trình, luyện trả lời phỏng vấn tự nhiên về lý do chọn trường và ngành. Tuyệt đối không nhờ dịch vụ “làm giả hồ sơ” – hậu quả có thể là bị cấm nhập cảnh.</p></div>

<h2 id="sau-khi-den">Việc cần làm khi đến Đài Loan</h2>
<ul>
<li>Nhập học, làm thẻ sinh viên, đăng ký ký túc xá.</li>
<li>Làm thẻ cư trú (ARC) trong thời hạn quy định.</li>
<li>Mua bảo hiểm, sau đó tham gia bảo hiểm y tế quốc gia khi đủ điều kiện.</li>
<li>Mở tài khoản ngân hàng/bưu điện, đăng ký sim điện thoại.</li>
</ul>

[[cta]]
""",
"faq": [
  ("Xin visa du học Đài Loan mất bao lâu?", "Thời gian xét duyệt thường từ vài ngày làm việc đến vài tuần tùy loại thị thực và mùa cao điểm. Nên nộp hồ sơ sớm, tốt nhất 1–2 tháng trước ngày nhập học."),
  ("Du học Đài Loan có phải phỏng vấn không?", "Tùy trường hợp. Cơ quan cấp thị thực có thể yêu cầu phỏng vấn để kiểm tra kế hoạch học tập, khả năng ngôn ngữ và tài chính."),
],
},
{
"slug": "cach-chon-cong-ty-tu-van-du-hoc-dai-loan",
"title": "Cách chọn công ty tư vấn du học Đài Loan uy tín: 9 điểm cần kiểm tra",
"seo_title": "Cách chọn công ty tư vấn du học Đài Loan uy tín – 9 điểm phải kiểm tra",
"description": "Hướng dẫn kiểm tra giấy phép, hợp đồng, phí dịch vụ và cam kết của công ty tư vấn du học Đài Loan. Dấu hiệu cảnh báo lừa đảo và câu hỏi nên đặt ra trước khi ký.",
"category": "Kinh nghiệm",
"cat": "kinh-nghiem",
"date": "2026-11-30",
"image": "taipei-101",
"image_alt": "Tòa tháp Taipei 101 rực sáng pháo hoa đêm giao thừa",
"takeaways": [
  "Công ty tư vấn du học phải có giấy chứng nhận đăng ký hoạt động do Sở GD&ĐT cấp.",
  "Tự xác minh quan hệ đối tác với trường bằng cách email phòng quốc tế của trường.",
  "Hợp đồng phải ghi rõ phí, các mốc thanh toán, điều kiện hoàn phí.",
  "Cảnh giác với cam kết “đậu visa 100%”, “việc làm lương cao”, hoặc yêu cầu đóng tiền mặt không hóa đơn.",
],
"body": """
<p class="lead">Thị trường tư vấn du học Đài Loan tại Việt Nam có hàng trăm đơn vị, từ công ty lớn có văn phòng ở nhiều tỉnh đến trung tâm nhỏ vài nhân viên. Phần lớn làm ăn tử tế, nhưng không ít gia đình đã mất tiền vì chọn sai. Dưới đây là 9 điểm bạn nên kiểm tra trước khi ký hợp đồng.</p>

<h2 id="giay-phep">1. Giấy phép hoạt động tư vấn du học</h2>
<p>Theo quy định hiện hành, tổ chức kinh doanh dịch vụ tư vấn du học phải có <strong>giấy chứng nhận đăng ký hoạt động dịch vụ tư vấn du học</strong> do Sở Giáo dục và Đào tạo cấp. Hãy đề nghị xem bản gốc hoặc tra cứu trên cổng thông tin của Sở GD&amp;ĐT nơi công ty đặt trụ sở.</p>

<h2 id="doi-tac">2. Quan hệ với trường Đài Loan</h2>
<p>Nhiều đơn vị tự giới thiệu là “đại diện tuyển sinh độc quyền”. Cách xác minh đơn giản nhất: <strong>gửi email trực tiếp đến Phòng Hợp tác Quốc tế (Office of International Affairs) của trường</strong> và hỏi họ có hợp tác với công ty đó không.</p>

<h2 id="hop-dong">3. Hợp đồng minh bạch</h2>
[[fig:nthu-campus|Khuôn viên xanh mát của Đại học Thanh Hoa, Tân Trúc|Hãy dành thời gian tìm hiểu trực tiếp về trường – thay vì chỉ dựa vào tờ rơi của đơn vị tư vấn.]]
<p>Một hợp đồng tốt cần ghi rõ:</p>
<ul>
<li>Danh mục dịch vụ: chọn trường, hồ sơ, visa, đón sân bay, ký túc xá…</li>
<li>Tổng phí, các mốc thanh toán, khoản nào đóng cho trường, khoản nào là phí dịch vụ.</li>
<li>Điều kiện hoàn phí khi trượt visa, trường từ chối, hoặc học sinh rút hồ sơ.</li>
<li>Trách nhiệm hai bên và cách giải quyết tranh chấp.</li>
</ul>

<h2 id="phi">4. Phí dịch vụ hợp lý</h2>
<p>Hãy hỏi ít nhất 3 đơn vị để so sánh. Phí quá thấp có thể đi kèm chi phí ẩn; phí quá cao (vài nghìn USD cho một hồ sơ đơn giản) là dấu hiệu cần cân nhắc. <strong>Học phí nên được đóng thẳng vào tài khoản của trường</strong> theo hóa đơn trường phát hành.</p>

<h2 id="cam-ket">5. Cẩn thận với lời hứa quá tốt</h2>
<div class="callout callout--red"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Dấu hiệu cảnh báo:</strong> “cam kết đậu visa 100%”, “bao việc làm thu nhập 30–40 triệu/tháng”, “không cần tiếng vẫn vào đại học top”, “đóng tiền mặt, không xuất hóa đơn”, “giữ hộ chiếu của học sinh”.</p></div>

<h2 id="kinh-nghiem">6. Kinh nghiệm và hồ sơ thực tế</h2>
<p>Hỏi số lượng học sinh đã gửi đi theo từng trường, đề nghị được nói chuyện với du học sinh cũ (không phải chỉ xem ảnh trên fanpage).</p>

<h2 id="tu-van-vien">7. Chất lượng tư vấn viên</h2>
<p>Tư vấn viên giỏi sẽ hỏi về mục tiêu, năng lực và tài chính của bạn trước khi gợi ý trường – thay vì chỉ đẩy một “gói” duy nhất.</p>

<h2 id="ho-tro">8. Hỗ trợ sau khi sang</h2>
<p>Đón sân bay, hỗ trợ làm thẻ cư trú, xử lý sự cố… Hãy hỏi rõ người phụ trách tại Đài Loan là ai, liên hệ thế nào.</p>

<h2 id="danh-gia">9. Đánh giá độc lập</h2>
<p>Đọc review trên nhiều kênh (nhóm du học sinh Việt Nam tại Đài Loan, diễn đàn), không chỉ bài PR. Bạn có thể bắt đầu từ <a href="../cong-ty-tu-van.html">danh bạ công ty tư vấn du học Đài Loan</a> do chúng tôi tổng hợp, rồi tự kiểm tra theo 9 tiêu chí trên.</p>

[[cta]]
""",
"faq": [
  ("Làm sao kiểm tra công ty du học có giấy phép không?", "Yêu cầu xem giấy chứng nhận đăng ký hoạt động dịch vụ tư vấn du học do Sở GD&ĐT cấp, và đối chiếu trên cổng thông tin của Sở GD&ĐT tỉnh/thành nơi công ty đặt trụ sở."),
  ("Có nên đóng tiền học phí qua công ty tư vấn?", "Nên đóng học phí trực tiếp vào tài khoản của trường theo hóa đơn trường phát hành; chỉ đóng phí dịch vụ cho công ty theo hợp đồng có hóa đơn."),
],
},
{
"slug": "top-truong-dai-hoc-dai-loan",
"title": "Top trường đại học Đài Loan được du học sinh Việt Nam lựa chọn",
"seo_title": "Top trường đại học Đài Loan tốt nhất cho du học sinh Việt Nam 2027",
"description": "Giới thiệu các trường đại học hàng đầu Đài Loan: NTU, NTHU, NCKU, NYCU, NTUST, NCCU và các trường tư thục mạnh. Thế mạnh ngành, vị trí, học phí và gợi ý chọn trường.",
"category": "Trường học",
"cat": "truong",
"date": "2026-11-22",
"image": "ncku-campus",
"image_alt": "Bãi cỏ và hàng cây cổ thụ trong khuôn viên Đại học Thành Công, Đài Nam",
"takeaways": [
  "Nhóm trường công lập hàng đầu: NTU, NTHU, NYCU, NCKU – rất mạnh về kỹ thuật, bán dẫn, y khoa.",
  "Trường khoa học công nghệ (NTUST, NKUST…) có thế mạnh thực hành, liên kết doanh nghiệp.",
  "Trường tư thục như Feng Chia, Tunghai, Chung Yuan, Yuan Ze có học bổng hấp dẫn cho sinh viên quốc tế.",
  "Chọn trường theo ngành và ngân sách, không chỉ theo thứ hạng.",
],
"body": """
<p class="lead">Đài Loan có nhiều trường đại học thường xuyên góp mặt trong các bảng xếp hạng đại học châu Á và thế giới. Dưới đây là những cái tên được du học sinh Việt Nam quan tâm nhiều nhất, chia theo nhóm để bạn dễ so sánh.</p>

<h2 id="cong-lap-hang-dau">Nhóm đại học công lập hàng đầu</h2>
[[fig:ntu-library|Thư viện chính Đại học Quốc gia Đài Loan|Đại học Quốc gia Đài Loan (NTU) – trường đại học lâu đời và có uy tín bậc nhất Đài Loan.]]
<h3>Đại học Quốc gia Đài Loan – NTU (Đài Bắc)</h3>
<p>Trường số một Đài Loan, mạnh toàn diện từ kỹ thuật, y khoa, nông nghiệp đến kinh tế, luật. Khuôn viên rộng với đại lộ cây cọ nổi tiếng. Cạnh tranh đầu vào cao.</p>
<h3>Đại học Quốc gia Thanh Hoa – NTHU (Tân Trúc)</h3>
<p>Nằm cạnh Khu Khoa học Tân Trúc – “thung lũng Silicon” của Đài Loan. Thế mạnh: khoa học vật liệu, điện – điện tử, vật lý, kỹ thuật hạt nhân.</p>
<h3>Đại học Quốc gia Dương Minh Giao Thông – NYCU (Tân Trúc &amp; Đài Bắc)</h3>
<p>Hình thành từ sáp nhập hai trường mạnh về công nghệ thông tin – viễn thông và y sinh. Rất được yêu thích với sinh viên ngành bán dẫn, CNTT.</p>
<h3>Đại học Quốc gia Thành Công – NCKU (Đài Nam)</h3>
[[fig:ncku-campus|Khuôn viên Đại học Thành Công với cây cổ thụ lớn|Khuôn viên NCKU tại Đài Nam – thành phố cổ có chi phí sinh hoạt dễ chịu hơn Đài Bắc.]]
<p>Thế mạnh kỹ thuật, kiến trúc, y khoa; liên kết chặt với các khu công nghiệp miền Nam. Chi phí sống tại Đài Nam thấp hơn Đài Bắc đáng kể.</p>

<h2 id="khoa-hoc-cong-nghe">Nhóm đại học khoa học – công nghệ</h2>
<ul>
<li><strong>NTUST – ĐH Khoa học Kỹ thuật Quốc gia Đài Loan</strong> (Đài Bắc): nhiều chương trình tiếng Anh, mạnh kỹ thuật và quản trị.</li>
<li><strong>NKUST – ĐH Khoa học Kỹ thuật Quốc gia Cao Hùng</strong>: quy mô lớn, thực hành, hàng hải, cơ khí.</li>
<li><strong>NTUT – ĐH Khoa học Kỹ thuật Quốc gia Đài Bắc</strong>: thế mạnh kỹ thuật ứng dụng, thiết kế.</li>
</ul>

<h2 id="xa-hoi-su-pham">Khối xã hội, ngôn ngữ, sư phạm</h2>
<ul>
<li><strong>NCCU – ĐH Chính trị Quốc gia</strong> (Đài Bắc): kinh doanh, truyền thông, ngoại giao.</li>
<li><strong>NTNU – ĐH Sư phạm Quốc gia Đài Loan</strong> (Đài Bắc): nổi tiếng với Trung tâm Hoa ngữ (MTC) lâu đời.</li>
</ul>

<h2 id="tu-thuc">Các trường tư thục nổi bật</h2>
[[fig:taichung|Khung cảnh đô thị Đài Trung nhìn về phía đông bắc|Đài Trung – nơi có nhiều trường tư thục mạnh như Feng Chia, Tunghai, cùng khí hậu dễ chịu và chi phí hợp lý.]]
<ul>
<li><strong>Feng Chia (Phùng Giáp, Đài Trung)</strong>: kỹ thuật, kinh doanh, có chợ đêm Phùng Giáp sầm uất.</li>
<li><strong>Tunghai (Đông Hải, Đài Trung)</strong>: khuôn viên đẹp, nhiều chương trình quốc tế.</li>
<li><strong>Chung Yuan (Trung Nguyên, Đào Viên)</strong> và <strong>Yuan Ze (Nguyên Trí, Đào Viên)</strong>: kỹ thuật, quản trị, gần sân bay.</li>
<li><strong>Fu Jen (Phụ Nhân)</strong>, <strong>Tamkang (Đạm Giang)</strong> tại Tân Bắc: đa ngành, nhiều sinh viên quốc tế.</li>
<li><strong>Kaohsiung Medical University</strong>, <strong>China Medical University</strong>: thế mạnh y – dược.</li>
</ul>

<h2 id="cach-chon">Gợi ý chọn trường</h2>
<ol>
<li>Xác định ngành học trước, sau đó lọc các trường mạnh ngành đó.</li>
<li>So sánh ngôn ngữ giảng dạy (Trung/Anh) với năng lực hiện tại.</li>
<li>Cân đối học phí, học bổng và chi phí sống theo thành phố.</li>
<li>Tham khảo cơ hội thực tập, việc làm sau tốt nghiệp của ngành.</li>
</ol>
<p>Bạn có thể lọc nhanh theo thành phố và loại hình trong trang <a href="../truong-dai-hoc.html">danh sách trường đại học Đài Loan</a>.</p>

[[cta]]
""",
"faq": [
  ("Trường đại học nào tốt nhất Đài Loan?", "Đại học Quốc gia Đài Loan (NTU) thường được xem là trường hàng đầu; NTHU, NYCU và NCKU cũng thuộc nhóm mạnh nhất, đặc biệt về kỹ thuật và công nghệ."),
  ("Du học Đài Loan nên chọn trường công hay tư?", "Học phí công lập và tư thục cho sinh viên quốc tế chênh lệch không nhiều. Trường công lập cạnh tranh cao hơn; nhiều trường tư có học bổng hấp dẫn. Nên chọn theo ngành, năng lực và ngân sách."),
],
},
{
"slug": "cuoc-song-du-hoc-sinh-dai-loan",
"title": "Cuộc sống du học sinh tại Đài Loan: làm thêm, ăn ở và khám phá",
"seo_title": "Cuộc sống du học sinh Đài Loan: làm thêm, nhà ở, văn hóa, du lịch",
"description": "Trải nghiệm thực tế của du học sinh Việt Nam tại Đài Loan: quy định làm thêm 20 giờ/tuần, lương theo giờ, nhà ở, ăn uống, văn hóa và những địa điểm nên khám phá.",
"category": "Cuộc sống",
"cat": "cuoc-song",
"date": "2026-12-01",
"image": "lantern",
"image_alt": "Hàng trăm chiếc đèn trời bay lên tại lễ hội đèn trời Bình Khê",
"takeaways": [
  "Du học sinh có giấy phép lao động được làm thêm tối đa 20 giờ/tuần trong kỳ học, không giới hạn trong kỳ nghỉ đông và hè.",
  "Lương tối thiểu theo giờ năm 2026 tại Đài Loan là 196 NT$.",
  "Cộng đồng người Việt tại Đài Loan rất lớn, dễ tìm đồ ăn và hỗ trợ.",
  "Giao thông công cộng tiện lợi, an ninh tốt, rất phù hợp với sinh viên.",
],
"body": """
<p class="lead">Đài Loan thường được du học sinh mô tả là “dễ sống”: an toàn, thân thiện, giao thông tiện lợi, đồ ăn ngon và rẻ, khí hậu gần giống Việt Nam. Bài viết này giúp bạn hình dung một ngày của du học sinh và những điều cần biết.</p>

<h2 id="lam-them">Làm thêm: quy định cần nắm</h2>
<ul>
<li>Du học sinh cần <strong>giấy phép làm việc</strong> (work permit) trước khi đi làm thêm; trường và cơ quan lao động sẽ hướng dẫn thủ tục.</li>
<li>Trong kỳ học: tối đa <strong>20 giờ/tuần</strong>. Kỳ nghỉ đông và hè: không giới hạn số giờ.</li>
<li>Lương tối thiểu theo giờ năm 2026: <strong>196 NT$</strong>. Công việc phổ biến: phục vụ nhà hàng, cửa hàng tiện lợi, gia sư tiếng Việt/tiếng Anh, trợ lý phòng thí nghiệm.</li>
<li>Sinh viên hệ ngôn ngữ có điều kiện riêng về thời gian học trước khi được xin phép làm thêm – hãy kiểm tra quy định mới nhất.</li>
</ul>
<div class="callout callout--red"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p>Làm thêm không phép hoặc vượt giờ có thể bị phạt, thu hồi giấy phép, thậm chí ảnh hưởng đến visa. Đừng để việc làm thêm ảnh hưởng điểm số – nhiều học bổng bị cắt vì GPA giảm.</p></div>

<h2 id="am-thuc">Ăn uống và chợ đêm</h2>
[[fig:night-market|Con phố trong chợ đêm Sĩ Lâm với các gian hàng ăn uống|Chợ đêm Sĩ Lâm – địa chỉ quen thuộc của sinh viên Đài Bắc mỗi tối.]]
<p>Văn hóa ăn ngoài phát triển giúp sinh viên tiết kiệm thời gian. Bạn sẽ nhanh chóng quen với cơm hộp, mì bò, trà sữa trân châu và chuỗi cửa hàng tiện lợi 24/7. Tại các thành phố lớn đều có quán Việt và cửa hàng thực phẩm Việt Nam.</p>

<h2 id="di-lai">Đi lại</h2>
<p>Đài Bắc và Cao Hùng có hệ thống MRT hiện đại; giữa các thành phố có tàu cao tốc (HSR) và tàu hỏa (TRA). Xe đạp công cộng YouBike phủ khắp nhiều thành phố – phương tiện “quốc dân” của sinh viên.</p>

<h2 id="kham-pha">Khám phá Đài Loan cuối tuần</h2>
<div class="mosaic">
[[mosaic:jiufen|Làng cổ Cửu Phần trên sườn núi nhìn ra biển|Cửu Phần (Jiufen)]]
[[mosaic:sun-moon-lake|Cáp treo và bến tàu bên hồ Nhật Nguyệt|Hồ Nhật Nguyệt]]
[[mosaic:alishan|Đầu máy hơi nước cổ của tuyến đường sắt rừng A Lý Sơn|A Lý Sơn]]
[[mosaic:kaohsiung|Sông Ái Hà lung linh ánh đèn về đêm ở Cao Hùng|Sông Ái Hà, Cao Hùng]]
[[mosaic:lantern|Đèn trời bay lên tại lễ hội Bình Khê|Lễ hội đèn trời Bình Khê]]
[[mosaic:night-market|Chợ đêm Sĩ Lâm nhộn nhịp về đêm|Chợ đêm Sĩ Lâm]]
[[mosaic:taipei-101|Pháo hoa giao thừa trên tòa tháp Taipei 101|Giao thừa Taipei 101]]
</div>
<p>Kỳ nghỉ là dịp tuyệt vời để khám phá: phố cổ Cửu Phần, thả đèn trời ở Bình Khê, ngắm bình minh trên A Lý Sơn, đạp xe quanh hồ Nhật Nguyệt hay dạo sông Ái Hà ở Cao Hùng. Sinh viên có thể dùng thẻ giảm giá cho nhiều điểm tham quan.</p>

<h2 id="hoa-nhap">Hòa nhập và an toàn</h2>
<ul>
<li>Tham gia câu lạc bộ, hội sinh viên Việt Nam tại trường.</li>
<li>Lưu số khẩn cấp: cảnh sát 110, cứu thương/cứu hỏa 119.</li>
<li>Tìm hiểu về động đất, bão và cách phòng tránh – trường sẽ hướng dẫn trong tuần định hướng.</li>
<li>Giữ liên lạc với gia đình, chủ động chăm sóc sức khỏe tinh thần.</li>
</ul>

[[cta]]
""",
"faq": [
  ("Du học sinh Đài Loan được làm thêm bao nhiêu giờ?", "Khi có giấy phép lao động, du học sinh được làm tối đa 20 giờ/tuần trong kỳ học và không giới hạn số giờ trong kỳ nghỉ đông, hè."),
  ("Lương làm thêm ở Đài Loan bao nhiêu?", "Lương tối thiểu theo giờ năm 2026 là 196 NT$. Mức thực tế tùy công việc và khu vực."),
],
},
{
"slug": "tieng-trung-tocfl-du-hoc-dai-loan",
"title": "TOCFL là gì? Lộ trình học tiếng Trung để du học Đài Loan",
"seo_title": "TOCFL là gì? Cấp độ, lệ phí, nơi thi & lộ trình tiếng Trung du học Đài Loan",
"description": "Giải thích kỳ thi năng lực Hoa ngữ TOCFL: các cấp độ, yêu cầu của từng hệ du học, nơi thi tại Việt Nam và lộ trình học tiếng Trung phồn thể từ con số 0.",
"category": "Tiếng Trung",
"cat": "tieng-trung",
"date": "2026-11-15",
"image": "jiufen",
"image_alt": "Làng cổ Cửu Phần nằm trên sườn núi mờ sương",
"takeaways": [
  "TOCFL là kỳ thi năng lực Hoa ngữ chính thức của Đài Loan, gồm các băng A (sơ cấp), B (trung cấp), C (cao cấp).",
  "Chương trình đại học dạy bằng tiếng Trung thường yêu cầu TOCFL từ cấp 3 (B1) trở lên.",
  "Đài Loan dùng chữ phồn thể và chú âm (bopomofo), nhưng nhiều nơi chấp nhận pinyin.",
  "Học từ con số 0 lên B1 thường mất khoảng 9–15 tháng học nghiêm túc.",
],
"body": """
<p class="lead">Tiếng Trung là chìa khóa mở rộng lựa chọn ngành học, học bổng và việc làm tại Đài Loan. Hiểu đúng về TOCFL giúp bạn lên kế hoạch học tiếng hiệu quả ngay từ Việt Nam.</p>

<h2 id="tocfl-la-gi">TOCFL là gì?</h2>
<p><strong>TOCFL (Test of Chinese as a Foreign Language)</strong> là kỳ thi năng lực Hoa ngữ do Ủy ban Công tác Thúc đẩy Kỳ thi Năng lực Hoa ngữ Quốc gia (SC-TOP) của Đài Loan tổ chức. Chứng chỉ dùng cho xin nhập học, học bổng và một số vị trí việc làm.</p>

<h2 id="cap-do">Các cấp độ TOCFL</h2>
<table>
<thead><tr><th>Băng</th><th>Cấp</th><th>Tương đương CEFR</th><th>Thường dùng cho</th></tr></thead>
<tbody>
<tr><td>Băng A</td><td>Cấp 1 – Cấp 2</td><td>A1 – A2</td><td>Hệ ngôn ngữ, giao tiếp cơ bản</td></tr>
<tr><td>Băng B</td><td>Cấp 3 – Cấp 4</td><td>B1 – B2</td><td>Đại học, thạc sĩ dạy bằng tiếng Trung</td></tr>
<tr><td>Băng C</td><td>Cấp 5 – Cấp 6</td><td>C1 – C2</td><td>Ngành ngôn ngữ, biên phiên dịch, việc làm chuyên sâu</td></tr>
</tbody>
</table>

<h2 id="thi-o-dau">Thi TOCFL ở đâu tại Việt Nam?</h2>
[[fig:taipei-city|Đài Bắc nhìn từ trên cao với tòa tháp Taipei 101|Nắm vững tiếng Trung giúp bạn tự tin hơn ngay từ những ngày đầu ở Đài Bắc.]]
<p>TOCFL được tổ chức định kỳ tại Hà Nội, TP.HCM và một số thành phố khác thông qua các đơn vị phối hợp như Trung tâm Giáo dục Đài Loan (TEC) đặt tại các đại học lớn. Lịch thi, lệ phí và hình thức (giấy/máy tính) được công bố trên trang của SC-TOP và các điểm thi.</p>

<h2 id="lo-trinh">Lộ trình học từ con số 0</h2>
<ol>
<li><strong>Tháng 1–3:</strong> phát âm, chú âm hoặc pinyin, 500 từ vựng đầu tiên, chữ phồn thể cơ bản.</li>
<li><strong>Tháng 4–6:</strong> ngữ pháp sơ cấp, giao tiếp hằng ngày – mục tiêu TOCFL cấp 2 (A2).</li>
<li><strong>Tháng 7–12:</strong> đọc hiểu, nghe tin ngắn, viết đoạn văn – mục tiêu TOCFL cấp 3 (B1).</li>
<li><strong>Sau 12 tháng:</strong> luyện đề, học từ vựng chuyên ngành – mục tiêu cấp 4 nếu xin trường top.</li>
</ol>
<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Mẹo:</strong> Người Việt có lợi thế lớn với từ Hán Việt – rất nhiều từ tiếng Trung có âm gần giống. Hãy tận dụng để học từ vựng nhanh hơn.</p></div>

<h2 id="hoc-tai-dai-loan">Học tiếng ngay tại Đài Loan</h2>
<p>Nếu có điều kiện, học 6–12 tháng tại trung tâm Hoa ngữ ở Đài Loan là cách tiến bộ nhanh nhất. Bạn có thể xin <a href="hoc-bong-du-hoc-dai-loan.html">học bổng Hoa ngữ HES</a> và xem chi phí ở bài <a href="chi-phi-du-hoc-dai-loan.html">chi phí du học Đài Loan</a>.</p>

[[cta]]
""",
"faq": [
  ("Du học Đài Loan cần TOCFL cấp mấy?", "Chương trình đại học, thạc sĩ dạy bằng tiếng Trung thường yêu cầu TOCFL từ cấp 3 (B1) trở lên; một số ngành và trường top yêu cầu cấp 4. Chương trình tiếng Anh không bắt buộc TOCFL."),
  ("Học tiếng Trung bao lâu để thi TOCFL B1?", "Với người bắt đầu từ con số 0 và học nghiêm túc, thường mất khoảng 9–15 tháng."),
],
},
# ---------------------------------------------------------------------------
# Bài 9 – Danh sách toàn bộ trường đại học & viện nghiên cứu (12/2026).
# Bảng dữ liệu sinh tự động từ tools/institutions.py qua thẻ [[unilist]] và [[institutes]].
{
"slug": "danh-sach-truong-dai-hoc-vien-nghien-cuu-dai-loan",
"title": "Danh sách đầy đủ 144 trường đại học và các viện nghiên cứu ở Đài Loan",
"seo_title": "Danh sách 144 trường đại học & viện nghiên cứu Đài Loan (cập nhật 2026)",
"description": "Toàn bộ 144 trường đại học, học viện đang hoạt động ở Đài Loan (54 công lập, 90 tư thục) và 35 viện nghiên cứu lớn như Academia Sinica, ITRI, NIAR. Có bảng lọc theo vùng, loại hình và website chính thức.",
"category": "Trường học",
"cat": "truong",
"date": "2026-12-19",
"image": "nycu-aerial",
"image_alt": "Khuôn viên Đại học Dương Minh Giao Thông và Đại học Thanh Hoa nhìn từ trên cao, Tân Trúc",
"takeaways": [
  "Năm học 2026–27, Đài Loan có 144 trường cấp bằng đại học đang hoạt động: 54 công lập, 90 tư thục (chưa tính 14 trường cao đẳng chuyên khoa).",
  "Có hai hệ song song: đại học phổ thông (nghiên cứu, học thuật) và đại học khoa học kỹ thuật (thực hành, gắn với doanh nghiệp).",
  "Hơn một nửa số trường nằm ở miền Bắc (Đài Bắc, Tân Bắc, Đào Viên, Tân Trúc); miền Trung và miền Nam có chi phí sống dễ chịu hơn.",
  "Academia Sinica, NIAR, ITRI, NHRI… là các viện nghiên cứu lớn; sinh viên quốc tế có thể học tiến sĩ qua chương trình TIGP hoặc nghiên cứu cùng giáo sư hướng dẫn.",
  "Từ 2014 đến nay hơn 15 trường đã đóng cửa – hãy luôn kiểm tra tên trường trong danh sách chính thức trước khi nộp hồ sơ.",
],
"body": """
<p class="lead">“Đài Loan có bao nhiêu trường đại học, trường nào ở đâu, trường nào còn tuyển sinh?” là câu hỏi chúng tôi nhận được nhiều nhất. Bài viết này tổng hợp <strong>toàn bộ 144 trường</strong> đang hoạt động trong năm học 2026–27 và <strong>35 viện, trung tâm nghiên cứu</strong> tiêu biểu, kèm bảng tra cứu có bộ lọc và đường dẫn tới website chính thức của từng nơi.</p>

<h2 id="tong-quan">Tổng quan hệ thống đại học Đài Loan</h2>
<p>Theo danh bạ trường của Bộ Giáo dục Đài Loan, cộng thêm các trường quân sự – cảnh sát, đại học mở và học viện tôn giáo (vốn được quản lý riêng), hiện có <strong>144 cơ sở cấp bằng đại học</strong>. Con số này chưa gồm 14 trường cao đẳng chuyên khoa (專科學校), chủ yếu đào tạo điều dưỡng và y tế.</p>
<table>
<thead><tr><th>Loại hình</th><th>Số trường</th><th>Đặc điểm</th></tr></thead>
<tbody>
<tr><td>Đại học (大學)</td><td>64</td><td>Đào tạo đa ngành, mạnh về nghiên cứu, có đủ cử nhân – thạc sĩ – tiến sĩ</td></tr>
<tr><td>Đại học Khoa học Kỹ thuật (科技大學)</td><td>57</td><td>Hệ kỹ thuật – nghề: thực hành, thực tập doanh nghiệp, nhiều chương trình hợp tác</td></tr>
<tr><td>Học viện, Học viện Kỹ thuật (學院)</td><td>6</td><td>Quy mô nhỏ, tập trung vài lĩnh vực</td></tr>
<tr><td>Quân sự / Cảnh sát</td><td>7</td><td>Đào tạo sĩ quan, cảnh sát – hầu như không dành cho du học sinh</td></tr>
<tr><td>Đại học Mở</td><td>2</td><td>Học từ xa, chủ yếu cho người đi làm tại Đài Loan</td></tr>
<tr><td>Học viện tôn giáo</td><td>8</td><td>Thần học, Phật học và các tôn giáo khác</td></tr>
</tbody>
</table>
<p>Điểm cần nhớ: <strong>54 trường công lập</strong> (quốc lập hoặc do thành phố quản lý) và <strong>90 trường tư thục</strong>. Với sinh viên quốc tế, học phí hai khối chênh lệch không nhiều; khác biệt nằm ở mức độ cạnh tranh, ngành mạnh và học bổng.</p>

<h2 id="nhom-truong">Các nhóm trường và những cái tên tiêu biểu</h2>
<h3>Đại học nghiên cứu hàng đầu</h3>
<p>Nhóm được nhắc tới nhiều nhất gồm <strong>Đại học Quốc gia Đài Loan (NTU)</strong>, <strong>Thanh Hoa (NTHU)</strong>, <strong>Dương Minh Giao Thông (NYCU)</strong>, <strong>Thành Công (NCKU)</strong>, cùng <strong>Trung Ương (NCU)</strong>, <strong>Trung Hưng (NCHU)</strong>, <strong>Trung Sơn (NSYSU)</strong>, <strong>Chính trị (NCCU)</strong> và <strong>Trung Chính (CCU)</strong>. Đây là nơi có nhiều phòng thí nghiệm, học bổng nghiên cứu và chương trình dạy bằng tiếng Anh nhất. Xem phân tích chi tiết ở bài <a href="top-truong-dai-hoc-dai-loan.html">top trường đại học Đài Loan</a>.</p>
[[fig:ntnu-campus|Các tòa nhà cổ trong khuôn viên chính Đại học Sư phạm Quốc gia Đài Loan|Đại học Sư phạm Quốc gia Đài Loan (NTNU) ở Đài Bắc – nơi có Trung tâm Hoa ngữ MTC nổi tiếng.]]
<h3>Đại học Khoa học Kỹ thuật (hệ kỹ thuật – nghề)</h3>
<p>Đài Loan có một hệ đại học riêng thiên về thực hành: <strong>ĐH KHKT Quốc gia Đài Loan (NTUST/Taiwan Tech)</strong>, <strong>ĐH Công nghệ Quốc gia Đài Bắc (Taipei Tech)</strong>, <strong>ĐH KHKT Quốc gia Cao Hùng (NKUST)</strong>, <strong>Vân Lâm (YunTech)</strong>, <strong>Bình Đông (NPUST)</strong>, cùng nhiều trường tư như <strong>Triều Dương</strong>, <strong>Nam Đài</strong>, <strong>Minh Chí</strong>. Thế mạnh là thực tập tại doanh nghiệp, các lớp chuyên ban quốc tế và chương trình hợp tác nhà trường – doanh nghiệp. Lưu ý: trong nhóm này có cả những trường không mang chữ “科技” trong tên, như ĐH Điều dưỡng và Khoa học Sức khỏe Đài Bắc, ĐH Thương mại Đài Bắc hay ĐH Ngoại ngữ Văn Tảo.</p>
<h3>Sư phạm, y dược, nghệ thuật và thể thao</h3>
<ul>
<li><strong>Sư phạm – giáo dục:</strong> NTNU, ĐH Sư phạm Cao Hùng, ĐH Sư phạm Chương Hóa, ĐH Giáo dục Đài Bắc, ĐH Giáo dục Đài Trung, ĐH Thành phố Đài Bắc.</li>
<li><strong>Y dược:</strong> ĐH Y Đài Bắc (TMU), ĐH Y Cao Hùng (KMU), ĐH Y dược Trung Quốc (CMU – ở Đài Trung), ĐH Y Trung Sơn, ĐH Trường Canh, ĐH Y Mã Giai, ĐH Từ Tế, cùng khoa y của NYCU và NCKU. Chỉ tiêu ngành y cho sinh viên quốc tế rất ít và cạnh tranh cao.</li>
<li><strong>Nghệ thuật:</strong> ĐH Nghệ thuật Quốc gia Đài Bắc (TNUA), ĐH Nghệ thuật Quốc gia Đài Loan, ĐH Nghệ thuật Quốc gia Đài Nam, Học viện Hí khúc Quốc gia.</li>
<li><strong>Thể thao:</strong> ĐH Thể dục Quốc gia (Đào Viên) và ĐH Thể dục Thể thao Quốc gia Đài Loan (Đài Trung).</li>
</ul>
<h3>Trường tư thục được sinh viên quốc tế chọn nhiều</h3>
<p><strong>Đông Hải</strong>, <strong>Phụ Nhân</strong>, <strong>Phùng Giáp</strong>, <strong>Trung Nguyên</strong>, <strong>Nguyên Trí</strong>, <strong>Đạm Giang</strong>, <strong>Đông Ngô</strong>, <strong>Minh Truyền</strong>, <strong>Á Châu</strong>, <strong>Nghĩa Thủ</strong>… Nhiều trường có học bổng miễn giảm 25–100% học phí và ký túc xá ưu tiên cho sinh viên quốc tế.</p>
[[fig:tunghai-chapel|Giáo đường Luce mái cong trên bãi cỏ Đại học Đông Hải|Giáo đường Luce – biểu tượng kiến trúc của Đại học Đông Hải (Tunghai), Đài Trung.]]
<h3>Đại học Mở, quân sự – cảnh sát và tôn giáo</h3>
<p>Ba nhóm này có trong danh sách để bạn tra cứu đầy đủ, nhưng thường <strong>không phải lựa chọn của du học sinh</strong>: trường quân sự và cảnh sát đào tạo cho lực lượng của Đài Loan; đại học mở phục vụ người đi làm học từ xa; học viện tôn giáo đào tạo chuyên sâu về thần học, Phật học.</p>

<h2 id="theo-vung">Phân bố theo vùng – chọn nơi sống phù hợp</h2>
<ul>
<li><strong>Miền Bắc (73 trường):</strong> Đài Bắc, Tân Bắc, Cơ Long, Đào Viên, Tân Trúc, Nghi Lan. Nhiều trường top và cơ hội việc làm, nhưng chi phí cao nhất. Tân Trúc gắn với khu khoa học công nghệ và ngành bán dẫn.</li>
<li><strong>Miền Trung (29 trường):</strong> Đài Trung là trung tâm, cùng Miêu Lật, Chương Hóa, Nam Đầu, Vân Lâm. Chi phí vừa phải, khí hậu dễ chịu.</li>
<li><strong>Miền Nam (37 trường):</strong> Đài Nam, Cao Hùng, Gia Nghĩa, Bình Đông. Sinh hoạt rẻ hơn Đài Bắc rõ rệt, nhiều khu công nghiệp lớn.</li>
<li><strong>Miền Đông và hải đảo (5 trường):</strong> ĐH Đông Hoa và ĐH Từ Tế (Hoa Liên), ĐH Đài Đông, ĐH Kim Môn, ĐH KHKT Bành Hồ. Thiên nhiên đẹp, yên tĩnh, ít sinh viên Việt.</li>
</ul>
[[fig:fju-campus|Khu vực quanh Đại học Phụ Nhân ở Tân Trang, Tân Bắc nhìn từ trên cao|Khu vực quanh Đại học Phụ Nhân (Tân Trang, Tân Bắc) – nhiều trường lớn nằm ở vùng ven Đài Bắc với chi phí thuê nhà dễ chịu hơn trung tâm.]]
<p>Muốn biết sống ở từng nơi tốn bao nhiêu, hãy dùng <a href="../tinh-chi-phi.html">công cụ tính chi phí</a> và đọc bài <a href="cuoc-song-du-hoc-sinh-dai-loan.html">cuộc sống du học sinh tại Đài Loan</a>.</p>

<h2 id="danh-sach-day-du">Danh sách đầy đủ 144 trường đại học</h2>
<p>Bấm các nút để lọc theo công lập/tư thục hoặc theo vùng; ô tìm kiếm nhận cả tên tiếng Anh, tên tiếng Trung và tên thành phố. Tên trường được giữ nguyên tên chính thức để bạn tra cứu chính xác.</p>
[[unilist]]
<p>Cần thông tin chi tiết hơn về các trường nổi bật? Xem trang <a href="../truong-dai-hoc.html">trường đại học</a> với mô tả ngành mạnh và hình ảnh.</p>

<h2 id="truong-dong-cua">Trường đã đóng cửa hoặc sáp nhập – cần cảnh giác</h2>
<p>Do số học sinh giảm, từ 2014 đến nay hơn 15 trường đại học, học viện ở Đài Loan đã đóng cửa, ví dụ: Nam Vinh (2019), Trung Châu và Thủ Phủ (2023), Minh Đạo, Hoàn Cầu, Thiết kế Đông Phương (2024), Học viện Kỹ thuật Đại Hán (2025). Một số trường khác đã sáp nhập:</p>
<ul>
<li>2014: ĐH Giáo dục Bình Đông + Học viện Thương mại Bình Đông → <strong>ĐH Quốc gia Bình Đông</strong>.</li>
<li>2016: ĐH Giáo dục Tân Trúc sáp nhập vào <strong>ĐH Thanh Hoa</strong>.</li>
<li>2018: ba trường ĐH KHKT ở Cao Hùng → <strong>ĐH KHKT Quốc gia Cao Hùng (NKUST)</strong>.</li>
<li>2021: ĐH Dương Minh + ĐH Giao Thông → <strong>ĐH Dương Minh Giao Thông (NYCU)</strong>.</li>
<li>2024: ĐH KHKT Từ Tế sáp nhập vào <strong>ĐH Từ Tế</strong>.</li>
</ul>
<div class="callout callout--warn"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Lưu ý:</strong> nếu được giới thiệu một trường “nhận hết hồ sơ, không cần tiếng, học phí rất rẻ”, hãy tra tên trường trong bảng trên và trên trang của Bộ Giáo dục Đài Loan. Các trường đang ngừng tuyển sinh được đánh dấu ⚠ trong bảng. Đọc thêm <a href="cach-chon-cong-ty-tu-van-du-hoc-dai-loan.html">cách chọn công ty tư vấn du học Đài Loan</a>.</p></div>

<h2 id="vien-nghien-cuu">Các viện nghiên cứu lớn ở Đài Loan</h2>
<p>Ngoài các trường đại học, Đài Loan có một mạng lưới viện nghiên cứu mạnh. Viện nghiên cứu không tự cấp bằng (trừ chương trình liên kết), nhưng là nơi sinh viên cao học và nghiên cứu sinh có thể làm luận văn, thực tập hoặc làm trợ lý nghiên cứu.</p>
<h3>Academia Sinica (Viện Hàn lâm Trung ương)</h3>
[[fig:academia-sinica|Toàn cảnh khu viện của Academia Sinica ở quận Nam Cảng, Đài Bắc|Khu viện Academia Sinica tại Nam Cảng, Đài Bắc – cơ quan nghiên cứu học thuật cao nhất Đài Loan.]]
<p>Thành lập năm 1928, trụ sở tại quận Nam Cảng (Đài Bắc), trực thuộc Phủ Tổng thống. Viện có ba khối: <strong>Toán – Khoa học tự nhiên</strong> (11 viện/trung tâm), <strong>Khoa học sự sống</strong> (8) và <strong>Nhân văn – Xã hội</strong> (12), cùng một số trung tâm liên ngành – tổng cộng khoảng 35 đơn vị.</p>
<p><strong>Chương trình TIGP (Taiwan International Graduate Program)</strong> là cửa ngõ chính cho sinh viên quốc tế: chương trình tiến sĩ mở từ năm 2002, hiện có 14 ngành (13 ngành dạy hoàn toàn bằng tiếng Anh). Nghiên cứu sinh làm việc tại phòng thí nghiệm của Academia Sinica, còn bằng tiến sĩ do trường đối tác cấp (như NTU, NTHU, NYCU, NCKU, NCU, NCHU, NTNU, NCCU, Đông Hải…). Năm 2023 chương trình có 577 nghiên cứu sinh đến từ 48 quốc gia. Trang học bổng của TIGP hiện ghi mức <strong>40.000 Đài tệ/tháng</strong> cho năm đầu (các văn bản cũ ghi mức khác) – hãy xác nhận lại với văn phòng TIGP khi nộp hồ sơ.</p>
<h3>NIAR – Viện Nghiên cứu Ứng dụng Quốc gia</h3>
<p>Trước đây có tên tiếng Anh là NARLabs, từ tháng 3/2025 đổi thành <strong>National Institutes of Applied Research (NIAR)</strong>. NIAR có 8 trung tâm, trong đó nổi bật là <strong>Trung tâm Nghiên cứu Bán dẫn (TSRI)</strong> và <strong>Trung tâm Tính toán Hiệu năng cao (NCHC)</strong> ở Tân Trúc, cùng Trung tâm Robot Thông minh mới khai trương ở Đài Nam năm 2026.</p>
<h3>Trung tâm Bức xạ Synchrotron Quốc gia (NSRRC)</h3>
[[fig:synchrotron|Tòa nhà hình vòng tròn của nguồn sáng synchrotron Taiwan Photon Source nhìn từ trên cao|Nguồn sáng Taiwan Photon Source (TPS) của NSRRC tại Tân Trúc – thiết bị khoa học quy mô lớn phục vụ nhà nghiên cứu nhiều ngành.]]
<p>Đặt tại Tân Trúc, vận hành hai nguồn sáng synchrotron: TLS (từ năm 1993) và TPS (từ cuối năm 2014). Các nhóm nghiên cứu vật liệu, hóa học, sinh học cấu trúc ở nhiều trường đại học đều dùng thiết bị tại đây.</p>
<h3>Viện Nghiên cứu Y tế Quốc gia (NHRI)</h3>
<p>Đặt tại Trúc Nam (Miêu Lật), nghiên cứu y sinh và y tế công cộng, có chương trình sau đại học liên kết với NTHU, NCU, ĐH Y dược Trung Quốc và ĐH Liên Hợp.</p>
<h3>ITRI và các viện nghiên cứu công nghiệp</h3>
<p><strong>Viện Nghiên cứu Công nghệ Công nghiệp (ITRI)</strong>, thành lập năm 1973 tại Tân Trúc, là nơi khởi nguồn của TSMC và UMC. Cùng với III (công nghệ thông tin), MIRDC (kim loại), ARTC (ô tô), DCB (dược sinh học), FIRDI (thực phẩm)… đây là những viện gắn chặt với doanh nghiệp và thường nhận sinh viên thực tập.</p>
<h3>Các viện khác</h3>
<p>Cơ quan Vũ trụ Đài Loan (TASA), Trung tâm Phòng chống Thiên tai (NCDR), Viện Năng lượng Nguyên tử Quốc gia (NARI, tên mới từ 2023), các viện nghiên cứu nông nghiệp, lâm nghiệp, thủy sản thuộc Bộ Nông nghiệp, và hai viện chính sách kinh tế CIER, TIER. Riêng Viện Khoa học Trung Sơn (NCSIST) là viện quốc phòng, thường chỉ tuyển công dân Đài Loan.</p>
[[institutes]]

<h2 id="co-hoi">Sinh viên Việt Nam có thể làm gì ở viện nghiên cứu?</h2>
<ol>
<li><strong>Học tiến sĩ qua TIGP</strong> – nộp hồ sơ từ khoảng tháng 11 cho kỳ nhập học năm sau.</li>
<li><strong>Làm luận văn thạc sĩ, tiến sĩ tại viện</strong> khi giáo sư hướng dẫn ở trường có hợp tác với viện – rất phổ biến ở NHRI, NSRRC, TSRI.</li>
<li><strong>Trợ lý nghiên cứu</strong> sau khi tốt nghiệp – vị trí có lương, giúp tích lũy kinh nghiệm trước khi học tiếp hoặc đi làm.</li>
<li><strong>Thực tập tại viện công nghiệp</strong> như ITRI, III – phù hợp sinh viên kỹ thuật, CNTT muốn làm việc tại Đài Loan.</li>
</ol>

<h2 id="cach-chon">Cách dùng danh sách này để chọn trường</h2>
<ol>
<li>Xác định ngành và bậc học, rồi lọc vùng phù hợp với ngân sách.</li>
<li>Vào website chính thức của trường (cột cuối bảng), tìm mục <em>International Admission</em> hoặc 境外生招生.</li>
<li>Kiểm tra chương trình dạy bằng tiếng Trung hay tiếng Anh và yêu cầu TOCFL/IELTS – xem bài <a href="tieng-trung-tocfl-du-hoc-dai-loan.html">TOCFL cho du học Đài Loan</a>.</li>
<li>So sánh học bổng – xem bài <a href="hoc-bong-du-hoc-dai-loan.html">học bổng du học Đài Loan</a>.</li>
<li>Bỏ qua các trường có dấu ⚠ hoặc không có trong danh sách chính thức.</li>
</ol>

[[cta]]

<p class="source-note"><small>Nguồn dữ liệu: danh bạ trường của Bộ Giáo dục Đài Loan (data.gov.tw, năm học 2026–27), website chính thức của Academia Sinica, TIGP, NIAR và các viện. Số liệu được biên tập lại; vui lòng kiểm tra thông tin tuyển sinh mới nhất trên website của từng trường.</small></p>
""",
"faq": [
  ("Đài Loan có bao nhiêu trường đại học?", "Năm học 2026–27 có 144 cơ sở cấp bằng đại học đang hoạt động (54 công lập, 90 tư thục), gồm đại học, đại học khoa học kỹ thuật, học viện, trường quân sự – cảnh sát, đại học mở và học viện tôn giáo. Ngoài ra còn 14 trường cao đẳng chuyên khoa."),
  ("Trường đại học tốt nhất Đài Loan là trường nào?", "Đại học Quốc gia Đài Loan (NTU) thường đứng đầu; nhóm mạnh tiếp theo gồm NTHU, NYCU, NCKU. Tuy nhiên nên chọn theo ngành, vì nhiều trường khác rất mạnh ở lĩnh vực riêng."),
  ("Bằng của trường Đài Loan có được công nhận ở Việt Nam không?", "Bằng do trường được Bộ Giáo dục Đài Loan cấp phép cấp có thể làm thủ tục công nhận văn bằng tại Bộ GD&ĐT Việt Nam. Vì vậy hãy chọn trường có trong danh sách chính thức và đang hoạt động bình thường."),
  ("Sinh viên quốc tế có học tiến sĩ tại Academia Sinica được không?", "Có, thông qua chương trình TIGP. Nghiên cứu sinh làm việc ở phòng thí nghiệm của Academia Sinica và nhận bằng tiến sĩ từ trường đại học đối tác."),
  ("Làm sao biết trường còn tuyển sinh hay đã đóng cửa?", "Tra tên trường trong danh sách của Bộ Giáo dục Đài Loan hoặc bảng trong bài này (trường đang ngừng tuyển sinh được đánh dấu ⚠), và đọc thông báo tuyển sinh trên website chính thức của trường."),
],
},
# ---------------------------------------------------------------------------
# Bài 10 – Lộ trình kỳ tháng 9/2027 (12/2026). Nguồn: thông báo học bổng 2026 của TECO TP.HCM
# (https://www.roc-taiwan.org/vnsgn/cat/90.html), taiwanscholarship.moe.gov.tw, TMU OGE.
{
"slug": "lo-trinh-du-hoc-dai-loan-ky-thang-9-2027",
"title": "Lộ trình du học Đài Loan kỳ tháng 9/2027: lịch từng tháng từ A–Z",
"seo_title": "Lộ trình du học Đài Loan kỳ tháng 9/2027 – Lịch chuẩn bị từng tháng",
"description": "Muốn nhập học Đài Loan tháng 9/2027 thì phải làm gì, khi nào? Lịch chuẩn bị từng tháng: chọn trường, thi TOCFL, học bổng MOE/HES, nộp hồ sơ, visa và nhập cảnh.",
"category": "Kinh nghiệm",
"cat": "kinh-nghiem",
"date": "2026-12-23",
"image": "ntnu-campus",
"image_alt": "Các tòa nhà chính trong khuôn viên Đại học Sư phạm Quốc gia Đài Loan (NTNU), Đài Bắc",
"takeaways": [
  "Muốn nhập học tháng 9/2027, bạn cần bắt đầu ngay từ tháng 12/2026 – tháng 1/2027. Phần lớn hạn nộp hồ sơ trường và học bổng rơi vào tháng 2 đến tháng 4.",
  "Học bổng Chính phủ (MOE, HES) năm 2026 nhận hồ sơ từ 01/02 đến 31/03. Năm 2027 nhiều khả năng tương tự nhưng phải chờ thông báo chính thức.",
  "Hợp pháp hóa bằng cấp và thi chứng chỉ ngôn ngữ là hai việc tốn thời gian nhất, nên làm đầu tiên.",
  "Sai lầm phổ biến nhất là chờ có kết quả học bổng rồi mới nộp hồ sơ vào trường. Thực tế, hai việc phải làm song song.",
],
"body": """
<p class="lead">Mỗi năm, rất nhiều bạn trẻ lỡ kỳ nhập học tháng 9 không phải vì hồ sơ yếu, mà vì <strong>bắt đầu quá muộn</strong>. Đến tháng 5 mới hỏi “giờ nộp còn kịp không?” thì phần lớn học bổng và nhiều trường top đã đóng hồ sơ.</p>

<p>Bài viết này đưa ra lịch chuẩn bị theo từng tháng cho kỳ <strong>tháng 9/2027</strong>. Các mốc học bổng dựa trên thông báo chính thức năm 2026 của Văn phòng Kinh tế và Văn hóa Đài Bắc (TECO) tại TP.HCM. Bạn hãy dùng làm khung kế hoạch và luôn đối chiếu với thông báo mới nhất của năm 2027.</p>

<h2 id="tong-quan">Bảng tổng quan: 9 tháng chuẩn bị</h2>
<table>
<thead><tr><th>Thời gian</th><th>Việc chính</th></tr></thead>
<tbody>
<tr><td>Tháng 12/2026 – 1/2027</td><td>Chọn hệ, ngành, trường; đăng ký thi TOCFL/IELTS; làm hộ chiếu; bắt đầu hợp pháp hóa bằng cấp</td></tr>
<tr><td>Cuối tháng 1/2027</td><td>Theo dõi thông báo học bổng MOE/HES của TECO (năm 2026 công bố ngày 31/01)</td></tr>
<tr><td>Tháng 2 – 3/2027</td><td>Nộp hồ sơ học bổng online; nộp hồ sơ nhập học các trường</td></tr>
<tr><td>Tháng 4 – 5/2027</td><td>Kết quả sơ tuyển, phỏng vấn học bổng; kết quả trúng tuyển của trường</td></tr>
<tr><td>Tháng 6 – 7/2027</td><td>Xác nhận nhập học, đăng ký ký túc xá, khám sức khỏe, xin visa</td></tr>
<tr><td>Tháng 8/2027</td><td>Vé máy bay, bảo hiểm, chuẩn bị tiền ban đầu</td></tr>
<tr><td>Tháng 9/2027</td><td>Nhập học, làm thẻ cư trú (ARC)</td></tr>
</tbody>
</table>

<h2 id="thang-12-thang-1">Tháng 12/2026 – tháng 1/2027: đặt nền móng</h2>
<h3>1. Chọn hệ học và ngành</h3>
<p>Trước tiên hãy trả lời: bạn đi <strong>học tiếng</strong>, <strong>đại học</strong>, hay <strong>thạc sĩ/tiến sĩ</strong>? Học bằng <strong>tiếng Trung</strong> hay <strong>tiếng Anh</strong>? Câu trả lời quyết định bạn cần thi chứng chỉ gì, nộp học bổng nào và có những trường nào để chọn. Nếu chưa chắc, đọc bài <a href="cac-he-du-hoc-dai-loan.html">Các hệ du học Đài Loan</a>.</p>

<h3>2. Lập danh sách 5–8 trường</h3>
<p>Nên chia thành 3 nhóm: 2 trường “mơ ước”, 3–4 trường “vừa sức”, 1–2 trường “an toàn”. Ghi lại cho từng trường: <strong>hạn nộp hồ sơ, yêu cầu ngôn ngữ, mức chứng minh tài chính, học bổng của trường</strong>. Bạn có thể tra thông tin cơ bản của 144 trường trong <a href="danh-sach-truong-dai-hoc-vien-nghien-cuu-dai-loan.html">danh sách trường đại học Đài Loan</a>.</p>

<h3>3. Đăng ký thi chứng chỉ ngôn ngữ</h3>
<ul>
<li>Chương trình dạy bằng tiếng Trung: <strong>TOCFL</strong>. Riêng học bổng MOE năm 2026 yêu cầu <strong>TOCFL cấp 3 (Tiến cấp) trở lên</strong> và không chấp nhận chứng chỉ khác.</li>
<li>Chương trình dạy bằng tiếng Anh: <strong>IELTS/TOEFL</strong> theo yêu cầu của trường.</li>
</ul>
<p>Lịch thi TOCFL tại Việt Nam không diễn ra hằng tháng, và kết quả cũng cần thời gian để có. Hãy đăng ký <strong>đợt sớm nhất có thể</strong>. Nếu đến lúc nộp hồ sơ vẫn chưa có kết quả, thông báo học bổng 2026 cho phép nộp bản sao giấy báo dự thi, rồi xuất trình bản chính ở vòng phỏng vấn. Xem thêm <a href="tieng-trung-tocfl-du-hoc-dai-loan.html">lộ trình học TOCFL</a>.</p>

<h3>4. Hợp pháp hóa bằng cấp và bảng điểm: làm ngay</h3>
<p>Đây là bước nhiều bạn để muộn nhất nhưng lại mất nhiều thời gian nhất. Quy trình cơ bản với công dân Việt Nam gồm 3 bước:</p>
<ol>
<li>Dịch thuật (sang tiếng Anh hoặc tiếng Trung) và công chứng.</li>
<li>Hợp pháp hóa lãnh sự (Sở Ngoại vụ TP.HCM ở phía Nam; Cục Lãnh sự, Bộ Ngoại giao ở phía Bắc).</li>
<li>Mang đến Văn phòng Kinh tế và Văn hóa Đài Bắc để chứng thực.</li>
</ol>
<p>Học sinh lớp 12 chưa có bằng tốt nghiệp vẫn nộp hồ sơ được bằng học bạ và giấy xác nhận đang học, rồi bổ sung bằng sau. Thông báo học bổng MOE 2026 yêu cầu nộp bổ sung bằng tốt nghiệp đã chứng thực <strong>trước ngày 28/7</strong>.</p>

<h3>5. Chuẩn bị giấy tờ cá nhân</h3>
<p>Hộ chiếu (còn hạn dài), ảnh 4x6 chụp gần đây, căn cước, giấy tờ chứng minh địa chỉ thường trú. Giấy tờ địa chỉ quan trọng vì học bổng MOE/HES <strong>chia theo khu vực</strong>: từ Đà Nẵng trở vào Nam nộp tại TP.HCM, từ Huế trở ra Bắc nộp tại Hà Nội.</p>

<h3>6. Xin thư giới thiệu</h3>
<p>Học bổng MOE yêu cầu <strong>2 thư giới thiệu</strong> của giáo viên, giảng viên hoặc lãnh đạo nơi học tập, làm việc. Hãy hỏi người viết thư từ bây giờ, vì giáo viên thường rất bận vào tháng 2–3.</p>

<h2 id="thang-2-thang-3">Cuối tháng 1 – tháng 3/2027: cao điểm nộp hồ sơ</h2>
<h3>Học bổng Chính phủ Đài Loan (MOE và HES)</h3>
<p>Theo thông báo năm 2026 của TECO TP.HCM:</p>
<ul>
<li>Nộp hồ sơ <strong>online</strong> trên hệ thống taiwanscholarship.moe.gov.tw, <strong>từ 01/02 đến 31/03</strong>.</li>
<li>Hồ sơ thiếu hoặc nộp trễ sẽ bị loại ngay.</li>
</ul>
<p>Giá trị, điều kiện của từng loại học bổng xem ở bài <a href="hoc-bong-du-hoc-dai-loan.html">Học bổng du học Đài Loan: Taiwan Scholarship, HES và học bổng trường</a>.</p>

<h3>Hồ sơ nhập học các trường</h3>
<p>Người xin học bổng MOE <strong>phải tự nộp hồ sơ vào trường</strong> đúng hạn của từng trường, và phải nộp <strong>bằng chứng đã nộp hồ sơ vào trường</strong> (biên lai lệ phí, email xác nhận…) cùng hồ sơ học bổng. Vì vậy, bạn không thể đợi có học bổng rồi mới nộp trường.</p>
<p>Hạn nộp của nhiều trường rơi vào tháng 2–4, có trường đóng rất sớm. Ví dụ, hạn nộp hệ thạc sĩ cho sinh viên quốc tế của Đại học Y Đài Bắc (TMU) kỳ tháng 9/2026 là <strong>12/02/2026</strong>. Hãy kiểm tra hạn của từng trường ngay từ tháng 12.</p>

<h2 id="thang-4-thang-5">Tháng 4 – 5/2027: chờ kết quả và phỏng vấn</h2>
<p>Theo lịch năm 2026 (TECO TP.HCM):</p>
<ul>
<li><strong>Sơ tuyển học bổng:</strong> có kết quả trước 30/4 (MOE) và 20/4 (HES).</li>
<li><strong>Vòng hai (phỏng vấn hoặc thi viết):</strong> giữa tháng 5 (MOE), đầu tháng 5 (HES). Ứng viên phải <strong>đến trực tiếp</strong> và mang <strong>toàn bộ hồ sơ bản giấy</strong> để đối chiếu.</li>
<li><strong>Kết quả cuối:</strong> 29/5 (MOE), 20/5 (HES).</li>
</ul>
<p>Các trường thường gửi kết quả trúng tuyển trong khoảng tháng 4–6. Trong thời gian này, bạn nên luyện phỏng vấn, chuẩn bị câu trả lời về kế hoạch học tập và chuẩn bị hồ sơ tài chính (xem bài <a href="ho-so-xin-visa-du-hoc-dai-loan.html">Hồ sơ xin visa du học Đài Loan</a>).</p>

<h2 id="thang-6-thang-7">Tháng 6 – 7/2027: chốt trường, chuẩn bị đi</h2>
<ul>
<li><strong>Xác nhận nhập học</strong> với trường đúng hạn (một số trường yêu cầu đặt cọc hoặc ký xác nhận).</li>
<li><strong>Đăng ký ký túc xá</strong> ngay khi trường mở, vì chỗ ở năm đầu thường hết rất nhanh.</li>
<li><strong>Nộp giấy báo nhập học cho TECO</strong> nếu bạn đậu học bổng. Năm 2026, mốc này là <strong>10 giờ sáng ngày 10/7</strong> và phải đến trực tiếp. Vắng mặt sẽ bị hủy học bổng.</li>
<li><strong>Khám sức khỏe</strong> theo mẫu, tại bệnh viện được chỉ định.</li>
<li><strong>Xin visa</strong> tại TECO. Người nhận học bổng mang theo giấy chứng nhận học bổng. Checklist chi tiết ở bài <a href="ho-so-xin-visa-du-hoc-dai-loan.html">Hồ sơ xin visa du học Đài Loan</a>.</li>
</ul>

<h2 id="thang-8">Tháng 8/2027: hậu cần</h2>
[[fig:airport|Khu vực khởi hành Nhà ga 2, sân bay quốc tế Đào Viên|Tháng 8 là lúc chốt vé máy bay, bảo hiểm và tiền mặt ban đầu cho những tuần đầu ở Đài Loan.]]
<ul>
<li>Mua vé máy bay (sau khi có visa), mua bảo hiểm cho giai đoạn đầu.</li>
<li>Chuẩn bị <strong>tiền mặt ban đầu</strong>. Ngay cả người nhận học bổng HES cũng được khuyến nghị chuẩn bị tối thiểu <strong>3.000 USD</strong> cho học phí, tiền cọc nhà và sinh hoạt, vì tiền học bổng tháng đầu thường về sau 1–2 tháng.</li>
<li>Ước tính tổng ngân sách năm đầu bằng công cụ tính chi phí bên dưới, hoặc đọc bài <a href="chi-phi-du-hoc-dai-loan.html">Chi phí du học Đài Loan</a>.</li>
</ul>
[[calc]]

<h2 id="thang-9">Tháng 9/2027: nhập học</h2>
<p>Làm thủ tục nhập học, thẻ sinh viên, <strong>thẻ cư trú ARC</strong>, mở tài khoản, mua SIM. Người nhận học bổng chú ý: mỗi học kỳ phải nộp bản sao ARC cho trường đúng hạn. Nếu không nộp, học bổng có thể bị tạm ngưng.</p>

<h2 id="sai-lam">5 sai lầm khiến bạn lỡ kỳ tháng 9</h2>
<ol>
<li><strong>Chờ học bổng rồi mới nộp trường.</strong> Học bổng MOE yêu cầu bằng chứng đã nộp trường.</li>
<li><strong>Hợp pháp hóa bằng cấp sát hạn.</strong> Một lần sai dấu hoặc sai bản dịch có thể mất thêm vài tuần.</li>
<li><strong>Chứng chỉ ngôn ngữ hết hạn trước tháng 9.</strong> Thông báo 2026 yêu cầu chứng chỉ còn hiệu lực đến tháng 9 của năm nhập học.</li>
<li><strong>Chỉ nộp 1–2 trường.</strong> Rủi ro rất cao nếu trượt.</li>
<li><strong>Không đọc thông báo bản tiếng Trung.</strong> Khi bản dịch và bản gốc không thống nhất, <strong>bản tiếng Trung được ưu tiên áp dụng</strong>.</li>
</ol>

<h2 id="lo-ky-thang-9">Nếu đã lỡ kỳ tháng 9 thì sao?</h2>
<p>Một số trường có kỳ nhập học <strong>tháng 2</strong> (kỳ mùa xuân), thường nhận hồ sơ vào khoảng cuối năm trước. Bạn cũng có thể đi học tiếng trước tại trung tâm Hoa ngữ (nhiều trung tâm khai giảng theo quý) rồi chuyển lên đại học. Lưu ý: học bổng MOE và HES chỉ xét một lần mỗi năm.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Các mốc thời gian trong bài lấy từ “Hướng dẫn xin Học bổng Đài Loan và Học bổng tiếng Hoa năm 2026” của TECO TP.HCM (roc-taiwan.org) và hệ thống taiwanscholarship.moe.gov.tw. Lịch năm 2027 có thể thay đổi – hãy đọc thông báo mới nhất trước khi nộp.</p></div>

[[cta]]
""",
"faq": [
  ("Du học Đài Loan kỳ tháng 9 thì khi nào bắt đầu chuẩn bị?", "Nên bắt đầu từ tháng 11–12 năm trước. Hạn học bổng Chính phủ (năm 2026 là 31/3) và hạn nộp nhiều trường rơi vào tháng 2–4."),
  ("Có thể nộp học bổng MOE trước rồi mới nộp trường không?", "Không nên. Thông báo năm 2026 yêu cầu ứng viên nộp kèm bằng chứng đã nộp hồ sơ nhập học kỳ tháng 9 vào trường đại học."),
  ("Học sinh lớp 12 có nộp hồ sơ được không?", "Được. Bạn nộp học bạ và giấy chứng nhận đang học, rồi bổ sung bằng tốt nghiệp đã chứng thực trước hạn trường hoặc học bổng quy định."),
],
},
{
"slug": "thu-tuc-xin-visa-du-lich-dai-loan",
"title": "Thủ tục xin visa du lịch Đài Loan: hồ sơ, cách điền tờ khai và nơi nộp",
"seo_title": "Thủ tục xin visa Đài Loan 2027 – Hồ sơ, điền tờ khai online, miễn visa TAC, nơi nộp",
"description": "Hướng dẫn chi tiết xin visa du lịch Đài Loan cho người Việt: miễn visa có điều kiện (TAC), checklist hồ sơ, cách điền tờ khai online, lệ phí, địa chỉ TECO Hà Nội và TP.HCM.",
"category": "Visa & Hồ sơ",
"cat": "visa",
"date": "2026-12-25",
"image": "taipei-101",
"image_alt": "Tòa tháp Taipei 101 rực sáng pháo hoa đêm giao thừa",
"takeaways": [
  "Ai có visa hoặc thẻ cư trú (còn hạn hoặc hết hạn chưa quá 10 năm) của Mỹ, Canada, Anh, Schengen, Úc, New Zealand có thể xin miễn visa online (TAC), miễn phí.",
  "Từ 14/9/2023, visa Nhật Bản và Hàn Quốc không còn được dùng để xin TAC đối với công dân Việt Nam.",
  "Visa du lịch nộp tại TECO: lệ phí 50 USD (5 ngày làm việc) hoặc 75 USD (2 ngày làm việc), chỉ thu USD, lưu trú tối đa 14 ngày.",
  "Tờ khai điền online tại visawebapp.boca.gov.tw, in ra, ký tên và nộp cùng hồ sơ giấy.",
],
"body": """
<p class="lead">Đài Loan là điểm đến gần, chi phí hợp lý và ngày càng được người Việt yêu thích, kể cả phụ huynh muốn sang thăm con đang du học. Bài viết tổng hợp đầy đủ thủ tục xin visa du lịch Đài Loan theo hướng dẫn chính thức của Văn phòng Kinh tế và Văn hóa Đài Bắc (TECO) năm 2026: chọn đúng diện, chuẩn bị giấy tờ, điền tờ khai và nơi nộp.</p>

<h2 id="chon-dien">Bước 1: Chọn đúng diện xin</h2>
<table>
<thead><tr><th>Trường hợp của bạn</th><th>Cách làm</th><th>Chi phí</th></tr></thead>
<tbody>
<tr><td>Đang có hoặc từng có (hết hạn chưa quá 10 năm) visa/thẻ cư trú của Mỹ, Canada, Anh, khối Schengen, Úc, New Zealand, hoặc visa Đài Loan</td><td><strong>Miễn visa có điều kiện (TAC)</strong>, đăng ký online</td><td>Miễn phí</td></tr>
<tr><td>Không có các giấy tờ trên</td><td><strong>Visa du lịch</strong> nộp tại TECO</td><td>50 USD hoặc 75 USD</td></tr>
<tr><td>Đi tour của công ty du lịch được Đài Loan chỉ định</td><td>Visa du lịch theo đoàn</td><td>Miễn nộp chứng minh tài chính và việc làm</td></tr>
</tbody>
</table>

<div class="callout callout--warn"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Lưu ý quan trọng:</strong> từ 10 giờ ngày 14/9/2023, công dân Việt Nam <strong>không còn được dùng visa Nhật Bản hoặc Hàn Quốc</strong> để xin TAC. Một số trang hướng dẫn cũ vẫn ghi Nhật/Hàn và thời gian lưu trú 30 ngày – thông tin đó đã lỗi thời.</p></div>

<h2 id="mien-visa-tac">Cách A: Miễn visa có điều kiện (TAC) – làm online</h2>
<p><strong>Điều kiện cơ bản</strong> (phải đáp ứng tất cả):</p>
<ul>
<li>Hộ chiếu phổ thông còn hạn trên 6 tháng <strong>tính đến ngày nhập cảnh</strong>.</li>
<li>Có vé khứ hồi hoặc vé đi tiếp sang nước thứ ba.</li>
<li>Chưa từng sang Đài Loan làm lao động, chưa có hồ sơ vi phạm tại Đài Loan.</li>
<li>Visa Đài Loan diện FL (lao động), X hoặc diện “Quan Hồng” không được dùng làm điều kiện; e-visa Úc/New Zealand đã hết hạn cũng không được chấp nhận.</li>
</ul>
<p><strong>Các bước:</strong></p>
<ol>
<li>Vào hệ thống của Sở Di dân Đài Loan: <a href="https://niaspeedy.immigration.gov.tw/nia_southeast/" rel="noopener" target="_blank">niaspeedy.immigration.gov.tw/nia_southeast</a>.</li>
<li>Điền thông tin hộ chiếu, visa/thẻ cư trú dùng làm điều kiện, chuyến bay và nơi ở tại Đài Loan.</li>
<li>In giấy chứng nhận (nên in màu), mang theo cùng hộ chiếu và visa gốc khi làm thủ tục bay và nhập cảnh.</li>
</ol>
<p>Giấy chứng nhận có <strong>hiệu lực 90 ngày</strong>, nhập cảnh nhiều lần, mỗi lần lưu trú tối đa <strong>14 ngày</strong>; mỗi năm dùng tối đa 6 lần. Khai sai có thể đăng ký lại ngay.</p>

<h2 id="ho-so">Cách B: Hồ sơ xin visa du lịch tại TECO</h2>
[[fig:jiufen|Làng cổ Cửu Phần trên sườn núi nhìn ra biển|Cửu Phần – điểm đến quen thuộc trong lịch trình du lịch Đài Loan. Lịch trình là giấy tờ bắt buộc trong hồ sơ visa.]]
<table>
<thead><tr><th>#</th><th>Giấy tờ</th><th>Ghi chú</th></tr></thead>
<tbody>
<tr><td>1</td><td><strong>Hộ chiếu gốc</strong> còn hạn trên 6 tháng, có ký tên, kèm 1 bản photo trang thông tin</td><td>Nên photo thêm các trang visa và dấu xuất nhập cảnh cũ</td></tr>
<tr><td>2</td><td><strong>Tờ khai online</strong> tại visawebapp.boca.gov.tw, in ra và ký tên</td><td>Xem hướng dẫn điền bên dưới</td></tr>
<tr><td>3</td><td><strong>2 ảnh nền trắng</strong> chụp trong vòng 6 tháng</td><td>TECO TP.HCM yêu cầu 3,5×4,5 cm; trang TECO Hà Nội ghi 4×6 – nên hỏi lại hoặc mang cả hai cỡ</td></tr>
<tr><td>4</td><td><strong>Chứng minh việc làm</strong>: hợp đồng lao động, BHXH, BHYT (bản gốc và photo)</td><td>Chủ doanh nghiệp: giấy phép kinh doanh và giấy nộp thuế</td></tr>
<tr><td>5</td><td><strong>Đơn xin nghỉ phép</strong> có chữ ký thủ trưởng và dấu công ty</td><td>Thời gian nghỉ phải khớp lịch trình</td></tr>
<tr><td>6</td><td><strong>Chứng minh tài chính</strong>: sao kê tài khoản 6 tháng có xác nhận ngân hàng, sổ tiết kiệm, giấy tờ nhà đất</td><td>Bản gốc đối chiếu xong trả lại</td></tr>
<tr><td>7</td><td><strong>Lịch trình du lịch</strong> và <strong>đặt phòng khách sạn</strong></td><td>Xem mẫu bên dưới</td></tr>
<tr><td>8</td><td><strong>Đặt chỗ vé máy bay khứ hồi</strong></td><td>Hồ sơ hợp lệ mới bị yêu cầu trình vé – chưa nên xuất vé</td></tr>
<tr><td>9</td><td><strong>Lệ phí</strong></td><td>50 USD (sau 5 ngày làm việc) hoặc 75 USD (sau 2 ngày làm việc), chỉ thu USD</td></tr>
</tbody>
</table>
<p>Visa được cấp có hiệu lực 3 tháng, cho phép lưu trú tối đa 14 ngày. TECO có quyền yêu cầu phỏng vấn hoặc bổ sung giấy tờ. Học sinh, sinh viên thường thay mục 4–5 bằng giấy xác nhận đang học; người nghỉ hưu nộp quyết định hoặc sổ hưu – nên hỏi TECO trước với các trường hợp này.</p>

<h2 id="dien-to-khai">Cách điền tờ khai online</h2>
<p>Tờ khai tại <a href="https://visawebapp.boca.gov.tw" rel="noopener" target="_blank">visawebapp.boca.gov.tw</a> chỉ có tiếng Anh và tiếng Trung. Viết tên <strong>IN HOA, không dấu, đúng như hộ chiếu</strong>. Tên trường trên hệ thống có thể khác đôi chút, hãy đối chiếu màn hình thực tế.</p>
<table>
<thead><tr><th>Trường</th><th>Ý nghĩa</th><th>Ví dụ</th></tr></thead>
<tbody>
<tr><td>Applying location</td><td>Nơi nộp hồ sơ</td><td>Taipei Economic and Cultural Office in Vietnam (Hà Nội) hoặc in Ho Chi Minh City</td></tr>
<tr><td>Type of visa / Purpose</td><td>Loại visa / Mục đích</td><td>Visitor Visa / Tourism</td></tr>
<tr><td>Entries</td><td>Số lần nhập cảnh</td><td>Single</td></tr>
<tr><td>Surname / Given name</td><td>Họ / Tên đệm và tên</td><td>NGUYEN / VAN AN</td></tr>
<tr><td>Date / Place of birth</td><td>Ngày, nơi sinh</td><td>1990-05-20 / HA NOI, VIETNAM</td></tr>
<tr><td>ID No.</td><td>Số CCCD</td><td>Số căn cước 12 chữ số</td></tr>
<tr><td>Passport No. / Issue / Expiry</td><td>Số, ngày cấp, ngày hết hạn hộ chiếu</td><td>Ghi đúng như hộ chiếu</td></tr>
<tr><td>Occupation / Employer</td><td>Nghề nghiệp / Nơi làm việc</td><td>ACCOUNTANT / tên công ty</td></tr>
<tr><td>Arrival date / Duration of stay</td><td>Ngày đến / Số ngày ở</td><td>Tối đa 14 ngày</td></tr>
<tr><td>Address in Taiwan</td><td>Nơi ở tại Đài Loan</td><td>Khách sạn đêm đầu tiên, khớp booking</td></tr>
<tr><td>Background questions</td><td>Câu hỏi lý lịch</td><td>Khai trung thực – khai sai là lý do bị từ chối phổ biến</td></tr>
</tbody>
</table>
<p>Sau khi gửi, hệ thống tạo file PDF có mã vạch. In ra, ký tên, dán ảnh và ghi lại số đơn để sửa khi cần.</p>

<h2 id="mau-lich-trinh">Mẫu lịch trình du lịch</h2>
<p>Lịch trình nên in trên khổ A4, ghi rõ họ tên, số hộ chiếu, ngày đi – về, và mỗi ngày: thành phố, điểm tham quan, khách sạn. Ví dụ 7 ngày:</p>
<ol>
<li><strong>Ngày 1:</strong> bay Hà Nội/TP.HCM – Đài Bắc, nhận phòng khách sạn.</li>
<li><strong>Ngày 2:</strong> Taipei 101, Bảo tàng Cố cung, chợ đêm Sĩ Lâm.</li>
<li><strong>Ngày 3:</strong> Cửu Phần, Thập Phần (Tân Bắc).</li>
<li><strong>Ngày 4:</strong> đi tàu cao tốc xuống Đài Trung.</li>
<li><strong>Ngày 5:</strong> hồ Nhật Nguyệt.</li>
<li><strong>Ngày 6:</strong> về Đài Bắc, mua sắm ở Tây Môn Đình.</li>
<li><strong>Ngày 7:</strong> bay về Việt Nam.</li>
</ol>
<p>Cuối lịch trình ghi “Chi phí: tự túc”, số điện thoại, email và chữ ký. Đơn xin nghỉ phép cần nêu thời gian nghỉ (khớp lịch trình), mục đích “du lịch Đài Loan”, cam kết quay lại làm việc, chữ ký thủ trưởng và dấu đỏ công ty.</p>

<h2 id="noi-nop">Nộp hồ sơ ở đâu?</h2>
<ul>
<li><strong>TECO Hà Nội</strong> (các tỉnh phía Bắc): Tầng 21, PVI Tower, số 1 Phạm Văn Bạch, Cầu Giấy. ĐT 024-3833-5501. Làm việc 8:30–12:00 và 13:30–17:30.</li>
<li><strong>TECO TP.HCM</strong> (từ Đà Nẵng trở vào Nam): 336 Nguyễn Tri Phương, TP.HCM. ĐT 028-3834-9160. Thứ Hai – Thứ Sáu, 8:00–12:00 và 13:30–17:30.</li>
</ul>
<p>Giờ nhận hồ sơ lãnh sự có thể khác giờ làm việc chung – nên gọi trước khi đến. Hộ chiếu làm tại phòng Xuất nhập cảnh Công an tỉnh/thành hoặc qua Cổng Dịch vụ công; sao kê và xác nhận số dư làm tại ngân hàng.</p>

<h2 id="visa-tham-than">Phụ huynh sang thăm con: visa thăm thân</h2>
<p>Phụ huynh có con du học tại Đài Loan thường xin visa du lịch theo hồ sơ trên, kèm giấy khai sinh và giấy xác nhận sinh viên hoặc thẻ cư trú (ARC) của con để chứng minh quan hệ. Trường hợp có con lấy chồng/vợ Đài Loan, TECO yêu cầu thêm: trích lục hộ tịch Đài Loan của con rể (trong 3 tháng), giấy đăng ký kết hôn có bản dịch tiếng Trung đã hợp pháp hóa, bản photo ARC của con và giấy bảo lãnh theo mẫu. Visa du học xem bài <a href="ho-so-xin-visa-du-hoc-dai-loan.html">Hồ sơ xin visa du học Đài Loan</a>.</p>

<h2 id="tranh-bi-tu-choi">6 lỗi khiến hồ sơ bị từ chối</h2>
<ol>
<li><strong>Thông tin không khớp</strong> giữa đơn nghỉ phép, lịch trình, booking và tờ khai.</li>
<li><strong>Sổ tiết kiệm mới mở</strong> sát ngày nộp, không có sao kê dòng tiền.</li>
<li><strong>Từng lao động hoặc ở quá hạn tại Đài Loan</strong>: mất quyền xin TAC và rất khó đậu visa.</li>
<li><strong>Khai sai hoặc giấu thông tin</strong> trên tờ khai.</li>
<li><strong>Tin dịch vụ “bao đậu, làm nhanh”</strong>: chính TECO đã cảnh báo; hồ sơ giả có thể bị cấm nhập cảnh.</li>
<li><strong>Xuất vé máy bay trước</strong> khi có visa.</li>
</ol>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Hướng dẫn thủ tục visa du lịch của TECO TP.HCM (03/2026), trang hướng dẫn của TECO Hà Nội và thông báo về hệ thống xét duyệt nhập cảnh qua mạng trên roc-taiwan.org. Lệ phí và yêu cầu có thể thay đổi – hãy kiểm tra lại trước khi nộp.</p></div>

[[cta]]
""",
"faq": [
  ("Xin visa du lịch Đài Loan mất bao lâu?", "Theo TECO, dịch vụ thường trả kết quả sau 5 ngày làm việc (50 USD), dịch vụ gấp sau 2 ngày làm việc (75 USD). Mùa cao điểm có thể lâu hơn."),
  ("Có visa Nhật hoặc Hàn Quốc có được miễn visa Đài Loan không?", "Không. Từ 14/9/2023, công dân Việt Nam không còn được dùng visa Nhật Bản hoặc Hàn Quốc để xin giấy phép nhập cảnh TAC."),
  ("Visa du lịch Đài Loan được ở bao lâu?", "Visa du lịch và giấy phép TAC đều cho phép lưu trú tối đa 14 ngày mỗi lần nhập cảnh."),
  ("Có cần mua vé máy bay trước khi xin visa không?", "Không cần. Chỉ cần đặt chỗ; TECO sẽ yêu cầu trình vé khi hồ sơ được xét hợp lệ."),
],
},
# ---------------------------------------------------------------------------
# Bài 12 – Thẻ cư trú ARC (29/12/2026). Nguồn: NIA – hướng dẫn xin cư trú online cho du học sinh,
# NIA – hướng dẫn hồ sơ ARC, NIA News (phạt quá hạn từ 1/3/2024).
{
"slug": "the-cu-tru-arc-du-hoc-sinh-dai-loan",
"title": "Thẻ cư trú ARC cho du học sinh Đài Loan: xin ở đâu, cần gì, mất bao lâu?",
"seo_title": "Thẻ cư trú ARC du học Đài Loan: hồ sơ, lệ phí, thời hạn",
"description": "Hướng dẫn xin thẻ cư trú ARC cho du học sinh Đài Loan: hạn 30 ngày sau nhập cảnh, hồ sơ online, lệ phí 1.000 Đài tệ/năm, gia hạn và các khoản phạt cần tránh.",
"category": "Visa & Hồ sơ",
"cat": "visa",
"date": "2026-12-29",
"image": "taipei-mrt",
"image_alt": "Tàu điện MRT tuyến Đạm Thủy tại sân ga ở Đài Bắc",
"takeaways": [
  "Visa du học chỉ cho bạn vào Đài Loan. Muốn ở lại học dài hạn, bạn phải có thẻ cư trú người nước ngoài (ARC).",
  "Du học sinh phải nộp hồ sơ ARC trong vòng 30 ngày kể từ ngày nhập cảnh. Trễ hạn có thể bị phạt 2.000–10.000 Đài tệ.",
  "Hồ sơ nộp online trên hệ thống của Sở Di dân (NIA), xử lý trong 5 ngày làm việc. Lệ phí 1.000 Đài tệ cho mỗi năm hiệu lực.",
  "Nên xin gia hạn trong 3 tháng trước khi thẻ hết hạn. Từ 1/3/2024, phạt lưu trú quá hạn tối đa 50.000 Đài tệ, cấm nhập cảnh tới 7 năm.",
],
"body": """
<p class="lead">Nhiều bạn nghĩ có visa du học là xong. Thực tế, khi máy bay hạ cánh, việc giấy tờ mới bắt đầu. Việc quan trọng nhất trong tháng đầu tiên là <strong>thẻ cư trú ARC</strong> (Alien Resident Certificate) – “chứng minh thư” của bạn tại Đài Loan.</p>

<p>Bài viết tóm tắt quy định của <strong>Sở Di dân Đài Loan (National Immigration Agency – NIA)</strong> dành cho du học sinh. Các con số lấy từ văn bản hướng dẫn chính thức của NIA. Quy định có thể thay đổi, nên hãy đối chiếu lại với trang của NIA và phòng quốc tế của trường trước khi làm.</p>

<h2 id="arc-la-gi">ARC là gì và vì sao bắt buộc phải có?</h2>
<p>ARC là thẻ cư trú NIA cấp cho người nước ngoài được phép cư trú dài hạn tại Đài Loan. Với du học sinh, lý do cư trú là <strong>“đi học”</strong>. Bạn sẽ cần ARC cho hầu hết thủ tục sau khi sang:</p>
<ul>
<li>Mở tài khoản ngân hàng, đăng ký số điện thoại trả sau.</li>
<li>Tham gia <strong>bảo hiểm y tế quốc gia (NHI)</strong> khi cư trú đủ thời gian quy định.</li>
<li>Xin <strong>giấy phép làm thêm</strong> (work permit).</li>
<li>Xuất nhập cảnh trong thời gian học mà không phải xin visa lại (trong thời hạn thẻ).</li>
</ul>
<p>Những việc cần làm khi mới sang được tổng hợp trong bài <a href="cuoc-song-du-hoc-sinh-dai-loan.html">Cuộc sống du học sinh tại Đài Loan</a>.</p>

<h2 id="doi-tuong">Ai được xin ARC theo diện du học?</h2>
<p>Theo hướng dẫn xin cư trú online dành cho du học sinh của NIA, các nhóm chính gồm:</p>
<table>
<thead><tr><th>Nhóm</th><th>Ghi chú</th></tr></thead>
<tbody>
<tr><td>Sinh viên được trường có phép tuyển sinh viên quốc tế nhận vào học</td><td>Diện phổ biến nhất của du học sinh Việt Nam</td></tr>
<tr><td>Học viên trung tâm Hoa ngữ thuộc trường đại học được Bộ Giáo dục công nhận</td><td>Đã học <strong>ít nhất 4 tháng</strong> và tiếp tục đăng ký học <strong>trên 3 tháng</strong></td></tr>
<tr><td>Người đang cư trú diện học tiếng, sau đó được trường nhận vào học</td><td>Chuyển từ học tiếng sang học chính quy</td></tr>
</tbody>
</table>
<p>Với học viên Hoa ngữ, NIA yêu cầu <strong>tối thiểu 15 giờ học mỗi tuần</strong> (thứ Hai đến thứ Sáu). Số giờ vắng, kể cả có phép, <strong>không được quá 1/4</strong> tổng số giờ học.</p>

<h2 id="ho-so">Hồ sơ xin ARC lần đầu</h2>
[[fig:airport|Khu vực khởi hành Nhà ga 2, sân bay quốc tế Đào Viên|Đồng hồ 30 ngày để nộp hồ sơ ARC bắt đầu chạy từ ngày bạn nhập cảnh.]]
<p><strong>Giấy tờ chung:</strong></p>
<ol>
<li>Hộ chiếu.</li>
<li>Ảnh màu 2 inch, chụp nửa người, không đội mũ, chụp trong vòng 2 năm (tiêu chuẩn như ảnh căn cước Đài Loan).</li>
</ol>
<p><strong>Giấy tờ riêng khi xin cư trú lần đầu (sinh viên chính quy):</strong></p>
<ol>
<li>Visa cư trú, hoặc visa lưu trú ngắn hạn (visitor visa) có mục đích du học.</li>
<li>Giấy báo nhập học, hoặc giấy xác nhận đang học do trường cấp <strong>trong vòng 1 tháng</strong>.</li>
<li>Giấy tờ chứng minh <strong>địa chỉ cư trú</strong> tại Đài Loan (ví dụ hợp đồng thuê nhà, xác nhận ký túc xá).</li>
<li>Nếu nhập cảnh bằng <strong>visa lưu trú ngắn hạn</strong>: nộp thêm <strong>giấy khám sức khỏe cấp trong vòng 3 tháng</strong>.</li>
</ol>
<p>Giấy tờ cấp ở nước ngoài phải kèm bản dịch tiếng Trung và được cơ quan đại diện của Đài Loan chứng thực. Hồ sơ visa trước khi sang xem bài <a href="ho-so-xin-visa-du-hoc-dai-loan.html">Hồ sơ xin visa du học Đài Loan</a>.</p>
<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Mẹo thực tế:</strong> nhiều trường có phòng quốc tế hướng dẫn tân sinh viên làm ARC theo nhóm. Hãy hỏi lịch hướng dẫn ngay tuần đầu.</p></div>

<h2 id="nop-online">Quy trình nộp online từng bước</h2>
<p>NIA đã chuyển thủ tục cư trú của du học sinh sang <strong>hệ thống trực tuyến</strong> tại <a href="https://coa.immigration.gov.tw/coa-frontend/student/entry" rel="noopener" target="_blank">coa.immigration.gov.tw</a>.</p>
<ol>
<li><strong>Tạo tài khoản</strong> trên hệ thống dành cho sinh viên nước ngoài.</li>
<li><strong>Khai thông tin và tải giấy tờ lên.</strong> File ảnh màu hoặc PDF (JPG, JPEG, PNG, BMP, PDF), <strong>mỗi file không quá 512KB</strong>, rõ nét, đặt tên đúng loại giấy tờ. Ảnh chân dung cắt bớt viền trắng, khuôn mặt chiếm khoảng 2/3 khung hình.</li>
<li><strong>Chờ duyệt:</strong> <strong>5 ngày làm việc</strong>. Nếu thiếu giấy tờ, bạn có <strong>15 ngày</strong> để bổ sung kể từ khi nhận thông báo.</li>
<li><strong>Nộp lệ phí trong vòng 5 ngày làm việc</strong> sau khi được duyệt (ATM online, tài khoản ảo hoặc hệ thống thanh toán điện tử).</li>
<li><strong>Nhận thẻ:</strong> ARC điện tử (thời hạn từ 6 tháng trở xuống) tải và in ngay sau khi nộp tiền; ARC thẻ chip thì in biên lai, sau <strong>3 ngày làm việc</strong> đến trung tâm phục vụ của NIA đã chọn để nhận.</li>
</ol>

<h2 id="le-phi">Lệ phí ARC bao nhiêu?</h2>
<table>
<thead><tr><th>Loại</th><th>Lệ phí theo NIA</th></tr></thead>
<tbody>
<tr><td>Cấp mới / gia hạn</td><td><strong>1.000 Đài tệ cho mỗi năm hiệu lực</strong></td></tr>
<tr><td>Người nhập cảnh bằng visa lưu trú ngắn hạn</td><td>Cộng thêm <strong>2.200 Đài tệ</strong></td></tr>
<tr><td>Cấp lại do mất, hỏng, đổi thông tin (tên, ngày sinh, ảnh…)</td><td><strong>500 Đài tệ/thẻ</strong></td></tr>
</tbody>
</table>
<p>Sinh viên <strong>Hoa kiều</strong> được giảm 50% lệ phí. Đa số du học sinh Việt Nam đi theo diện sinh viên quốc tế, nên hãy tính mức đầy đủ. Các khoản chi khác của năm đầu xem trong bài <a href="chi-phi-du-hoc-dai-loan.html">Chi phí du học Đài Loan</a>.</p>

<h2 id="gia-han">Gia hạn ARC: đừng để quá hạn</h2>
<ul>
<li><strong>Thời điểm:</strong> nộp gia hạn <strong>trong vòng 3 tháng trước ngày hết hạn</strong>.</li>
<li><strong>Hồ sơ:</strong> thẻ ARC hiện tại và giấy xác nhận đang học cấp <strong>trong vòng 1 tháng</strong>. Học viên Hoa ngữ nộp thêm bảng chuyên cần học kỳ gần nhất.</li>
<li><strong>Học viên Hoa ngữ:</strong> thời hạn mỗi lần cấp theo thời hạn giấy xác nhận nhập học (tối đa 6 tháng); tổng thời gian lưu trú và cư trú để học tiếng, về nguyên tắc, <strong>không quá 2 năm</strong>.</li>
</ul>
<p><strong>Nếu lỡ quá hạn:</strong> quá hạn <strong>dưới 30 ngày</strong> và lý do cư trú vẫn còn thì có thể nộp lại hồ sơ sau khi nộp phạt; quá hạn <strong>từ 30 ngày trở lên</strong> thì phải xuất cảnh và xin visa mới.</p>
<div class="callout callout--warn"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Phạt nặng:</strong> theo Sở Di dân, từ <strong>1/3/2024</strong> mức phạt lưu trú quá hạn đã tăng từ 10.000 lên <strong>50.000 Đài tệ</strong>, thời gian cấm nhập cảnh kéo dài tới <strong>7 năm</strong>. Hãy đặt lịch nhắc trên điện thoại trước ngày hết hạn ít nhất 3 tháng.</p></div>

<h2 id="nghia-vu-khac">Các nghĩa vụ khác khi đang giữ ARC</h2>
<ul>
<li><strong>Đổi địa chỉ:</strong> đăng ký thay đổi <strong>trong vòng 30 ngày</strong> kể từ ngày hôm sau ngày chuyển nhà. Không đăng ký có thể bị phạt <strong>2.000–10.000 Đài tệ</strong>.</li>
<li><strong>Đổi hộ chiếu:</strong> cập nhật hộ chiếu mới trên hệ thống.</li>
<li><strong>Mất thẻ:</strong> làm tờ khai mất hoặc trình báo công an, rồi xin cấp lại (500 Đài tệ).</li>
</ul>

<h2 id="loi-thuong-gap">5 lỗi hay gặp của tân sinh viên</h2>
<ol>
<li><strong>Để quá 30 ngày mới nộp</strong> vì bận nhập học. Hãy coi ARC là việc số 1 của tháng đầu.</li>
<li><strong>Ảnh không đạt chuẩn</strong> (mặt quá nhỏ, ảnh cũ hơn 2 năm).</li>
<li><strong>Giấy xác nhận đang học cấp quá 1 tháng</strong> khi nộp.</li>
<li><strong>Thiếu giấy tờ chứng minh chỗ ở</strong>, nhất là khi thuê nhà ngoài.</li>
<li><strong>Quên giấy khám sức khỏe</strong> khi nhập cảnh bằng visa lưu trú ngắn hạn.</li>
</ol>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> “Guidelines for Online Application for Residence, Extension of Residence, and Registration of Changes for Foreign Students and Overseas Compatriot Students” và hướng dẫn hồ sơ ARC của Sở Di dân Đài Loan (immigration.gov.tw); tin của NIA về mức phạt quá hạn từ 1/3/2024. Lệ phí và thủ tục có thể thay đổi – hãy kiểm tra lại trước khi nộp.</p></div>

[[cta]]
""",
"faq": [
  ("Visa du học của tôi là visa cư trú, tôi có cần làm ARC không?", "Có. Visa cư trú cho phép bạn nhập cảnh với mục đích cư trú. Sau khi vào Đài Loan, bạn vẫn phải nộp hồ sơ ARC trong vòng 30 ngày."),
  ("Tôi có thể nhờ người khác nộp hồ sơ ARC không?", "Hồ sơ du học sinh nộp online bằng tài khoản cá nhân. Hướng dẫn chung của NIA cho phép ủy quyền trong một số trường hợp, kèm giấy ủy quyền. Hãy hỏi phòng quốc tế của trường trước."),
  ("ARC có thời hạn bao lâu?", "Thời hạn phụ thuộc giấy tờ chứng minh lý do cư trú (thời gian học) và do NIA quyết định. Lệ phí tính 1.000 Đài tệ cho mỗi năm hiệu lực."),
  ("ARC điện tử và ARC thẻ chip khác nhau thế nào?", "Theo NIA, ARC điện tử dành cho thời hạn từ 6 tháng trở xuống, tải và in ngay sau khi nộp lệ phí. Thời hạn dài hơn sẽ nhận thẻ chip tại trung tâm phục vụ sau 3 ngày làm việc."),
],
},
# ---------------------------------------------------------------------------
# Bài 13 – Ở lại làm việc sau tốt nghiệp (29/12/2026). Nguồn: WDA ezworktaiwan (cập nhật 30/1/2026),
# NIA News (gia hạn tìm việc 1+1 năm), NIA – hướng dẫn hồ sơ ARC.
{
"slug": "o-lai-dai-loan-lam-viec-sau-tot-nghiep",
"title": "Ở lại Đài Loan làm việc sau tốt nghiệp: quy định mới cho sinh viên quốc tế",
"seo_title": "Ở lại Đài Loan làm việc sau tốt nghiệp: 2 năm không cần giấy phép",
"description": "Sinh viên quốc tế tốt nghiệp ở Đài Loan được gia hạn cư trú tìm việc 1+1 năm và làm việc không cần giấy phép tối đa 2 năm. Điều kiện, thủ tục, việc cần làm.",
"category": "Kinh nghiệm",
"cat": "kinh-nghiem",
"date": "2026-12-29",
"image": "graduation",
"image_alt": "Lễ tốt nghiệp của sinh viên tại Đại học Chính trị Quốc gia Đài Loan",
"takeaways": [
  "Sau tốt nghiệp, sinh viên quốc tế có thể xin gia hạn cư trú để tìm việc 1 năm và gia hạn thêm 1 năm – tối đa 2 năm.",
  "Người có bằng từ cao đẳng (副學士) trở lên của Đài Loan, trong thời gian gia hạn cư trú với tư cách sinh viên vừa tốt nghiệp, được làm việc không cần giấy phép lao động, không giới hạn ngành nghề, tối đa 2 năm.",
  "Sau thời gian đó, muốn làm tiếp phải có giấy phép lao động theo diện phù hợp, ví dụ hệ thống tính điểm dành cho sinh viên quốc tế tốt nghiệp tại Đài Loan.",
  "Quá hạn cư trú có thể bị phạt tới 50.000 Đài tệ và cấm nhập cảnh tới 7 năm (từ 1/3/2024).",
],
"body": """
<p class="lead">“Học xong có ở lại Đài Loan làm việc được không?” là câu hỏi phụ huynh và học sinh nào cũng hỏi. Tin vui là quy định hiện nay <strong>thoáng hơn nhiều</strong> so với trước. Bài viết tổng hợp từ trang thông tin chính thức của <strong>Cơ quan Phát triển Lực lượng Lao động (WDA, Bộ Lao động)</strong> và <strong>Sở Di dân (NIA)</strong>.</p>

<h2 id="gia-han-tim-viec">Bước 1: Gia hạn cư trú để tìm việc (1 năm + 1 năm)</h2>
<p>Theo bài viết của Sở Di dân về hội thảo việc làm cho sinh viên quốc tế tại Đại học Sư phạm Quốc gia Đài Loan:</p>
<ul>
<li>Sau khi tốt nghiệp, sinh viên quốc tế có thể dùng <strong>bằng tốt nghiệp, hộ chiếu và thẻ cư trú</strong> để xin <strong>giai đoạn tìm việc 1 năm</strong> tại bất kỳ trạm dịch vụ nào của NIA.</li>
<li>Giai đoạn này có thể <strong>gia hạn thêm 1 lần</strong>, tức <strong>tối đa 2 năm</strong>.</li>
</ul>
<p>Hướng dẫn chung của NIA về thẻ cư trú cũng liệt kê “bằng tốt nghiệp chính thức” là giấy tờ chứng minh khi xin gia hạn cư trú với <strong>lý do khác</strong>, kèm bản trình bày lý do gia hạn.</p>
<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Mẹo:</strong> đừng đợi thẻ cư trú diện du học hết hạn mới làm thủ tục. Hãy hỏi phòng quốc tế của trường lịch nộp cụ thể ngay khi có bằng.</p></div>

<h2 id="mien-giay-phep">Bước 2: Làm việc không cần giấy phép trong thời gian gia hạn</h2>
<p>Đây là thay đổi lớn nhất. Trang thông tin của WDA (cập nhật 30/1/2026) ghi:</p>
<ul>
<li>Người nước ngoài có <strong>bằng từ cao đẳng (副學士) trở lên</strong> của Đài Loan, khi được NIA cho <strong>gia hạn cư trú với tư cách sinh viên vừa tốt nghiệp</strong>, thì làm việc tại Đài Loan <strong>được miễn xin giấy phép lao động</strong>.</li>
<li><strong>Không giới hạn loại công việc</strong>, <strong>tối đa 2 năm</strong>.</li>
<li>Nếu công việc cần <strong>chứng chỉ hành nghề</strong> theo luật khác (ví dụ bác sĩ), bạn vẫn phải có chứng chỉ đó.</li>
</ul>
<p>Nghĩa là trong giai đoạn này, bạn có thể đi làm và thử nhiều công việc để tìm hướng đi phù hợp, mà công ty không phải xin giấy phép lao động cho bạn.</p>

<h3>So sánh trước và sau tốt nghiệp</h3>
<table>
<thead><tr><th>Giai đoạn</th><th>Giấy phép lao động</th><th>Giới hạn giờ làm</th></tr></thead>
<tbody>
<tr><td>Đang học</td><td><strong>Bắt buộc</strong> có giấy phép làm thêm</td><td>Tối đa 20 giờ/tuần, trừ kỳ nghỉ đông và nghỉ hè</td></tr>
<tr><td>Sau tốt nghiệp, trong thời gian gia hạn cư trú (tối đa 2 năm)</td><td><strong>Miễn</strong></td><td>Không áp dụng giới hạn của sinh viên</td></tr>
<tr><td>Sau đó</td><td>Phải có giấy phép theo diện phù hợp</td><td>Theo hợp đồng lao động</td></tr>
</tbody>
</table>

<h2 id="chuyen-dien">Bước 3: Chuyển sang diện lao động chính thức</h2>
[[fig:taipei-city|Đài Bắc nhìn từ trên cao với tòa tháp Taipei 101|Đài Bắc tập trung nhiều doanh nghiệp tuyển sinh viên quốc tế tốt nghiệp tại Đài Loan.]]
<p>Khi hết thời gian miễn giấy phép, muốn tiếp tục làm việc bạn cần <strong>chủ thuê xin giấy phép lao động</strong> theo một trong các diện WDA đang công bố, ví dụ:</p>
<ol>
<li><strong>Diện thông thường</strong>, xét theo các điều kiện như mức lương, kinh nghiệm làm việc.</li>
<li><strong>Hệ thống tính điểm dành cho sinh viên quốc tế tốt nghiệp tại Đài Loan</strong> (僑外生留臺工作評點新制) – con đường riêng, đánh giá ứng viên theo thang điểm với các tiêu chí do WDA công bố.</li>
<li>Diện dành cho <strong>người tốt nghiệp từ 200 trường đại học hàng đầu thế giới</strong> xin phép làm công việc chuyên môn (thuộc nhóm thu hút nhân tài nước ngoài, không riêng cho sinh viên tốt nghiệp tại Đài Loan).</li>
</ol>
<p>Sau khi có giấy phép, bạn làm thủ tục <strong>đổi lý do cư trú sang “làm việc”</strong> với NIA. Theo NIA, người đổi lý do cư trú phải <strong>nộp lại lệ phí</strong> thẻ cư trú và thời hạn cư trú được tính lại. Tiêu chí, ngưỡng điểm cụ thể có thể điều chỉnh, hãy xem trang của WDA khi chuẩn bị chuyển diện.</p>

<h2 id="ke-hoach-4-nam">Kế hoạch 4 năm để ở lại thành công</h2>
<ul>
<li><strong>Năm 1–2:</strong> học tiếng Trung nghiêm túc. Tại hội thảo của NIA, một cựu sinh viên Việt Nam đã làm việc nhiều năm ở Đài Loan nhấn mạnh <strong>kỹ năng ngôn ngữ và giao tiếp</strong> là yếu tố then chốt để hòa nhập nơi làm việc. Xin giấy phép làm thêm hợp pháp để tích lũy kinh nghiệm.</li>
<li><strong>Năm 3–4:</strong> tìm thực tập đúng ngành, tham gia hội chợ việc làm và hội thảo hướng nghiệp của trường.</li>
<li><strong>Ngay sau tốt nghiệp:</strong> làm thủ tục gia hạn cư trú tìm việc với NIA và bắt đầu đi làm.</li>
<li><strong>Trước khi hết thời gian miễn giấy phép:</strong> thương lượng với công ty để xin giấy phép lao động theo diện phù hợp.</li>
</ul>
<p>Nếu đang chọn hệ học, đọc thêm bài <a href="cac-he-du-hoc-dai-loan.html">Các hệ du học Đài Loan</a> và <a href="cuoc-song-du-hoc-sinh-dai-loan.html">Cuộc sống du học sinh tại Đài Loan</a>.</p>

<h2 id="sai-lam">Những sai lầm cần tránh</h2>
<ol>
<li><strong>Để thẻ cư trú hết hạn</strong> trước khi làm thủ tục gia hạn. Từ <strong>1/3/2024</strong>, phạt lưu trú quá hạn tối đa tăng từ 10.000 lên <strong>50.000 Đài tệ</strong>, cấm nhập cảnh có thể tới <strong>7 năm</strong>.</li>
<li><strong>Hiểu nhầm “miễn giấy phép” là vĩnh viễn.</strong> Chỉ áp dụng trong thời gian gia hạn cư trú, tối đa 2 năm.</li>
<li><strong>Không học tiếng Trung</strong>, chỉ dựa vào tiếng Anh – cơ hội việc làm sẽ hẹp hơn nhiều.</li>
<li><strong>Làm ngành cần chứng chỉ hành nghề</strong> mà chưa có chứng chỉ.</li>
</ol>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> trang “應屆畢業生延期居留期間免申請工作許可” trên cổng ezworktaiwan.wda.gov.tw của Bộ Lao động (cập nhật 30/1/2026), tin của Sở Di dân về gia hạn tìm việc 1+1 năm và hướng dẫn hồ sơ ARC của NIA. Quy định có thể thay đổi – hãy kiểm tra lại trước khi làm thủ tục.</p></div>

[[cta]]
""",
"faq": [
  ("Học hệ Hoa ngữ (học tiếng) có được miễn giấy phép lao động sau khi học xong không?", "Không. Quy định miễn giấy phép của WDA áp dụng cho người có bằng từ cao đẳng (副學士) trở lên của Đài Loan."),
  ("Giai đoạn gia hạn cư trú tìm việc kéo dài bao lâu?", "Theo Sở Di dân, sinh viên quốc tế tốt nghiệp được xin 1 năm và gia hạn thêm 1 lần, tối đa 2 năm."),
  ("Trong thời gian miễn giấy phép, tôi có được làm nhiều việc cùng lúc không?", "WDA ghi không giới hạn loại công việc. Bạn vẫn phải tuân thủ luật lao động và quy định về chứng chỉ hành nghề."),
],
},
# ---------------------------------------------------------------------------
# Bài 14 – TOCFL cấp 2 bao lâu thì đạt (30/12/2026). Nguồn: SC-TOP – TOCFL_En_DM.pdf (giờ học, từ vựng),
# SC-TOP – trang 留學臺灣 (ngưỡng A2), TECO Hà Nội – visa du học chính quy (post 4928).
{
"slug": "tocfl-cap-2-bao-lau-thi-dat",
"title": "Bao lâu thì đạt TOCFL cấp 2? Số giờ học chuẩn và kế hoạch học theo tuần",
"seo_title": "TOCFL cấp 2 mất bao lâu? Số giờ học và lộ trình theo tuần",
"description": "TOCFL cấp 2 (A2) cần 480–720 giờ học nếu học tại Việt Nam, theo khung chính thức của SC-TOP. Cách tự tính thời gian và lập kế hoạch học theo tuần.",
"category": "Tiếng Trung",
"cat": "tieng-trung",
"date": "2026-12-30",
"image": "nccu-library",
"image_alt": "Không gian học tập trong thư viện Đại học Chính trị Quốc gia Đài Loan",
"takeaways": [
  "TOCFL cấp 2 tương đương CEFR A2 – mức tối thiểu để vào các khoa đại học dạy bằng tiếng Trung tại Đài Loan theo quy định của Bộ Giáo dục Đài Loan.",
  "Theo SC-TOP, cần khoảng 480–720 giờ học nếu học ở nơi không nói tiếng Trung (như Việt Nam), hoặc 240–360 giờ nếu học tại nơi nói tiếng Trung.",
  "Học đều 10 giờ/tuần mất khoảng 11–17 tháng; học 20 giờ/tuần rút xuống khoảng 6–8 tháng.",
  "Lượng từ vựng nền tham khảo cho cấp 2 là khoảng 1.000 từ.",
],
"body": """
<p class="lead">“Em học bao lâu thì thi được TOCFL cấp 2?” là câu hỏi phụ huynh và học sinh hỏi nhiều nhất khi bắt đầu chuẩn bị du học Đài Loan. Câu trả lời ngắn gọn: <strong>tùy số giờ bạn thực sự ngồi học</strong>, không tùy số tháng. Bài này dùng khung giờ học chính thức của đơn vị ra đề thi TOCFL để giúp bạn tự tính.</p>

<p>Nếu chưa nắm TOCFL là gì, có mấy cấp, hãy đọc trước bài <a href="tieng-trung-tocfl-du-hoc-dai-loan.html">Tiếng Trung và TOCFL cho du học Đài Loan</a>.</p>

<h2 id="vi-sao-quan-trong">Vì sao TOCFL cấp 2 quan trọng với du học sinh?</h2>
<p>Trang chính thức của <strong>Ủy ban Thúc đẩy Kỳ thi Năng lực Hoa ngữ Quốc gia (SC-TOP)</strong> ghi rõ: theo quy định của Bộ Giáo dục Đài Loan, các khoa dạy bằng tiếng Trung phải đặt ngưỡng tiếng Trung đầu vào, thấp nhất là <strong>TOCFL cấp 2 (A2)</strong>. Ngoại lệ gồm các lớp dự bị quốc tế (國際專修部), lớp hợp tác học – làm theo chính sách Hướng Nam mới và các lớp có quy định tuyển sinh riêng.</p>
<p>Về phía visa, hướng dẫn xin visa du học chính quy của Văn phòng Kinh tế và Văn hóa Đài Bắc tại Hà Nội yêu cầu:</p>
<ul>
<li>Học <strong>đại học trở lên</strong> theo chương trình dạy bằng tiếng Trung: nộp TOCFL <strong>từ cấp 2</strong>.</li>
<li>Học các <strong>lớp chuyên ban</strong> (năm đầu chuyên học tiếng Hoa): nộp TOCFL <strong>từ cấp 1</strong>.</li>
</ul>
<p>Nói cách khác, cấp 2 là “vé vào cửa” của phần lớn chương trình đại học dạy bằng tiếng Trung. Nhiều trường và khoa còn đặt yêu cầu cao hơn, hãy xem kỹ yêu cầu của khoa bạn định nộp. Danh sách giấy tờ visa đầy đủ có trong bài <a href="ho-so-xin-visa-du-hoc-dai-loan.html">Hồ sơ xin visa du học Đài Loan</a>.</p>

<h2 id="so-gio-hoc">Số giờ học chuẩn theo SC-TOP</h2>
<p>Tài liệu giới thiệu kỳ thi TOCFL (bản tiếng Anh) của SC-TOP đưa ra số giờ học tham khảo cho từng cấp:</p>
<table>
<thead><tr><th>Cấp TOCFL</th><th>CEFR</th><th>Học tại nơi nói tiếng Trung</th><th>Học tại nơi không nói tiếng Trung</th></tr></thead>
<tbody>
<tr><td>Cấp 1</td><td>A1</td><td>120–240 giờ</td><td>240–480 giờ</td></tr>
<tr><td><strong>Cấp 2</strong></td><td><strong>A2</strong></td><td><strong>240–360 giờ</strong></td><td><strong>480–720 giờ</strong></td></tr>
<tr><td>Cấp 3</td><td>B1</td><td>360–480 giờ</td><td>720–960 giờ</td></tr>
<tr><td>Cấp 4</td><td>B2</td><td>480–960 giờ</td><td>960–1.920 giờ</td></tr>
<tr><td>Cấp 5</td><td>C1</td><td>960–1.920 giờ</td><td>1.920–3.840 giờ</td></tr>
<tr><td>Cấp 6</td><td>C2</td><td>Trên 1.920 giờ</td><td>Trên 3.840 giờ</td></tr>
</tbody>
</table>
<p>Cùng tài liệu đó ghi lượng từ vựng nền tham khảo: khoảng <strong>500 từ</strong> cho cấp 1, <strong>1.000 từ</strong> cho cấp 2, <strong>2.500 từ</strong> cho cấp 3, <strong>5.000 từ</strong> cho cấp 4 và <strong>8.000 từ</strong> cho cấp 5–6.</p>
<p><strong>Đọc bảng này thế nào?</strong> Số giờ là giờ <strong>học trong khóa học tiếng Trung</strong>. Học ở Việt Nam, bạn thuộc cột “nơi không nói tiếng Trung”. Số giờ gấp đôi vì bạn ít được nghe, nói tiếng Trung ngoài lớp học.</p>

<h2 id="tu-tinh">Tự tính: bạn cần bao nhiêu tháng?</h2>
<p>Công thức đơn giản: <strong>số giờ cần học ÷ số giờ học mỗi tuần = số tuần</strong>. Lấy mốc <strong>480–720 giờ</strong> (học tại Việt Nam, bắt đầu từ con số 0):</p>
<table>
<thead><tr><th>Cường độ học</th><th>Số tuần</th><th>Quy ra tháng (khoảng)</th></tr></thead>
<tbody>
<tr><td>6 giờ/tuần (3 buổi × 2 giờ)</td><td>80–120 tuần</td><td>18–28 tháng</td></tr>
<tr><td>10 giờ/tuần</td><td>48–72 tuần</td><td>11–17 tháng</td></tr>
<tr><td>15 giờ/tuần</td><td>32–48 tuần</td><td>7–11 tháng</td></tr>
<tr><td>20 giờ/tuần (học tập trung)</td><td>24–36 tuần</td><td>6–8 tháng</td></tr>
</tbody>
</table>
<p><em>Đây là phép tính dựa trên khung giờ của SC-TOP, không phải cam kết. Người đã học tiếng Trung trước đó, hoặc biết nhiều từ Hán Việt, có thể nhanh hơn.</em></p>
<div class="callout callout--warn"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Ví dụ thực tế:</strong> một học sinh lớp 12 muốn nhập học tháng 9/2027 và bắt đầu học từ tháng 1/2027, 10 giờ/tuần. Phải khoảng 48 tuần, tức đến cuối năm 2027, mới chạm mốc tối thiểu 480 giờ. Như vậy <strong>không kịp</strong> nộp hồ sơ kỳ tháng 9/2027 với yêu cầu TOCFL cấp 2. Học sinh này nên cân nhắc hệ có năm đầu học tiếng (visa chỉ cần cấp 1) hoặc chương trình dạy bằng tiếng Anh. Xem thêm <a href="lo-trinh-du-hoc-dai-loan-ky-thang-9-2027.html">Lộ trình du học Đài Loan kỳ tháng 9/2027</a>.</p></div>

<h2 id="ke-hoach">Kế hoạch học 10 giờ/tuần để lên cấp 2</h2>
<p>Khung gợi ý cho người bắt đầu từ con số 0, học tại Việt Nam, mục tiêu khoảng 12–15 tháng. Đây là gợi ý của tác giả dựa trên mốc từ vựng của SC-TOP, bạn điều chỉnh theo lớp mình học.</p>
<table>
<thead><tr><th>Giai đoạn</th><th>Mục tiêu</th><th>Việc mỗi tuần</th></tr></thead>
<tbody>
<tr><td>Tháng 1–2</td><td>Phát âm, thanh điệu, chữ phồn thể cơ bản</td><td>6 giờ học lớp + 4 giờ luyện nghe, tập viết chữ</td></tr>
<tr><td>Tháng 3–6</td><td>Khoảng 500 từ (nền cấp 1)</td><td>Học từ mới mỗi ngày, ôn lặp lại; nghe hội thoại ngắn</td></tr>
<tr><td>Tháng 6–7</td><td>Thử sức với đề cấp 1</td><td>Làm đề mẫu trên website TOCFL, tìm phần yếu</td></tr>
<tr><td>Tháng 7–12</td><td>Khoảng 1.000 từ (nền cấp 2)</td><td>Đọc đoạn văn ngắn, nghe tin tức chậm, luyện đề theo dạng câu</td></tr>
<tr><td>Tháng 12–15</td><td>Luyện đề, đăng ký thi</td><td>Mỗi tuần 1 đề nghe + 1 đề đọc có bấm giờ</td></tr>
</tbody>
</table>
[[fig:ntnu-campus|Khuôn viên chính Đại học Sư phạm Quốc gia Đài Loan ở Đài Bắc|Học tại trung tâm Hoa ngữ ở Đài Loan, số giờ cần để lên cấp 2 theo SC-TOP chỉ khoảng một nửa so với học ở Việt Nam.]]
<p><strong>Mẹo để không “học mãi không lên”:</strong></p>
<ul>
<li><strong>Học chữ phồn thể ngay từ đầu.</strong> Đài Loan dùng chữ phồn thể; học giản thể rồi chuyển đổi sẽ tốn thêm thời gian.</li>
<li><strong>Đếm giờ học thật.</strong> Ghi lại số giờ mỗi tuần. Sau 3 tháng, bạn biết mình đang ở đâu so với mốc 480 giờ.</li>
<li><strong>Luyện nghe mỗi ngày.</strong> Học ở Việt Nam thiếu môi trường nghe, nên phần nghe thường yếu hơn phần đọc.</li>
<li><strong>Dùng tài liệu chính thức.</strong> Website TOCFL có mục đề thi mẫu (模擬試題) và danh sách từ vựng tham khảo (參考詞表).</li>
</ul>

<h2 id="hoc-o-dau">Nên học ở Việt Nam hay sang Đài Loan học tiếng?</h2>
<p>Theo bảng của SC-TOP, học tại nơi nói tiếng Trung chỉ cần <strong>khoảng một nửa</strong> số giờ. Đó là lý do nhiều bạn sang Đài Loan học tiếng ở trung tâm Hoa ngữ trước, rồi mới vào đại học.</p>
<table>
<thead><tr><th>Học ở Việt Nam</th><th>Học tại trung tâm Hoa ngữ ở Đài Loan</th></tr></thead>
<tbody>
<tr><td>Chi phí thấp hơn</td><td>Chi phí cao hơn (học phí, ăn ở)</td></tr>
<tr><td>Cần 480–720 giờ cho cấp 2</td><td>Cần 240–360 giờ cho cấp 2</td></tr>
<tr><td>Không cần visa</td><td>Phải xin visa và thẻ cư trú theo diện học tiếng</td></tr>
<tr><td>Tự giữ kỷ luật học</td><td>Lịch học dày, môi trường buộc phải nói</td></tr>
</tbody>
</table>
<p>Nhiều gia đình chọn cách kết hợp: <strong>học ở Việt Nam đến cấp 1</strong>, rồi sang Đài Loan học tiếng để lên cấp 2–3. Xem thêm bài <a href="cac-he-du-hoc-dai-loan.html">Các hệ du học Đài Loan</a>.</p>

<h2 id="hieu-lam">Những hiểu lầm hay gặp</h2>
<ul>
<li><strong>“Biết giao tiếp là thi được cấp 2.”</strong> Không hẳn. Bài thi nghe – đọc dùng chữ phồn thể; người chỉ nói được mà không đọc được chữ vẫn có thể trượt phần đọc.</li>
<li><strong>“Cấp 2 là đủ để học đại học suôn sẻ.”</strong> Cấp 2 chỉ là mức tối thiểu. Bài giảng đại học dùng nhiều thuật ngữ chuyên ngành, nhiều khoa yêu cầu cấp 3 trở lên. Đạt cấp 2 rồi vẫn nên học tiếp.</li>
<li><strong>“Học 6 tháng là chắc chắn đạt.”</strong> Sáu tháng chỉ đủ nếu học khoảng 20 giờ/tuần một cách nghiêm túc. Hãy tính theo giờ, đừng tính theo tháng.</li>
</ul>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> tài liệu giới thiệu Test of Chinese as a Foreign Language (TOCFL) của SC-TOP (tocfl.edu.tw – bảng giờ học và từ vựng theo cấp); trang “留學臺灣” của SC-TOP (ngưỡng tối thiểu cấp 2/A2); hướng dẫn thủ tục xin visa du học chính quy của Văn phòng Kinh tế và Văn hóa Đài Bắc tại Hà Nội (roc-taiwan.org). Quy định có thể thay đổi – hãy kiểm tra lại trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("TOCFL cấp 2 tương đương HSK mấy?", "Tài liệu chính thức của SC-TOP chỉ đối chiếu TOCFL với khung CEFR (cấp 2 = A2), không đưa ra bảng quy đổi sang HSK. Hãy dùng mốc CEFR khi so sánh và nộp đúng chứng chỉ trường yêu cầu."),
  ("Đã đạt cấp 1, cần thêm bao nhiêu giờ để lên cấp 2?", "Học tại Việt Nam, khung của cấp 1 là 240–480 giờ, cấp 2 là 480–720 giờ – chênh nhau khoảng 240 giờ. Số giờ thực tế tùy nền tảng của bạn."),
  ("Học chương trình đại học dạy bằng tiếng Anh có cần TOCFL không?", "Theo hướng dẫn visa của Văn phòng Đài Bắc tại Hà Nội, chương trình dạy bằng tiếng Anh yêu cầu chứng chỉ tiếng Anh (TOEFL iBT từ 26, TOEIC từ 375 hoặc IELTS từ 3.0) thay cho TOCFL. Trường có thể đặt yêu cầu cao hơn."),
  ("Khi nào nên thi thử?", "Nên làm đề mẫu khi đã học khoảng hai phần ba số giờ mục tiêu. Kết quả cho biết bạn còn yếu phần nghe hay phần đọc để điều chỉnh."),
],
},
# ---------------------------------------------------------------------------
# Bài 15 – Ký túc xá đại học Đài Loan (30/12/2026). Nguồn: bảng phí ký túc xá NTU 2026/27 (26/5/2026),
# NTU OSA thông báo kết quả ký túc xá tân sinh viên 2026–2027, NTNU Accommodation Fee (2026),
# NSYSU bảng phí phòng chung (27/4/2026), Bộ Giáo dục – Quy định sinh viên nước ngoài, Điều 16.
{
"slug": "ky-tuc-xa-dai-hoc-dai-loan",
"title": "Ký túc xá đại học Đài Loan: giá năm học 2026–2027, cách đăng ký và chi phí phát sinh",
"seo_title": "Ký túc xá Đài Loan: giá năm 2026–2027 và cách đăng ký",
"description": "Giá ký túc xá đại học Đài Loan năm học 2026–2027 theo bảng phí chính thức của NTU, NTNU, NSYSU, kèm tiền cọc, điện nước và cách đăng ký giữ chỗ.",
"category": "Cuộc sống",
"cat": "cuoc-song",
"date": "2026-12-30",
"image": "ntu-fu-bell",
"image_alt": "Chuông Phó Chung và đài phun nước trong khuôn viên Đại học Quốc gia Đài Loan",
"takeaways": [
  "Ký túc xá trường thường là lựa chọn rẻ nhất cho năm đầu. Năm học 2026–2027, phí ở NTU khoảng 7.900–13.460 Đài tệ/học kỳ, ở NTNU 6.850–26.710 Đài tệ/học kỳ tùy loại phòng.",
  "Ngoài tiền phòng còn có tiền cọc (NTU 3.600 Đài tệ; NSYSU 1.000 Đài tệ/năm), phí Internet, và ở nhiều ký túc xá còn tiền điện, nước nóng, gas theo mức dùng.",
  "Phòng phổ biến là 4 hoặc 6 người. Phòng 2 người, phòng khép kín đắt hơn rõ rệt.",
  "Kết quả xếp phòng thường có hạn xác nhận rất ngắn – NTU chỉ cho 3 ngày. Không xác nhận trong hạn coi như từ chối.",
],
"body": """
<p class="lead">Câu hỏi đầu tiên của nhiều phụ huynh khi con nhận giấy báo nhập học: “Con ở đâu, bao nhiêu tiền?”. Bài này tổng hợp <strong>bảng phí ký túc xá chính thức</strong> của ba trường lớn cho năm học 2026–2027 (năm học 115 theo lịch Đài Loan), cách đăng ký và các khoản phát sinh hay bị bỏ sót.</p>

<h2 id="truong-ho-tro">Trường có bảo đảm chỗ ở cho sinh viên quốc tế không?</h2>
<p>Quy định về sinh viên nước ngoài sang Đài Loan học của Bộ Giáo dục Đài Loan (Điều 16) yêu cầu các trường đại học chỉ định <strong>đơn vị hoặc người chuyên trách</strong> lo việc tuyển sinh, hỗ trợ và liên lạc với sinh viên nước ngoài, đồng thời tăng cường sắp xếp gia đình bản xứ (host family). Quy định này <strong>không</strong> bắt buộc trường phải bảo đảm chỗ trong ký túc xá cho mọi sinh viên. Mỗi trường có chính sách riêng, hãy đọc kỹ phần “Accommodation” trong thông báo tuyển sinh của trường bạn chọn.</p>

<h2 id="ntu">Đại học Quốc gia Đài Loan (NTU) – Đài Bắc</h2>
<p>Trích bảng phí năm học 2026/27 (thông qua ngày 26/5/2026), đơn vị Đài tệ:</p>
<table>
<thead><tr><th>Ký túc xá</th><th>Phí/học kỳ</th><th>Phí hè</th><th>Tiền cọc</th></tr></thead>
<tbody>
<tr><td>Nữ số 4</td><td>7.900</td><td>3.160</td><td>3.600</td></tr>
<tr><td>Nam số 3 / Nữ số 6</td><td>8.000</td><td>3.140 / 3.200</td><td>3.600</td></tr>
<tr><td>Nam số 1, Nữ số 1, Nữ số 2</td><td>10.000</td><td>3.940</td><td>3.600</td></tr>
<tr><td>Ký túc xá nữ tân sinh viên</td><td>11.900</td><td>4.700</td><td>3.600</td></tr>
<tr><td>Sau đại học nam số 3</td><td>12.900</td><td>5.100</td><td>3.600</td></tr>
<tr><td>Nữ số 5</td><td>13.460</td><td>5.980</td><td>3.600</td></tr>
</tbody>
</table>
<p>Thông báo kết quả xếp ký túc xá năm học 2026–2027 của NTU cho biết số tiền phải đóng gồm <strong>phí ký túc xá học kỳ, tiền cọc và phí Internet ký túc xá</strong>. Ngoài ký túc xá của trường, NTU còn có khu <strong>Prince House</strong> (vận hành theo mô hình BOT) với kết quả xét và thủ tục đóng tiền riêng.</p>

<h2 id="ntnu">Đại học Sư phạm Quốc gia Đài Loan (NTNU) – Đài Bắc</h2>
<p>Bảng phí áp dụng từ năm học 115 (2026), thông qua ngày 26/9/2025, đơn vị Đài tệ:</p>
<table>
<thead><tr><th>Ký túc xá</th><th>Loại phòng</th><th>Phí/học kỳ</th></tr></thead>
<tbody>
<tr><td>Ký túc xá số 1</td><td>6 người, có điều hòa</td><td>6.850</td></tr>
<tr><td>Ký túc xá nữ số 1 (khu nhánh)</td><td>4 người, có điều hòa</td><td>10.270</td></tr>
<tr><td>Ký túc xá số 7</td><td>4 người, khép kín</td><td>13.430</td></tr>
<tr><td>Ký túc xá số 2</td><td>4 người, có điều hòa</td><td>15.760</td></tr>
<tr><td>Ký túc xá số 2 (nam)</td><td>3 người</td><td>21.020</td></tr>
<tr><td>Ký túc xá số 2</td><td>2 người, khép kín</td><td>26.710</td></tr>
</tbody>
</table>
<div class="callout callout--warn"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg><p><strong>Chưa gồm điện nước:</strong> NTNU ghi rõ người ở phải trả thêm <strong>tiền điện phòng, nước nóng, gas</strong>; ở ký túc xá số 7 và số 2 còn có điện – nước của hệ thống bơm nhiệt và phí bảo trì <strong>50 Đài tệ/người/tháng</strong>, tính theo hóa đơn thực tế. Từ năm học 118 (2029), phí sẽ điều chỉnh 3 năm một lần theo chỉ số giá tiêu dùng.</p></div>

<h2 id="nsysu">Đại học Quốc gia Trung Sơn (NSYSU) – Cao Hùng</h2>
[[fig:kaohsiung|Sông Ái Hà ở trung tâm thành phố Cao Hùng|Cao Hùng, nơi có Đại học Quốc gia Trung Sơn – giá ký túc xá chia theo từng học kỳ và kỳ hè.]]
<p>Bảng phí phòng ở chung (phòng tắm dùng chung) thông qua ngày 27/4/2026, đơn vị Đài tệ/giường:</p>
<table>
<thead><tr><th>Khu</th><th>Học kỳ 1</th><th>Học kỳ 2</th><th>Hè</th></tr></thead>
<tbody>
<tr><td>Tòa A, B, E, F; làng Wuling I, II, IV</td><td>10.800</td><td>9.700</td><td>4.300</td></tr>
<tr><td>Tòa C</td><td>11.900</td><td>10.600</td><td>4.800</td></tr>
<tr><td>Tòa H, L</td><td>14.700</td><td>12.300</td><td>5.800</td></tr>
<tr><td>Tòa D, G</td><td>15.500</td><td>13.950</td><td>6.300</td></tr>
<tr><td>Làng Wuling III</td><td>16.900</td><td>15.200</td><td>7.000</td></tr>
<tr><td>Ký túc xá quốc tế</td><td>20.400</td><td>18.200</td><td>8.600</td></tr>
</tbody>
</table>
<p>NSYSU ghi chú: phí học kỳ 1 <strong>đã gồm ở lại kỳ nghỉ đông</strong>; phí mỗi học kỳ đã gồm 200 Đài tệ phí điện nhẹ (mạng); tiền cọc <strong>1.000 Đài tệ/năm học</strong>, đóng cùng phí ký túc xá. Các tòa <strong>không có thang máy</strong>, trừ tòa H và L.</p>

<h2 id="mot-nam-bao-nhieu">Một năm ở ký túc xá tốn bao nhiêu?</h2>
<p>Ví dụ tính nhanh cho một sinh viên ở phòng 10.000 Đài tệ/học kỳ tại NTU:</p>
<table>
<thead><tr><th>Khoản</th><th>Số tiền (Đài tệ)</th></tr></thead>
<tbody>
<tr><td>Phí 2 học kỳ</td><td>20.000</td></tr>
<tr><td>Ở lại hè (nếu cần)</td><td>3.940</td></tr>
<tr><td>Tiền cọc</td><td>3.600</td></tr>
<tr><td>Phí Internet ký túc xá</td><td>Theo thông báo của trường</td></tr>
</tbody>
</table>
<p>Như vậy tiền phòng cả năm khoảng <strong>20.000–24.000 Đài tệ</strong>, chưa kể tiền cọc và phí Internet. Hãy so với giá thuê phòng thực tế quanh trường trước khi quyết định. Các khoản chi khác của năm đầu xem trong bài <a href="chi-phi-du-hoc-dai-loan.html">Chi phí du học Đài Loan</a>.</p>

<h2 id="dang-ky">Cách đăng ký ký túc xá</h2>
<p>Quy trình mỗi trường khác nhau. Lấy ví dụ NTU với tân sinh viên năm học 2026–2027:</p>
<ol>
<li><strong>Đăng ký nguyện vọng ở ký túc xá</strong> trên hệ thống của trường sau khi trúng tuyển.</li>
<li><strong>Xem kết quả xếp phòng.</strong> NTU công bố kết quả ngày <strong>26/8/2026</strong>.</li>
<li><strong>Xác nhận nhận phòng.</strong> Bấm “Xác nhận nhận phòng” hoặc “Từ chối” trước <strong>12 giờ trưa thứ Bảy 29/8/2026</strong>. Không chọn trong hạn <strong>coi như từ chối</strong>.</li>
<li><strong>Tải hóa đơn và đóng tiền</strong> trước khi nhận phòng.</li>
<li><strong>Lỡ hạn đăng ký?</strong> NTU cho đăng ký <strong>danh sách chờ</strong> bằng biểu mẫu trực tuyến kèm giấy tờ.</li>
</ol>
<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Mẹo:</strong> thông báo thường gửi qua email trường hoặc email đăng ký. Hãy kiểm tra email mỗi ngày trong tháng 7–8; nhiều bạn mất chỗ chỉ vì không đọc email kịp.</p></div>

<h2 id="can-biet">Ở ký túc xá cần biết gì?</h2>
<ul>
<li><strong>Phòng chung nhiều người.</strong> Phòng 4–6 người là phổ biến; chuẩn bị tinh thần chia sẻ không gian và giờ giấc.</li>
<li><strong>Nội quy riêng.</strong> Mỗi ký túc xá có quy định về nấu ăn, khách thăm, giờ giấc, dùng điện. Đọc kỹ khi nhận phòng.</li>
<li><strong>Kỳ hè tính riêng.</strong> Muốn ở lại hè phải đăng ký và đóng phí hè.</li>
<li><strong>Địa chỉ cư trú.</strong> Xác nhận ký túc xá dùng làm giấy tờ chứng minh chỗ ở khi xin thẻ cư trú; chuyển chỗ ở thì phải đăng ký đổi địa chỉ trong hạn. Xem bài <a href="the-cu-tru-arc-du-hoc-sinh-dai-loan.html">Thẻ cư trú ARC cho du học sinh</a>.</li>
</ul>

<h2 id="ktx-hay-thue-nha">Nên ở ký túc xá hay thuê nhà?</h2>
<table>
<thead><tr><th>Tiêu chí</th><th>Ký túc xá</th><th>Thuê nhà ngoài</th></tr></thead>
<tbody>
<tr><td>Chi phí</td><td>Thấp, giá công khai</td><td>Thường cao hơn, thêm tiền cọc theo hợp đồng</td></tr>
<tr><td>Thủ tục</td><td>Đơn giản, qua trường</td><td>Hợp đồng, cần đọc kỹ điều khoản</td></tr>
<tr><td>Tự do</td><td>Ít hơn (nội quy)</td><td>Nhiều hơn</td></tr>
<tr><td>An toàn, hỗ trợ</td><td>Có quản lý, gần trường</td><td>Tùy chủ nhà</td></tr>
</tbody>
</table>
<p>Lời khuyên: <strong>năm đầu nên ở ký túc xá</strong> để quen môi trường và tiết kiệm. Từ năm hai, khi đã hiểu khu vực, có thể cân nhắc thuê ngoài. Đọc thêm <a href="cuoc-song-du-hoc-sinh-dai-loan.html">Cuộc sống du học sinh tại Đài Loan</a>.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> bảng phí ký túc xá năm học 2026/27 của Đại học Quốc gia Đài Loan (aca.ntu.edu.tw) và thông báo kết quả ký túc xá tân sinh viên 2026–2027 (osa_dorm.ntu.edu.tw); Student Accommodation Fee (2026) của Đại học Sư phạm Quốc gia Đài Loan (dorm.sa.ntnu.edu.tw); bảng phí phòng ở chung của Đại học Quốc gia Trung Sơn (nsysu.edu.tw); Quy định về sinh viên nước ngoài sang Đài Loan học của Bộ Giáo dục (edu.law.moe.gov.tw). Phí có thể thay đổi theo năm học – hãy kiểm tra lại trên trang của trường.</p></div>

[[cta]]
""",
"faq": [
  ("Sinh viên quốc tế có được ưu tiên ký túc xá không?", "Tùy chính sách từng trường; quy định của Bộ Giáo dục không đặt mức ưu tiên chung. Hãy hỏi phòng quốc tế của trường ngay khi nhận giấy báo nhập học."),
  ("Giá trong bảng đã gồm điện nước chưa?", "Không phải lúc nào cũng gồm. Ví dụ NTNU tính riêng tiền điện, nước nóng, gas theo hóa đơn. Hãy đọc phần ghi chú dưới bảng phí của trường bạn."),
  ("Tiền cọc có được trả lại không?", "Điều kiện hoàn cọc do quy định ký túc xá của từng trường đặt ra. Hãy hỏi rõ khi nhận phòng và giữ biên lai."),
  ("Học viên trung tâm Hoa ngữ có được ở ký túc xá không?", "Tùy từng trường. Hãy hỏi trực tiếp trung tâm Hoa ngữ trước khi đăng ký học và chuẩn bị phương án thuê nhà nếu trung tâm không có chỗ."),
],
},# Bài mới (2026-12-30) – hoc-phi-dai-hoc-dai-loan-cong-lap-tu-thuc
{
"slug": "hoc-phi-dai-hoc-dai-loan-cong-lap-tu-thuc",
"title": "Học phí đại học Đài Loan cho sinh viên quốc tế: công lập và tư thục chênh nhau bao nhiêu?",
"seo_title": "Học phí đại học Đài Loan 2026–2027: công lập vs tư thục",
"description": "Với sinh viên quốc tế, trường công Đài Loan không rẻ hơn tư thục bao nhiêu. Năm 2026–2027: NTU 50.460–79.120, Yuan Ze 47.879–56.239 Đài tệ/kỳ.",
"category": "Chi phí",
"cat": "chi-phi",
"date": "2026-12-30",
"image": "ntu-library",
"image_alt": "Thư viện chính Đại học Quốc gia Đài Loan (NTU) với kiến trúc gạch đỏ",
"takeaways": [
  "Ở Đài Loan, sinh viên quốc tế đóng học phí theo biểu phí dành cho sinh viên nước ngoài, khác với sinh viên Đài Loan.",
  "Theo quy định của Bộ Giáo dục Đài Loan, biểu phí cho sinh viên nước ngoài không được thấp hơn mức của trường tư thục cùng cấp. Vì vậy, học trường công lập không rẻ hơn nhiều như nhiều người nghĩ.",
  "Số liệu năm học 2026–2027: NTU (công lập) khoảng 50.460–79.120 Đài tệ/học kỳ cho hệ cử nhân; Yuan Ze (tư thục) khoảng 47.879–56.239 Đài tệ/học kỳ.",
  "Học phí thay đổi mạnh theo ngành: y khoa, kỹ thuật đắt hơn khoa học xã hội.",
],
"body": """
<p class="lead">Nhiều phụ huynh Việt Nam quen nghĩ "trường công rẻ, trường tư đắt". Ở Đài Loan, điều này đúng với sinh viên bản địa, nhưng <strong>không hẳn đúng với sinh viên quốc tế</strong>. Bài này giải thích lý do và đưa số liệu học phí thật của năm học 2026–2027 (năm học 115 theo lịch Đài Loan).</p>

<h2 id="hoc-phi-dai-loan-gom-nhung">Học phí Đài Loan gồm những gì?</h2>

<p>Hóa đơn học phí ở Đài Loan thường chia thành:</p>

<ul>
<li><strong>Học phí (學費)</strong>: tiền dạy học.</li>
<li><strong>Tạp phí (雜費)</strong>: chi phí cơ sở vật chất, hoạt động.</li>
<li>Hai khoản cộng lại gọi là <strong>học tạp phí (學雜費)</strong>, đóng mỗi học kỳ. Một năm có 2 học kỳ.</li>
<li><strong>Phí theo tín chỉ (學分費)</strong>: áp dụng cho một số hệ (thường là sau đại học, hoặc khi học kéo dài).</li>
<li>Các khoản khác: bảo hiểm, phí Internet, phí khám sức khỏe tân sinh viên…</li>
</ul>

<p>Khi so sánh trường, hãy so <strong>tổng học tạp phí mỗi học kỳ</strong>, không chỉ so dòng "học phí".</p>

<h2 id="vi-sao-truong-cong-khong-re">Vì sao trường công không rẻ hơn nhiều với sinh viên quốc tế?</h2>

<p>Điều 21 của Quy định về sinh viên nước ngoài sang Đài Loan học (外國學生來臺就學辦法) chia sinh viên nước ngoài thành 3 nhóm khi thu phí:</p>

<ol>
<li>Sinh viên nhập học như học sinh Đài Loan, <strong>người nhận học bổng Đài Loan của Bộ Ngoại giao</strong> do cơ quan đại diện giới thiệu, và người có <strong>thường trú</strong> tại Đài Loan: đóng theo <strong>mức của sinh viên Đài Loan</strong>.</li>
<li>Sinh viên vào học theo <strong>thỏa thuận hợp tác giáo dục</strong>: đóng theo thỏa thuận.</li>
<li><strong>Các sinh viên nước ngoài còn lại</strong> (phần lớn du học sinh Việt Nam): đóng theo <strong>biểu phí dành cho sinh viên nước ngoài</strong> của trường, và <strong>không được thấp hơn mức thu của trường tư thục cùng cấp</strong>.</li>
</ol>

<p>Vì vậy, trường công lập thường thu sinh viên quốc tế mức cao gần gấp đôi sinh viên bản địa, đưa học phí lên ngang trường tư.</p>

<h2 id="vi-du-1-dai-hoc-quoc">Ví dụ 1: Đại học Quốc lập Đài Loan (NTU) – công lập</h2>

<p>Theo bảng phí năm học 2026–2027 của NTU (thông qua ngày 26/5/2026), mức học tạp phí mỗi học kỳ cho <strong>sinh viên quốc tế hệ cử nhân nhập học từ năm học 2011 trở đi</strong> như sau (đơn vị Đài tệ):</p>

<table>
<thead><tr><th>Nhóm ngành</th><th>Sinh viên quốc tế</th><th>Sinh viên Đài Loan (để so sánh)</th></tr></thead>
<tbody>
<tr><td>Văn, Khoa học xã hội, Luật</td><td>50.460</td><td>25.230</td></tr><tr><td>Khoa học tự nhiên, Sinh học – Nông nghiệp</td><td>58.520</td><td>29.260</td></tr><tr><td>Kỹ thuật, Điện – CNTT, Thiết kế sáng tạo, Y tế công cộng</td><td>58.940</td><td>29.470</td></tr><tr><td>Y khoa (khoa Y – chuyên ngành bác sĩ đa khoa)</td><td>79.120</td><td>39.560</td></tr>
</tbody>
</table>

<p>Có thể thấy, sinh viên quốc tế đóng <strong>khoảng gấp đôi</strong> sinh viên Đài Loan. Riêng người nhận <strong>học bổng Đài Loan của Bộ Ngoại giao</strong> và người có thường trú được đóng theo mức của sinh viên Đài Loan.</p>

<h2 id="vi-du-2-dai-hoc-yuan">Ví dụ 2: Đại học Yuan Ze – tư thục</h2>

<p>Theo bảng học tạp phí năm học 2026–2027 dành cho <strong>sinh viên nước ngoài</strong> của Đại học Yuan Ze (Đào Viên), mỗi học kỳ (đã gồm 199 Đài tệ bảo hiểm):</p>

<table>
<thead><tr><th>Khoa</th><th>Năm nhất</th><th>Năm 2–4</th></tr></thead>
<tbody>
<tr><td>Kỹ thuật, CNTT, Điện – Viễn thông</td><td>56.239</td><td>55.729</td></tr><tr><td>Quản trị</td><td>49.109</td><td>48.599</td></tr><tr><td>Văn</td><td>48.389</td><td>47.879</td></tr><tr><td>Y tế – Điều dưỡng</td><td>56.239</td><td>55.729</td></tr>
</tbody>
</table>

<h2 id="so-sanh-nhanh-cong-lap-va">So sánh nhanh: công lập và tư thục</h2>

<table>
<thead><tr><th>Ngành</th><th>NTU (công lập)</th><th>Yuan Ze (tư thục)</th></tr></thead>
<tbody>
<tr><td>Kỹ thuật / CNTT</td><td>58.940</td><td>56.239 (năm nhất)</td></tr><tr><td>Văn / Xã hội</td><td>50.460</td><td>48.389 (năm nhất)</td></tr>
</tbody>
</table>

<p><strong>Kết luận:</strong> chênh lệch giữa trường công top đầu và trường tư trong ví dụ này chỉ khoảng <strong>2.000–3.000 Đài tệ mỗi học kỳ</strong>. Đừng chọn trường chỉ vì "công lập chắc rẻ hơn". Hãy so <strong>chất lượng ngành học, học bổng và chi phí sinh hoạt</strong> của thành phố.</p>

<p><em>Lưu ý: đây chỉ là hai trường ví dụ. Mức phí của các trường khác có thể cao hoặc thấp hơn. Luôn tra biểu phí chính thức của trường bạn chọn cho đúng năm nhập học.</em></p>

<h2 id="hoc-phi-ca-khoa-cu-nhan">Học phí cả khóa cử nhân là bao nhiêu?</h2>

<p>Ví dụ ngành Kỹ thuật ở NTU với mức năm học 2026–2027:</p>

<ul>
<li>1 học kỳ: 58.940 Đài tệ</li>
<li>1 năm (2 học kỳ): <strong>117.880 Đài tệ</strong></li>
<li>4 năm: khoảng <strong>471.520 Đài tệ</strong>, chưa tính việc trường có thể điều chỉnh phí qua các năm.</li>
</ul>

<p>Ngoài học phí, bạn còn cần tính <strong>ký túc xá, ăn uống, bảo hiểm y tế, sách vở, đi lại</strong>. Xem bài <a href="chi-phi-du-hoc-dai-loan.html">Chi phí du học Đài Loan</a> và dùng <a href="../tinh-chi-phi.html">công cụ tính chi phí</a> để ước tính tổng ngân sách.</p>

<h2 id="cach-giam-hoc-phi">Cách giảm học phí</h2>

<ul>
<li><strong>Học bổng của trường.</strong> Nhiều trường miễn học phí cho sinh viên quốc tế giỏi. Ví dụ, NTNU có học bổng sinh viên quốc tế miễn học tạp phí năm đầu cho hệ cử nhân; NTNU yêu cầu nộp đơn học bổng <strong>cùng lúc với hồ sơ nhập học</strong>.</li>
<li><strong>Học bổng Bộ Giáo dục Đài Loan (MOE).</strong> Theo trang học bổng của NTNU, học bổng MOE gồm <strong>sinh hoạt phí hàng tháng</strong> (15.000 Đài tệ cho cử nhân, 20.000 cho thạc sĩ, tiến sĩ) và <strong>miễn một phần học phí</strong> mỗi học kỳ.</li>
<li><strong>Chọn ngành phù hợp ngân sách.</strong> Cùng một trường, ngành xã hội rẻ hơn ngành kỹ thuật, y khoa.</li>
</ul>

<p>Xem bài <a href="hoc-bong-du-hoc-dai-loan.html">Học bổng du học Đài Loan</a> và <a href="hoc-bong-cua-truong-dai-hoc-dai-loan.html">Học bổng của trường đại học Đài Loan</a> để biết thêm.</p>

<h2 id="nhung-diem-de-nham">Những điểm dễ nhầm</h2>

<ul>
<li><strong>Đọc nhầm dòng phí.</strong> Bảng phí của trường Đài Loan thường có nhiều dòng: sinh viên bản địa, Hoa kiều, sinh viên quốc tế, sinh viên vào trước một năm nào đó. Hãy tìm đúng dòng <strong>國際學位生 / 外籍生 (sinh viên quốc tế)</strong>.</li>
<li><strong>Nhầm học kỳ với năm học.</strong> Số trong bảng là <strong>mỗi học kỳ</strong>. Nhân 2 để ra mỗi năm.</li>
<li><strong>Quên phí phát sinh.</strong> Phí tín chỉ, bảo hiểm, phí mạng… không lớn nhưng cộng lại đáng kể.</li>
<li><strong>Quy đổi sai tỷ giá.</strong> Học phí thu bằng Đài tệ. Hãy dùng tỷ giá ngân hàng tại thời điểm nộp tiền.</li>
</ul>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Bộ Giáo dục Đài Loan – Quy định về sinh viên nước ngoài sang Đài Loan học (外國學生來臺就學辦法), Điều 21 (edu.law.moe.gov.tw); Đại học Quốc lập Đài Loan (NTU) – Bảng phí năm học 115 (2026–2027), hệ cử nhân (ntuinfo.ntu.edu.tw); Đại học Yuan Ze – Học tạp phí năm học 115 (sinh viên nước ngoài và Đại lục) (yzu.edu.tw); Đại học Sư phạm Quốc lập Đài Loan (NTNU) – Trang học bổng cho sinh viên quốc tế (bds.oia.ntnu.edu.tw). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Sinh viên Việt Nam có được đóng học phí như sinh viên Đài Loan không?", "Có, nếu thuộc nhóm được Điều 21 cho phép: ví dụ người nhận học bổng Đài Loan của Bộ Ngoại giao do cơ quan đại diện giới thiệu, hoặc người có thường trú. Đa số du học sinh tự túc đóng theo biểu phí sinh viên nước ngoài."),
  ("Học phí có tăng mỗi năm không?", "Biểu phí do trường công bố theo từng năm học. Bảng phí bài này dẫn là của năm học 2026–2027. Khi lập kế hoạch 4 năm, nên dự phòng thêm một khoản cho khả năng điều chỉnh."),
  ("Học phí đóng khi nào?", "Thường đóng trước hoặc khi đăng ký nhập học mỗi học kỳ. Trường gửi hóa đơn qua hệ thống của trường. Hãy hỏi phòng quốc tế về cách đóng từ nước ngoài cho học kỳ đầu."),
],
},
# Bài mới (2026-12-30) – hoc-thac-si-tai-dai-loan
{
"slug": "hoc-thac-si-tai-dai-loan",
"title": "Học thạc sĩ tại Đài Loan kỳ tháng 9/2027: hồ sơ, lịch nộp và học bổng",
"seo_title": "Học thạc sĩ Đài Loan kỳ 9/2027: hồ sơ, lịch nộp, học bổng",
"description": "Hướng dẫn học thạc sĩ tại Đài Loan kỳ tháng 9/2027: lịch nhận hồ sơ của NCKU, NCCU, Taipei Tech; giấy tờ cần có; yêu cầu ngoại ngữ cho visa và học bổng nộp kèm.",
"category": "Chương trình",
"cat": "chuong-trinh",
"date": "2026-12-30",
"image": "ncku-campus",
"image_alt": "Bãi cỏ và hàng cây cổ thụ trong khuôn viên Đại học Thành Công, Đài Nam",
"takeaways": [
  "Sinh viên quốc tế nộp hồ sơ thẳng vào từng trường, không qua kỳ thi chung. Mỗi trường có cổng nộp online và hạn riêng.",
  "Kỳ tháng 9/2027, nhiều trường đã mở cổng: NCKU 11/12/2026 – 3/3/2027; Taipei Tech 1/12/2026 – 10/3/2027; NCCU 19/1/2027 – 4/3/2027.",
  "Hồ sơ thạc sĩ thường gồm: bằng đại học, bảng điểm, kế hoạch học tập, CV/tự giới thiệu, thư giới thiệu, chứng minh tài chính, chứng chỉ ngoại ngữ.",
  "Visa du học yêu cầu TOCFL cấp 2 (chương trình tiếng Trung) hoặc chứng chỉ tiếng Anh tối thiểu (chương trình tiếng Anh), theo hướng dẫn của Văn phòng Đài Bắc tại Hà Nội.",
],
"body": """
<p class="lead">Thạc sĩ là bậc học được nhiều người Việt chọn khi sang Đài Loan: thời gian ngắn (học bổng thạc sĩ của NCKU, ví dụ, tính tối đa 2 năm), có chương trình dạy bằng tiếng Anh, và có cơ chế ở lại làm việc sau tốt nghiệp. Bài này giúp bạn chuẩn bị hồ sơ cho <strong>kỳ nhập học tháng 9/2027</strong> dựa trên thông báo chính thức của các trường.</p>

<h2 id="ai-duoc-nop-ho-so-dien">Ai được nộp hồ sơ diện sinh viên quốc tế?</h2>

<p>Theo Quy định về sinh viên nước ngoài sang Đài Loan học của Bộ Giáo dục Đài Loan, người <strong>có quốc tịch nước ngoài và chưa từng có quốc tịch Trung Hoa Dân Quốc</strong> được nộp hồ sơ theo diện sinh viên quốc tế, trực tiếp vào trường.</p>

<p>Một số điểm cần biết:</p>

<ul>
<li>Mỗi người chỉ được nộp theo diện này <strong>một lần</strong> để vào Đài Loan học. Nhưng nếu đã <strong>hoàn thành bậc học</strong> ở trường đó, bạn được nộp tiếp <strong>thạc sĩ trở lên</strong> theo quy định của từng trường.</li>
<li>Đã tốt nghiệp đại học <strong>tại Đài Loan</strong>: dùng bằng và bảng điểm của trường Đài Loan để nộp thạc sĩ.</li>
<li>Sinh viên nước ngoài <strong>không được học</strong> các lớp chỉ dạy buổi tối, cuối tuần, hoặc lớp thạc sĩ dành cho người đi làm, trừ khi đã có cư trú hợp pháp tại Đài Loan hoặc lớp được Bộ Giáo dục duyệt riêng.</li>
</ul>

<h2 id="lich-nop-ho-so-ky-thang">Lịch nộp hồ sơ kỳ tháng 9/2027 ở một số trường</h2>

<table>
<thead><tr><th>Trường</th><th>Nhận hồ sơ</th><th>Công bố kết quả</th><th>Ghi chú</th></tr></thead>
<tbody>
<tr><td>Đại học Quốc lập Thành Công (NCKU)</td><td>11/12/2026 – 3/3/2027</td><td>25/5/2027 (kết quả nhập học và học bổng)</td><td>Giấy báo nhập học gửi cuối tháng 6/2027</td></tr><tr><td>Đại học Khoa học Kỹ thuật Quốc lập Đài Bắc (Taipei Tech)</td><td>1/12/2026 – 10/3/2027</td><td>Cuối tháng 4/2027</td><td>Khai giảng đầu tháng 9/2027</td></tr><tr><td>Đại học Quốc lập Chính trị (NCCU)</td><td>19/1/2027 – 4/3/2027 (17:00 giờ Đài Loan)</td><td>—</td><td>Hồ sơ thiếu sau 23/3/2027 bị coi là không hợp lệ</td></tr>
</tbody>
</table>

<p>Các trường khác thường có lịch tương tự (tháng 12 đến tháng 3). Hãy vào trang tuyển sinh sinh viên quốc tế (International Admission) của trường bạn chọn để xem chính xác.</p>

<p><strong>Lưu ý:</strong> Ở NCKU, mỗi người chỉ được tạo <strong>một tài khoản</strong> và chọn <strong>tối đa 3 khoa</strong>. Ở Taipei Tech, mỗi người được chọn <strong>tối đa 2 chương trình</strong>. Taipei Tech nhấn mạnh: <strong>đóng phí xong chưa phải là nộp xong</strong>, phải bấm nộp chính thức trước hạn.</p>

<h2 id="ho-so-thac-si-gom-nhung">Hồ sơ thạc sĩ gồm những gì?</h2>

<p>Danh sách dưới đây tổng hợp từ trang tuyển sinh của NCKU và Taipei Tech. Mỗi khoa có thể yêu cầu thêm.</p>

<table>
<thead><tr><th>Giấy tờ</th><th>Ghi chú</th></tr></thead>
<tbody>
<tr><td>Đơn đăng ký online</td><td>Điền trên cổng tuyển sinh của trường</td></tr><tr><td>Bằng đại học</td><td>Bản dịch tiếng Anh/Trung; có thể cần hợp pháp hóa</td></tr><tr><td>Bảng điểm chính thức</td><td>Toàn khóa đại học</td></tr><tr><td>Kế hoạch học tập (Study Plan)</td><td>Taipei Tech yêu cầu cho thạc sĩ</td></tr><tr><td>CV / tự giới thiệu (Autobiography)</td><td>Nêu quá trình học, kinh nghiệm, lý do chọn ngành</td></tr><tr><td>Thư giới thiệu</td><td>NCKU: <strong>ít nhất 2 thư</strong>; Taipei Tech: <strong>1 thư</strong></td></tr><tr><td>Chứng minh tài chính</td><td>Taipei Tech: tối thiểu <strong>150.000 Đài tệ</strong></td></tr><tr><td>Chứng chỉ ngoại ngữ</td><td>Theo yêu cầu của từng khoa</td></tr><tr><td>Video tự giới thiệu</td><td>Taipei Tech yêu cầu</td></tr><tr><td>Bản cam kết (Declaration)</td><td>NCKU có mẫu riêng</td></tr>
</tbody>
</table>

<p><strong>Thư giới thiệu ở NCKU</strong> có thể nộp theo 3 cách: tự tải lên hệ thống; người giới thiệu tải lên qua đường link trong email thông báo; hoặc người giới thiệu gửi thẳng cho trường.</p>

<p><strong>Mẹo:</strong> Taipei Tech khuyên chuẩn bị xong giấy tờ <strong>ít nhất 2 tuần trước hạn</strong>, vì giấy tờ công chứng có thể mất vài tuần. Với người Việt, thời gian dịch thuật và hợp pháp hóa bằng cấp cũng cần tính vào.</p>

<h2 id="yeu-cau-ngoai-ngu-khi-xin">Yêu cầu ngoại ngữ khi xin visa</h2>

<p>Ngoài yêu cầu của trường, khi xin visa du học, Văn phòng Kinh tế và Văn hóa Đài Bắc tại Hà Nội yêu cầu:</p>

<table>
<thead><tr><th>Chương trình</th><th>Yêu cầu tối thiểu cho visa</th></tr></thead>
<tbody>
<tr><td>Dạy bằng tiếng Trung</td><td>TOCFL <strong>từ cấp 2</strong></td></tr><tr><td>Dạy bằng tiếng Anh</td><td>TOEFL iBT 26 / pBT 385, hoặc TOEIC 375, hoặc IELTS 3.0</td></tr>
</tbody>
</table>

<p>Đây là mức tối thiểu để xin visa. <strong>Yêu cầu của khoa thường cao hơn nhiều.</strong> Hãy xem kỹ yêu cầu trong thông báo tuyển sinh của khoa.</p>

<h2 id="hoc-bong-nop-kem-ho-so">Học bổng nộp kèm hồ sơ nhập học</h2>

<p>Một điểm khác biệt quan trọng: nhiều học bổng của trường <strong>xét cùng lúc với hồ sơ nhập học</strong>, không có đợt nộp riêng.</p>

<ul>
<li><strong>NCKU</strong> – Học bổng Sinh viên quốc tế xuất sắc (áp dụng cho tân sinh viên từ năm học 2026–2027): thạc sĩ được <strong>miễn học tạp phí</strong> (gồm phí tín chỉ cơ bản), <strong>sinh hoạt phí hàng tháng do từng khoa quyết định</strong>. Không cần đơn riêng; ứng viên thạc sĩ phải <strong>phỏng vấn</strong> với khoa (trực tiếp hoặc online). Người hoãn nhập học sẽ <strong>mất học bổng</strong>.</li>
<li><strong>NCKU</strong> lưu ý: về nguyên tắc <strong>không được nhận cùng lúc</strong> học bổng của các cơ quan chính phủ Đài Loan và học bổng của NCKU.</li>
<li><strong>Taipei Tech</strong>: có một số học bổng yêu cầu <strong>nộp cùng lúc với hồ sơ nhập học</strong>.</li>
<li><strong>Học bổng Bộ Giáo dục Đài Loan (MOE)</strong>: nộp qua Văn phòng Đài Bắc tại Việt Nam. Năm 2026, TECO TP.HCM nhận hồ sơ từ 1/2 đến 31/3/2026; lịch năm 2027 cần chờ thông báo mới. Xem bài <a href="hoc-bong-du-hoc-dai-loan.html">Học bổng du học Đài Loan</a> và <a href="hoc-bong-cua-truong-dai-hoc-dai-loan.html">Học bổng của trường đại học Đài Loan</a>.</li>
</ul>

<h2 id="lo-trinh-goi-y-cho-ky">Lộ trình gợi ý cho kỳ tháng 9/2027</h2>

<table>
<thead><tr><th>Thời điểm</th><th>Việc cần làm</th></tr></thead>
<tbody>
<tr><td>Tháng 12/2026 – 1/2027</td><td>Chọn 3–5 trường, đọc thông báo tuyển sinh; liên hệ người viết thư giới thiệu</td></tr><tr><td>Tháng 1 – 2/2027</td><td>Hoàn thiện kế hoạch học tập, CV; dịch và hợp pháp hóa bằng, bảng điểm</td></tr><tr><td>Trước hạn mỗi trường (tháng 3/2027)</td><td>Nộp hồ sơ online, đóng phí, bấm nộp chính thức</td></tr><tr><td>Tháng 4 – 5/2027</td><td>Phỏng vấn (nếu có), nhận kết quả</td></tr><tr><td>Tháng 6 – 7/2027</td><td>Nhận giấy báo, khám sức khỏe, xin visa</td></tr><tr><td>Tháng 8 – 9/2027</td><td>Sang Đài Loan, nhập học, xin thẻ cư trú ARC trong 30 ngày</td></tr>
</tbody>
</table>

<p>Xem thêm bài <a href="lo-trinh-du-hoc-dai-loan-ky-thang-9-2027.html">Lộ trình du học Đài Loan kỳ tháng 9/2027</a> để có lịch chi tiết.</p>

<h2 id="co-nen-lien-he-giao-su">Có nên liên hệ giáo sư trước không?</h2>

<p>Học thạc sĩ theo hướng nghiên cứu cần <strong>giáo sư hướng dẫn</strong> luận văn. Ở NCKU, học bổng tiến sĩ cho khóa nhập học 2024–2026 từng có phần sinh hoạt phí do <strong>giáo sư hướng dẫn đóng góp</strong>, cho thấy vai trò của giáo sư khá lớn. Theo kinh nghiệm của tác giả, gửi email ngắn gọn giới thiệu bản thân và hướng nghiên cứu cho giáo sư phù hợp là việc nên làm, đặc biệt với ngành kỹ thuật, khoa học. Đây không phải điều kiện bắt buộc trong các nguồn chính thức bài này tham khảo.</p>

<p>Khi viết email: nêu rõ bạn đã đọc bài báo nào của giáo sư, vì sao quan tâm, đính kèm CV. Đừng gửi hàng loạt một nội dung cho nhiều giáo sư.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> NCKU – Lịch tuyển sinh sinh viên quốc tế kỳ Fall 2027 / Spring 2028 (oia.ncku.edu.tw); NCKU – Trang nộp hồ sơ (cách nộp, thư giới thiệu, mẫu biểu) (oia.ncku.edu.tw); NCKU – Học bổng cho sinh viên quốc tế (cập nhật 16/12/2026) (oia.ncku.edu.tw); NCCU – Quy trình nộp hồ sơ sinh viên quốc tế 2027 (nccuadmission.nccu.edu.tw); Taipei Tech – Trang tuyển sinh sinh viên quốc tế (lịch, giấy tờ) (oia.ntut.edu.tw); Bộ Giáo dục Đài Loan – Quy định về sinh viên nước ngoài sang Đài Loan học, Điều 2, 4, 8, 10 (edu.law.moe.gov.tw); Văn phòng Kinh tế và Văn hóa Đài Bắc tại Việt Nam – Hướng dẫn thủ tục xin visa du học chính quy (roc-taiwan.org); Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Hướng dẫn xin học bổng Đài Loan (MOE) năm 2026 (roc-taiwan.org); Sở Di dân Đài Loan – Hướng dẫn nộp hồ sơ cư trú online cho sinh viên nước ngoài (hạn 30 ngày sau nhập cảnh) (immigration.gov.tw). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Có cần thi đầu vào không?", "Với diện sinh viên quốc tế, các trường chủ yếu xét hồ sơ. Một số khoa có thêm phỏng vấn (như phỏng vấn học bổng ở NCKU). Thông báo tuyển sinh của khoa sẽ ghi rõ."),
  ("Tốt nghiệp đại học loại trung bình có nộp được không?", "Các trường không công bố một ngưỡng điểm chung trong nguồn bài này tham khảo. Hồ sơ được đánh giá tổng thể: điểm, kế hoạch học tập, thư giới thiệu, kinh nghiệm. Điểm thấp thì nên bù bằng kế hoạch học tập thuyết phục và kinh nghiệm liên quan."),
  ("Học xong thạc sĩ có được ở lại làm việc không?", "Có cơ chế cho sinh viên quốc tế tốt nghiệp ở lại tìm việc và làm việc. Xem bài Ở lại Đài Loan làm việc sau tốt nghiệp."),
],
},
# Bài mới (2026-12-30) – hoc-bong-cua-truong-dai-hoc-dai-loan
{
"slug": "hoc-bong-cua-truong-dai-hoc-dai-loan",
"title": "Học bổng của trường đại học Đài Loan cho sinh viên quốc tế: loại nào, xin thế nào?",
"seo_title": "Học bổng trường đại học Đài Loan: cách xin cho người Việt",
"description": "Học bổng do chính trường đại học Đài Loan cấp: miễn học phí, sinh hoạt phí. Ví dụ NCKU, NTNU năm 2026–2027, cách xét cùng hồ sơ và điều kiện giữ.",
"category": "Học bổng",
"cat": "hoc-bong",
"date": "2026-12-30",
"image": "ntnu-campus",
"image_alt": "Các tòa nhà chính trong khuôn viên Đại học Sư phạm Quốc gia Đài Loan (NTNU), Đài Bắc",
"takeaways": [
  "Ngoài học bổng của Bộ Giáo dục (MOE) và Bộ Ngoại giao, các trường đại học Đài Loan tự cấp học bổng cho sinh viên quốc tế. Quy định của Bộ Giáo dục cho phép trường tự trích kinh phí lập học bổng.",
  "Hình thức phổ biến: miễn học phí/học tạp phí và sinh hoạt phí hàng tháng.",
  "Nhiều học bổng trường xét cùng lúc với hồ sơ nhập học, không có đơn riêng. Nộp hồ sơ nhập học muộn là mất luôn cơ hội học bổng.",
  "Thường không được nhận cùng lúc học bổng chính phủ Đài Loan và học bổng trường (ví dụ quy định của NCKU).",
],
"body": """
<p class="lead">Khi nói "học bổng du học Đài Loan", nhiều người chỉ nghĩ tới học bổng MOE hoặc ICDF. Thực tế, số suất học bổng <strong>do chính các trường cấp</strong> rất đáng kể, và cách xin cũng khác. Bài này giải thích cơ chế chung và đưa ví dụ cụ thể từ trang chính thức của một số trường.</p>

<h2 id="co-so-phap-ly">Cơ sở pháp lý</h2>

<p>Điều 15 của Quy định về sinh viên nước ngoài sang Đài Loan học ghi:</p>

<ul>
<li>Bộ Giáo dục có thể <strong>lập hoặc hỗ trợ trường lập</strong> học bổng cho sinh viên nước ngoài giỏi.</li>
<li>Các trường đại học <strong>được tự trích kinh phí</strong> để lập học bổng, trợ cấp cho sinh viên nước ngoài.</li>
</ul>

<p>Vì vậy, mỗi trường có quy chế học bổng riêng, mức tiền và điều kiện khác nhau.</p>

<h2 id="vi-du-1-dai-hoc-quoc">Ví dụ 1: Đại học Quốc lập Thành Công (NCKU)</h2>

<p>Theo trang học bổng cho sinh viên quốc tế của NCKU (cập nhật 16/12/2026):</p>

<h3>Học bổng Sinh viên quốc tế xuất sắc (áp dụng cho tân sinh viên từ năm học 2026–2027)</h3>

<table>
<thead><tr><th>Bậc học</th><th>Quyền lợi</th></tr></thead>
<tbody>
<tr><td>Cử nhân</td><td><strong>Miễn học phí</strong>; sinh hoạt phí hàng tháng do từng học viện quyết định</td></tr><tr><td>Thạc sĩ, tiến sĩ</td><td><strong>Miễn học tạp phí</strong> (gồm phí tín chỉ cơ bản); sinh hoạt phí do từng học viện quyết định</td></tr>
</tbody>
</table>

<ul>
<li><strong>Không có đơn riêng.</strong> Hội đồng tuyển sinh xét hồ sơ nhập học để quyết định học bổng năm đầu.</li>
<li>Ứng viên <strong>thạc sĩ, tiến sĩ</strong> phải <strong>phỏng vấn</strong> với khoa (trực tiếp hoặc online).</li>
<li>Từ năm thứ hai, có thể <strong>xin gia hạn</strong> theo điều kiện của học viện.</li>
<li>Người <strong>hoãn nhập học</strong> sẽ mất học bổng. Người có ARC diện <strong>lao động</strong> không được nhận.</li>
</ul>

<h3>Học bổng Tiến sĩ ưu tú (Elite Doctoral, áp dụng từ năm học 2026–2027)</h3>

<ul>
<li>Dành cho nghiên cứu sinh toàn thời gian năm 1–4.</li>
<li><strong>Miễn toàn bộ học tạp phí</strong> (gồm phí tín chỉ cơ bản) và <strong>sinh hoạt phí tối đa 25.000 Đài tệ/tháng</strong>.</li>
</ul>

<p><strong>Lịch xét:</strong> Với kỳ tháng 9/2027, NCKU nhận hồ sơ từ <strong>11/12/2026 đến 3/3/2027</strong> và công bố <strong>kết quả nhập học và học bổng ngày 25/5/2027</strong>.</p>

<p><strong>Lưu ý của NCKU:</strong> Về nguyên tắc, <strong>không được nhận cùng lúc</strong> học bổng của cơ quan chính phủ Đài Loan và học bổng NCKU. Người nhận học bổng Sinh viên quốc tế xuất sắc vẫn có thể nhận thêm học bổng của khoa. Được học bổng <strong>không đồng nghĩa</strong> được nhập học; vẫn phải qua xét tuyển.</p>

<h2 id="vi-du-2-dai-hoc-su">Ví dụ 2: Đại học Sư phạm Quốc lập Đài Loan (NTNU)</h2>

<p>Theo trang học bổng của Phòng Hợp tác Quốc tế NTNU:</p>

<h3>Học bổng Sinh viên quốc tế NTNU</h3>

<ul>
<li><strong>Đối tượng:</strong> tân sinh viên năm nhất các hệ có bằng, <strong>chưa nhận học bổng</strong> của cơ quan chính phủ Đài Loan.</li>
<li><strong>Quyền lợi:</strong><ul><li>Cử nhân: <strong>miễn học tạp phí</strong> mỗi học kỳ trong <strong>một năm học</strong>.</li><li>Thạc sĩ: miễn học phí cơ bản và phí tín chỉ cơ bản trong một năm học.</li><li>Tiến sĩ: miễn trong năm thứ nhất; năm thứ hai, thứ ba có thể tiếp tục nếu khoa đề cử.</li></ul></li>
<li><strong>Cách nộp:</strong> nộp <strong>cùng lúc với hồ sơ nhập học</strong> qua kênh tuyển sinh sinh viên quốc tế. <strong>Hạn nộp học bổng trùng với hạn nộp hồ sơ.</strong></li>
<li><strong>Cách xét:</strong> từng khoa quyết định người nhận.</li>
<li><strong>Lưu ý:</strong> học bổng bị hủy nếu không đăng ký nhập học, hoãn nhập học, bảo lưu, bị đuổi học hoặc chuyển trường. Nếu dừng giữa chừng, phải <strong>hoàn lại</strong> phần học phí được miễn theo tỷ lệ thời gian học thực tế.</li>
</ul>

<h2 id="vi-du-3-dai-hoc-khoa">Ví dụ 3: Đại học Khoa học Kỹ thuật Quốc lập Đài Bắc (Taipei Tech)</h2>

<p>Trang tuyển sinh của Taipei Tech cho biết trường có <strong>nhiều học bổng</strong> cho sinh viên quốc tế, trong đó <strong>một số học bổng yêu cầu nộp cùng lúc với hồ sơ nhập học</strong>. Kỳ tháng 9/2027 nhận hồ sơ từ <strong>1/12/2026 đến 10/3/2027</strong>.</p>

<h2 id="so-sanh-nhanh-cac-loai-hoc">So sánh nhanh các loại học bổng</h2>

<table>
<thead><tr><th>Tiêu chí</th><th>Học bổng của trường</th><th>Học bổng MOE (Bộ Giáo dục)</th></tr></thead>
<tbody>
<tr><td>Nộp ở đâu</td><td>Cổng tuyển sinh của trường</td><td>Văn phòng Đài Bắc tại Việt Nam</td></tr><tr><td>Thời điểm</td><td>Cùng hồ sơ nhập học</td><td>Đợt riêng (năm 2026: 1/2 – 31/3)</td></tr><tr><td>Quyền lợi phổ biến</td><td>Miễn học phí, có thể có sinh hoạt phí</td><td>Sinh hoạt phí hàng tháng + hỗ trợ học phí một phần</td></tr><tr><td>Thời hạn</td><td>Thường 1 năm, xét gia hạn</td><td>Theo bậc học (ví dụ cử nhân tối đa 4 năm)</td></tr><tr><td>Nhận cùng lúc</td><td>Thường không được nhận cùng học bổng chính phủ</td><td>—</td></tr>
</tbody>
</table>

<p><em>Thông tin học bổng MOE theo trang học bổng của NTNU (cử nhân 15.000 Đài tệ/tháng, thạc sĩ và tiến sĩ 20.000 Đài tệ/tháng, kèm miễn một phần học phí). Xem bài <a href="hoc-bong-du-hoc-dai-loan.html">Học bổng du học Đài Loan</a> để biết chi tiết.</em></p>

<h2 id="lam-sao-tang-co-hoi-nhan">Làm sao tăng cơ hội nhận học bổng trường?</h2>

<ol>
<li><strong>Nộp sớm, nộp đủ.</strong> Vì học bổng xét cùng hồ sơ nhập học, hồ sơ thiếu giấy là mất cả hai.</li>
<li><strong>Đọc kỹ quy chế học bổng</strong> của trường, đặc biệt phần "không được nhận cùng lúc".</li>
<li><strong>Kế hoạch học tập rõ ràng.</strong> Khoa quyết định học bổng, nên hồ sơ cần cho thấy bạn hợp với khoa.</li>
<li><strong>Chuẩn bị phỏng vấn</strong> (với bậc sau đại học): giới thiệu hướng nghiên cứu, lý do chọn khoa.</li>
<li><strong>Thành tích nổi bật:</strong> điểm học tập, chứng chỉ ngoại ngữ, giải thưởng, nghiên cứu.</li>
<li><strong>Giữ điều kiện gia hạn.</strong> Nhiều học bổng chỉ cấp năm đầu, gia hạn theo kết quả học tập.</li>
</ol>

<h2 id="nhung-hieu-lam-hay-gap">Những hiểu lầm hay gặp</h2>

<ul>
<li><strong>"Có học bổng là chắc chắn đỗ."</strong> Sai. NCKU ghi rõ: được học bổng không bảo đảm nhập học.</li>
<li><strong>"Nhận nhiều học bổng cùng lúc càng tốt."</strong> Có thể vi phạm quy định, bị thu hồi và phải hoàn tiền.</li>
<li><strong>"Hoãn nhập học một năm vẫn giữ học bổng."</strong> Cả NCKU và NTNU đều ghi: hoãn nhập học thì mất học bổng.</li>
</ul>

<p>Xem thêm bài <a href="hoc-phi-dai-hoc-dai-loan-cong-lap-tu-thuc.html">Học phí đại học Đài Loan</a> để biết một suất miễn học phí đáng giá bao nhiêu.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> NCKU – Học bổng cho sinh viên quốc tế (cập nhật 16/12/2026) (oia.ncku.edu.tw); NCKU – Lịch tuyển sinh sinh viên quốc tế kỳ Fall 2027 (oia.ncku.edu.tw); NTNU – Trang học bổng cho sinh viên quốc tế (bds.oia.ntnu.edu.tw); Taipei Tech – Trang tuyển sinh sinh viên quốc tế (oia.ntut.edu.tw); Bộ Giáo dục Đài Loan – Quy định về sinh viên nước ngoài sang Đài Loan học, Điều 15 (edu.law.moe.gov.tw); Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Hướng dẫn xin học bổng Đài Loan (MOE) năm 2026 (roc-taiwan.org). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Học bổng trường có cần nộp đơn riêng không?", "Tùy trường. NCKU xét học bổng dựa trên hồ sơ nhập học, không cần đơn riêng. NTNU yêu cầu nộp học bổng cùng lúc qua kênh tuyển sinh. Hãy đọc mục \"Scholarship\" trong thông báo tuyển sinh của từng trường."),
  ("Học bổng miễn học phí có gồm tiền ký túc xá không?", "Các quyền lợi trong nguồn bài này tham khảo chỉ nêu miễn học phí/học tạp phí và sinh hoạt phí. Các khoản khác như ký túc xá, bảo hiểm không được nhắc tới trong quyền lợi, nên hãy dự trù tự chi trả và hỏi lại trường."),
  ("Đang nhận học bổng MOE có xin thêm học bổng trường được không?", "Với NCKU, về nguyên tắc là không. NTNU cũng chỉ xét học bổng sinh viên quốc tế cho người chưa nhận học bổng của cơ quan chính phủ Đài Loan."),
],
},
# Bài mới (2026-12-30) – cau-truc-de-thi-tocfl-nghe-doc
{
"slug": "cau-truc-de-thi-tocfl-nghe-doc",
"title": "Cấu trúc đề thi TOCFL nghe – đọc: mỗi band thi gì, chọn cấp nào cho đúng mục tiêu du học?",
"seo_title": "Cấu trúc đề thi TOCFL nghe đọc: Band A, B, C và cách chọn cấp",
"description": "Đề thi TOCFL nghe và đọc gồm những phần nào, bao nhiêu câu, thi bao lâu? Cách tính điểm thang 80, số giờ học gợi ý và cấp TOCFL cần có cho visa du học Đài Loan.",
"category": "Tiếng Trung",
"cat": "tieng-trung",
"date": "2026-12-30",
"image": "lantern",
"image_alt": "Hàng trăm chiếc đèn trời bay lên tại lễ hội đèn trời Bình Khê",
"takeaways": [
  "Đề TOCFL nghe – đọc chia theo band: Band A (cấp 1–2), Band B (cấp 3–4), Band C (cấp 5–6). Ngoài ra có band Chuẩn bị (Novice) cho người mới học.",
  "Mỗi bài thi nghe và đọc đều có 50 câu, làm trong khoảng 60 phút.",
  "Điểm tính theo thang điểm quy đổi, tối đa 80. Bạn thi một band, kết quả sẽ cho biết bạn đạt cấp thấp hay cấp cao của band đó.",
  "Để xin visa du học hệ đại học trở lên dạy bằng tiếng Trung, Văn phòng Đài Bắc tại TP.HCM yêu cầu TOCFL cấp 2 trở lên.",
],
"body": """
<p class="lead">Bài tổng quan <a href="tieng-trung-tocfl-du-hoc-dai-loan.html">TOCFL là gì?</a> đã giới thiệu các cấp độ và nơi thi. Bài này đi sâu hơn: <strong>đề thi trông như thế nào</strong>, <strong>mỗi phần có bao nhiêu câu</strong>, và <strong>nên đăng ký band nào</strong> để không phí tiền, phí công. Thông tin lấy từ tài liệu giới thiệu chính thức của <strong>Ủy ban Thúc đẩy Kỳ thi Hoa ngữ Quốc gia (SC-TOP)</strong> và <strong>Bộ Giáo dục Đài Loan</strong>.</p>

<h2 id="khung-cap-do-tocfl-va-cefr">Khung cấp độ TOCFL và CEFR</h2>

<p>Theo bảng của Bộ Giáo dục Đài Loan, TOCFL có 4 nhóm (band), tổng cộng 8 cấp:</p>

<table>
<thead><tr><th>Band</th><th>Cấp</th><th>Tương đương CEFR</th></tr></thead>
<tbody>
<tr><td>Chuẩn bị (Novice)</td><td>Chuẩn bị 1, Chuẩn bị 2</td><td>Pre-A1</td></tr><tr><td>Band A</td><td>Cấp 1 (Nhập môn)</td><td>A1</td></tr><tr><td>Band A</td><td>Cấp 2 (Cơ sở)</td><td>A2</td></tr><tr><td>Band B</td><td>Cấp 3 (Tiến bộ)</td><td>B1</td></tr><tr><td>Band B</td><td>Cấp 4 (Cao cấp)</td><td>B2</td></tr><tr><td>Band C</td><td>Cấp 5 (Lưu loát)</td><td>C1</td></tr><tr><td>Band C</td><td>Cấp 6 (Tinh thông)</td><td>C2</td></tr>
</tbody>
</table>

<p><strong>Điểm cần hiểu:</strong> bạn <strong>không đăng ký thi "cấp 2"</strong>. Bạn đăng ký <strong>Band A</strong>. Nếu điểm đủ ngưỡng cao, bạn được công nhận cấp 2; nếu chỉ đủ ngưỡng thấp, bạn được cấp 1. Vì vậy chọn đúng band là rất quan trọng.</p>

<h2 id="bai-thi-nghe-tocfl-listening">Bài thi Nghe (TOCFL Listening)</h2>

<p><strong>Band A – 4 phần, 50 câu, khoảng 60 phút:</strong></p>

<ol>
<li><strong>Nhìn tranh trả lời</strong> – nghe một câu, chọn tranh phù hợp.</li>
<li><strong>Hỏi – đáp ngắn</strong> (đáp án bằng tranh).</li>
<li><strong>Hội thoại nhiều lượt</strong> (đáp án bằng tranh).</li>
<li><strong>Hội thoại</strong> (đáp án bằng chữ).</li>
</ol>

<p>Ba phần đầu là câu hỏi 3 lựa chọn. Phần 4 là câu hỏi 4 lựa chọn.</p>

<p><strong>Band B và Band C – 2 phần, 50 câu, khoảng 60 phút:</strong></p>

<ol>
<li><strong>Hội thoại</strong> (đáp án bằng chữ).</li>
<li><strong>Đoạn độc thoại</strong> (bài nói, bài giảng ngắn; đáp án bằng chữ).</li>
</ol>

<p>Tất cả là câu hỏi 4 lựa chọn.</p>

<h2 id="bai-thi-doc-tocfl-reading">Bài thi Đọc (TOCFL Reading)</h2>

<p><strong>Band A – 5 phần, 60 phút:</strong></p>

<ol>
<li>Hiểu câu đơn.</li>
<li>Nhìn tranh hiểu nghĩa.</li>
<li>Chọn từ điền chỗ trống.</li>
<li>Hoàn thành đoạn văn.</li>
<li>Đọc hiểu.</li>
</ol>

<p>Gồm <strong>40 câu 3 lựa chọn</strong>, <strong>5 câu 4 lựa chọn</strong> và <strong>5 câu ghép nối</strong>.</p>

<p><strong>Band B và Band C – 2 phần, 50 câu 4 lựa chọn, 60 phút:</strong></p>

<ol>
<li>Chọn từ điền chỗ trống.</li>
<li>Đọc hiểu.</li>
</ol>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nhận xét của chuyên gia:</strong> Band A dùng nhiều <strong>tranh</strong>, phù hợp người mới. Từ Band B, mọi thứ là <strong>chữ</strong> và đoạn văn dài hơn. Nhiều bạn đạt cấp 2 khá dễ nhưng "vấp" khi lên Band B vì tốc độ đọc. Hãy luyện đọc văn bản dài sớm.</p></div>

<h2 id="cach-tinh-diem">Cách tính điểm</h2>

<ul>
<li>TOCFL dùng <strong>điểm quy đổi</strong> (scale score), <strong>tối đa 80 điểm</strong> cho mỗi kỹ năng.</li>
<li>Điểm quy đổi được tính theo mô hình thống kê (mô hình Rasch), dựa trên <strong>độ khó của câu hỏi</strong> và <strong>số câu bạn làm đúng</strong>. Vì vậy, đề khó hay dễ hơn một chút cũng không làm điểm bị lệch nhiều.</li>
<li>Mỗi cấp có <strong>ngưỡng điểm đạt</strong> riêng cho nghe và đọc. Bảng ngưỡng điểm được công bố trên tài liệu của SC-TOP. Hãy xem bảng mới nhất trên trang chính thức trước khi thi.</li>
</ul>

<h2 id="can-hoc-bao-nhieu-gio-cho">Cần học bao nhiêu giờ cho mỗi cấp?</h2>

<p>Tài liệu của SC-TOP đưa ra số giờ học <strong>tham khảo</strong>, khác nhau tùy bạn học <strong>tại vùng nói tiếng Trung</strong> (như Đài Loan) hay <strong>ngoài vùng</strong> (như Việt Nam):</p>

<table>
<thead><tr><th>Cấp</th><th>Học tại vùng nói tiếng Trung</th><th>Học ngoài vùng nói tiếng Trung</th></tr></thead>
<tbody>
<tr><td>Cấp 1 (A1)</td><td>120–240 giờ</td><td>240–480 giờ</td></tr><tr><td>Cấp 2 (A2)</td><td>240–360 giờ</td><td>480–720 giờ</td></tr><tr><td>Cấp 3 (B1)</td><td>360–480 giờ</td><td>720–960 giờ</td></tr><tr><td>Cấp 4 (B2)</td><td>480–960 giờ</td><td>960–1.920 giờ</td></tr><tr><td>Cấp 5 (C1)</td><td>960–1.920 giờ</td><td>1.920–3.840 giờ</td></tr><tr><td>Cấp 6 (C2)</td><td>Trên 1.920 giờ</td><td>Trên 3.840 giờ</td></tr>
</tbody>
</table>

<p>Ví dụ: học ở Việt Nam, mỗi tuần 6 giờ, thì để đạt cấp 2 (480–720 giờ) bạn cần khoảng <strong>1,5–2,3 năm</strong>. Học ở trung tâm Hoa ngữ tại Đài Loan với cường độ cao hơn sẽ nhanh hơn đáng kể. Kế hoạch học theo tuần có trong bài <a href="tocfl-cap-2-bao-lau-thi-dat.html">Bao lâu thì đạt TOCFL cấp 2?</a></p>

<h2 id="chon-band-nao-cho-dung-muc">Chọn band nào cho đúng mục tiêu?</h2>

<p><strong>1. Xin visa du học hệ chính quy dạy bằng tiếng Trung</strong> Theo hướng dẫn xin visa du học chính quy của Văn phòng Đài Bắc tại TP.HCM:</p>

<ul>
<li>Học lấy bằng <strong>đại học trở lên</strong>: cần <strong>TOCFL cấp 2 trở lên</strong> → đăng ký <strong>Band A</strong> và nhắm điểm cấp 2.</li>
<li>Học <strong>hệ đại học chuyên ban có năm đầu học tiếng Hoa</strong>: cần <strong>cấp 1 hoặc cấp 2 trở lên</strong> tùy yêu cầu của Bộ Giáo dục.</li>
</ul>

<p><strong>2. Học ngành khối xã hội – nhân văn hoặc ngành tiếng Trung</strong> Tài liệu SC-TOP dẫn kết quả nghiên cứu: muốn học <strong>ngành tiếng Trung/văn học Trung Quốc</strong> nên đạt <strong>cấp 5</strong>; các ngành khác của <strong>khối nhân văn</strong> nên đạt <strong>cấp 4</strong>. Các ngành ngoài khối nhân văn do từng khoa tự đặt ngưỡng, và SC-TOP khuyến nghị tối thiểu <strong>cấp 2</strong> để giao tiếp hằng ngày.</p>

<p><strong>3. Học chương trình dạy bằng tiếng Anh</strong> Visa có thể yêu cầu chứng chỉ tiếng Anh thay vì TOCFL. Tuy vậy, có cấp TOCFL vẫn giúp hồ sơ học bổng và cuộc sống dễ hơn.</p>

<p><strong>Quy tắc chọn band:</strong></p>

<ul>
<li>Nếu bài thi thử của bạn ở mức cấp 2 "chắc chắn": thi <strong>Band A</strong>.</li>
<li>Nếu bạn đã vượt cấp 2 rõ ràng và cần cấp 3–4: thi <strong>Band B</strong>. Đừng thi Band A vì tối đa chỉ được cấp 2.</li>
<li>Nếu chưa chắc: tìm <strong>đề mẫu</strong> trên trang chính thức của SC-TOP (tocfl.edu.tw) và tự làm thử trước khi đăng ký.</li>
</ul>

<h2 id="meo-on-thi-theo-tung-phan">Mẹo ôn thi theo từng phần</h2>

<ul>
<li><strong>Nghe Band A:</strong> luyện nghe số, thời gian, giá tiền, phương hướng. Tranh thường "bẫy" ở chi tiết nhỏ.</li>
<li><strong>Đọc Band A:</strong> học chắc <strong>từ vựng theo chủ đề</strong> và mẫu câu cơ bản. Phần ghép nối cần đọc nhanh.</li>
<li><strong>Band B:</strong> luyện đọc báo, thông báo, email ngắn. Luyện nghe bài nói 1–2 phút, ghi chú ý chính.</li>
<li><strong>Chung:</strong> Đài Loan dùng chữ <strong>phồn thể</strong> trong đời sống và học tập. Nếu bạn học giản thể, hãy làm quen mặt chữ phồn thể sớm để không bỡ ngỡ khi sang học.</li>
</ul>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> SC-TOP – Tài liệu giới thiệu Test of Chinese as a Foreign Language (TOCFL Listening &amp; Reading) (tocfl.edu.tw); Bộ Giáo dục Đài Loan – Bảng cấp độ TOCFL và tương quan CEFR (ws.moe.edu.tw); Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Hướng dẫn xin visa du học chính quy (roc-taiwan.org). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Tôi thi Band A nhưng chỉ đạt cấp 1, có phải thi lại không?", "Nếu mục tiêu là cấp 2 (ví dụ để xin visa hệ đại học), bạn cần thi lại và đạt ngưỡng cấp 2."),
  ("Vì sao bài này chỉ nói về nghe – đọc?", "Tài liệu giới thiệu chính thức của SC-TOP mô tả bài thi TOCFL nghe và đọc, và chứng chỉ nghe – đọc là loại thường được yêu cầu khi xin visa và nhập học. Nếu trường yêu cầu kỹ năng khác, hãy đọc kỹ thông báo tuyển sinh."),
  ("Thi TOCFL ở Việt Nam ở đâu, phí bao nhiêu?", "Lịch, địa điểm và lệ phí tại Việt Nam do các Văn phòng Đài Bắc thông báo theo từng năm. Xem bài TOCFL là gì? và thông báo mới nhất của Văn phòng."),
],
},
# Bài mới (2026-12-30) – kham-suc-khoe-xin-visa-du-hoc-dai-loan
{
"slug": "kham-suc-khoe-xin-visa-du-hoc-dai-loan",
"title": "Khám sức khỏe xin visa du học Đài Loan: khám ở đâu, hiệu lực bao lâu, cần lưu ý gì?",
"seo_title": "Khám sức khỏe xin visa du học Đài Loan: bệnh viện chỉ định",
"description": "Giấy khám sức khỏe xin visa du học Đài Loan phải theo mẫu Bộ Y tế Đài Loan, khám tại bệnh viện chỉ định, hiệu lực 3 tháng. Danh sách bệnh viện và lưu ý.",
"category": "Visa & Hồ sơ",
"cat": "visa",
"date": "2026-12-30",
"image": "taichung",
"image_alt": "Toàn cảnh khu trung tâm thành phố Đài Trung",
"takeaways": [
  "Hồ sơ xin visa du học chính quy tại Văn phòng Đài Bắc TP.HCM yêu cầu giấy khám sức khỏe theo mẫu của Bộ Y tế và Phúc lợi Đài Loan, khám tại bệnh viện chỉ định, còn hiệu lực 3 tháng.",
  "Văn phòng TP.HCM liệt kê 4 bệnh viện: Thống Nhất, Đà Nẵng, Đa khoa tỉnh Khánh Hòa, Đa khoa Trung ương Cần Thơ.",
  "Văn phòng Hà Nội công bố danh sách 17 bệnh viện/phòng khám được chỉ định khám cho người Việt Nam xin visa sang Đài Loan.",
  "Khám quá sớm thì giấy hết hạn trước khi nộp; khám quá muộn thì có thể lỡ lịch. Hãy canh thời điểm.",
],
"body": """
<p class="lead">Giấy khám sức khỏe là một trong những giấy tờ dễ bị <strong>làm lại</strong> nhất trong hồ sơ visa du học. Lý do thường gặp: khám sai bệnh viện, khám sai mẫu, hoặc giấy đã quá hạn khi nộp. Bài viết này giúp bạn làm đúng ngay từ lần đầu, dựa trên hướng dẫn chính thức của <strong>Văn phòng Kinh tế và Văn hóa Đài Bắc (TECO)</strong> tại Việt Nam.</p>

<h2 id="yeu-cau-chinh-thuc-ve-giay">Yêu cầu chính thức về giấy khám sức khỏe</h2>

<p>Theo <strong>Hướng dẫn xin visa du học chính quy</strong> của Văn phòng Đài Bắc tại TP.HCM, giấy khám sức khỏe phải đáp ứng <strong>đủ 3 điều kiện</strong>:</p>

<ol>
<li><strong>Theo mẫu quy định của Bộ Y tế Đài Loan.</strong> Không dùng mẫu khám sức khỏe thông thường của Việt Nam.</li>
<li><strong>Khám tại bệnh viện chỉ định.</strong></li>
<li><strong>Còn hiệu lực trong 3 tháng.</strong></li>
</ol>

<p>Thiếu một trong ba điều kiện, hồ sơ có thể bị yêu cầu bổ sung hoặc làm lại.</p>

<h2 id="danh-sach-benh-vien-chi-dinh">Danh sách bệnh viện chỉ định</h2>

<h3>Văn phòng Đài Bắc tại TP.HCM (trong hướng dẫn visa du học)</h3>

<table>
<thead><tr><th>STT</th><th>Bệnh viện</th></tr></thead>
<tbody>
<tr><td>1</td><td>Bệnh viện Thống Nhất</td></tr><tr><td>2</td><td>Bệnh viện Đà Nẵng</td></tr><tr><td>3</td><td>Bệnh viện Đa khoa tỉnh Khánh Hòa</td></tr><tr><td>4</td><td>Bệnh viện Đa khoa Trung ương Cần Thơ</td></tr>
</tbody>
</table>

<h3>Văn phòng Đài Bắc tại Hà Nội (danh sách chỉ định khám cho người Việt Nam xin visa sang Đài Loan)</h3>

<table>
<thead><tr><th>STT</th><th>Bệnh viện / phòng khám</th></tr></thead>
<tbody>
<tr><td>1</td><td>Bệnh viện Bạch Mai</td></tr><tr><td>2</td><td>Bệnh viện Trung ương Huế</td></tr><tr><td>3</td><td>Bệnh viện Chợ Rẫy</td></tr><tr><td>4</td><td>Bệnh viện Saint Paul</td></tr><tr><td>5</td><td>Bệnh viện Giao thông Vận tải Trung ương</td></tr><tr><td>6</td><td>Bệnh viện Thống Nhất</td></tr><tr><td>7</td><td>Bệnh viện đa khoa tư nhân Tràng An</td></tr><tr><td>8</td><td>Bệnh viện đa khoa tư nhân Hồng Ngọc</td></tr><tr><td>9</td><td>Bệnh viện E</td></tr><tr><td>10</td><td>Bệnh viện Đại học Y Hải Phòng</td></tr><tr><td>11</td><td>Bệnh viện Đà Nẵng</td></tr><tr><td>12</td><td>Bệnh viện đa khoa Khánh Hòa</td></tr><tr><td>13</td><td>Bệnh viện đa khoa Trung ương Cần Thơ</td></tr><tr><td>14</td><td>Phòng khám đa khoa 182 Lương Thế Vinh, Đại học Quốc gia Hà Nội</td></tr><tr><td>15</td><td>Bệnh viện đa khoa Minh An</td></tr><tr><td>16</td><td>Bệnh viện đa khoa Thăng Long</td></tr><tr><td>17</td><td>Bệnh viện đa khoa Chữ Thập Xanh</td></tr>
</tbody>
</table>

<p><strong>Quan trọng:</strong> hai danh sách <strong>không giống nhau</strong>. Bạn nộp hồ sơ visa ở Văn phòng nào thì <strong>ưu tiên khám tại bệnh viện trong danh sách của Văn phòng đó</strong>. Danh sách có thể thay đổi, nên hãy kiểm tra lại trên trang của Văn phòng ngay trước khi đi khám.</p>

<p>Nộp ở đâu? Theo thông báo của Văn phòng Đài Bắc tại Hà Nội, người có hộ khẩu <strong>từ Huế trở ra Bắc</strong> thuộc Văn phòng Hà Nội, người có hộ khẩu <strong>từ Đà Nẵng trở vào Nam</strong> thuộc Văn phòng TP.HCM. Xem chi tiết trong bài <a href="ho-so-xin-visa-du-hoc-dai-loan.html">Hồ sơ xin visa du học Đài Loan</a>.</p>

<h2 id="khi-nao-nen-di-kham">Khi nào nên đi khám?</h2>

<p>Giấy khám <strong>chỉ có hiệu lực 3 tháng</strong>. Vì vậy, đừng khám quá sớm.</p>

<p>Một mốc gợi ý (tham khảo):</p>

<ol>
<li>Chờ có <strong>giấy báo nhập học</strong> (hoặc chắc chắn sắp có).</li>
<li>Chuẩn bị xong các giấy tờ khác: bằng tốt nghiệp, học bạ dịch và hợp pháp hóa, chứng minh tài chính, kế hoạch học tập.</li>
<li><strong>Đi khám</strong> – kết quả thường cần vài ngày mới có.</li>
<li>Nộp hồ sơ visa <strong>khi giấy khám còn nhiều thời gian hiệu lực</strong>, phòng trường hợp bị yêu cầu bổ sung.</li>
</ol>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Kinh nghiệm thực tế:</strong> Hãy gọi trước cho bệnh viện, nói rõ bạn khám <strong>"theo mẫu đi du học Đài Loan"</strong>, hỏi thời gian trả kết quả và giấy tờ cần mang (thường là hộ chiếu, ảnh thẻ). Thời gian trả kết quả và chi phí khám do từng bệnh viện quy định.</p></div>

<h2 id="giay-kham-suc-khoe-con-dung">Giấy khám sức khỏe còn dùng ở đâu nữa?</h2>

<p>Ngoài hồ sơ visa, giấy khám sức khỏe còn liên quan tới <strong>thẻ cư trú (ARC)</strong> tại Đài Loan. Theo hướng dẫn của Sở Di dân Đài Loan dành cho du học sinh (xem thêm bài <a href="the-cu-tru-arc-du-hoc-sinh-dai-loan.html">Thẻ cư trú ARC</a>):</p>

<ul>
<li>Nếu bạn nhập cảnh bằng <strong>visa lưu trú ngắn hạn</strong> (visitor visa) có mục đích du học, khi xin ARC phải nộp <strong>giấy khám sức khỏe cấp trong vòng 3 tháng</strong>.</li>
<li>Giấy khám phải theo <strong>danh mục khám do Bộ Y tế và Phúc lợi Đài Loan công bố</strong>.</li>
<li>Nếu khám ở nước ngoài, giấy phải được <strong>cơ quan đại diện của Đài Loan xác nhận</strong>.</li>
<li>Nếu <strong>thiếu mục khám</strong>, bạn phải khám bổ sung tại bệnh viện chỉ định ở Đài Loan.</li>
</ul>

<p>Vì vậy, hãy <strong>giữ bản sao</strong> giấy khám sức khỏe sau khi nộp visa. Có thể bạn sẽ cần lại.</p>

<h2 id="nhung-loi-thuong-gap">Những lỗi thường gặp</h2>

<ol>
<li><strong>Khám ở bệnh viện không có trong danh sách</strong> – phải khám lại.</li>
<li><strong>Dùng sai mẫu</strong> (mẫu khám sức khỏe đi làm, mẫu khám trong nước).</li>
<li><strong>Giấy quá 3 tháng</strong> khi nộp – thường do chờ giấy báo nhập học quá lâu.</li>
<li><strong>Thông tin cá nhân không khớp hộ chiếu</strong> (sai chính tả tên, sai ngày sinh). Kiểm tra kỹ trước khi rời bệnh viện.</li>
<li><strong>Không giữ bản sao</strong>, đến khi làm ARC cần lại thì không có.</li>
</ol>

<h2 id="checklist-truoc-khi-di-kham">Checklist trước khi đi khám</h2>

<ul>
<li>Đã xác định Văn phòng Đài Bắc sẽ nộp hồ sơ (Hà Nội hay TP.HCM).</li>
<li>Đã kiểm tra danh sách bệnh viện mới nhất trên trang của Văn phòng đó.</li>
<li>Đã gọi bệnh viện hỏi lịch khám mẫu du học Đài Loan.</li>
<li>Mang hộ chiếu (và giấy tờ bệnh viện yêu cầu).</li>
<li>Tính ngày: giấy khám sẽ còn hiệu lực khi nộp visa.</li>
</ul>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Hướng dẫn xin visa du học chính quy (roc-taiwan.org); Văn phòng Kinh tế và Văn hóa Đài Bắc tại Việt Nam (Hà Nội) – Danh sách các bệnh viện được Văn phòng Đài Bắc chỉ định khám cho người Việt Nam xin visa sang Đài Loan (roc-taiwan.org); Văn phòng Kinh tế và Văn hóa Đài Bắc tại Việt Nam (Hà Nội) – Thông báo học bổng ICDF 2026 (phân chia khu vực tiếp nhận hồ sơ Hà Nội/TP.HCM) (roc-taiwan.org); Sở Di dân Đài Loan – Hướng dẫn xin cư trú online cho sinh viên quốc tế (immigration.gov.tw). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Tôi ở Hà Nội nhưng có thể khám ở Bệnh viện Chợ Rẫy không?", "Bệnh viện Chợ Rẫy nằm trong danh sách của Văn phòng Hà Nội. Điều quan trọng là bệnh viện nằm trong danh sách của Văn phòng bạn nộp hồ sơ, và giấy còn hiệu lực khi nộp."),
  ("Giấy khám sức khỏe có hiệu lực bao lâu?", "Theo hướng dẫn visa du học của Văn phòng TP.HCM: 3 tháng."),
  ("Khám sức khỏe đi du học Đài Loan hết bao nhiêu tiền?", "Chi phí do từng bệnh viện quy định và có thể thay đổi. Hãy hỏi trực tiếp bệnh viện khi đặt lịch."),
],
},
# Bài mới (2026-12-30) – kiem-tra-truong-dai-hoc-dai-loan-truoc-khi-nop-ho-so
{
"slug": "kiem-tra-truong-dai-hoc-dai-loan-truoc-khi-nop-ho-so",
"title": "Cách kiểm tra một trường đại học Đài Loan trước khi nộp hồ sơ: 7 bước tránh rủi ro",
"seo_title": "Kiểm tra trường đại học Đài Loan trước khi nộp hồ sơ: 7 bước",
"description": "7 bước tự kiểm tra trường đại học Đài Loan trước khi nộp hồ sơ: quy chế tuyển sinh viên quốc tế, điều kiện hồ sơ, yêu cầu visa và các dấu hiệu cảnh báo.",
"category": "Trường học",
"cat": "truong",
"date": "2026-12-30",
"image": "tunghai-chapel",
"image_alt": "Nhà thờ Luce trong khuôn viên Đại học Đông Hải, Đài Trung",
"takeaways": [
  "Theo Bộ Giáo dục Đài Loan, năm học 114 (2025–2026) cả nước có 139 trường đại học, cao đẳng. Không phải trường nào cũng phù hợp với bạn.",
  "Theo quy chế của Bộ Giáo dục, trường muốn tuyển sinh viên quốc tế phải có quy định tuyển sinh được Bộ phê duyệt và tự ban hành thông báo tuyển sinh công khai (ngành, thời gian học, chỉ tiêu, điều kiện, cách xét tuyển).",
  "Sinh viên quốc tế nộp hồ sơ trực tiếp cho trường trong thời gian trường quy định; đạt yêu cầu thì trường cấp giấy báo nhập học.",
  "Đừng chỉ nghe giới thiệu. Hãy tự đối chiếu thông báo tuyển sinh chính thức, yêu cầu visa của Văn phòng Đài Bắc và điều kiện hồ sơ của bạn.",
],
"body": """
<p class="lead">Mỗi năm, nhiều gia đình Việt Nam chọn trường Đài Loan chỉ dựa vào lời giới thiệu, một buổi hội thảo hoặc một tờ rơi. Đa số trường hợp không có vấn đề. Nhưng cũng có không ít trường hợp <strong>chọn sai chương trình</strong>, <strong>hiểu sai quyền lợi</strong>, hoặc <strong>không đủ điều kiện visa</strong> sau khi đã đóng tiền. Bài viết này đưa ra 7 bước kiểm tra mà phụ huynh và học sinh <strong>tự làm được</strong>, dựa trên quy chế chính thức của Bộ Giáo dục Đài Loan và yêu cầu visa của Văn phòng Kinh tế và Văn hóa Đài Bắc.</p>

<h2 id="boi-canh-he-thong-truong-cua">Bối cảnh: hệ thống trường của Đài Loan</h2>

<p>Theo thống kê tổng quan năm học 114 của Bộ Giáo dục Đài Loan:</p>

<table>
<thead><tr><th>Loại</th><th>Số trường (năm học 114)</th></tr></thead>
<tbody>
<tr><td>Đại học (大學)</td><td>121</td></tr><tr><td>Học viện độc lập (獨立學院)</td><td>6</td></tr><tr><td>Trường chuyên khoa/cao đẳng (專科學校)</td><td>12</td></tr><tr><td><strong>Tổng</strong></td><td><strong>139</strong></td></tr>
</tbody>
</table>

<p>Số trường đã <strong>giảm 13 trường</strong> so với năm học 109. Bộ Giáo dục cũng ghi nhận số sinh viên đại học, cao đẳng giảm khoảng <strong>14,7 vạn người</strong> trong 5 năm, chủ yếu ở bậc cử nhân do tỷ lệ sinh thấp.</p>

<p>Điều này có hai mặt. Một mặt, nhiều trường tích cực tuyển sinh viên quốc tế, cơ hội cho bạn rộng hơn. Mặt khác, bạn cần <strong>tìm hiểu kỹ</strong> trường và chương trình trước khi quyết định.</p>

<h2 id="buoc-1-xac-nhan-ban-du">Bước 1: Xác nhận bạn đủ tư cách "sinh viên quốc tế"</h2>

<p>Quy chế <strong>"外國學生來臺就學辦法"</strong> (Quy chế sinh viên nước ngoài đến Đài Loan học tập) của Bộ Giáo dục quy định người được nộp hồ sơ theo diện sinh viên quốc tế là người <strong>có quốc tịch nước ngoài và chưa từng có quốc tịch Trung Hoa Dân Quốc</strong>, đồng thời <strong>chưa từng học tại Đài Loan theo diện Hoa kiều</strong>.</p>

<p>Quy chế cũng nêu: sinh viên quốc tế <strong>chỉ được xin vào học theo diện này một lần</strong>. Muốn học tiếp sau đó, cách nhập học giống sinh viên Đài Loan, trừ một số ngoại lệ (ví dụ học xong rồi xin lên thạc sĩ trở lên thì làm theo quy định của từng trường). Người <strong>bị đuổi học</strong> vì hạnh kiểm, học lực không đạt hoặc vi phạm nghiêm trọng <strong>không được</strong> xin lại theo diện này.</p>

<p>→ <strong>Ý nghĩa thực tế:</strong> chọn trường lần đầu rất quan trọng. Đừng nghĩ "cứ sang đã, không hợp thì đổi trường sau".</p>

<h2 id="buoc-2-tim-thong-bao-tuyen">Bước 2: Tìm thông báo tuyển sinh chính thức của trường</h2>

<p>Theo quy chế, trường tuyển sinh viên quốc tế phải xây dựng <strong>quy định tuyển sinh công khai</strong>, trình <strong>Bộ Giáo dục phê duyệt</strong>, rồi tự ban hành <strong>thông báo tuyển sinh</strong> ghi rõ:</p>

<ul>
<li>Ngành tuyển sinh.</li>
<li>Thời gian học.</li>
<li>Chỉ tiêu.</li>
<li>Điều kiện nộp hồ sơ.</li>
<li>Cách xét tuyển.</li>
</ul>

<p><strong>Cách kiểm tra:</strong> vào <strong>website chính thức</strong> của trường (thường có đuôi <code>.edu.tw</code>), tìm mục tuyển sinh quốc tế (International Admission / 外國學生招生). Tải thông báo tuyển sinh (簡章) của năm bạn định nhập học. Nếu người giới thiệu không chỉ ra được thông báo này, đó là dấu hiệu cần cảnh giác.</p>

<h2 id="buoc-3-nop-ho-so-truc">Bước 3: Nộp hồ sơ trực tiếp cho trường – hiểu đúng quy trình</h2>

<p>Theo quy chế của Bộ Giáo dục, sinh viên quốc tế <strong>nộp hồ sơ trực tiếp cho trường</strong> trong thời gian trường chỉ định. Hồ sơ cơ bản gồm <strong>đơn xin nhập học</strong> và <strong>giấy tờ chứng minh học lực</strong> (bằng cấp nước ngoài phải được công nhận theo quy định), cùng các giấy tờ khác theo yêu cầu. Đạt yêu cầu xét tuyển, trường cấp <strong>giấy báo nhập học</strong>.</p>

<p>→ Bạn có thể nhờ đơn vị tư vấn hỗ trợ chuẩn bị hồ sơ. Nhưng hãy <strong>đảm bảo bạn biết</strong> hồ sơ đã nộp vào <strong>trường nào, ngành nào, hệ nào</strong>, và <strong>giữ bản sao</strong>. Xem thêm bài <a href="cach-chon-cong-ty-tu-van-du-hoc-dai-loan.html">Cách chọn công ty tư vấn du học Đài Loan</a>.</p>

<h2 id="buoc-4-doi-chieu-yeu-cau">Bước 4: Đối chiếu yêu cầu visa ngay từ đầu</h2>

<p>Có giấy báo nhập học <strong>chưa chắc</strong> đã có visa. Theo <strong>Hướng dẫn xin visa du học chính quy</strong> của Văn phòng Đài Bắc tại TP.HCM:</p>

<ul>
<li>Người tốt nghiệp <strong>THPT hoặc cao đẳng</strong> phải có <strong>điểm trung bình các môn mỗi năm từ 6.0 trở lên</strong>.</li>
<li>Chương trình dạy bằng <strong>tiếng Trung</strong>: cần <strong>TOCFL cấp 2 trở lên</strong> với hệ lấy bằng đại học trở lên.</li>
<li>Chương trình dạy bằng <strong>tiếng Anh</strong>: cần TOEFL/TOEIC/IELTS theo mức quy định (ví dụ IELTS 3.0 trở lên).</li>
<li>Cần <strong>chứng minh tài chính</strong>, <strong>kế hoạch học tập</strong>, <strong>giấy khám sức khỏe</strong> tại bệnh viện chỉ định.</li>
</ul>

<p>Ngoài ra, theo thông báo của Văn phòng Đài Bắc tại TP.HCM, <strong>từ năm học 2026</strong>, Văn phòng tại TP.HCM và Hà Nội <strong>chỉ nhận hồ sơ visa du học của người đã có bằng tốt nghiệp THPT chính thức</strong> (không nhận giấy chứng nhận tốt nghiệp tạm thời).</p>

<p>→ <strong>Kiểm tra trước:</strong> học bạ của bạn có năm nào dưới 6.0 không? Bạn có kịp có bằng tốt nghiệp chính thức trước hạn xin visa không? Nếu không, hãy tính lại kế hoạch <strong>trước khi</strong> đóng bất kỳ khoản phí nào.</p>

<h2 id="buoc-5-hieu-ro-chuong-trinh">Bước 5: Hiểu rõ chương trình bạn đăng ký</h2>

<p>Cùng một trường có thể có nhiều loại chương trình: hệ chính quy dạy bằng tiếng Trung, chương trình tiếng Anh, chương trình có năm đầu học tiếng Hoa, chương trình hợp tác doanh nghiệp… Mỗi loại có <strong>yêu cầu ngôn ngữ, học phí, lịch học và quyền lợi khác nhau</strong>.</p>

<p>Hãy hỏi và yêu cầu tài liệu xác nhận:</p>

<ul>
<li>Chương trình có cấp <strong>bằng chính quy</strong> (cử nhân/thạc sĩ/tiến sĩ) không?</li>
<li>Ngôn ngữ giảng dạy là gì?</li>
<li>Thời gian học bao lâu?</li>
<li>Học phí, tạp phí, ký túc xá mỗi học kỳ bao nhiêu?</li>
<li>Có thực tập không? Thực tập ở đâu, có lương không, ai sắp xếp?</li>
</ul>

<h2 id="buoc-6-kiem-tra-dieu-kien">Bước 6: Kiểm tra điều kiện sau khi sang</h2>

<p>Một trường tốt là trường giúp bạn <strong>ổn định cuộc sống hợp pháp</strong>. Hỏi trường:</p>

<ul>
<li>Có <strong>phòng quốc tế</strong> hỗ trợ làm <strong>thẻ cư trú ARC</strong> không? Theo Sở Di dân Đài Loan, du học sinh phải nộp hồ sơ cư trú <strong>trong 30 ngày</strong> sau nhập cảnh.</li>
<li>Ký túc xá có đủ chỗ cho tân sinh viên quốc tế không?</li>
<li>Trường có hướng dẫn xin <strong>giấy phép làm thêm</strong> hợp pháp không?</li>
</ul>

<p>Sở Di dân Đài Loan chỉ cấp cư trú diện du học cho sinh viên được nhận bởi <strong>trường được cơ quan chủ quản cho phép tuyển sinh viên quốc tế</strong>. Đây cũng là lý do bước 2 quan trọng.</p>

<h2 id="buoc-7-nhan-dien-dau-hieu">Bước 7: Nhận diện dấu hiệu cảnh báo</h2>

<p>Hãy dừng lại và kiểm tra kỹ nếu gặp các tình huống sau:</p>

<ul>
<li><strong>Không có thông báo tuyển sinh chính thức</strong> trên website của trường cho chương trình được giới thiệu.</li>
<li>Được hứa <strong>"chắc chắn đậu visa"</strong> dù học bạ có năm dưới 6.0 hoặc chưa có chứng chỉ ngôn ngữ theo yêu cầu.</li>
<li>Bị yêu cầu <strong>đóng khoản tiền lớn</strong> trước khi có giấy báo nhập học, mà không có hợp đồng rõ ràng.</li>
<li>Được hứa <strong>"vừa học vừa làm, thu nhập cao"</strong> mà không giải thích quy định giấy phép làm thêm và giới hạn giờ làm.</li>
<li>Không được cung cấp <strong>bản sao hồ sơ</strong> đã nộp.</li>
</ul>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Bộ Giáo dục Đài Loan – 外國學生來臺就學辦法 (Quy chế sinh viên nước ngoài đến Đài Loan học tập, bản công bố 22/1/2021) (edu.law.moe.gov.tw); Bộ Giáo dục Đài Loan – Thống kê tổng quan các cấp học năm học 114 (stats.moe.gov.tw); Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Hướng dẫn xin visa du học chính quy (roc-taiwan.org); Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Thông báo chỉ nhận hồ sơ visa du học có bằng tốt nghiệp THPT chính thức (roc-taiwan.org); Sở Di dân Đài Loan – Hướng dẫn xin cư trú online cho sinh viên quốc tế (immigration.gov.tw). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Trường tư thục ở Đài Loan có kém hơn trường quốc lập không?", "Không thể kết luận chung. Có trường tư thục rất mạnh về một số ngành. Hãy đánh giá theo ngành cụ thể, chương trình, điều kiện hỗ trợ sinh viên quốc tế."),
  ("Tôi đã có giấy báo nhập học, có chắc được visa không?", "Không. Văn phòng Đài Bắc xét hồ sơ visa theo danh mục riêng và có quyền phỏng vấn hoặc yêu cầu bổ sung giấy tờ."),
  ("Tôi có thể tự nộp hồ sơ vào trường mà không qua công ty tư vấn không?", "Có. Theo quy chế, sinh viên quốc tế nộp hồ sơ trực tiếp cho trường. Dịch vụ tư vấn là lựa chọn hỗ trợ, không bắt buộc."),
],
},
# Bài mới (2026-12-30) – trung-tam-hoa-ngu-dai-loan-chon-the-nao
{
"slug": "trung-tam-hoa-ngu-dai-loan-chon-the-nao",
"title": "Chọn trung tâm Hoa ngữ ở Đài Loan: 7 tiêu chí kiểm tra trước khi đóng tiền",
"seo_title": "Chọn trung tâm Hoa ngữ Đài Loan: 7 tiêu chí cần kiểm tra",
"description": "Cách chọn trung tâm Hoa ngữ ở Đài Loan: kiểm tra danh sách Bộ Giáo dục, khóa 15 giờ/tuần, quy định điểm danh, chỗ ở và giấy tờ hỗ trợ visa, ARC.",
"category": "Tiếng Trung",
"cat": "tieng-trung",
"date": "2026-12-30",
"image": "fju-campus",
"image_alt": "Khuôn viên Đại học Phụ Nhân, Tân Bắc",
"takeaways": [
  "Chỉ nên chọn trung tâm có tên trong danh sách trung tâm Hoa ngữ thuộc trường đại học được phép tuyển học viên nước ngoài của Bộ Giáo dục Đài Loan (bản mới nhất tác giả tìm được: ngày 4/2/2025).",
  "Để đủ điều kiện xin thẻ cư trú ARC sau 4 tháng, khóa học phải có ít nhất 15 giờ/tuần từ thứ Hai đến thứ Sáu, và bạn không được nghỉ quá 1/4 số giờ.",
  "Học tại Đài Loan, số giờ cần để đạt mỗi cấp TOCFL chỉ khoảng một nửa so với học ở Việt Nam (theo khung của SC-TOP).",
  "Trước khi đóng tiền, hỏi rõ: lịch khai giảng, số học viên/lớp, chỗ ở, chính sách hoàn phí, giấy tờ hỗ trợ visa và ARC.",
],
"body": """
<p class="lead">Sang Đài Loan học tiếng là bước đệm phổ biến trước khi vào đại học. Nhưng chọn sai trung tâm có thể khiến bạn <strong>không xin được thẻ cư trú</strong>, mất thời gian, thậm chí phải về nước. Bài này đưa ra 7 tiêu chí cụ thể, dựa trên quy định của Bộ Giáo dục và Sở Di dân Đài Loan.</p>

<h2 id="tieu-chi-1-co-trong-danh">Tiêu chí 1: Có trong danh sách của Bộ Giáo dục không?</h2>

<p>Bộ Giáo dục Đài Loan công bố <strong>"Danh sách trung tâm Hoa ngữ thuộc các trường đại học được tuyển sinh từ nước ngoài"</strong> (我國各大學校院附設華語文教學中心可境外招生一覽表). Bản tác giả tìm được đề ngày <strong>4/2/2025</strong>, liệt kê tên trung tâm, website, địa chỉ và liên lạc, chia theo khu vực.</p>

<p>Một số trung tâm trong danh sách (ví dụ, khu vực phía Bắc):</p>

<ul>
<li>Trung tâm Ngôn ngữ – Đại học Quốc lập Trung ương (NCU)</li>
<li>Trung tâm Hoa văn – Đại học Giáo dục Quốc lập Đài Bắc (NTUE)</li>
<li>Trung tâm Ngôn ngữ (Tổ Hoa văn) và Viện Nghiên cứu Hoa ngữ Quốc tế (ICLP) – Đại học Quốc lập Đài Loan (NTU)</li>
<li>Trung tâm Giảng dạy Quốc ngữ (MTC) – Đại học Sư phạm Quốc lập Đài Loan (NTNU)</li>
<li>Trung tâm Ngôn ngữ (Tổ Hoa ngữ) – Đại học Quốc lập Dương Minh Giao Thông (NYCU)</li>
<li>Trung tâm Giảng dạy Hoa ngữ – Đại học Quốc lập Chính trị (NCCU)</li>
</ul>

<p><strong>Vì sao quan trọng?</strong> Sở Di dân chỉ cho học viên xin ARC theo diện học tiếng nếu học tại <strong>trung tâm Hoa ngữ thuộc trường đại học được Bộ Giáo dục công nhận</strong>. Học ở nơi không thuộc danh sách, bạn có thể không xin được cư trú dài hạn.</p>

<p>Danh sách có thể thay đổi. Trước khi đăng ký, hãy tra bản mới nhất trên website Bộ Giáo dục hoặc hỏi Văn phòng Đài Bắc tại Việt Nam.</p>

<h2 id="tieu-chi-2-khoa-hoc-co">Tiêu chí 2: Khóa học có đủ 15 giờ/tuần không?</h2>

<p>Theo hướng dẫn của Sở Di dân (bản 6/5/2026), để xin ARC sau khi học đủ 4 tháng, giấy xác nhận của trung tâm phải chứng minh bạn học <strong>mỗi tuần từ thứ Hai đến thứ Sáu ít nhất 15 giờ</strong>.</p>

<p>Nhiều trung tâm có cả khóa thường (đủ giờ) lẫn khóa ngắn, khóa buổi tối, khóa 1 kèm 1 (có thể ít giờ hơn). Nếu bạn định ở lâu và xin ARC, hãy chọn <strong>khóa thường đủ 15 giờ/tuần</strong>.</p>

<h2 id="tieu-chi-3-quy-dinh-diem">Tiêu chí 3: Quy định điểm danh ra sao?</h2>

<p>Bộ Giáo dục Đài Loan yêu cầu trung tâm Hoa ngữ <strong>báo cáo</strong> học viên <strong>nghỉ quá 1/4 tổng số giờ</strong> của khóa. Sở Di dân cũng yêu cầu <strong>bảng điểm danh</strong> khi xin và gia hạn ARC: nghỉ (<strong>kể cả có phép</strong>) không quá 1/4.</p>

<p>Hỏi trung tâm:</p>

<ul>
<li>Đi muộn bao nhiêu phút bị tính là nghỉ?</li>
<li>Nghỉ ốm có giấy bác sĩ có được trừ không?</li>
<li>Trung tâm cảnh báo học viên thế nào khi sắp chạm ngưỡng?</li>
</ul>

<h2 id="tieu-chi-4-lich-khai-giang">Tiêu chí 4: Lịch khai giảng và thời lượng mỗi kỳ</h2>

<p>Các trung tâm thường chia thành kỳ học (theo quý hoặc theo học kỳ). Lịch khai giảng ảnh hưởng tới:</p>

<ul>
<li>Thời điểm bạn xin visa và mua vé máy bay.</li>
<li>Mốc <strong>4 tháng</strong> để xin ARC.</li>
<li>Thời gian bạn kịp thi TOCFL và nộp hồ sơ đại học.</li>
</ul>

<p>Theo hướng dẫn của Sở Di dân, mỗi lần gia hạn ARC diện học tiếng có hiệu lực <strong>tối đa 6 tháng</strong>, và tổng thời gian lưu trú – cư trú để học tiếng <strong>về nguyên tắc không quá 2 năm</strong>. Hãy lập kế hoạch học trong khung này.</p>

<h2 id="tieu-chi-5-hoc-phi-cho">Tiêu chí 5: Học phí, chỗ ở và chính sách hoàn phí</h2>

<p>Học phí mỗi trung tâm khác nhau và thay đổi theo năm. Bài này không liệt kê mức phí vì cần tra trực tiếp trên website từng trung tâm cho đúng kỳ học.</p>

<p>Khi so sánh, hãy tính <strong>tổng chi phí</strong> cho cả thời gian học, gồm:</p>

<ul>
<li>Học phí mỗi kỳ, phí đăng ký, phí tài liệu.</li>
<li><strong>Chỗ ở</strong>: trung tâm có ký túc xá hay phải tự thuê? Nếu thuê, giá thuê khu vực đó?</li>
<li><strong>Bảo hiểm</strong>: theo Điều 22 và 26 của quy định về sinh viên nước ngoài, học viên mới khi đăng ký phải có bảo hiểm y tế và tai nạn hiệu lực ít nhất 6 tháng kể từ ngày nhập cảnh.</li>
<li><strong>Chính sách hoàn phí</strong> nếu visa bị từ chối hoặc phải dừng học.</li>
</ul>

<p>So sánh chi phí sinh hoạt giữa các thành phố: xem bài <a href="chi-phi-du-hoc-dai-loan.html">Chi phí du học Đài Loan</a>.</p>

<h2 id="tieu-chi-6-ho-tro-giay">Tiêu chí 6: Hỗ trợ giấy tờ visa và ARC</h2>

<p>Trung tâm cần cung cấp:</p>

<ul>
<li><strong>Giấy báo nhập học</strong> để xin visa học tiếng.</li>
<li><strong>Giấy xác nhận đang học, giấy đăng ký học, bảng điểm danh</strong> để xin và gia hạn ARC.</li>
</ul>

<p>Hồ sơ visa du học tiếng Hoa của TECO TP.HCM yêu cầu chứng chỉ ngoại ngữ: <strong>TOCFL từ cấp 1</strong>, hoặc tiếng Anh (TOEFL iBT 18, TOEIC 300, IELTS 2.5), hoặc đang học chuyên ngành tiếng Hoa/Anh ở Việt Nam với điều kiện về điểm. Hỏi trung tâm xem họ có kinh nghiệm hỗ trợ học viên Việt Nam không.</p>

<h2 id="tieu-chi-7-phu-hop-muc">Tiêu chí 7: Phù hợp mục tiêu của bạn</h2>

<table>
<thead><tr><th>Mục tiêu</th><th>Nên ưu tiên</th></tr></thead>
<tbody>
<tr><td>Lên đại học ở chính trường đó</td><td>Trung tâm thuộc trường bạn muốn học</td></tr><tr><td>Đạt TOCFL nhanh</td><td>Khóa thường đủ giờ, lớp nhỏ, có luyện đề</td></tr><tr><td>Học bổng Hoa ngữ (HES)</td><td>Đọc điều kiện về trung tâm trong thông báo học bổng HES năm bạn nộp</td></tr><tr><td>Tiết kiệm chi phí</td><td>Trung tâm ở thành phố có chi phí sinh hoạt thấp hơn</td></tr><tr><td>Trải nghiệm thành phố lớn</td><td>Đài Bắc, Tân Bắc</td></tr>
</tbody>
</table>

<h2 id="hoc-o-dai-loan-nhanh-hon">Học ở Đài Loan nhanh hơn bao nhiêu?</h2>

<p>Chi tiết số giờ và kế hoạch học có trong bài <a href="tocfl-cap-2-bao-lau-thi-dat.html">Bao lâu thì đạt TOCFL cấp 2?</a></p>

<p>Theo khung giờ học của SC-TOP, để đạt <strong>TOCFL cấp 2</strong>:</p>

<ul>
<li>Học tại nơi nói tiếng Trung: <strong>240–360 giờ</strong>.</li>
<li>Học tại nơi không nói tiếng Trung: <strong>480–720 giờ</strong>.</li>
</ul>

<p>Với khóa 15 giờ/tuần, 240–360 giờ tương đương khoảng <strong>16–24 tuần</strong> học. Đây là tính toán dựa trên khung của SC-TOP, không phải cam kết của trung tâm nào.</p>

<h2 id="cau-hoi-nen-gui-email-cho">Câu hỏi nên gửi email cho trung tâm</h2>

<ol>
<li>Trung tâm có trong danh sách được tuyển sinh từ nước ngoài của Bộ Giáo dục không?</li>
<li>Khóa thường có bao nhiêu giờ/tuần? Bao nhiêu học viên/lớp?</li>
<li>Lịch khai giảng 12 tháng tới?</li>
<li>Học phí, phí đăng ký, chính sách hoàn phí?</li>
<li>Có ký túc xá hoặc hỗ trợ tìm nhà không?</li>
<li>Quy định điểm danh và cách tính nghỉ?</li>
<li>Có hỗ trợ học viên chuyển lên hệ đại học của trường không?</li>
</ol>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Bộ Giáo dục Đài Loan – Danh sách trung tâm Hoa ngữ thuộc các trường đại học được tuyển sinh từ nước ngoài (bản 4/2/2025) (ws.moe.edu.tw); Sở Di dân Đài Loan – Hướng dẫn nộp hồ sơ cư trú online cho sinh viên nước ngoài (bản 6/5/2026) (immigration.gov.tw); Bộ Giáo dục Đài Loan – Quy định về sinh viên nước ngoài sang Đài Loan học, Điều 22, 26 (edu.law.moe.gov.tw); Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Hướng dẫn xin visa du học tiếng Hoa (roc-taiwan.org); SC-TOP – Tài liệu giới thiệu TOCFL (số giờ học theo cấp) (tocfl.edu.tw). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Học ở trung tâm tư nhân bên ngoài có được không?", "Bạn vẫn có thể học, nhưng để xin visa du học tiếng và ARC theo diện học tiếng, Sở Di dân yêu cầu trung tâm thuộc trường đại học được Bộ Giáo dục công nhận. Kiểm tra kỹ trước khi đăng ký."),
  ("Học viên trung tâm Hoa ngữ có được làm thêm không?", "Học viên chỉ được làm thêm khi có giấy phép lao động, với điều kiện riêng cho học viên Hoa ngữ. Hãy hỏi trung tâm về quy định hiện hành trước khi nhận bất kỳ công việc nào."),
  ("Có nên đi qua công ty tư vấn để đăng ký trung tâm không?", "Bạn có thể tự đăng ký trực tiếp với trung tâm. Nếu dùng dịch vụ tư vấn, hãy xem bài Cách chọn công ty tư vấn du học Đài Loan."),
],
},
# Bài mới (2026-12-30) – dai-hoc-quoc-lap-dai-loan-va-ky-thuat-khac-gi
{
"slug": "dai-hoc-quoc-lap-dai-loan-va-ky-thuat-khac-gi",
"title": "Đại học và đại học khoa học kỹ thuật ở Đài Loan khác nhau thế nào? Chọn loại nào?",
"seo_title": "Đại học và đại học khoa học kỹ thuật Đài Loan khác gì?",
"description": "Đài Loan có đại học phổ thông (học thuật) và đại học khoa học kỹ thuật (ứng dụng, gắn doanh nghiệp). So sánh mục tiêu, giảng viên, thực tập, cách chọn.",
"category": "Trường học",
"cat": "truong",
"date": "2026-12-30",
"image": "nycu-aerial",
"image_alt": "Khuôn viên Đại học Dương Minh Giao Thông và Đại học Thanh Hoa nhìn từ trên cao, Tân Trúc",
"takeaways": [
  "Giáo dục đại học Đài Loan có hai nhánh chính: đại học phổ thông (一般大學) và hệ kỹ thuật – nghề nghiệp gồm đại học khoa học kỹ thuật (科技大學), học viện kỹ thuật (技術學院) và trường chuyên khoa (專科學校).",
  "Theo Bộ Giáo dục Đài Loan: hệ kỹ thuật dạy khoa học ứng dụng và kỹ thuật, đào tạo nhân lực thực hành; đại học phổ thông nghiên cứu học thuật chuyên sâu, đào tạo nhân tài chuyên môn.",
  "Năm học 2025–2026, Đài Loan có 139 trường đại học, cao đẳng (bậc đại học và chuyên khoa).",
  "Bằng cử nhân của hai loại trường đều là bằng đại học. Chọn loại nào nên dựa vào mục tiêu nghề nghiệp, ngành học và cách bạn thích học, không dựa vào tên gọi.",
],
"body": """
<p class="lead">Khi xem danh sách trường Đài Loan, học sinh Việt Nam hay thắc mắc: "Đại học Khoa học Kỹ thuật" có "kém" hơn "Đại học" không? Câu trả lời là <strong>không phải kém hơn, mà khác định hướng</strong>. Bài này giải thích sự khác nhau dựa trên luật và số liệu của Bộ Giáo dục Đài Loan.</p>

<h2 id="he-thong-dai-hoc-dai-loan">Hệ thống đại học Đài Loan gồm những gì?</h2>

<p>Theo phần giải thích thuật ngữ trong báo cáo thống kê năm học 2025–2026 (năm học 114) của Bộ Giáo dục Đài Loan, giáo dục bậc cao (大專校院) gồm:</p>

<table>
<thead><tr><th>Loại trường</th><th>Tên tiếng Trung</th><th>Định hướng theo Bộ Giáo dục</th></tr></thead>
<tbody>
<tr><td>Đại học (phổ thông)</td><td>一般大學</td><td>Nghiên cứu học thuật chuyên sâu, đào tạo nhân tài chuyên môn</td></tr><tr><td>Học viện độc lập</td><td>獨立學院</td><td>Như trên</td></tr><tr><td>Đại học khoa học kỹ thuật</td><td>科技大學</td><td>Dạy khoa học ứng dụng và kỹ thuật, đào tạo nhân lực thực hành</td></tr><tr><td>Học viện kỹ thuật</td><td>技術學院</td><td>Như trên</td></tr><tr><td>Trường chuyên khoa</td><td>專科學校</td><td>Như trên</td></tr>
</tbody>
</table>

<p>Cùng báo cáo đó cho biết năm học 2025–2026 có tổng cộng <strong>139 trường</strong> bậc này, giảm 1 trường so với năm trước và giảm 13 trường so với năm học 2020–2021.</p>

<h2 id="luat-giao-duc-ky-thuat-va">Luật Giáo dục Kỹ thuật và Nghề nghiệp nói gì?</h2>

<p>Luật Giáo dục Kỹ thuật và Nghề nghiệp (技術及職業教育法) định nghĩa <strong>"trường kỹ thuật bậc cao" (技專校院)</strong> gồm <strong>trường chuyên khoa, học viện kỹ thuật và đại học khoa học kỹ thuật</strong>. Một số quy định cho thấy rõ định hướng thực hành:</p>

<ul>
<li><strong>Chương trình gắn với doanh nghiệp.</strong> Trường được cùng doanh nghiệp thiết kế môn chuyên ngành. Trường kỹ thuật bậc cao phải <strong>rà soát nội dung môn học hằng năm</strong> theo tiêu chuẩn năng lực nghề do các bộ ngành công bố (Điều 11).</li>
<li><strong>Thực tập.</strong> Trường được mở môn thực tập theo tính chất ngành, kể cả thực tập ngoài trường (Điều 12).</li>
<li><strong>Giảng viên có kinh nghiệm doanh nghiệp.</strong> Giảng viên môn chuyên ngành, môn kỹ thuật phải có <strong>ít nhất 1 năm kinh nghiệm làm việc thực tế</strong> liên quan (Điều 25, có ngoại lệ cho người đã giảng dạy trước khi luật có hiệu lực).</li>
<li><strong>Giảng viên định kỳ về doanh nghiệp.</strong> Cứ <strong>6 năm</strong> giảng dạy, giảng viên chuyên ngành phải đi nghiên cứu, tập huấn tại doanh nghiệp liên quan; với trường kỹ thuật bậc cao, <strong>ít nhất nửa năm</strong> (Điều 26).</li>
</ul>

<p>Nói ngắn gọn: hệ kỹ thuật được thiết kế để <strong>gần doanh nghiệp hơn</strong>.</p>

<h2 id="so-sanh-hai-loai-truong">So sánh hai loại trường</h2>

<table>
<thead><tr><th>Tiêu chí</th><th>Đại học phổ thông</th><th>Đại học khoa học kỹ thuật</th></tr></thead>
<tbody>
<tr><td>Mục tiêu đào tạo</td><td>Học thuật, nghiên cứu</td><td>Ứng dụng, thực hành</td></tr><tr><td>Chương trình</td><td>Nặng lý thuyết, nền tảng rộng</td><td>Gắn tiêu chuẩn năng lực nghề, rà soát hằng năm</td></tr><tr><td>Giảng viên</td><td>Chủ yếu giảng viên nghiên cứu</td><td>Giảng viên chuyên ngành có kinh nghiệm doanh nghiệp theo luật</td></tr><tr><td>Thực tập</td><td>Tùy ngành</td><td>Được luật khuyến khích, phổ biến</td></tr><tr><td>Phù hợp với</td><td>Người muốn học lên thạc sĩ, tiến sĩ, làm nghiên cứu</td><td>Người muốn đi làm sớm, thích học qua thực hành</td></tr><tr><td>Bằng cấp</td><td>Cử nhân, thạc sĩ, tiến sĩ</td><td>Có trường đào tạo đủ cử nhân, thạc sĩ, tiến sĩ (ví dụ Taipei Tech tuyển cả ba bậc)</td></tr>
</tbody>
</table>

<p><em>Phần "phù hợp với" là nhận định của tác giả dựa trên định hướng đào tạo, không phải quy định.</em></p>

<h2 id="hieu-lam-khoa-hoc-ky-thuat">Hiểu lầm: "khoa học kỹ thuật" = trường yếu?</h2>

<p>Không đúng. Trong hệ kỹ thuật có nhiều trường mạnh, ví dụ <strong>Đại học Khoa học Kỹ thuật Quốc lập Đài Loan (NTUST)</strong> hay <strong>Đại học Khoa học Kỹ thuật Quốc lập Đài Bắc (Taipei Tech)</strong>. Ngược lại, chất lượng các trường đại học phổ thông cũng không đồng đều.</p>

<p>Khi đánh giá trường, hãy xem:</p>

<ul>
<li><strong>Trường công lập hay tư thục</strong>, được Bộ Giáo dục công nhận không.</li>
<li><strong>Chất lượng ngành cụ thể</strong> bạn định học, không chỉ tên trường.</li>
<li><strong>Liên kết doanh nghiệp, tỷ lệ việc làm</strong> (hỏi trường số liệu).</li>
<li><strong>Học bổng và chi phí.</strong> Ví dụ trang tuyển sinh của Taipei Tech nêu chứng minh tài chính tối thiểu 150.000 Đài tệ và có nhiều học bổng cho sinh viên quốc tế.</li>
</ul>

<p>Xem thêm bài <a href="top-truong-dai-hoc-dai-loan.html">Top trường đại học Đài Loan</a> và <a href="danh-sach-truong-dai-hoc-vien-nghien-cuu-dai-loan.html">Danh sách trường đại học, viện nghiên cứu</a>.</p>

<h2 id="nguong-tieng-trung-co-khac-khong">Ngưỡng tiếng Trung có khác không?</h2>

<p>Theo SC-TOP, Bộ Giáo dục Đài Loan quy định các khoa dạy bằng tiếng Trung phải đặt ngưỡng tối thiểu <strong>TOCFL cấp 2 (A2)</strong>, <strong>trừ</strong> một số lớp có quy định riêng như <strong>lớp dự bị quốc tế (國際專修部)</strong> và <strong>lớp hợp tác học – làm theo chính sách Hướng Nam mới</strong> (新南向國際產學合作專班).</p>

<p>Khi xin visa, Văn phòng Đài Bắc tại Hà Nội yêu cầu:</p>

<ul>
<li>Hệ đại học trở lên (dạy bằng tiếng Trung): TOCFL <strong>từ cấp 2</strong>.</li>
<li>Các <strong>lớp chuyên ban</strong> (năm đầu học tiếng Hoa): TOCFL <strong>từ cấp 1</strong>.</li>
</ul>

<p>Các lớp có năm đầu học tiếng Hoa thường do trường mở theo dự án riêng. Trước khi đăng ký, hãy kiểm tra kỹ: lớp có được Bộ Giáo dục duyệt không, năm đầu học gì, có cho làm thêm không, điều kiện tốt nghiệp ra sao. Xem bài <a href="cac-he-du-hoc-dai-loan.html">Các hệ du học Đài Loan</a> để biết thêm.</p>

<h2 id="nen-chon-loai-truong-nao">Nên chọn loại trường nào?</h2>

<p>Tự hỏi 4 câu:</p>

<ol>
<li><strong>Sau tốt nghiệp muốn làm gì?</strong> Đi làm ngay trong ngành kỹ thuật, sản xuất, dịch vụ → hệ kỹ thuật là lựa chọn tốt. Muốn làm nghiên cứu, giảng dạy → đại học phổ thông có lợi thế.</li>
<li><strong>Thích học kiểu nào?</strong> Thích làm dự án, thực hành, thực tập → hệ kỹ thuật. Thích lý thuyết, đọc nhiều → đại học phổ thông.</li>
<li><strong>Ngành nào?</strong> Theo quan sát của tác giả, các ngành nặng học thuật như y khoa, luật, khoa học cơ bản thường nằm ở đại học phổ thông; kỹ thuật, quản trị, thiết kế có ở cả hai loại trường. Hãy tra danh sách ngành của từng trường.</li>
<li><strong>Ngân sách?</strong> So học phí và học bổng của từng trường cụ thể. Với sinh viên quốc tế, trường công không phải lúc nào cũng rẻ hơn nhiều. Ví dụ, năm học 2026–2027 NTU thu sinh viên quốc tế hệ cử nhân ngành kỹ thuật <strong>58.940 Đài tệ/học kỳ</strong> (xem bài <a href="hoc-phi-dai-hoc-dai-loan-cong-lap-tu-thuc.html">Học phí đại học Đài Loan</a>).</li>
</ol>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Luật Giáo dục Kỹ thuật và Nghề nghiệp (技術及職業教育法), Điều 3, 11, 12, 25, 26 – Cơ sở dữ liệu pháp luật quốc gia Đài Loan (law.moj.gov.tw); Bộ Giáo dục Đài Loan – Phân tích tóm tắt thống kê cơ bản các cấp học năm học 114 (2025–2026) (stats.moe.gov.tw); SC-TOP – Công dụng chứng chỉ TOCFL khi du học Đài Loan (tocfl.edu.tw); Văn phòng Kinh tế và Văn hóa Đài Bắc tại Việt Nam – Hướng dẫn thủ tục xin visa du học chính quy (roc-taiwan.org); Taipei Tech – Trang tuyển sinh sinh viên quốc tế (oia.ntut.edu.tw); Đại học Quốc lập Đài Loan – Bảng phí năm học 115 (2026–2027) (ntuinfo.ntu.edu.tw). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Bằng của đại học khoa học kỹ thuật có được công nhận như đại học thường không?", "Cả hai đều cấp bằng cử nhân, thạc sĩ, tiến sĩ trong hệ thống giáo dục bậc cao của Đài Loan. Khi về Việt Nam công nhận văn bằng, thủ tục theo quy định của Việt Nam áp dụng cho cả hai."),
  ("Học đại học khoa học kỹ thuật rồi có học thạc sĩ ở đại học phổ thông được không?", "Được. Sinh viên quốc tế đã tốt nghiệp đại học tại Đài Loan có thể dùng bằng và bảng điểm của trường Đài Loan để nộp thạc sĩ theo quy định của Bộ Giáo dục và của trường nhận hồ sơ."),
  ("Trường chuyên khoa (專科) có phù hợp với học sinh Việt Nam không?", "Trường chuyên khoa đào tạo bậc thấp hơn đại học. Hãy cân nhắc kỹ bằng cấp nhận được và điều kiện học tiếp. Bài này tập trung vào bậc đại học."),
],
},
# Bài mới (2026-12-31) – dang-ky-thi-tocfl-tai-viet-nam
{
"slug": "dang-ky-thi-tocfl-tai-viet-nam",
"title": "Thi TOCFL tại Việt Nam năm 2027: địa điểm, lịch thi, lệ phí và cách đăng ký",
"seo_title": "Thi TOCFL tại Việt Nam 2027: lịch thi, địa điểm, lệ phí",
"description": "Lịch thi TOCFL tại Việt Nam năm 2027: 7 đơn vị tổ chức ở Hà Nội, TP.HCM, Cần Thơ, Thái Nguyên, Hải Dương, Vinh, Hà Tĩnh; lệ phí 700.000 đồng; cách đăng ký.",
"category": "Tiếng Trung",
"cat": "tieng-trung",
"date": "2026-12-31",
"image": "nccu-library",
"image_alt": "Sinh viên tự học trong thư viện chính Đại học Chính trị Quốc gia Đài Loan",
"takeaways": [
  "Theo lịch trên website chính thức của Ủy ban TOCFL (SC-TOP, tra cứu ngày 31/12/2026), năm 2027 có 96 ca thi TOCFL tại Việt Nam do 7 đơn vị tổ chức: Hà Nội, TP.HCM, Cần Thơ, Thái Nguyên, Hải Dương, Vinh và Hà Tĩnh.",
  "Tất cả các ca ở Việt Nam là thi Nghe + Đọc trên máy tính, lệ phí niêm yết 700.000 đồng/lần, có chọn chữ phồn thể hoặc giản thể.",
  "Hạn đăng ký thường đóng trước ngày thi 1–2 tháng. Ví dụ ca 19/2/2027 ở Hà Nội nhận đăng ký từ 10/12/2026 đến 10/1/2027.",
  "Từ năm 2026, TOCFL chỉ cấp bảng điểm và chứng chỉ điện tử, không in bản giấy. Chứng chỉ không ghi thời hạn, nhưng trường hoặc cơ quan nhận hồ sơ có thể tự đặt yêu cầu.",
],
"body": """
<p class="lead">Muốn du học Đài Loan hệ đại học dạy bằng tiếng Trung, bạn cần chứng chỉ <strong>TOCFL</strong>. Theo Văn phòng Kinh tế và Văn hóa Đài Bắc tại Hà Nội, người xin visa du học đại học trở lên phải nộp <strong>TOCFL cấp 2 trở lên</strong>; người học lớp dự bị (năm đầu học tiếng Hoa) cần <strong>cấp 1 trở lên</strong>.</p>

<p>Câu hỏi tiếp theo luôn là: <strong>thi ở đâu, khi nào, bao nhiêu tiền?</strong> Bài này tổng hợp trực tiếp từ hệ thống đăng ký thi toàn cầu của SC-TOP (đơn vị thuộc Bộ Giáo dục Đài Loan quản lý kỳ thi TOCFL).</p>

<h2 id="cac-don-vi-to-chuc-thi">Các đơn vị tổ chức thi TOCFL tại Việt Nam</h2>

<p>Trang giới thiệu "Thi toàn cầu" của SC-TOP cho biết: ở nước ngoài, việc tổ chức thi thường <strong>ủy thác cho Phòng Giáo dục của cơ quan đại diện Đài Loan</strong>, và <strong>cách đăng ký, lệ phí do từng nơi quy định</strong>. Tại Việt Nam, danh sách gồm:</p>

<table>
<thead><tr><th>Khu vực</th><th>Đơn vị tổ chức (theo SC-TOP)</th><th>Số ca năm 2027</th></tr></thead>
<tbody>
<tr><td>Hà Nội</td><td>Phòng Giáo dục – Văn phòng Kinh tế và Văn hóa Đài Bắc tại Hà Nội</td><td>20</td></tr><tr><td>TP.HCM</td><td>Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM (địa điểm: Trường Đài Loan tại TP.HCM – 越南胡志明市臺灣學校)</td><td>20</td></tr><tr><td>Cần Thơ</td><td>Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM (địa điểm: Đại học Cần Thơ)</td><td>5</td></tr><tr><td>Thái Nguyên</td><td>Đại học Thái Nguyên</td><td>11</td></tr><tr><td>Hải Dương</td><td>Đại học Thành Đông</td><td>11</td></tr><tr><td>Nghệ An</td><td>Đại học Vinh</td><td>17</td></tr><tr><td>Hà Tĩnh</td><td>Đại học Hà Tĩnh</td><td>12</td></tr>
</tbody>
</table>

<p><em>Số ca được đếm từ bảng "測驗場次" (danh sách ca thi) trên website SC-TOP ngày 31/12/2026. Lịch có thể được bổ sung hoặc thay đổi.</em></p>

<p><strong>Liên hệ chính thức (theo SC-TOP):</strong></p>

<ul>
<li><strong>Hà Nội:</strong> Phòng Giáo dục, Văn phòng Kinh tế và Văn hóa Đài Bắc tại Việt Nam – Phòng 305, tòa HITC, 239 Xuân Thủy, Cầu Giấy, Hà Nội. Email: tweduvn@gmail.com.</li>
<li><strong>TP.HCM:</strong> Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Phòng 220, 336 Nguyễn Tri Phương, Quận 10 (địa chỉ cũ). Email: tocflhcmc@mail.moe.gov.tw hoặc tocflhcmc@gmail.com.</li>
<li>Các trường đại học Thái Nguyên, Thành Đông, Vinh, Hà Tĩnh: xem mục liên hệ trên trang SC-TOP hoặc website của trường.</li>
</ul>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Lưu ý:</strong> Địa chỉ trên là thông tin SC-TOP đăng. Sau sắp xếp đơn vị hành chính năm 2025, tên phường/quận ở Việt Nam đã thay đổi. Hãy xác nhận lại địa điểm trong email xác nhận dự thi.</p></div>

<h2 id="lich-thi-quy-i-2027-va">Lịch thi quý I/2027 và hạn đăng ký</h2>

<p>Một số ca tiêu biểu đầu năm 2027 (trích từ bảng SC-TOP):</p>

<table>
<thead><tr><th>Ngày thi</th><th>Đơn vị</th><th>Thời gian nhận đăng ký</th></tr></thead>
<tbody>
<tr><td>10/1/2027</td><td>Đại học Thái Nguyên</td><td>18/11 – 10/12/2026</td></tr><tr><td>23/1/2027</td><td>TP.HCM (Trường Đài Loan tại TP.HCM)</td><td>23/11 – 7/12/2026</td></tr><tr><td>30/1/2027</td><td>Đại học Hà Tĩnh</td><td>11/12 – 21/12/2026</td></tr><tr><td>19/2/2027</td><td>Hà Nội (Phòng Giáo dục)</td><td>10/12/2026 – 10/1/2027</td></tr><tr><td>21/2/2027</td><td>TP.HCM</td><td>10/12/2026 – 4/1/2027</td></tr><tr><td>26/2/2027</td><td>Hà Nội</td><td>17/12/2026 – 17/1/2027</td></tr><tr><td>28/2/2027</td><td>Đại học Vinh</td><td>8/12/2026 – 19/1/2027</td></tr><tr><td>7/3/2027</td><td>Đại học Thành Đông</td><td>28/11/2026 – 15/1/2027</td></tr><tr><td>12/3/2027</td><td>Hà Nội</td><td>31/12/2026 – 31/1/2027</td></tr><tr><td>21/3/2027</td><td>Cần Thơ (Đại học Cần Thơ)</td><td>10/12/2026 – 25/1/2027</td></tr><tr><td>26/3/2027</td><td>Hà Nội</td><td>14/1 – 14/2/2027</td></tr><tr><td>27/3/2027</td><td>TP.HCM</td><td>11/1 – 25/1/2027</td></tr>
</tbody>
</table>

<p><em>Tại thời điểm đăng bài (31/12/2026), hạn đăng ký của các ca tháng 1/2027 trong bảng đã đóng. Hãy xem các ca từ tháng 2/2027 trở đi.</em></p>

<p><strong>Nhận xét:</strong></p>

<ul>
<li>Hà Nội và TP.HCM có ca thi <strong>gần như mỗi tháng</strong>. Từ tháng 2 đến tháng 8/2027, Hà Nội thường có 2 ca/tháng.</li>
<li><strong>Hạn đăng ký đóng sớm</strong>, có ca ở TP.HCM chỉ mở đăng ký khoảng 2 tuần. Đừng đợi gần ngày thi mới đăng ký.</li>
<li>Lịch kéo dài tới tháng 12/2027, nên nếu lỡ một ca, bạn vẫn có ca tiếp theo.</li>
</ul>

<h2 id="hinh-thuc-thi-va-le-phi">Hình thức thi và lệ phí</h2>

<p>Tất cả <strong>96 ca</strong> ở Việt Nam năm 2027 đều là:</p>

<ul>
<li><strong>Formal TOCFL Listening Reading (Computer-based)</strong> – thi chính thức, kỹ năng <strong>Nghe và Đọc</strong>, làm bài <strong>trên máy tính</strong>.</li>
<li>Lệ phí niêm yết: <strong>700.000 đồng</strong> (giống nhau cho chữ phồn thể và giản thể).</li>
</ul>

<p>Theo phần hỏi đáp của SC-TOP, kỳ thi ở <strong>Đài Loan</strong> chỉ dùng chữ phồn thể, còn kỳ thi <strong>ở nước ngoài</strong> cho chọn phồn thể hoặc giản thể. Nếu bạn định du học Đài Loan, nên học và thi <strong>phồn thể</strong> để quen với chữ dùng hằng ngày ở đó.</p>

<p>Khi đăng ký, bạn chọn <strong>band</strong> (A, B hoặc C), không chọn cấp. Ví dụ muốn đạt cấp 2, bạn thi <strong>Band A</strong> và cần đạt ngưỡng điểm cấp 2. Chi tiết cấu trúc đề xem bài <a href="cau-truc-de-thi-tocfl-nghe-doc.html">Cấu trúc đề thi TOCFL nghe – đọc</a>.</p>

<h2 id="cach-dang-ky-cac-buoc-chung">Cách đăng ký (các bước chung)</h2>

<p>Theo SC-TOP, <strong>cách đăng ký và thanh toán do từng đơn vị ở nước sở tại quy định</strong>. Quy trình thường gồm:</p>

<ol>
<li><strong>Chọn ca thi</strong> trên trang "Thi toàn cầu – Danh sách ca thi" của SC-TOP (lọc quốc gia Vietnam), xem ngày thi, hạn đăng ký và đơn vị tổ chức.</li>
<li><strong>Bấm đăng ký</strong> hoặc vào website của đơn vị tổ chức theo đường dẫn trên trang SC-TOP.</li>
<li><strong>Điền thông tin</strong> đúng như hộ chiếu/CCCD (họ tên không dấu, ngày sinh). Thông tin này in lên chứng chỉ.</li>
<li><strong>Nộp lệ phí</strong> theo hướng dẫn của đơn vị (chuyển khoản hoặc nộp trực tiếp).</li>
<li><strong>Nhận email xác nhận</strong> và giấy báo dự thi; đọc kỹ giờ có mặt và giấy tờ phải mang.</li>
</ol>

<p>Mọi câu hỏi về <strong>công bố điểm và nhận chứng chỉ</strong> khi thi ở nước ngoài, SC-TOP hướng dẫn <strong>liên hệ trực tiếp đơn vị tổ chức</strong>.</p>

<h2 id="chung-chi-dien-tu-va-thoi">Chứng chỉ điện tử và "thời hạn" của TOCFL</h2>

<p>Theo phần hỏi đáp của SC-TOP:</p>

<ul>
<li>Từ năm 2026, TOCFL chuyển sang <strong>bảng điểm và chứng chỉ điện tử</strong>. Các kỳ thi từ <strong>1/1/2026</strong> không còn in và gửi bản giấy. Bản điện tử có <strong>giá trị như bản giấy</strong> và là văn bản điện tử chính thức của Bộ Giáo dục Đài Loan. Nếu cần, bạn tự in ra.</li>
<li>Bảng điểm và chứng chỉ <strong>không có "thời hạn hiệu lực"</strong>. Tuy vậy, trường đại học hoặc cơ quan tuyển dụng có thể có quy định riêng. Hãy kiểm tra yêu cầu của nơi nhận hồ sơ.</li>
<li>Việc xin cấp thêm bảng điểm/chứng chỉ phải làm trong <strong>2 năm</strong> kể từ ngày thi.</li>
</ul>

<h2 id="khong-co-ca-phu-hop-thi">Không có ca phù hợp? Thi tại nhà (Home test)</h2>

<p>SC-TOP có hình thức <strong>thi tại nhà qua mạng</strong>, có giám thị trực tuyến:</p>

<ul>
<li>Mở cho khu vực <strong>chưa có điểm thi</strong>, hoặc nơi có điểm thi nhưng <strong>không có kỳ thi chính thức trong khoảng 2 tháng trước và sau</strong> thời điểm bạn xin thi.</li>
<li>Chỉ thi <strong>Nghe – Đọc</strong> dạng <strong>thích ứng</strong> (máy tính tự điều chỉnh độ khó), kết quả bao trùm Band A, B, C. Thời gian thi khoảng 2 giờ, tính cả khâu kiểm tra khoảng 2,5 giờ.</li>
<li>Lệ phí <strong>3.000 Đài tệ</strong>, thanh toán bằng <strong>thẻ tín dụng</strong>, đã nộp thì <strong>không hoàn</strong>.</li>
<li>Yêu cầu máy tính Windows 10/macOS 12 trở lên, mạng từ 5 Mbps, tai nghe có dây, webcam, trình duyệt Chrome, phần mềm TeamViewer, phòng kín chỉ có một mình.</li>
<li>Người thi tại nhà <strong>không được thi lại cùng cấp độ trong vòng 1 năm</strong>.</li>
</ul>

<p>Vì Việt Nam có ca thi gần như hằng tháng, đa số các bạn <strong>nên thi tại điểm thi</strong>, vừa rẻ hơn vừa ít rủi ro kỹ thuật.</p>

<h2 id="nen-thi-vao-thoi-diem-nao">Nên thi vào thời điểm nào?</h2>

<p>Với kỳ nhập học <strong>tháng 9/2027</strong>, nhiều trường nhận hồ sơ từ cuối năm 2026 đến khoảng tháng 3/2027. Ví dụ, Đại học Quốc lập Thành Công (NCKU) nhận hồ sơ sinh viên quốc tế kỳ Fall 2027 từ <strong>11/12/2026 đến 3/3/2027</strong>. Nếu trường yêu cầu nộp TOCFL cùng hồ sơ, bạn cần <strong>có kết quả trước hạn nộp</strong>. Lịch gợi ý:</p>

<ul>
<li><strong>Đã sẵn sàng cấp 2:</strong> đăng ký ngay các ca tháng 2–3/2027.</li>
<li><strong>Chưa đủ trình độ:</strong> chọn ca tháng 4–6/2027 để kịp làm hồ sơ visa (visa cần chứng chỉ TOCFL cấp 2 trở lên với hệ đại học dạy bằng tiếng Trung). Đồng thời hỏi trường có chấp nhận bổ sung chứng chỉ sau không.</li>
<li><strong>Xin học bổng Bộ Giáo dục (MOE):</strong> xem kỹ yêu cầu tiếng Trung trong thông báo học bổng năm 2027 của Văn phòng Đài Bắc.</li>
</ul>

<p>Lộ trình chi tiết xem <a href="lo-trinh-du-hoc-dai-loan-ky-thang-9-2027.html">Lộ trình du học Đài Loan kỳ tháng 9/2027</a>.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> SC-TOP – Thi toàn cầu: giới thiệu và danh sách đơn vị tổ chức (tocfl.edu.tw); SC-TOP – Thi toàn cầu: danh sách ca thi (lọc Vietnam, năm 2027) (tocfl.edu.tw); SC-TOP – Hướng dẫn thi tại nhà (居家考試申請須知) (tocfl.edu.tw); SC-TOP – Câu hỏi thường gặp (chứng chỉ điện tử, thời hạn, chữ phồn/giản thể) (tocfl.edu.tw); Văn phòng Kinh tế và Văn hóa Đài Bắc tại Việt Nam (Hà Nội) – Hướng dẫn thủ tục xin visa du học chính quy (roc-taiwan.org); NCKU – Trang nộp hồ sơ sinh viên quốc tế kỳ Fall 2027 (oia.ncku.edu.tw). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Thi TOCFL ở Việt Nam có kỹ năng Nói và Viết không?", "Theo lịch năm 2027 trên website SC-TOP, các ca ở Việt Nam đều là thi Nghe – Đọc trên máy tính. Visa du học và đa số trường chỉ yêu cầu kết quả Nghe – Đọc."),
  ("Lệ phí thi TOCFL ở Việt Nam là bao nhiêu?", "Bảng ca thi của SC-TOP niêm yết 700.000 đồng cho mỗi ca ở Việt Nam. Hãy xác nhận lại với đơn vị tổ chức khi đóng tiền."),
  ("Bao lâu thì có kết quả?", "SC-TOP không công bố một thời gian chung cho kỳ thi ở nước ngoài, mà hướng dẫn hỏi trực tiếp đơn vị tổ chức. Nếu cần chứng chỉ gấp để nộp hồ sơ, hãy hỏi rõ trước khi đăng ký."),
  ("Chứng chỉ TOCFL thi năm 2025 còn dùng được không?", "Chứng chỉ không ghi thời hạn. Tuy nhiên trường và cơ quan nhận hồ sơ có thể quy định chỉ nhận kết quả trong một khoảng thời gian nhất định. Hãy đọc kỹ hướng dẫn tuyển sinh."),
],
},
# Bài mới (2026-12-31) – chuong-trinh-day-bang-tieng-anh-dai-loan
{
"slug": "chuong-trinh-day-bang-tieng-anh-dai-loan",
"title": "Du học Đài Loan bằng tiếng Anh: có bao nhiêu chương trình, ngành nào, cần IELTS bao nhiêu?",
"seo_title": "Du học Đài Loan bằng tiếng Anh: chương trình và yêu cầu",
"description": "Study in Taiwan liệt kê 358 chương trình dạy trên 90% bằng tiếng Anh tại 42 trường. Ngành phổ biến, yêu cầu IELTS/TOEFL của visa và của trường, cách kiểm tra.",
"category": "Chương trình",
"cat": "chuong-trinh",
"date": "2026-12-31",
"image": "academia-sinica",
"image_alt": "Khuôn viên Viện Nghiên cứu Trung ương (Academia Sinica) ở Đài Bắc nhìn từ trên cao",
"takeaways": [
  "Cổng Study in Taiwan (Bộ Giáo dục Đài Loan) có 2.992 mục chương trình. Trong đó 358 mục được gắn nhãn dạy trên 90% bằng tiếng Anh, thuộc 42 trường (tra cứu ngày 31/12/2026).",
  "Chương trình toàn tiếng Anh tập trung ở bậc thạc sĩ, tiến sĩ. Chỉ 111 mục trong nhóm trên có bậc cử nhân, thuộc 29 trường.",
  "Ngành nhiều nhất: kỹ thuật – sản xuất, khoa học tự nhiên, kinh doanh – quản trị – luật, sức khỏe, CNTT.",
  "Visa du học: hai Văn phòng Đài Bắc tại Việt Nam yêu cầu chứng chỉ tiếng Anh tối thiểu IELTS 3.0 / TOEFL iBT 26 / TOEIC 375. Nhưng trường thường đòi cao hơn, ví dụ NCKU yêu cầu CEFR B1 trở lên.",
  "Nhãn \"tiếng Anh\" trên cổng thông tin không thay thế xác nhận của trường. Luôn kiểm tra trang tuyển sinh của khoa.",
],
"body": """
<p class="lead">"Không biết tiếng Trung có du học Đài Loan được không?" Câu trả lời là <strong>có</strong>, nếu bạn chọn đúng chương trình. Nhưng số lựa chọn <strong>ít hơn nhiều</strong> so với chương trình dạy bằng tiếng Trung, nhất là ở bậc đại học. Bài viết này dùng dữ liệu trực tiếp từ cổng Study in Taiwan và quy định chính thức để bạn có bức tranh thực tế.</p>

<h2 id="co-bao-nhieu-chuong-trinh-day">Có bao nhiêu chương trình dạy bằng tiếng Anh?</h2>

<p>Cổng <strong>Study in Taiwan</strong> (studyintaiwan.org) có công cụ "Find a Program", cho phép lọc theo tỷ lệ giảng dạy bằng tiếng Anh. Chúng tôi tải dữ liệu của từng bộ lọc ngày 31/12/2026:</p>

<table>
<thead><tr><th>Mức độ dạy bằng tiếng Anh (nhãn trên cổng)</th><th>Số mục chương trình</th><th>Số trường</th></tr></thead>
<tbody>
<tr><td>Trên 90% bằng tiếng Anh</td><td>358</td><td>42</td></tr><tr><td>Khoảng 70% bằng tiếng Anh</td><td>146</td><td>14</td></tr><tr><td>Khoảng 50% bằng tiếng Anh</td><td>76</td><td>14</td></tr><tr><td>Dưới 50% bằng tiếng Anh</td><td>113</td><td>16</td></tr><tr><td>Dạy bằng tiếng Trung</td><td>898</td><td>54</td></tr>
</tbody>
</table>

<p><strong>Lưu ý khi đọc số liệu:</strong></p>

<ul>
<li>Tổng số mục trên cổng là 2.992, nhưng chỉ khoảng 1.590 mục có gắn nhãn ngôn ngữ. Phần còn lại <strong>không ghi ngôn ngữ giảng dạy</strong>, nên con số thật có thể khác.</li>
<li>Một "mục" có thể gồm nhiều bậc (ví dụ "Bachelor, Master, Ph.D." của cùng một khoa). Nhãn tiếng Anh có thể chỉ đúng với một bậc trong đó.</li>
</ul>

<p>Bộ Giáo dục Đài Loan cũng công bố riêng <strong>"Danh sách trường có chương trình dạy toàn bằng tiếng Anh"</strong> dùng cho người xin Học bổng Đài Loan, cập nhật ngày <strong>8/5/2026</strong> cho năm học 2026. Danh sách này ghi rõ: thông tin do các trường cung cấp, <strong>quyết định cuối cùng theo hướng dẫn tuyển sinh của từng trường</strong>.</p>

<h2 id="bac-nao-co-nhieu-chuong-trinh">Bậc nào có nhiều chương trình tiếng Anh nhất?</h2>

<p>Trong 358 mục dạy trên 90% bằng tiếng Anh:</p>

<table>
<thead><tr><th>Bậc học (theo nhãn trên cổng)</th><th>Số mục</th></tr></thead>
<tbody>
<tr><td>Chỉ thạc sĩ</td><td>107</td></tr><tr><td>Thạc sĩ + tiến sĩ</td><td>85</td></tr><tr><td>Chỉ tiến sĩ</td><td>55</td></tr><tr><td>Chỉ cử nhân</td><td>58</td></tr><tr><td>Cử nhân + thạc sĩ (+ tiến sĩ)</td><td>52</td></tr><tr><td>Khác (có cao đẳng)</td><td>1</td></tr>
</tbody>
</table>

<p><strong>Kết luận thực tế:</strong></p>

<ul>
<li>Nếu bạn học <strong>thạc sĩ, tiến sĩ</strong>, lựa chọn bằng tiếng Anh <strong>khá rộng</strong>. Xem thêm bài <a href="hoc-thac-si-tai-dai-loan.html">Học thạc sĩ tại Đài Loan</a>.</li>
<li>Nếu bạn vừa <strong>tốt nghiệp THPT</strong>, lựa chọn hẹp hơn nhiều: khoảng <strong>111 mục, 29 trường</strong>. Nhiều bạn chọn học tiếng Trung trước, rồi vào chương trình tiếng Trung để có nhiều ngành hơn. Xem <a href="cac-he-du-hoc-dai-loan.html">Các hệ du học Đài Loan</a>.</li>
</ul>

<h2 id="nganh-nao-co-nhieu-chuong-trinh">Ngành nào có nhiều chương trình tiếng Anh?</h2>

<p>Phân theo lĩnh vực (nhóm trên 90% tiếng Anh):</p>

<table>
<thead><tr><th>Lĩnh vực</th><th>Số mục</th></tr></thead>
<tbody>
<tr><td>Kỹ thuật, sản xuất, xây dựng</td><td>79</td></tr><tr><td>Khoa học tự nhiên, toán, thống kê</td><td>69</td></tr><tr><td>Kinh doanh, quản trị, luật</td><td>67</td></tr><tr><td>Sức khỏe và phúc lợi xã hội</td><td>43</td></tr><tr><td>Công nghệ thông tin – truyền thông</td><td>29</td></tr><tr><td>Nghệ thuật và nhân văn</td><td>28</td></tr><tr><td>Khoa học xã hội, báo chí</td><td>16</td></tr><tr><td>Giáo dục</td><td>10</td></tr><tr><td>Dịch vụ</td><td>7</td></tr><tr><td>Nông – lâm – ngư nghiệp, thú y</td><td>6</td></tr>
</tbody>
</table>

<p>Theo vùng: <strong>miền Bắc 165</strong>, <strong>miền Nam 81</strong>, <strong>miền Trung 76</strong>, <strong>miền Đông 36</strong> mục.</p>

<h3>Một số trường có nhiều mục dạy trên 90% tiếng Anh</h3>

<p>Đại học Quốc lập Trung ương (NCU, 40 mục), Đại học Quốc lập Đài Loan (NTU, 35), Đại học Y Trung Quốc (China Medical University, 27), Đại học Khoa học Kỹ thuật Quốc lập Đài Loan (Taiwan Tech, 26), Đại học Quốc lập Đông Hoa (25), Đại học Quốc lập Trung Sơn (NSYSU, 17), Đại học Đông Hải (16), Đại học Minh Truyền (14), Đại học Quốc lập Thành Công (NCKU, 12).</p>

<h3>Ví dụ chương trình bậc cử nhân có nhãn "trên 90% tiếng Anh"</h3>

<ul>
<li>NTU: Global Undergraduate Program in Semiconductors.</li>
<li>Taipei Tech: International Bachelor Program of Semiconductor Manufacturing and Equipment.</li>
<li>NCU: Division of International Advanced Semiconductor (Khoa Cơ khí).</li>
<li>Feng Chia: các chương trình 2+2 liên kết với trường Úc, Mỹ (CNTT, kinh doanh, điện).</li>
<li>Minh Truyền (Ming Chuan): Kinh doanh quốc tế, CNTT và quản lý, Du lịch, Báo chí…</li>
<li>Đông Hải (Tunghai): Global Elite Program (Quản trị kinh doanh, Tài chính, Kinh doanh quốc tế).</li>
<li>Đông Hoa (NDHU): Khoa học dữ liệu, CNTT (quốc tế), Kế toán và quản lý thông tin.</li>
</ul>

<p>Danh sách đầy đủ, link website và email liên hệ có trên cổng Study in Taiwan (có nút tải về file Excel).</p>

[[fig:ntu-library|Thư viện chính Đại học Quốc gia Đài Loan (NTU) với kiến trúc gạch đỏ|NTU là một trong những trường có nhiều mục chương trình được gắn nhãn dạy trên 90% bằng tiếng Anh (35 mục, theo Study in Taiwan ngày 31/12/2026).]]

<h2 id="yeu-cau-tieng-anh-visa-va">Yêu cầu tiếng Anh: visa và trường khác nhau</h2>

<h3>Yêu cầu tối thiểu để xin visa</h3>

<p>Hướng dẫn xin visa du học chính quy của <strong>Văn phòng Đài Bắc tại Hà Nội</strong> và <strong>tại TP.HCM</strong> đều ghi: nếu học chương trình <strong>đại học, thạc sĩ, tiến sĩ dạy bằng tiếng Anh</strong>, phải nộp một chứng chỉ quốc tế <strong>TOEFL, TOEIC hoặc IELTS</strong>, với mức tối thiểu:</p>

<table>
<thead><tr><th>Chứng chỉ</th><th>Mức tối thiểu cho visa</th></tr></thead>
<tbody>
<tr><td>IELTS</td><td>3.0</td></tr><tr><td>TOEFL iBT</td><td>26</td></tr><tr><td>TOEFL PBT</td><td>385</td></tr><tr><td>TOEIC</td><td>375</td></tr>
</tbody>
</table>

<h3>Yêu cầu của trường thường cao hơn</h3>

<p>Mức của visa là <strong>ngưỡng tối thiểu</strong>. Trường mới là nơi quyết định bạn có được nhận không:</p>

<ul>
<li><strong>NCKU</strong> (kỳ Fall 2027): chương trình dạy bằng tiếng Anh yêu cầu chứng chỉ tiếng Anh <strong>CEFR B1 trở lên</strong>. Chương trình dạy cả tiếng Trung và tiếng Anh yêu cầu <strong>TOCFL A2 và CEFR B1</strong>. Trường ghi rõ đây là yêu cầu chung, từng khoa có thể quy định riêng.</li>
<li><strong>Taipei Tech</strong>: chương trình tiếng Anh yêu cầu IELTS hoặc TOEFL; một số khoa có yêu cầu bổ sung, phải xem cẩm nang tuyển sinh.</li>
</ul>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nhận xét của chuyên gia:</strong> Đừng chuẩn bị IELTS 3.0 rồi nghĩ là đủ. Hãy xem yêu cầu cụ thể của khoa bạn nhắm tới. Học trọn chương trình bằng tiếng Anh với giáo trình chuyên ngành cần trình độ thực sự vững.</p></div>

<h3>Nếu xin Học bổng Đài Loan (MOE)</h3>

<p>Theo <strong>Quy định hướng dẫn Học bổng Đài Loan của Bộ Giáo dục</strong> (bản sửa đổi 10/2/2026):</p>

<ul>
<li>Người xin học chương trình <strong>dạy toàn bằng tiếng Anh</strong> phải nộp điểm TOEFL hoặc chứng chỉ tiếng Anh trình độ trung cấp được chính phủ nước sở tại công nhận.</li>
<li>Chương trình đó phải nằm trong <strong>danh sách chương trình toàn tiếng Anh</strong> của Bộ Giáo dục. Nếu không có trong danh sách, phải có <strong>văn bản chính thức của trường</strong> (không phải của khoa) xác nhận chương trình dạy hoàn toàn bằng tiếng Anh.</li>
<li>Học chương trình <strong>không hoàn toàn bằng tiếng Anh</strong> thì yêu cầu <strong>TOCFL Band B</strong> (trừ khi Văn phòng đại diện cho phép thay thế).</li>
</ul>

<p>Xem thêm <a href="hoc-bong-du-hoc-dai-loan.html">Tổng quan học bổng du học Đài Loan</a>.</p>

<h2 id="hoc-bang-tieng-anh-co-can">Học bằng tiếng Anh có cần biết tiếng Trung không?</h2>

<p>Về <strong>học tập</strong>: không bắt buộc với chương trình dạy toàn bằng tiếng Anh, theo các yêu cầu tuyển sinh nêu trên.</p>

<p>Về <strong>cuộc sống</strong>: nên có. Đi chợ, khám bệnh, thuê nhà, làm thêm đều dễ hơn nhiều khi bạn nói được tiếng Trung cơ bản. Nếu sau này muốn <strong>ở lại Đài Loan làm việc</strong>, tiếng Trung là lợi thế lớn khi xin việc. Trước khi nhập học, hãy hỏi trường xem có lớp tiếng Trung dành cho sinh viên quốc tế không, học phí ra sao.</p>

<h2 id="cach-kiem-tra-mot-chuong-trinh">Cách kiểm tra một chương trình có thật sự dạy bằng tiếng Anh</h2>

<ol>
<li><strong>Tra trên Study in Taiwan</strong>, lọc "Taught in English", ghi lại tên khoa và link.</li>
<li><strong>Mở website của khoa</strong>: xem danh sách môn học, ngôn ngữ giảng dạy từng môn, điều kiện tốt nghiệp.</li>
<li><strong>Đọc cẩm nang tuyển sinh</strong> (admission prospectus) năm 2027 của trường: yêu cầu ngoại ngữ, giấy tờ, hạn nộp.</li>
<li><strong>Email khoa hoặc phòng quốc tế</strong> hỏi rõ: "Tất cả môn bắt buộc có dạy bằng tiếng Anh không? Luận văn có viết bằng tiếng Anh được không?"</li>
<li><strong>Kiểm tra trường</strong> theo <a href="kiem-tra-truong-dai-hoc-dai-loan-truoc-khi-nop-ho-so.html">hướng dẫn kiểm tra trường trước khi nộp hồ sơ</a>.</li>
</ol>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Study in Taiwan (Bộ Giáo dục Đài Loan) – Find a Program, dữ liệu lọc theo mức dạy bằng tiếng Anh, tải về ngày 31/12/2026 (studyintaiwan.org); Taiwan Scholarship Program – Scholarship Guidelines (danh sách chương trình toàn tiếng Anh cập nhật 8/5/2026) (taiwanscholarship.moe.gov.tw); Bộ Giáo dục Đài Loan – Operation Directions Governing the MOE Taiwan Scholarships (sửa đổi 10/2/2026) (edu.law.moe.gov.tw); NCKU – Trang nộp hồ sơ sinh viên quốc tế kỳ Fall 2027 (yêu cầu ngôn ngữ) (oia.ncku.edu.tw); Văn phòng Kinh tế và Văn hóa Đài Bắc tại Việt Nam (Hà Nội) – Hướng dẫn thủ tục xin visa du học chính quy (roc-taiwan.org); Văn phòng Kinh tế và Văn hóa Đài Bắc tại TP.HCM – Hướng dẫn xin visa du học chính quy (PDF) (roc-taiwan.org); Taipei Tech – Hướng dẫn tuyển sinh sinh viên quốc tế (oia.ntut.edu.tw). Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi nộp hồ sơ.</p></div>

[[cta]]
""",
"faq": [
  ("Có thể du học đại học Đài Loan bằng tiếng Anh ngay sau THPT không?", "Có, nhưng ít lựa chọn. Theo dữ liệu Study in Taiwan (31/12/2026), có khoảng 111 mục chương trình có bậc cử nhân được gắn nhãn dạy trên 90% bằng tiếng Anh, thuộc 29 trường."),
  ("IELTS bao nhiêu thì xin được visa du học Đài Loan?", "Mức tối thiểu trong hướng dẫn của Văn phòng Đài Bắc tại Hà Nội và TP.HCM là IELTS 3.0 (hoặc TOEFL iBT 26, TOEIC 375). Tuy nhiên, trường thường yêu cầu cao hơn, ví dụ NCKU yêu cầu CEFR B1."),
  ("Học bằng tiếng Anh có được xin Học bổng Đài Loan (MOE) không?", "Được, nếu chương trình nằm trong danh sách chương trình toàn tiếng Anh của Bộ Giáo dục hoặc có xác nhận chính thức của trường, và bạn nộp chứng chỉ tiếng Anh theo yêu cầu."),
],
},

# Bài mới (2027-01-02) – chuan-bi-hanh-ly-du-hoc-dai-loan
{
"slug": "chuan-bi-hanh-ly-du-hoc-dai-loan",
"title": "Chuẩn bị hành lý du học Đài Loan: mang gì, không được mang gì, khai báo hải quan thế nào",
"seo_title": "Hành lý du học Đài Loan: đồ cấm mang, mức miễn thuế",
"description": "Hành lý du học Đài Loan: thịt heo, trái cây tươi, thuốc lá điện tử bị cấm; mức miễn thuế rượu, thuốc lá, tiền mặt cần khai báo và checklist đồ nên mang.",
"category": "Kinh nghiệm",
"cat": "kinh-nghiem",
"date": "2027-01-02",
"image": "airport",
"image_alt": "Khu vực khởi hành nhà ga 2 sân bay quốc tế Đào Viên, cửa ngõ đầu tiên của nhiều du học sinh",
"takeaways": [
  "Không mang trái cây tươi, thịt heo và sản phẩm từ thịt heo (chả lụa, lạp xưởng, xúc xích, ruốc…), đất, cây có đất, côn trùng sống. Không khai báo kiểm dịch có thể bị phạt 10.000 – 1.000.000 Đài tệ.",
  "Thuốc lá điện tử và các sản phẩm \"giống thuốc lá\" bị cấm nhập khẩu và cấm sử dụng tại Đài Loan; người sử dụng có thể bị phạt 2.000 – 10.000 Đài tệ.",
  "Miễn thuế (quy định sửa đổi ngày 30/1/2026): 1,5 lít rượu (từ đủ 18 tuổi) và 200 điếu thuốc lá (từ đủ 20 tuổi).",
  "Phải đi lối đỏ và khai báo nếu mang trên 100.000 Đài tệ tiền mặt, ngoại tệ trên 10.000 USD, bất kỳ thủy sản, sản phẩm động – thực vật nào, hoặc có hành lý gửi sau.",
  "Nên mang: giấy tờ gốc (bản cứng + bản scan), thuốc cá nhân kèm đơn, ổ cắm chuyển đổi, quần áo cho cả mùa nóng ẩm lẫn mùa đông lạnh.",
],
"body": """
<p class="lead">Mỗi năm, câu hỏi "mang gì sang Đài Loan" luôn nằm trong nhóm được hỏi nhiều nhất. Phần lớn rắc rối ở sân bay không phải vì quá cân. Rắc rối đến từ <strong>một gói lạp xưởng mẹ gửi theo</strong> hoặc <strong>một chiếc thuốc lá điện tử</strong> trong ba lô.</p>

<p>Bài này dựa trên văn bản pháp luật chính thức của Đài Loan: quy định về hành lý của hành khách nhập cảnh (Bộ Tài chính), luật phòng chống dịch bệnh động vật, luật phòng chống tác hại thuốc lá và hướng dẫn của Cục Kiểm dịch Động thực vật (APHIA). Quy định về số cân hành lý thì do <strong>hãng bay</strong> quyết định, bạn kiểm tra trên vé của mình.</p>

<h2 id="nhung-thu-khong-duoc-mang">1. Những thứ tuyệt đối không mang</h2>

<p>Theo Cục Kiểm dịch Động thực vật Đài Loan (APHIA), hành khách (kể cả hành lý ký gửi) <strong>không được mang</strong>:</p>

<table>
<thead><tr><th>Nhóm</th><th>Ví dụ thường gặp với người Việt</th></tr></thead>
<tbody>
<tr><td>Trái cây tươi, quả tươi</td><td>Xoài, nhãn, vải, chôm chôm, cau tươi</td></tr>
<tr><td>Đất, cây có dính đất</td><td>Chậu cây, củ giống còn đất</td></tr>
<tr><td>Sinh vật gây hại, côn trùng sống</td><td>Bọ, sâu, mẫu vật sống</td></tr>
<tr><td>Thực vật thuộc diện cấm từ vùng dịch</td><td>Một số loại cây giống, cành ghép</td></tr>
<tr><td>Động vật, sản phẩm động vật bị cấm nhập</td><td><strong>Thịt heo và sản phẩm từ thịt heo</strong> từ nước có dịch tả heo châu Phi trong 3 năm gần nhất</td></tr>
</tbody>
</table>

<p>Với người Việt, nhóm nguy hiểm nhất là <strong>thực phẩm từ thịt heo</strong>: chả lụa, giò, lạp xưởng, xúc xích, thịt kho đóng hộp, ruốc (chà bông), pate, mì gói có gói gia vị thịt. Cách an toàn nhất: <strong>coi mọi sản phẩm có thịt heo mang từ Việt Nam là hàng cấm</strong>.</p>

<p><strong>Mức phạt:</strong> Điều 45-1 Luật phòng chống dịch bệnh động vật quy định hành khách không khai báo kiểm dịch theo quy định bị phạt <strong>từ 10.000 đến 1.000.000 Đài tệ</strong>. Mức cụ thể do cơ quan có thẩm quyền quyết định theo từng vụ.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Lời khuyên của chuyên gia:</strong> Đừng "liều" vì nghĩ chỉ một gói nhỏ. Hành lý được soi chiếu ở cửa khẩu. Một khoản phạt có thể bằng nhiều tháng sinh hoạt phí. Nếu gia đình muốn gửi đồ ăn, chọn đồ khô <strong>không có thịt</strong> và vẫn khai báo khi không chắc.</p></div>

<h2 id="thuoc-la-dien-tu">2. Thuốc lá điện tử: cấm cả mang vào lẫn sử dụng</h2>

<p>Luật phòng chống tác hại thuốc lá của Đài Loan (bản sửa đổi ngày 15/2/2023) có khái niệm "sản phẩm giống thuốc lá" (類菸品), bao gồm thiết bị điện tử mô phỏng hút thuốc. Điều 15 quy định:</p>

<ul>
<li><strong>Không ai được</strong> sản xuất, <strong>nhập khẩu</strong>, bán, cung cấp, trưng bày, quảng cáo sản phẩm giống thuốc lá và linh kiện của chúng.</li>
<li><strong>Không ai được sử dụng</strong> sản phẩm giống thuốc lá.</li>
</ul>

<p>Người sử dụng có thể bị phạt <strong>2.000 – 10.000 Đài tệ</strong>. Vì vậy, <strong>để thuốc lá điện tử, vape, pod ở nhà</strong>.</p>

<p>Thuốc lá thông thường vẫn được mang trong mức miễn thuế (xem mục 3), nhưng bạn phải từ đủ 20 tuổi.</p>

<h2 id="muc-mien-thue-khi-nhap-canh">3. Mức miễn thuế khi nhập cảnh</h2>

<p>Theo Điều 11 Quy định kiểm tra, miễn thuế hành lý của hành khách nhập cảnh (Bộ Tài chính, sửa đổi ngày 30/1/2026):</p>

<table>
<thead><tr><th>Hàng hóa</th><th>Mức miễn thuế</th><th>Điều kiện</th></tr></thead>
<tbody>
<tr><td>Rượu</td><td><strong>1,5 lít</strong> (không giới hạn số chai)</td><td>Từ đủ 18 tuổi</td></tr>
<tr><td>Thuốc lá</td><td><strong>200 điếu</strong>, hoặc 25 điếu xì gà, hoặc 1 pound thuốc sợi (hoặc 200 điếu sản phẩm thuốc lá chỉ định đã được Bộ Y tế duyệt)</td><td>Từ đủ 20 tuổi</td></tr>
<tr><td>Đồ dùng cá nhân đã qua sử dụng</td><td>Mỗi món/bộ có trị giá tính thuế <strong>≤ 10.000 Đài tệ</strong></td><td>Là đồ của bạn, đã dùng, số lượng hợp lý</td></tr>
<tr><td>Hàng hóa cá nhân khác (ngoài rượu, thuốc lá, hàng cấm)</td><td>Tổng trị giá <strong>≤ 35.000 Đài tệ</strong></td><td>Không có dấu hiệu buôn bán</td></tr>
</tbody>
</table>

<p>Đồ của sinh viên thường là quần áo, sách vở, laptop, điện thoại đang dùng. Những thứ này thường nằm trong diện miễn thuế vì là đồ cá nhân đã qua sử dụng.</p>

<p>Điều 15 của quy định này còn cho phép <strong>người sang Đài Loan cư trú từ 1 năm trở lên</strong> được hải quan xem xét <strong>nới mức số lượng, giá trị</strong> khi xuất trình giấy tờ liên quan, tối đa thêm một nửa. Du học sinh hệ đại học, thạc sĩ có thể thuộc nhóm này. Nếu bạn mang nhiều đồ mới (ví dụ máy tính mới mua), hãy mang theo giấy báo nhập học và hỏi nhân viên hải quan ở lối đỏ.</p>

<h2 id="khi-nao-phai-di-loi-do">4. Khi nào phải đi lối đỏ và khai báo?</h2>

<p>Sân bay Đài Loan có <strong>lối xanh</strong> (không có gì phải khai) và <strong>lối đỏ</strong> (phải khai báo). Theo Điều 7 của quy định trên, bạn <strong>phải điền tờ khai hải quan và đi lối đỏ</strong> nếu có một trong các trường hợp:</p>

<ol>
<li>Rượu, thuốc lá hoặc hàng hóa <strong>vượt mức miễn thuế</strong>.</li>
<li>Ngoại tệ tiền mặt (kể cả tiền Hồng Kông, Macao) <strong>trên 10.000 USD</strong> hoặc tương đương.</li>
<li>Séc du lịch, séc, hối phiếu, giấy tờ có giá vô danh <strong>trên 10.000 USD</strong>.</li>
<li>Tiền Đài tệ <strong>trên 100.000 Đài tệ</strong>.</li>
<li>Vàng trị giá <strong>trên 20.000 USD</strong>.</li>
<li>Nhân dân tệ <strong>trên 20.000 tệ</strong> (phần vượt phải gửi lại hải quan, khi xuất cảnh được mang ra).</li>
<li><strong>Bất kỳ thủy sản, sản phẩm động vật, thực vật nào.</strong></li>
<li>Có <strong>hành lý gửi sau</strong> (không đi cùng chuyến bay).</li>
<li>Kim cương, đá quý, bạch kim vượt mục đích cá nhân, tổng trị giá trên 500.000 Đài tệ.</li>
</ol>

<p>Điểm 7 rất quan trọng: chỉ cần mang <strong>một túi trà, hạt khô, cá khô</strong> mà không chắc có được phép không, hãy đi lối đỏ để hỏi. Quy định ghi rõ: nếu phân vân có được đi lối xanh không, <strong>hãy đi lối đỏ</strong>.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Mang tiền thế nào cho an toàn?</strong> Đa số chi phí năm đầu (học phí, ký túc xá) nên chuyển khoản hoặc nộp theo hướng dẫn của trường. Chỉ mang tiền mặt đủ cho 1–2 tháng đầu. Nếu vượt ngưỡng ở trên, cứ khai báo; khai báo không có nghĩa là bị đánh thuế. Ước tính chi phí năm đầu trong bài <a href="chi-phi-du-hoc-dai-loan.html">Chi phí du học Đài Loan</a>.</p></div>

<h2 id="hanh-ly-gui-sau">5. Hành lý gửi sau (không đi cùng chuyến bay)</h2>

<p>Nếu gửi đồ sang sau, Điều 8 của quy định cho phép hành lý không đi cùng chuyến bay được nhập <strong>trước khi bạn nhập cảnh hoặc trong vòng 6 tháng</strong> kể từ ngày nhập cảnh. Bạn phải:</p>

<ul>
<li><strong>Ghi rõ số kiện và món chính</strong> trên tờ khai hải quan <strong>ngay khi nhập cảnh</strong>.</li>
<li>Làm thủ tục khai báo trong <strong>15 ngày</strong> kể từ ngày sau khi phương tiện chở hàng đến.</li>
</ul>

<p>Nếu không ghi trên tờ khai lúc nhập cảnh, kiện hàng có thể bị xử lý như <strong>hàng nhập khẩu thông thường</strong>, không được hưởng miễn thuế.</p>

<h2 id="thuoc-ca-nhan">6. Thuốc cá nhân</h2>

<p>Quy định có bảng phụ lục giới hạn số lượng <strong>thuốc tự dùng</strong> hành khách được mang. Lời khuyên thực tế:</p>

<ul>
<li>Chỉ mang lượng thuốc <strong>đủ dùng</strong> cho bản thân, để trong <strong>hộp gốc</strong> có nhãn.</li>
<li>Thuốc kê đơn (bệnh mãn tính, dị ứng…): mang <strong>đơn thuốc hoặc giấy của bác sĩ</strong>, tốt nhất có bản tiếng Anh.</li>
<li>Không mang thuốc không rõ nguồn gốc, thuốc đông y có thành phần động vật.</li>
</ul>

<p>Sau khi có <a href="the-cu-tru-arc-du-hoc-sinh-dai-loan.html">thẻ cư trú ARC</a> và bảo hiểm y tế, bạn khám và mua thuốc ở Đài Loan khá thuận tiện, không cần mang quá nhiều.</p>

<h2 id="checklist-do-nen-mang">7. Checklist đồ nên mang</h2>

<p><strong>Giấy tờ (để trong hành lý xách tay):</strong></p>

<ul>
<li>Hộ chiếu (còn hạn dài), visa.</li>
<li>Giấy báo nhập học, giấy tờ học bổng (nếu có).</li>
<li>Bằng tốt nghiệp, học bạ/bảng điểm đã hợp pháp hóa (bản gốc + bản sao).</li>
<li>Giấy khám sức khỏe đã dùng khi xin visa (xem <a href="ho-so-xin-visa-du-hoc-dai-loan.html">hồ sơ xin visa du học</a>).</li>
<li>Ảnh thẻ nền trắng (dùng làm thẻ cư trú, thẻ sinh viên…).</li>
<li>Bản scan tất cả giấy tờ lưu trên điện thoại và email.</li>
</ul>

<p><strong>Đồ dùng:</strong></p>

<ul>
<li>Laptop, sạc, <strong>ổ cắm chuyển đổi</strong>. Kiểm tra trước điện áp và loại ổ cắm ở Đài Loan, xem cục sạc có ghi dải điện áp rộng (ví dụ 100–240V) không.</li>
<li>Quần áo cho mùa hè nóng ẩm và <strong>áo ấm cho mùa đông</strong> (miền Bắc Đài Loan mùa đông ẩm lạnh).</li>
<li>Áo mưa, ô gấp nhỏ.</li>
<li>Một ít đồ ăn khô <strong>không có thịt</strong> cho tuần đầu (nhớ khai báo nếu là sản phẩm thực vật).</li>
</ul>

<p><strong>Không cần mang nhiều:</strong> chăn gối, nồi niêu, đồ dùng nhà tắm. Ở Đài Loan mua dễ. Nên đọc trước nội quy <a href="ky-tuc-xa-dai-hoc-dai-loan.html">ký túc xá</a> xem được dùng thiết bị điện nào trong phòng rồi mới mua. Những việc cần làm sau khi đến nơi có trong bài <a href="cuoc-song-du-hoc-sinh-dai-loan.html">Cuộc sống du học sinh tại Đài Loan</a>.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Bộ Tài chính Đài Loan – Quy định kiểm tra, miễn thuế hành lý của hành khách nhập cảnh (入境旅客攜帶行李物品報驗稅放辦法), sửa đổi 30/1/2026, Điều 7, 8, 11, 15 (law.moj.gov.tw); Luật phòng chống dịch bệnh động vật (動物傳染病防治條例), Điều 45-1 (law.moj.gov.tw); Luật phòng chống tác hại thuốc lá (菸害防制法), sửa đổi 15/2/2023, Điều 15 và điều khoản xử phạt (law.moj.gov.tw); Cục Kiểm dịch Động thực vật (APHIA), Bộ Nông nghiệp – Chuyên mục hành khách nhập cảnh (aphia.gov.tw). Đối chiếu ngày 2/1/2027. Thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức trước khi bay.</p></div>

[[cta]]
""",
"faq": [
  ("Mang mì gói Việt Nam sang Đài Loan được không?", "Mì chay (gói gia vị không có thịt) thường không thuộc nhóm bị cấm, vì quy định cấm nhắm vào sản phẩm từ thịt heo. Nhưng nhiều loại mì có gói thịt sấy hoặc gia vị chiết xuất từ thịt. Đọc kỹ thành phần; nếu có thịt heo thì để lại. Nếu không chắc, đi lối đỏ và hỏi."),
  ("Bị phát hiện mang lạp xưởng mà chưa khai thì sao?", "Hàng sẽ bị xử lý và bạn có thể bị phạt theo Điều 45-1 Luật phòng chống dịch bệnh động vật, khung từ 10.000 đến 1.000.000 Đài tệ. Mức cụ thể do cơ quan có thẩm quyền quyết định."),
  ("Mang bao nhiêu tiền mặt thì phải khai báo?", "Trên 100.000 Đài tệ, hoặc ngoại tệ (kể cả USD, VND quy đổi) trên 10.000 USD. Khai báo là bắt buộc, không có nghĩa là bị đánh thuế."),
  ("Dưới 18 tuổi có được mang rượu làm quà không?", "Không được hưởng miễn thuế rượu. Mức miễn thuế 1,5 lít chỉ áp dụng cho hành khách từ đủ 18 tuổi."),
],
},
# Bài mới (2027-01-02) – thue-nha-o-dai-loan-cho-du-hoc-sinh
{
"slug": "thue-nha-o-dai-loan-cho-du-hoc-sinh",
"title": "Thuê nhà ở Đài Loan cho du học sinh: tiền cọc, hợp đồng, quyền lợi theo luật và những bẫy cần tránh",
"seo_title": "Thuê nhà ở Đài Loan cho du học sinh: cọc, hợp đồng, lưu ý",
"description": "Thuê nhà ở Đài Loan: luật giới hạn tiền cọc tối đa 2 tháng tiền thuê, trách nhiệm sửa chữa, cho thuê lại, chấm dứt hợp đồng sớm, báo đổi địa chỉ trong 30 ngày.",
"category": "Cuộc sống",
"cat": "cuoc-song",
"date": "2027-01-02",
"image": "taipei-city",
"image_alt": "Toàn cảnh các khu dân cư ở Đài Bắc, nơi nhiều du học sinh thuê phòng ngoài ký túc xá",
"takeaways": [
  "Luật Phát triển và quản lý thị trường nhà ở cho thuê của Đài Loan quy định tiền cọc không được vượt quá tổng tiền thuê 2 tháng.",
  "Chủ nhà phải giao nhà ở được và giữ nhà ở được trong suốt thời gian thuê; trước khi ký phải nói rõ hạng mục nào do chủ nhà sửa và cách liên lạc khi cần sửa.",
  "Cho thuê lại (sang phòng cho người khác) chỉ hợp pháp khi có đồng ý bằng văn bản của chủ nhà.",
  "Đổi chỗ ở phải đăng ký thay đổi với Sở Di dân trong 30 ngày; không làm có thể bị phạt 2.000 – 10.000 Đài tệ.",
  "Luật này không áp dụng cho hợp đồng thuê dưới 30 ngày hay chỗ ở du lịch, nghỉ dưỡng.",
],
"body": """
<p class="lead">Năm đầu, nhiều du học sinh ở <a href="ky-tuc-xa-dai-hoc-dai-loan.html">ký túc xá</a>. Từ năm hai, hoặc khi trường không đủ chỗ, bạn sẽ phải ra ngoài thuê. Đây là lúc dễ gặp rắc rối nhất: mất cọc, chủ nhà không sửa đồ hỏng, bị "đuổi" giữa chừng, hoặc thuê lại phòng của người khác mà không biết là trái phép.</p>

<p>Bài này dựa trên <strong>Luật Phát triển và quản lý thị trường nhà ở cho thuê</strong> (租賃住宅市場發展及管理條例, bản sửa đổi ngày 8/2/2023) và <strong>hướng dẫn cư trú của Sở Di dân</strong> dành cho sinh viên quốc tế (bản ngày 6/5/2026). Đây là hai văn bản chính thức áp dụng trực tiếp cho bạn.</p>

<h2 id="luat-ap-dung-khi-nao">Luật áp dụng khi nào?</h2>

<p>Điều 4 của luật nêu các trường hợp <strong>không áp dụng</strong>:</p>

<ol>
<li>Nhà cho thuê với mục đích <strong>nghỉ dưỡng, du lịch</strong>.</li>
<li>Nhà do <strong>chính quyền</strong> hoặc pháp nhân, cơ quan chuyên trách do chính quyền lập ra quản lý.</li>
<li>Nhà do <strong>hợp tác xã</strong> quản lý.</li>
<li>Thời gian thuê <strong>dưới 30 ngày</strong>.</li>
</ol>

<p>Như vậy, khi bạn thuê phòng trọ, căn hộ từ chủ nhà tư nhân <strong>từ 30 ngày trở lên</strong>, luật này bảo vệ bạn. Ngoài ra, Điều 5 coi quan hệ giữa chủ nhà và người thuê là <strong>quan hệ tiêu dùng</strong>, áp dụng các quy định liên quan của Luật Bảo vệ người tiêu dùng.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Lời khuyên:</strong> Thuê homestay hay căn hộ qua ứng dụng du lịch vài tuần lúc mới sang thì được. Nhưng ở lâu dài, hãy ký <strong>hợp đồng thuê nhà ở</strong> đàng hoàng, thời hạn từ 30 ngày trở lên.</p></div>

<h2 id="tien-coc-toi-da-2-thang">Tiền cọc: tối đa 2 tháng tiền thuê</h2>

<p>Điều 7 quy định rất rõ:</p>

<ul>
<li><strong>Tiền cọc không được vượt quá tổng tiền thuê 2 tháng.</strong></li>
<li>Khi hợp đồng kết thúc, bạn <strong>trả nhà</strong> và <strong>thanh toán các khoản nợ phát sinh từ hợp đồng</strong> (tiền thuê còn thiếu, tiền điện nước…), chủ nhà phải <strong>hoàn cọc</strong>, hoặc hoàn phần còn lại sau khi trừ nợ.</li>
</ul>

<p>Ví dụ: tiền thuê 8.000 Đài tệ/tháng thì tiền cọc <strong>tối đa 16.000 Đài tệ</strong>. Nếu chủ nhà đòi cọc 3 tháng, yêu cầu đó vượt quy định của luật.</p>

<p>Điều 6 cho phép <strong>tiền thuê do hai bên tự thỏa thuận</strong>; luật không đặt giá trần tiền thuê. Muốn ước tính ngân sách sống, hãy dùng <a href="../tinh-chi-phi.html">công cụ tính chi phí</a> và đọc bài <a href="chi-phi-du-hoc-dai-loan.html">Chi phí du học Đài Loan</a>.</p>

<h2 id="sua-chua-ai-chiu-trach-nhiem">Sửa chữa: ai chịu trách nhiệm?</h2>

<p>Theo Điều 8:</p>

<ul>
<li>Chủ nhà phải <strong>giao nhà phù hợp để ở</strong> theo thỏa thuận và <strong>giữ cho nhà phù hợp để ở</strong> trong suốt thời gian thuê.</li>
<li><strong>Trước khi ký hợp đồng</strong>, chủ nhà phải <strong>giải thích các hạng mục, phạm vi do chủ nhà sửa chữa</strong> và <strong>cách liên lạc</strong> khi cần sửa.</li>
<li>Nếu hạng mục thuộc trách nhiệm chủ nhà, bạn đã đặt một thời hạn hợp lý mà chủ nhà <strong>không sửa</strong>, bạn được <strong>tự sửa rồi yêu cầu chủ nhà hoàn tiền</strong>, hoặc <strong>trừ vào tiền thuê</strong>.</li>
<li>Chủ nhà vào làm những việc cần thiết để sửa nhà, bạn <strong>không được từ chối</strong>.</li>
</ul>

<p><strong>Việc nên làm:</strong> Ghi rõ trong hợp đồng hạng mục nào chủ nhà sửa (máy lạnh, bình nóng lạnh, máy giặt, ống nước…). Khi báo hỏng, hãy nhắn tin hoặc email để có bằng chứng, kèm ảnh và thời hạn đề nghị sửa.</p>

<h2 id="cho-thue-lai">Cho thuê lại: bẫy phổ biến với sinh viên</h2>

<p>Sinh viên hay "sang lại" phòng cho nhau khi về nước hoặc tốt nghiệp. Điều 9 quy định:</p>

<ul>
<li>Người thuê muốn <strong>cho thuê lại một phần hay toàn bộ</strong> phải có <strong>đồng ý bằng văn bản</strong> của chủ nhà.</li>
<li>Khi ký hợp đồng thuê lại, người cho thuê lại phải <strong>đưa cho bạn văn bản đồng ý đó</strong>, và ghi rõ trong hợp đồng phạm vi, thời hạn thuê của họ với chủ nhà, cùng các lý do có thể chấm dứt hợp đồng.</li>
<li>Người cho thuê lại phải <strong>báo chủ nhà bằng văn bản trong 30 ngày</strong> sau khi ký hợp đồng thuê lại.</li>
</ul>

<p>Điều 10 còn cho phép chủ nhà <strong>chấm dứt hợp đồng sớm mà không phải bồi thường</strong> nếu người thuê cho thuê lại khi chưa có đồng ý bằng văn bản. Nói cách khác: nếu bạn thuê lại "chui", <strong>chính bạn</strong> có nguy cơ phải dọn đi.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Chuyên gia khuyên:</strong> Khi thuê lại phòng của bạn bè, hãy <strong>xin xem văn bản đồng ý của chủ nhà</strong>. Không có văn bản này, đừng đặt cọc.</p></div>

<h2 id="cham-dut-hop-dong-som">Chấm dứt hợp đồng sớm</h2>

<h3>Chủ nhà được chấm dứt sớm, người thuê không được đòi bồi thường (Điều 10) khi:</h3>

<ol>
<li>Người thuê <strong>làm hư hỏng nhà hoặc thiết bị</strong> mà không sửa hoặc bồi thường tương xứng.</li>
<li>Người thuê <strong>chậm trả tiền thuê, phí đủ 2 tháng</strong>, đã bị nhắc trong thời hạn hợp lý mà vẫn không trả.</li>
<li>Người thuê <strong>cho thuê lại</strong> khi chưa có đồng ý bằng văn bản.</li>
<li>Chủ nhà cần lấy lại nhà để <strong>xây dựng lại</strong>.</li>
<li>Các trường hợp khác theo luật.</li>
</ol>

<p>Chủ nhà phải <strong>báo bằng văn bản kèm bằng chứng</strong>: trước <strong>30 ngày</strong> (trường hợp 1–3 và 5), hoặc trước <strong>3 tháng</strong> (trường hợp xây lại).</p>

<h3>Người thuê được chấm dứt sớm, chủ nhà không được đòi bồi thường (Điều 11) khi:</h3>

<ol>
<li>Bạn <strong>bệnh tật, tai nạn</strong>, cần điều trị, nghỉ dưỡng dài ngày.</li>
<li>Nhà <strong>không ở được</strong>, cần sửa, bạn đã nhắc trong thời hạn hợp lý mà chủ nhà không sửa.</li>
<li>Một phần nhà bị hư hỏng không do lỗi của bạn, phần còn lại khó ở tiếp.</li>
<li>Bên thứ ba tranh chấp quyền đối với căn nhà khiến bạn không thể ở.</li>
</ol>

<p>Bạn phải <strong>báo bằng văn bản kèm bằng chứng trước 30 ngày</strong>.</p>

<p>Ngoài các trường hợp trên, việc trả nhà trước hạn (ví dụ bạn chuyển trường, về nước sớm) sẽ theo <strong>điều khoản trong hợp đồng</strong>. Hãy đọc kỹ điều khoản "chấm dứt trước hạn" và mức phạt trước khi ký.</p>

<h2 id="tra-nha-va-lay-lai-coc">Trả nhà và lấy lại cọc</h2>

<p>Điều 12 quy định khi kết thúc hợp đồng, <strong>hai bên cùng kiểm tra, bàn giao</strong> hiện trạng nhà và thiết bị. Nếu một bên không đến, bên kia đã nhắc trong thời hạn hợp lý mà vẫn không đến, thì <strong>coi như đã bàn giao xong</strong>.</p>

<p>Đồ bạn để lại sau bàn giao, nếu chủ nhà đã nhắc trong thời hạn hợp lý mà bạn không lấy, sẽ <strong>bị coi là bỏ</strong> (trừ khi hai bên có thỏa thuận khác). Chi phí xử lý có thể <strong>bị trừ vào cọc</strong>, thiếu thì chủ nhà được yêu cầu bạn trả thêm.</p>

<p><strong>Mẹo để lấy đủ cọc:</strong></p>

<ul>
<li>Ngày nhận nhà: <strong>chụp ảnh, quay video</strong> toàn bộ phòng, ghi lại vết hỏng có sẵn, gửi cho chủ nhà qua tin nhắn.</li>
<li>Giữ <strong>biên lai</strong> hoặc lịch sử chuyển khoản tiền thuê, tiền điện nước.</li>
<li>Ngày trả nhà: hẹn chủ nhà <strong>cùng kiểm tra</strong>, chụp ảnh lại, dọn sạch, mang hết đồ đi.</li>
</ul>

<h2 id="doi-dia-chi-voi-so-di-dan">Đừng quên: đổi địa chỉ với Sở Di dân trong 30 ngày</h2>

<p>Đây là điểm nhiều du học sinh bỏ sót. Theo hướng dẫn của Sở Di dân Đài Loan (bản 6/5/2026) cho sinh viên quốc tế:</p>

<ul>
<li>Khi <strong>thay đổi địa chỉ cư trú</strong>, bạn phải chuẩn bị giấy tờ và <strong>đăng ký thay đổi trong 30 ngày</strong> kể từ ngày hôm sau ngày chuyển.</li>
<li>Không đăng ký thay đổi theo quy định có thể bị <strong>phạt 2.000 – 10.000 Đài tệ</strong>.</li>
<li>Khi xin hoặc gia hạn cư trú, hồ sơ cũng cần <strong>giấy tờ chứng minh địa chỉ cư trú</strong> tại Đài Loan.</li>
</ul>

<p>Vì vậy, <strong>hợp đồng thuê nhà có tên bạn</strong> rất quan trọng: đó là giấy tờ chứng minh địa chỉ. Thuê "miệng" không hợp đồng, bạn sẽ gặp khó khi làm thủ tục <a href="the-cu-tru-arc-du-hoc-sinh-dai-loan.html">thẻ cư trú ARC</a>.</p>

[[fig:kaohsiung|Sông Ái Hà (Love River) ở trung tâm thành phố Cao Hùng|Ngoài Đài Bắc, nhiều du học sinh thuê nhà ở Cao Hùng, Đài Trung, Đài Nam. Dù ở đâu, luật nhà ở cho thuê và nghĩa vụ báo đổi địa chỉ đều giống nhau.]]

<h2 id="checklist-truoc-khi-ky">Checklist trước khi ký hợp đồng</h2>

<table>
<thead><tr><th>Hạng mục</th><th>Cần kiểm tra</th></tr></thead>
<tbody>
<tr><td>Người cho thuê</td><td>Là chủ nhà thật? Nếu là người thuê trước, có văn bản đồng ý cho thuê lại không?</td></tr>
<tr><td>Thời hạn</td><td>Từ 30 ngày trở lên; ngày bắt đầu, kết thúc rõ ràng</td></tr>
<tr><td>Tiền thuê</td><td>Gồm những gì (phí quản lý, internet, nước…)? Trả ngày nào, bằng cách nào?</td></tr>
<tr><td>Tiền cọc</td><td>Không quá 2 tháng tiền thuê; điều kiện hoàn cọc</td></tr>
<tr><td>Điện</td><td>Tính theo đồng hồ riêng hay giá chủ nhà tự đặt?</td></tr>
<tr><td>Sửa chữa</td><td>Danh sách hạng mục chủ nhà chịu trách nhiệm, số liên lạc</td></tr>
<tr><td>Chấm dứt sớm</td><td>Mức phạt nếu bạn trả nhà trước hạn</td></tr>
<tr><td>Địa chỉ</td><td>Dùng được để đăng ký cư trú với Sở Di dân không?</td></tr>
<tr><td>Nội quy</td><td>Được nấu ăn, nuôi thú, có khách ở lại không?</td></tr>
</tbody>
</table>

<p>Nếu tiếng Trung chưa tốt, hãy nhờ <strong>phòng hợp tác quốc tế của trường</strong> hoặc bạn bè người Đài Loan đọc giúp hợp đồng trước khi ký. Hỏi trường xem có kênh hỗ trợ tìm nhà cho sinh viên không trước khi tìm trên mạng. Các mẹo sinh hoạt khác có trong bài <a href="cuoc-song-du-hoc-sinh-dai-loan.html">Cuộc sống du học sinh tại Đài Loan</a>.</p>

<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p><strong>Nguồn chính thức:</strong> Bộ Tư pháp Đài Loan – Cơ sở dữ liệu pháp luật: Luật Phát triển và quản lý thị trường nhà ở cho thuê (租賃住宅市場發展及管理條例), sửa đổi 8/2/2023, Điều 4–12 (law.moj.gov.tw); Sở Di dân Đài Loan – Hướng dẫn nộp hồ sơ online xin cư trú, gia hạn cư trú và đăng ký thay đổi cho sinh viên quốc tế, sinh viên Hoa kiều (bản 6/5/2026) (immigration.gov.tw). Đối chiếu ngày 2/1/2027. Bài viết mang tính thông tin, không thay thế tư vấn pháp lý; thông tin có thể thay đổi – hãy kiểm tra lại trên trang chính thức.</p></div>

[[cta]]
""",
"faq": [
  ("Chủ nhà đòi cọc 3 tháng có đúng luật không?", "Không. Điều 7 Luật nhà ở cho thuê giới hạn tiền cọc tối đa bằng tổng tiền thuê 2 tháng (áp dụng với hợp đồng thuê nhà ở từ 30 ngày trở lên, không phải chỗ ở du lịch)."),
  ("Máy lạnh hỏng mà chủ nhà không sửa thì làm gì?", "Nếu hạng mục này do chủ nhà chịu trách nhiệm, hãy báo bằng văn bản và đặt một thời hạn hợp lý. Quá hạn mà chủ nhà không sửa, Điều 8 cho phép bạn tự sửa rồi yêu cầu hoàn tiền hoặc trừ vào tiền thuê. Giữ hóa đơn sửa chữa."),
  ("Chuyển nhà có phải báo Sở Di dân không?", "Có. Phải đăng ký thay đổi địa chỉ trong 30 ngày kể từ ngày hôm sau ngày chuyển; không làm có thể bị phạt 2.000 – 10.000 Đài tệ."),
  ("Thuê lại phòng của bạn cùng lớp có sao không?", "Chỉ hợp pháp khi chủ nhà đồng ý bằng văn bản. Nếu không, chủ nhà có quyền chấm dứt hợp đồng sớm và bạn có thể phải dọn đi."),
],
},

]

# ---------------------------------------------------------------------------
# Trường đại học
# ---------------------------------------------------------------------------
SCHOOLS = [
  # name, short, zh, city, city_slug, type ("cong-lap"/"tu-thuc"), strength, image or None
  ("Đại học Quốc gia Đài Loan", "NTU", "國立臺灣大學", "Đài Bắc", "dai-bac", "cong-lap", "Đa ngành, kỹ thuật, y khoa, kinh tế", "ntu-library"),
  ("Đại học Quốc gia Thanh Hoa", "NTHU", "國立清華大學", "Tân Trúc", "tan-truc", "cong-lap", "Vật liệu, điện – điện tử, khoa học cơ bản", "nthu-campus"),
  ("Đại học Quốc gia Dương Minh Giao Thông", "NYCU", "國立陽明交通大學", "Tân Trúc", "tan-truc", "cong-lap", "CNTT, bán dẫn, viễn thông, y sinh", None),
  ("Đại học Quốc gia Thành Công", "NCKU", "國立成功大學", "Đài Nam", "dai-nam", "cong-lap", "Kỹ thuật, kiến trúc, y khoa", "ncku-campus"),
  ("Đại học Chính trị Quốc gia", "NCCU", "國立政治大學", "Đài Bắc", "dai-bac", "cong-lap", "Kinh doanh, truyền thông, ngoại giao", "nccu-library"),
  ("Đại học Sư phạm Quốc gia Đài Loan", "NTNU", "國立臺灣師範大學", "Đài Bắc", "dai-bac", "cong-lap", "Sư phạm, Hoa ngữ (MTC), nghệ thuật", None),
  ("ĐH Khoa học Kỹ thuật Quốc gia Đài Loan", "NTUST", "國立臺灣科技大學", "Đài Bắc", "dai-bac", "cong-lap", "Kỹ thuật, quản trị, chương trình tiếng Anh", None),
  ("Đại học Quốc gia Trung Ương", "NCU", "國立中央大學", "Đào Viên", "dao-vien", "cong-lap", "Khoa học không gian, kỹ thuật, quản lý", None),
  ("Đại học Quốc gia Trung Hưng", "NCHU", "國立中興大學", "Đài Trung", "dai-trung", "cong-lap", "Nông nghiệp, sinh học, kỹ thuật", None),
  ("Đại học Quốc gia Trung Sơn", "NSYSU", "國立中山大學", "Cao Hùng", "cao-hung", "cong-lap", "Hải dương học, quản trị, kỹ thuật", "kaohsiung"),
  ("ĐH Khoa học Kỹ thuật Quốc gia Cao Hùng", "NKUST", "國立高雄科技大學", "Cao Hùng", "cao-hung", "cong-lap", "Hàng hải, cơ khí, thực hành ứng dụng", None),
  ("Đại học Phùng Giáp", "FCU", "逢甲大學", "Đài Trung", "dai-trung", "tu-thuc", "Kỹ thuật, kinh doanh, kiến trúc", "taichung"),
  ("Đại học Đông Hải", "THU", "東海大學", "Đài Trung", "dai-trung", "tu-thuc", "Quản trị, kiến trúc, khoa học xã hội", None),
  ("Đại học Trung Nguyên", "CYCU", "中原大學", "Đào Viên", "dao-vien", "tu-thuc", "Kỹ thuật, thiết kế, quản trị", None),
  ("Đại học Nguyên Trí", "YZU", "元智大學", "Đào Viên", "dao-vien", "tu-thuc", "Kỹ thuật, CNTT, quản trị", None),
  ("Đại học Phụ Nhân", "FJU", "輔仁大學", "Tân Bắc", "dai-bac", "tu-thuc", "Ngoại ngữ, y khoa, nghệ thuật", None),
  ("Đại học Đạm Giang", "TKU", "淡江大學", "Tân Bắc", "dai-bac", "tu-thuc", "Đa ngành, quốc tế hóa cao", None),
  ("Đại học Y Cao Hùng", "KMU", "高雄醫學大學", "Cao Hùng", "cao-hung", "tu-thuc", "Y khoa, dược, điều dưỡng", None),
]

# ---------------------------------------------------------------------------
# Danh bạ công ty tư vấn (tổng hợp từ nguồn công khai — CHƯA xác minh)
# ---------------------------------------------------------------------------
COMPANIES = [
  # name, type ('chuyen'/'da-quoc-gia'), cities, website, note
  ("Eduviet Global / Việt Global", "chuyen", "Hà Nội, TP.HCM, Đà Nẵng", "eduvietglobal.vn", "Được nhắc tới nhiều nhất trong các bài tổng hợp."),
  ("Vinahure", "chuyen", "Hà Nội, TP.HCM, Đà Nẵng, Hải Phòng", "duhocvinahure.edu.vn", "Một số nguồn ghi thành lập năm 2006."),
  ("CHD Education", "chuyen", "Hà Nội, TP.HCM", "duhocchd.edu.vn", ""),
  ("OHA Taiwan", "chuyen", "TP.HCM", "ohataiwan.com", "Tự giới thiệu là tổ chức du học và nhân lực Đài Loan."),
  ("Katego (tiền thân T&T)", "chuyen", "Hà Nội, TP.HCM", "duhoc-taiwan.com", "Nguồn ghi thành lập năm 2015."),
  ("VinEdu", "chuyen", "Hà Nội", "duhocvinedu.edu.vn", "Nguồn ghi hoạt động từ năm 2007."),
  ("Future VFC", "chuyen", "Hà Nội", "vfc.edu.vn", ""),
  ("Cát Lâm", "chuyen", "Hà Nội", "duhoccatlam.edu.vn", ""),
  ("Edutime", "chuyen", "TP.HCM", "duhocedutime.edu.vn", "Đào tạo ngoại ngữ kết hợp tư vấn."),
  ("Du học Văn Lang", "chuyen", "Hà Nội", "duhocvanlang.vn", ""),
  ("Tân Việt", "chuyen", "Hà Nội", "", ""),
  ("Hoàn Cầu Việt", "chuyen", "Hà Nội, TP.HCM, Đà Nẵng", "", ""),
  ("Minh Hoàng An", "da-quoc-gia", "TP.HCM, Đà Nẵng", "minhhoangan.edu.vn", ""),
  ("ICC", "da-quoc-gia", "Hà Nội", "duhocicc.edu.vn", ""),
  ("VIED", "da-quoc-gia", "Hà Nội, TP.HCM", "vied.edu.vn", ""),
  ("Blue Galaxy", "da-quoc-gia", "TP.HCM", "bgg.edu.vn", "Nguồn ghi thành lập năm 2009."),
  ("VIC", "da-quoc-gia", "", "", ""),
  ("GSE", "da-quoc-gia", "", "", ""),
  ("VNPC", "da-quoc-gia", "", "", ""),
  ("AMEC", "da-quoc-gia", "", "", ""),
  ("Akina", "da-quoc-gia", "Hải Dương", "", ""),
]

HOME_FAQ = [
  ("Du học Đài Loan có tốt không?", "Đài Loan có nền giáo dục chất lượng cao, đặc biệt các ngành kỹ thuật, bán dẫn, công nghệ; chi phí thấp hơn nhiều nước phát triển; nhiều học bổng; được làm thêm hợp pháp; khoảng cách gần và văn hóa tương đồng với Việt Nam."),
  ("Du học Đài Loan cần bao nhiêu tiền?", "Phổ biến khoảng 180–300 triệu đồng cho năm đầu tùy hệ, trường và thành phố. Bạn có thể dùng công cụ tính chi phí trên website để ước tính theo nhu cầu."),
  ("Không biết tiếng Trung có đi được không?", "Được. Bạn có thể học hệ ngôn ngữ, hệ 1+4 có năm dự bị tiếng, hoặc chọn chương trình dạy bằng tiếng Anh."),
  ("Du học sinh được làm thêm bao nhiêu giờ?", "Khi có giấy phép lao động, tối đa 20 giờ/tuần trong kỳ học và không giới hạn trong kỳ nghỉ đông, hè."),
  ("Có những học bổng nào?", "Phổ biến nhất là Taiwan Scholarship của Bộ Giáo dục Đài Loan, học bổng Hoa ngữ HES và học bổng riêng của từng trường (giảm 25–100% học phí)."),
  ("Khi nào nên bắt đầu chuẩn bị?", "Lý tưởng là 9–12 tháng trước kỳ nhập học tháng 9, để kịp học tiếng, thi chứng chỉ và nộp học bổng vào khoảng tháng 2–3."),
]
