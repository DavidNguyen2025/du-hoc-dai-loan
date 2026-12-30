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
