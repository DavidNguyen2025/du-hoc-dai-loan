# -*- coding: utf-8 -*-
"""Danh sách trường đại học & viện nghiên cứu Đài Loan – dữ liệu DÙNG CHUNG cho cả 3 ngôn ngữ.

Được chèn vào bài viết bằng thẻ [[unilist]] và [[institutes]] (xem build.py → render_body).
Tên trường giữ nguyên tên chính thức (tiếng Anh + tiếng Trung); nhãn địa phương / loại hình được dịch ở đây.
Nguồn đối chiếu: danh sách trường của Bộ Giáo dục Đài Loan và Wikipedia (dữ kiện, không sao chép văn bản).
Cập nhật: 12/2026.
"""

# key: (tiếng Việt, English, 中文, vùng)
CITY = {
  "Taipei":         ("Đài Bắc", "Taipei", "臺北市", "north"),
  "New Taipei":     ("Tân Bắc", "New Taipei", "新北市", "north"),
  "Keelung":        ("Cơ Long", "Keelung", "基隆市", "north"),
  "Taoyuan":        ("Đào Viên", "Taoyuan", "桃園市", "north"),
  "Hsinchu City":   ("TP. Tân Trúc", "Hsinchu City", "新竹市", "north"),
  "Hsinchu County": ("Huyện Tân Trúc", "Hsinchu County", "新竹縣", "north"),
  "Yilan":          ("Nghi Lan", "Yilan", "宜蘭縣", "north"),
  "Miaoli":         ("Miêu Lật", "Miaoli", "苗栗縣", "central"),
  "Taichung":       ("Đài Trung", "Taichung", "臺中市", "central"),
  "Changhua":       ("Chương Hóa", "Changhua", "彰化縣", "central"),
  "Nantou":         ("Nam Đầu", "Nantou", "南投縣", "central"),
  "Yunlin":         ("Vân Lâm", "Yunlin", "雲林縣", "central"),
  "Chiayi City":    ("TP. Gia Nghĩa", "Chiayi City", "嘉義市", "south"),
  "Chiayi County":  ("Huyện Gia Nghĩa", "Chiayi County", "嘉義縣", "south"),
  "Tainan":         ("Đài Nam", "Tainan", "臺南市", "south"),
  "Kaohsiung":      ("Cao Hùng", "Kaohsiung", "高雄市", "south"),
  "Pingtung":       ("Bình Đông", "Pingtung", "屏東縣", "south"),
  "Hualien":        ("Hoa Liên", "Hualien", "花蓮縣", "east"),
  "Taitung":        ("Đài Đông", "Taitung", "臺東縣", "east"),
  "Penghu":         ("Bành Hồ", "Penghu", "澎湖縣", "east"),
  "Kinmen":         ("Kim Môn", "Kinmen", "金門縣", "east"),
  "Lienchiang":     ("Liên Giang (Mã Tổ)", "Lienchiang (Matsu)", "連江縣", "east"),
}

# key: (tiếng Việt, English, 中文)
KIND = {
  "university":      ("Đại học", "University", "大學"),
  "univ_tech":       ("ĐH Khoa học Kỹ thuật", "University of Science & Technology", "科技大學"),
  "college":         ("Học viện", "College", "學院"),
  "inst_tech":       ("Học viện Kỹ thuật", "Institute of Technology", "技術學院"),
  "military_police": ("Quân sự / Cảnh sát", "Military / Police", "軍警校院"),
  "open":            ("Đại học Mở", "Open university", "空中大學"),
  "religious":       ("Học viện tôn giáo", "Religious college", "宗教研修學院"),
}

# Danh sách 144 trường đang hoạt động: tools/data/universities.tsv
# (nguồn: danh bạ trường của Bộ Giáo dục Đài Loan – data.gov.tw bộ dữ liệu 6091, năm học 115 (2026-27);
#  bổ sung trường quân sự/cảnh sát, đại học mở, học viện tôn giáo; KHÔNG gồm 14 trường cao đẳng chuyên khoa 專科).
# Mỗi dòng: (tên tiếng Trung, tên tiếng Anh chính thức, CITY key, "public"/"private", KIND key, website)
import csv as _csv, pathlib as _pl
with open(_pl.Path(__file__).parent / "data" / "universities.tsv", encoding="utf-8", newline="") as _f:
    UNIS = [(r["zh_name"], r["en_name"], r["county_city"], r["control"], r["kind"], r["website"])
            for r in _csv.DictReader(_f, delimiter="\t")]

# Ghi chú tình trạng (trường đang ngừng tuyển sinh / sắp đóng) – (vi, en, zh)
NOTES = {
  "中華大學": ("Ngừng tuyển sinh từ 2/2026, sáp nhập vào ĐH Thanh Hoa (dự kiến 2030)",
               "No new admissions since Feb 2026; merging into NTHU (planned 2030)",
               "2026 年 2 月起停招，將併入清華大學（預計 2030 年）"),
  "華夏科技大學": ("Ngừng tuyển sinh từ 2023, đóng cửa 7/2027",
                 "No new admissions since 2023; closes July 2027",
                 "2023 年起停招，2027 年 7 月停辦"),
  "修平科技大學": ("Ngừng tuyển sinh từ năm học 2026",
                 "No new admissions from the 2026 academic year",
                 "115 學年度起停招"),
}
# (tên tiếng Trung, tên tiếng Anh, viết tắt, CITY key, (lĩnh vực vi, en, zh), (trực thuộc vi, en, zh), website)
_NSTC_AI = ("Cơ quan hành chính độc lập – NSTC", "Administrative institution – NSTC", "行政法人（國科會）")
_NIAR = ("NIAR (Viện Nghiên cứu Ứng dụng Quốc gia)", "NIAR", "國家實驗研究院")
_MOEA = ("Pháp nhân phi lợi nhuận – Bộ Kinh tế", "Non-profit foundation – Ministry of Economic Affairs", "財團法人（經濟部）")
_MOA = ("Bộ Nông nghiệp", "Ministry of Agriculture", "農業部")
_THINK = ("Viện chính sách phi lợi nhuận", "Non-profit think tank", "財團法人智庫")
INSTITUTES = [
  ("中央研究院", "Academia Sinica", "AS", "Taipei", ("Nghiên cứu cơ bản đa ngành (35 viện/trung tâm); đào tạo tiến sĩ TIGP", "Multidisciplinary basic research (35 institutes/centres); TIGP PhD program", "跨領域基礎研究（35 個所／中心）；TIGP 國際研究生學程"), ("Trực thuộc Phủ Tổng thống", "Presidential Office", "總統府"), "www.sinica.edu.tw"),
  ("國家實驗研究院", "National Institutes of Applied Research", "NIAR", "Taipei", ("Nền tảng nghiên cứu ứng dụng (8 trung tâm)", "Applied research platform (8 centres)", "應用研究平台（8 個中心）"), _NSTC_AI, "www.niar.org.tw"),
  ("台灣半導體研究中心", "Taiwan Semiconductor Research Institute", "TSRI", "Hsinchu City", ("Bán dẫn, thiết kế vi mạch", "Semiconductors, IC design", "半導體、晶片設計"), _NIAR, "www.tsri.org.tw"),
  ("國家高速網路與計算中心", "National Center for High-performance Computing", "NCHC", "Hsinchu City", ("Siêu máy tính, hạ tầng AI", "Supercomputing, AI infrastructure", "高速計算、AI 基礎設施"), _NIAR, "www.nchc.org.tw"),
  ("台灣儀器科技研究中心", "National Center for Instrumentation Research", "NCIR", "Hsinchu City", ("Quang học, thiết bị khoa học", "Optics, scientific instruments", "光學、儀器科技"), _NIAR, "www.tiri.narl.org.tw"),
  ("國家地震工程研究中心", "National Center for Research on Earthquake Engineering", "NCREE", "Taipei", ("Kỹ thuật động đất, công trình", "Earthquake engineering", "地震工程"), _NIAR, "www.ncree.org"),
  ("台灣海洋科技研究中心", "Taiwan Ocean Research Institute", "TORI", "Kaohsiung", ("Khoa học & công nghệ biển", "Ocean science & technology", "海洋科技"), _NIAR, "www.tori.org.tw"),
  ("科技政策研究與資訊中心", "Science & Technology Policy Research and Information Center", "STPI", "Taipei", ("Chính sách khoa học công nghệ", "Science & technology policy", "科技政策"), _NIAR, "www.stpi.niar.org.tw"),
  ("國家實驗動物中心", "National Center for Biomodels", "NCB", "Taipei", ("Mô hình động vật thí nghiệm", "Laboratory animals, biomodels", "實驗動物、生物模式"), _NIAR, "www.ncb.niar.org.tw"),
  ("國家智慧機器人研究中心", "National Center for AI Robotics", "NCAIR", "Tainan", ("Robot thông minh, AI (thành lập 2026)", "AI robotics (opened 2026)", "智慧機器人（2026 年成立）"), _NIAR, "www.niar.org.tw"),
  ("國家太空中心", "Taiwan Space Agency", "TASA", "Hsinchu City", ("Vũ trụ, vệ tinh", "Space, satellites", "太空、衛星"), _NSTC_AI, "www.tasa.org.tw"),
  ("國家災害防救科技中心", "National Science and Technology Center for Disaster Reduction", "NCDR", "New Taipei", ("Phòng chống thiên tai", "Disaster risk reduction", "災害防救"), _NSTC_AI, "www.ncdr.nat.gov.tw"),
  ("國家同步輻射研究中心", "National Synchrotron Radiation Research Center", "NSRRC", "Hsinchu City", ("Nguồn sáng synchrotron (TLS, TPS)", "Synchrotron light sources (TLS, TPS)", "同步輻射光源（TLS、TPS）"), ("Pháp nhân – NSTC", "Foundation – NSTC", "財團法人（國科會）"), "www.nsrrc.org.tw"),
  ("國家衛生研究院", "National Health Research Institutes", "NHRI", "Miaoli", ("Y sinh, y tế công cộng", "Biomedicine, public health", "生醫、公共衛生"), ("Pháp nhân – Bộ Y tế & Phúc lợi", "Foundation – Ministry of Health and Welfare", "財團法人（衛福部）"), "www.nhri.edu.tw"),
  ("工業技術研究院", "Industrial Technology Research Institute", "ITRI", "Hsinchu County", ("R&D công nghiệp ứng dụng (nơi khởi nguồn TSMC, UMC)", "Applied industrial R&D (birthplace of TSMC and UMC)", "產業應用研發（台積電、聯電的搖籃）"), _MOEA, "www.itri.org.tw"),
  ("資訊工業策進會", "Institute for Information Industry", "III", "Taipei", ("CNTT, chuyển đổi số", "ICT, digital transformation", "資通訊、數位轉型"), _MOEA, "www.iii.org.tw"),
  ("金屬工業研究發展中心", "Metal Industries Research & Development Centre", "MIRDC", "Kaohsiung", ("Kim loại, chế tạo, thiết bị y tế", "Metals, manufacturing, medical devices", "金屬、製造、醫材"), _MOEA, "www.mirdc.org.tw"),
  ("生物技術開發中心", "Development Center for Biotechnology", "DCB", "Taipei", ("Phát triển dược phẩm sinh học", "Biopharmaceutical development", "生技製藥開發"), _MOEA, "www.dcb.org.tw"),
  ("食品工業發展研究所", "Food Industry Research and Development Institute", "FIRDI", "Hsinchu City", ("Khoa học thực phẩm, ngân hàng vi sinh vật", "Food science, microbial culture collection", "食品科學、生物資源保存"), _MOEA, "www.firdi.org.tw"),
  ("紡織產業綜合研究所", "Taiwan Textile Research Institute", "TTRI", "New Taipei", ("Dệt may, vật liệu chức năng", "Textiles, functional materials", "紡織、機能材料"), _MOEA, "www.ttri.org.tw"),
  ("精密機械研究發展中心", "Precision Machinery Research & Development Center", "PMC", "Taichung", ("Máy công cụ, cơ khí chính xác", "Machine tools, precision machinery", "工具機、精密機械"), _MOEA, "www.pmc.org.tw"),
  ("車輛研究測試中心", "Automotive Research & Testing Center", "ARTC", "Changhua", ("Ô tô, xe điện, kiểm định", "Automotive, EVs, testing", "車輛、電動車、檢測"), _MOEA, "www.artc.org.tw"),
  ("塑膠工業技術發展中心", "Plastics Industry Development Center", "PIDC", "Taichung", ("Nhựa, polyme", "Plastics, polymers", "塑膠、高分子"), _MOEA, "www.pidc.org.tw"),
  ("船舶暨海洋產業研發中心", "Ship and Ocean Industries R&D Center", "SOIC", "New Taipei", ("Đóng tàu, điện gió ngoài khơi", "Shipbuilding, offshore wind", "造船、離岸風電"), _MOEA, "www.soic.org.tw"),
  ("國家中山科學研究院", "National Chung-Shan Institute of Science and Technology", "NCSIST", "Taoyuan", ("Quốc phòng, hàng không vũ trụ", "Defence, aerospace", "國防、航太"), ("Bộ Quốc phòng", "Ministry of National Defense", "國防部"), "www.ncsist.org.tw"),
  ("國家原子能科技研究院", "National Atomic Research Institute", "NARI", "Taoyuan", ("Hạt nhân, bức xạ, năng lượng", "Nuclear, radiation, energy", "核能、輻射、能源"), ("Ủy ban An toàn Hạt nhân", "Nuclear Safety Commission", "核能安全委員會"), "www.nari.org.tw"),
  ("農業部農業試驗所", "Taiwan Agricultural Research Institute", "TARI", "Taichung", ("Cây trồng, công nghệ nông nghiệp", "Crop science, agri-tech", "作物、農業科技"), _MOA, "www.tari.gov.tw"),
  ("農業部林業試驗所", "Taiwan Forestry Research Institute", "TFRI", "Taipei", ("Lâm nghiệp", "Forestry", "林業"), _MOA, "www.tfri.gov.tw"),
  ("農業部水產試驗所", "Fisheries Research Institute", "FRI", "Keelung", ("Thủy sản, nuôi trồng", "Fisheries, aquaculture", "水產、養殖"), _MOA, "www.tfrin.gov.tw"),
  ("農業部畜產試驗所", "Taiwan Livestock Research Institute", "TLRI", "Tainan", ("Chăn nuôi", "Animal science", "畜產"), _MOA, "www.tlri.gov.tw"),
  ("農業部獸醫研究所", "Veterinary Research Institute", "VRI", "New Taipei", ("Thú y, vắc-xin", "Veterinary science, vaccines", "獸醫、疫苗"), _MOA, "www.nvri.gov.tw"),
  ("農業部農業藥物試驗所", "Agricultural Chemicals Research Institute", "ACRI", "Taichung", ("Thuốc bảo vệ thực vật, độc chất học", "Pesticides, toxicology", "農藥、毒理"), _MOA, "www.acri.gov.tw"),
  ("農業部生物多樣性研究所", "Taiwan Biodiversity Research Institute", "TBRI", "Nantou", ("Đa dạng sinh học, bảo tồn", "Biodiversity, conservation", "生物多樣性、保育"), _MOA, "www.tbri.gov.tw"),
  ("中華經濟研究院", "Chung-Hua Institution for Economic Research", "CIER", "Taipei", ("Kinh tế, thương mại quốc tế", "Economics, trade policy", "經濟、貿易政策"), _THINK, "www.cier.edu.tw"),
  ("台灣經濟研究院", "Taiwan Institute of Economic Research", "TIER", "Taipei", ("Kinh tế, nghiên cứu ngành", "Economics, industry research", "經濟、產業研究"), _THINK, "www.tier.org.tw"),
]