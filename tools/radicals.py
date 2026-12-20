"""214 bộ Khang Hy: nghĩa Việt và liên tưởng sư phạm tự biên soạn.

Mẹo nhớ không phải giải thích từ nguyên. Số thứ tự theo Unicode Kangxi Radicals.
Mỗi dòng: chữ | Pinyin | tên Hán Việt | nghĩa | cảnh ghi nhớ.
"""
import unicodedata

RAW = """
一|yī|Nhất|một|Kẻ một đường ngang trên bàn: chỉ có MỘT mặt bàn.
丨|gǔn|Cổn|nét sổ thẳng|Nhìn cột cờ dựng thẳng giữa sân, từ trên xuống dưới.
丶|zhǔ|Chủ|chấm|Chấm một giọt mực đúng một điểm trên trang giấy.
丿|piě|Phiệt|nét phẩy|Tưởng tượng chiếc lá rơi chéo từ phải trên xuống trái dưới.
乙|yǐ|Ất|can thứ hai; nét uốn|Vẽ đường cua uốn cong trên bản đồ, nhớ dáng gấp của 乙.
亅|jué|Quyết|nét móc|Treo chiếc túi vào móc dài trên tường, đầu dưới quặp lên.
二|èr|Nhị|hai|Hai tầng kệ song song, một trên một dưới.
亠|tóu|Đầu|phần đầu; nắp|Đặt chiếc nắp có núm lên miệng hộp ở phía trên.
人|rén|Nhân|người|Một người đứng dang hai chân giữa sân trường.
儿|ér|Nhân đi|chân người; người|Nhìn đôi chân bên dưới bàn, thân người bị bàn che khuất.
入|rù|Nhập|đi vào|Hai lối đi chụm về cửa: bước VÀO nhà.
八|bā|Bát|tám; chia tách|Tách hai que sang hai bên, rồi đặt chúng ở vị trí tám giờ.
冂|jiōng|Quynh|vùng ngoài; khung bao|Đi qua cổng rộng có mái và hai cột, phía dưới mở.
冖|mì|Mịch|che phủ|Phủ khăn ngang trên đồ vật, hai mép khăn rủ xuống.
冫|bīng|Băng|băng đá|Buổi sáng lạnh: hai mẩu băng bám ở bên trái cửa sổ.
几|jī|Kỷ|bàn nhỏ|Đặt một chiếc bàn con có hai chân trong góc phòng.
凵|kǎn|Khảm|hố; đồ đựng mở miệng|Nhìn từ phía trước một chiếc hộp mở phía trên.
刀|dāo|Đao|dao|Treo con dao ở bếp, lưỡi dài cong xuống.
力|lì|Lực|sức mạnh|Buổi chiều tập kéo dây: phải dùng sức để kéo xuống.
勹|bāo|Bao|bao bọc|Cuộn tấm chăn từ trên sang phải để ôm lấy đồ vật.
匕|bǐ|Chủy|thìa; dao găm|Đặt chiếc thìa cán cong cạnh bát ăn sáng.
匚|fāng|Phương|hộp vuông mở một bên|Nhìn chiếc tủ có mặt mở về bên phải để lấy đồ.
匸|xǐ|Hệ|che giấu|Giấu lá thư dưới mái che kéo dài, bên phải để hở.
十|shí|Thập|mười|Đúng mười giờ, đánh dấu giao điểm hai đường bằng dấu cộng.
卜|bǔ|Bốc|bói toán|Trong căn phòng cổ, nhìn vết nứt để đoán việc ngày mai.
卩|jié|Tiết|ấn tín; đốt|Ấn con dấu cán gập xuống tờ giấy trên bàn.
厂|hǎn|Hán|vách đá|Đứng dưới vách núi có phần đá nhô ngang che đầu.
厶|sī|Tư|riêng tư|Cuộn một góc khăn ôm món đồ riêng của mình.
又|yòu|Hựu|lại; tay phải trong dạng cổ|Đưa tay lấy sách rồi LẠI đưa tay lấy lần nữa.
口|kǒu|Khẩu|miệng|Nhìn chiếc miệng há vuông khi đọc to trong lớp.
囗|wéi|Vi|bao quanh|Đi một vòng quanh tường sân lớn; bên trong còn chỗ chứa đồ.
土|tǔ|Thổ|đất|Một mầm cây đứng trên hai lớp đất dưới chân.
士|shì|Sĩ|người có học; kẻ sĩ|Kẻ sĩ đứng trước bàn dài: nét ngang trên dài hơn nét dưới.
夂|zhǐ|Truy|đi đến; bước từ sau|Cuối buổi học, hình dung bàn chân bước đến cửa từ phía sau.
夊|suī|Tuy|đi chậm|Đi chậm qua con đường trơn, kéo dài từng bước chân.
夕|xī|Tịch|buổi tối|Buổi tối nhìn mảnh trăng khuyết và một đốm sáng bên trong.
大|dà|Đại|lớn|Dang cả hai tay và hai chân để chiếm một khoảng thật lớn.
女|nǚ|Nữ|phụ nữ|Hình dung một người phụ nữ ngồi nghiêng, hai tay đặt trước người.
子|zǐ|Tử|con; trẻ nhỏ|Em bé dang tay đón người thân ở cửa lớp.
宀|mián|Miên|mái nhà|Đứng trong nhà, nhìn mái có chóp và hai mép che xuống.
寸|cùn|Thốn|tấc; đơn vị chiều dài|Đo đoạn ngắn trên cổ tay bằng một điểm đánh dấu.
小|xiǎo|Tiểu|nhỏ|Một hạt ở giữa, hai vụn nhỏ rơi sang hai phía.
尢|wāng|Uông|chân yếu; què|Hình dung người cần điểm tựa bên cạnh để đứng vững.
尸|shī|Thi|thi thể|Trong câu chuyện cổ, tấm vải phủ một thân người nằm yên.
屮|chè|Triệt|mầm cây|Một mầm non nhú lên khỏi đất, hai lá mở ở trên.
山|shān|Sơn|núi|Nhìn ba đỉnh núi xa, đỉnh giữa cao nhất.
巛|chuān|Xuyên|sông|Ba dòng nước uốn song song từ trên núi xuống.
工|gōng|Công|công việc; thợ|Xưởng có thanh chống đứng nối sàn và xà ngang.
己|jǐ|Kỷ|bản thân|Cuộn tờ nhật ký về phía mình: câu chuyện của chính bản thân.
巾|jīn|Cân|khăn|Vắt chiếc khăn lên giá, phần giữa và hai mép rủ xuống.
干|gān|Can|khiên; can dự; khô|Dựng chiếc khiên có cán và hai thanh ngang trước cổng.
幺|yāo|Yêu|nhỏ; sợi tơ nhỏ|Nhìn sợi chỉ bé xíu cuộn thành hai vòng trên bàn may.
广|yǎn|Nghiễm|mái che; nhà dựa vách|Trú mưa dưới mái nghiêng tựa vào vách bên trái.
廴|yǐn|Dẫn|bước dài|Đi một bước dài rồi rẽ theo lối kéo ngang dưới chân.
廾|gǒng|Củng|hai tay nâng|Hai bàn tay từ dưới cùng nâng khay ngang lên.
弋|yì|Dặc|bắn bằng tên có dây|Mũi tên lao chéo qua sân, còn dây giữ nối lại.
弓|gōng|Cung|cây cung|Nhìn cây cung uốn nhiều khúc treo trên vách.
彐|jì|Kệ|mõm lợn|Hình dung mõm lợn nhìn nghiêng như ba tầng nét ngang.
彡|shān|Sam|lông; nét trang trí|Ba sợi lông bay chéo cùng chiều trong gió chiều.
彳|chì|Xích|bước chân ngắn|Đi từng bước nhỏ dọc lối bên trái hành lang.
心|xīn|Tâm|tim; lòng|Buổi tối ngồi yên nghe tim, các chấm như nhịp đập quanh nét cong.
戈|gē|Qua|vũ khí cán dài có lưỡi ngang|Đặt cây qua nghiêng ở cổng, lưỡi ngang nhô ra bên cạnh.
戶|hù|Hộ|cửa một cánh; hộ nhà|Mở một cánh cửa nhỏ vào phòng riêng.
手|shǒu|Thủ|tay|Giơ bàn tay trước mặt, thấy các ngón xòe quanh cổ tay.
支|zhī|Chi|cành; chống đỡ|Dùng tay kê một cành cây làm thanh chống mái lều.
攴|pū|Phộc|gõ; đánh nhẹ|Cầm que gõ nhẹ lên cửa lúc đến thăm bạn.
文|wén|Văn|văn tự; hoa văn|Buổi học viết, vẽ hoa văn giao nhau trên tờ giấy.
斗|dǒu|Đẩu|đấu đong; cái gáo|Múc hạt bằng gáo có cán, hai hạt còn rơi ở miệng gáo.
斤|jīn|Cân|rìu; đơn vị cân|Trong xưởng, hình dung lưỡi rìu gắn cán chém xuống.
方|fāng|Phương|vuông; phương hướng|Đứng ở quảng trường vuông rồi chọn một hướng đi.
无|wú|Vô|không; không có|Đến chỗ hẹn, dang tay: chẳng có ai ở đó.
日|rì|Nhật|mặt trời; ngày|Buổi trưa nhìn mặt trời qua ô cửa cao có thanh ngang.
曰|yuē|Viết|nói rằng|Miệng mở ngang để nói; nhớ dáng bè hơn 日 trong cùng kiểu chữ.
月|yuè|Nguyệt|mặt trăng; tháng|Mỗi tháng nhìn trăng qua cửa sổ có hai vạch mây ngang.
木|mù|Mộc|cây; gỗ|Một cây giữa sân: tán ngang, thân dọc và rễ tỏa xuống.
欠|qiàn|Khiếm|thiếu; ngáp|Cuối ngày buồn ngủ, ngẩng đầu ngáp vì thiếu ngủ.
止|zhǐ|Chỉ|dừng|Đặt bàn chân trước vạch ở ngã tư rồi dừng lại.
歹|dǎi|Đãi|xấu; chết; xương tàn|Trong truyện cổ, nhìn mẩu xương còn lại ở nền đất tối.
殳|shū|Thù|binh khí; đánh|Bàn tay phía dưới cầm cây gậy có đầu tròn phía trên.
毋|wú|Vô|chớ; đừng|Đặt dấu cản giữa lối: đừng đi xuyên qua.
比|bǐ|Tỷ|so sánh|Hai người đứng cạnh nhau để so chiều cao.
毛|máo|Mao|lông|Vuốt ba lớp lông mềm xuôi xuống phần đuôi cong.
氏|shì|Thị|họ; dòng họ|Xem bảng gia phả treo ở góc nhà, nhớ những người cùng họ.
气|qì|Khí|hơi; khí|Buổi sáng hơi nước bốc thành nhiều lớp, cuối cùng cuộn ra ngoài.
水|shuǐ|Thủy|nước|Dòng chính ở giữa, nước bắn ra hai bên khi qua đá.
火|huǒ|Hỏa|lửa|Đêm cắm trại, hai tia lửa bật sang bên trên ngọn lửa giữa.
爪|zhǎo|Trảo|móng vuốt|Nhìn bàn chân chim từ trên chụp xuống, các móng xòe ra.
父|fù|Phụ|cha|Hình dung cha cầm dụng cụ sửa đồ trong sân vào cuối tuần.
爻|yáo|Hào|vạch quẻ|Hai cặp que bắt chéo xếp trên dưới trên bàn xem quẻ.
爿|qiáng|Tường|mảnh gỗ; nửa thân cây|Bổ khúc gỗ dọc, dựng nửa bên trái sát tường.
片|piàn|Phiến|mảnh; tấm|Dựng một tấm gỗ mỏng bên phải khúc gỗ vừa chẻ.
牙|yá|Nha|răng nanh|Nhìn chiếc răng nhô khỏi hàm khi soi gương buổi sáng.
牛|niú|Ngưu|bò; trâu|Con bò có hai sừng, đứng giữa đồng vào sáng sớm.
犬|quǎn|Khuyển|chó|Con chó nhảy dang chân, chấm bên trên là chiếc tai vểnh trong tưởng tượng.
玄|xuán|Huyền|đen sẫm; sâu xa|Đêm tối, sợi dây xoắn treo dưới mái chìm vào màu đen.
玉|yù|Ngọc|ngọc|Ba tầng ngọc xâu trên sợi dọc, một viên nhỏ ló bên phải.
瓜|guā|Qua|dưa|Bổ quả dưa trong bếp, thấy vỏ ngoài và hạt kéo dọc ở giữa.
瓦|wǎ|Ngõa|ngói|Nhìn viên ngói cong trên mái sau cơn mưa.
甘|gān|Cam|ngọt|Giữ viên kẹo ở giữa miệng để cảm nhận vị ngọt.
生|shēng|Sinh|sinh ra; sống|Buổi sáng thấy chồi cây mọc thêm trên mặt đất nhiều tầng.
用|yòng|Dụng|dùng; sử dụng|Nhìn hộp dụng cụ chia ngăn, lấy ra món cần dùng hôm nay.
田|tián|Điền|ruộng|Từ trên cao thấy bốn ô ruộng chia bởi hai bờ giao nhau.
疋|pǐ|Thất/Sơ|tấm vải; chân (nghĩa cổ)|Cuộn vải treo ở trên, đầu vải buông dài đến chân người.
疒|nè|Nạch|bệnh; đau ốm|Người bệnh nằm dưới mái, hai giọt mồ hôi ở bên trái.
癶|bō|Bát|hai chân dang; bước ra|Hai bàn chân tách về hai phía ở đầu cầu thang.
白|bái|Bạch|trắng|Nắng sớm chiếu lên ô cửa làm nó sáng trắng.
皮|pí|Bì|da; vỏ|Tay kéo một lớp vỏ khỏi vật treo trên giá.
皿|mǐn|Mãnh|bát đĩa; đồ đựng|Nhìn chiếc khay thấp có các ngăn đặt trên mặt bàn.
目|mù|Mục|mắt|Xoay hình con mắt theo chiều đứng, hai vạch giữa gợi mí mắt.
矛|máo|Mâu|giáo; mâu|Cây giáo dựng ở góc sân, mũi nhọn hướng lên trên.
矢|shǐ|Thỉ|mũi tên|Một mũi tên bay qua vạch ngang của bia ở sân tập.
石|shí|Thạch|đá|Một tảng đá vuông nằm dưới vách núi nghiêng.
示|shì|Thị|chỉ bảo; tế lễ|Trên bàn thờ, đồ lễ bày ở mặt ngang và chân bàn ở dưới.
禸|róu|Nhựu|dấu chân thú|Sau mưa, tìm dấu chân cuộn nhỏ trong một ô đất mềm.
禾|hé|Hòa|lúa|Cây lúa giống 木 nhưng thêm bông lúa nghiêng ở đỉnh.
穴|xué|Huyệt|hang; lỗ|Dưới mái đất là lối hang tách ra hai phía tối.
立|lì|Lập|đứng; dựng lên|Một người đứng vững trên nền ngang, đầu ở phía trên.
竹|zhú|Trúc|tre|Hai cụm lá tre rủ xuống hai thân cạnh nhau.
米|mǐ|Mễ|gạo|Hạt gạo văng tám hướng quanh điểm giữa chiếc nia.
糸|mì|Mịch|tơ; sợi|Cuộn tơ phía trên, ba đầu sợi nhỏ rủ xuống bên dưới.
缶|fǒu|Phẫu|vò; chum|Một chiếc vò có nắp ở trên và thân rộng ở dưới.
网|wǎng|Võng|lưới|Treo khung lưới, nhìn hai mắt lưới bắt chéo bên trong.
羊|yáng|Dương|dê; cừu|Con cừu có hai sừng trên đầu, thân ở giữa các lớp lông.
羽|yǔ|Vũ|lông vũ; cánh|Hai chiếc cánh nằm cạnh nhau, mỗi cánh có các vạch lông.
老|lǎo|Lão|già; người cao tuổi|Chiều đến, người ông ngồi dưới tán cây nhớ chuyện xưa.
而|ér|Nhi|mà; râu (nghĩa cổ)|Hình dung râu rủ dưới mũi, những sợi thẳng đứng trong khung.
耒|lěi|Lỗi|cái cày|Buổi sớm cầm cán cày có nhiều thanh ngang ra ruộng.
耳|ěr|Nhĩ|tai|Tai ở bên đầu như chiếc khung có nhiều nếp ngang.
聿|yù|Duật|bút; tay cầm bút|Trong lớp viết, tay nắm cán bút dài xuyên qua các ngón.
肉|ròu|Nhục|thịt|Trong quầy thịt, một khối có hai thớ bên trong khung.
臣|chén|Thần|bề tôi; quan|Người quan cúi nhìn qua khung cửa trong cung điện.
自|zì|Tự|bản thân; từ|Chỉ vào mũi mình khi nói về bản thân trước gương.
至|zhì|Chí|đến; tới|Mũi tên chạm đất ở đích: đã đến nơi trước khi trời tối.
臼|jiù|Cữu|cối giã|Nhìn từ trên xuống cối mở miệng, hai bên có vết khía.
舌|shé|Thiệt|lưỡi|Chiếc lưỡi thò ra phía trên miệng vuông khi luyện phát âm.
舛|chuǎn|Suyễn|trái ngược; sai lệch|Hai bàn chân quay ngược hướng, đi mãi không cùng đường.
舟|zhōu|Chu|thuyền|Nhìn thuyền dài từ trên xuống, các chấm là chỗ ngồi.
艮|gèn|Cấn|quẻ Cấn; dừng lại|Đến chân núi lúc chiều, quay người và dừng bước.
色|sè|Sắc|màu sắc|Đặt bảng màu dưới đèn, chọn một màu để tô góc giấy.
艸|cǎo|Thảo|cỏ|Hai bụi cỏ mọc cạnh nhau trên bãi đất buổi sớm.
虍|hū|Hô|đầu hổ; vằn hổ|Tưởng tượng đầu hổ nhìn nghiêng, trán nhô ra che mắt.
虫|chóng|Trùng|sâu; côn trùng|Con sâu có đầu vuông và đuôi cong bò trên lá.
血|xuè|Huyết|máu|Một giọt máu rơi vào chiếc đĩa đặt bên dưới.
行|xíng|Hành|đi; đường đi|Đứng giữa hai dãy phố, bước dọc con đường ở giữa.
衣|yī|Y|áo; quần áo|Chiếc áo treo trên móc, tay áo tỏa sang hai bên.
襾|yà|Á|che đậy|Phủ nắp lên chiếc hộp, giữ hai mép ở hai bên.
見|jiàn|Kiến|thấy; nhìn|Con mắt 目 ở trên đôi chân: bước tới để nhìn cho rõ.
角|jiǎo|Giác|sừng; góc|Chiếc sừng nhọn trên đầu con vật, bên dưới có các đốt.
言|yán|Ngôn|lời nói|Các dòng lời nói xếp trên chiếc miệng 口 trong lớp học.
谷|gǔ|Cốc|thung lũng|Hai sườn núi mở ra, dưới đáy là lối vào thung lũng.
豆|dòu|Đậu|đậu; đồ đựng có chân (nghĩa cổ)|Đặt hạt đậu vào bát cao có chân trên bàn bếp.
豕|shǐ|Thỉ|lợn; heo|Con heo quay ngang, chân và đuôi tỏa dưới thân dài.
豸|zhì|Trãi|thú có chân; loài thú|Một con thú lưng dài cúi đầu rình trong bụi tối.
貝|bèi|Bối|vỏ sò; tiền cổ|Nhặt vỏ sò có hai đầu nhỏ ở bãi biển, cất như tiền cổ.
赤|chì|Xích|đỏ|Lửa dưới đất nung làm nền phía trên đỏ rực lúc hoàng hôn.
走|zǒu|Tẩu|đi; chạy|Người ở phía trên, bàn chân bên dưới đang chạy về phía trước.
足|zú|Túc|chân; đủ|Nhìn từ đầu gối vuông xuống bàn chân đang đặt trên sàn.
身|shēn|Thân|thân thể|Soi người đứng nghiêng trong gương từ vai đến chân.
車|chē|Xa|xe|Từ trên cao thấy trục dọc xuyên qua thân xe và hai đầu bánh.
辛|xīn|Tân|cay; vất vả|Đứng trước quầy ăn tối, vị cay làm người khựng lại.
辰|chén|Thần|địa chi Thìn; thời điểm|Sáng sớm mở rèm dưới mái, đánh dấu thời điểm bắt đầu ngày.
辵|chuò|Sước|đi; bước rồi dừng|Đi dọc đường, bước vài bước rồi dừng ở chỗ rẽ.
邑|yì|Ấp|ấp; khu dân cư|Một khu nhà có cổng vuông, người ngồi ở phía dưới cổng.
酉|yǒu|Dậu|địa chi Dậu; bình rượu|Buổi chiều đặt bình rượu cổ có cổ hẹp vào tủ.
釆|biàn|Biện|phân biệt|Rải hạt ra nia, dùng vạch phía trên để chia loại.
里|lǐ|Lý|làng; dặm; bên trong|Ruộng 田 nằm trên đất 土: đi vào làng giữa đồng.
金|jīn|Kim|vàng; kim loại|Dưới mái kho là các thỏi kim loại, hai chấm gợi ánh lấp lánh.
長|cháng|Trường|dài; lớn lên|Chiếc áo dài kéo từ vai xuống tận gót khi bước qua sân.
門|mén|Môn|cửa hai cánh|Đứng trước cổng lớn, hai cánh cửa đóng đối xứng.
阜|fù|Phụ|gò đất; đồi|Leo từng bậc đất lên một gò cao ở phía trái con đường.
隶|lì|Đãi|bắt kịp; lệ thuộc|Tay từ phía trên chộp lấy những dòng đang tỏa xuống, bắt kịp chúng.
隹|zhuī|Chuy|chim đuôi ngắn|Chim đậu cạnh cột, thân có nhiều vạch lông và đuôi ngắn.
雨|yǔ|Vũ|mưa|Bốn giọt mưa rơi dưới lớp mây ngang ngoài cửa sổ.
青|qīng|Thanh|xanh; xanh lam hoặc xanh lục|Sáng ra thấy chồi xanh trên cao, bóng xanh soi xuống nước.
非|fēi|Phi|không phải; sai|Hai dãy vạch quay ra hai bên, không hướng về cùng một phía.
面|miàn|Diện|mặt; bề mặt|Nhìn khuôn mặt trong khung gương vuông vào buổi sáng.
革|gé|Cách|da thuộc; thay đổi|Miếng da căng trên khung có thanh ngang để phơi ngoài sân.
韋|wéi|Vi|da thuộc mềm; bao quanh|Dây da mềm quấn vòng quanh chiếc hộp ở giữa.
韭|jiǔ|Cửu|rau hẹ|Hai cụm lá hẹ mọc thẳng trên cùng luống đất ngang.
音|yīn|Âm|âm thanh|Đứng 立 hát một nốt kéo dài suốt buổi 日 trong tưởng tượng.
頁|yè|Hiệt|đầu; trang|Đầu người lớn nằm trên hai nét chân, như ảnh chân dung đầu trang.
風|fēng|Phong|gió|Cơn gió cuộn trong khung mở, cuốn cả con sâu nhỏ bên trong.
飛|fēi|Phi|bay|Hai cánh vỗ liên tiếp, chim bay vượt qua mái nhà lúc sáng.
食|shí|Thực|ăn; thức ăn|Mở nắp hộp cơm dưới mái che vào giờ ăn trưa.
首|shǒu|Thủ|đầu; đứng đầu|Mái tóc ở trên khuôn mặt, đầu luôn ở cao nhất khi đứng.
香|xiāng|Hương|thơm|Lúa 禾 gặp nắng 日, tỏa hương trên đồng vào buổi trưa.
馬|mǎ|Mã|ngựa|Ngựa có bờm nhiều vạch, bốn chấm dưới gợi bốn vó chạy.
骨|gǔ|Cốt|xương|Phần khớp ở trên, phần thân xương ở dưới trong mô hình cơ thể.
高|gāo|Cao|cao|Tòa tháp nhiều tầng, mái ở trên cùng cao hơn cổng dưới.
髟|biāo|Bưu|tóc dài|Tóc dài buông bên trái, ba lọn tóc bay sang phải trong gió.
鬥|dòu|Đấu|đấu; tranh đấu|Hai người đứng hai phía, giơ tay đối diện nhau trong sân đấu.
鬯|chàng|Sưởng|rượu thơm dùng tế lễ|Một bình có hạt hương bên trong được đặt lên bàn lễ buổi tối.
鬲|lì|Lịch|nồi ba chân|Nồi miệng rộng, bụng chia ngăn, ba chân đứng trên bếp cổ.
鬼|guǐ|Quỷ|ma; quỷ|Trong truyện đêm, bóng đầu to chân cong xuất hiện cạnh cửa.
魚|yú|Ngư|cá|Cá có đầu trên, thân chia vảy ở giữa, chấm dưới gợi đuôi quẫy.
鳥|niǎo|Điểu|chim|Chim có đầu nhỏ trên thân, cánh bên cạnh và chân ở dưới.
鹵|lǔ|Lỗ|muối mỏ; nước mặn|Nhìn hạt muối đọng trong ô ruộng muối sau một ngày nắng.
鹿|lù|Lộc|hươu|Hươu đứng dưới tán rừng, đôi chân mảnh ở phía dưới.
麥|mài|Mạch|lúa mì|Những bông lúa mì đứng thành hàng, chân người bước dưới ruộng.
麻|má|Ma|cây gai; sợi gai|Hai bó thân gai đặt dưới mái kho để lấy sợi vào buổi chiều.
黃|huáng|Hoàng|vàng (màu)|Đồng lúa chín vàng, các ô ruộng nằm giữa hai bờ ngang.
黍|shǔ|Thử|kê nếp|Bông kê phía trên rơi hạt xuống chậu nước ở dưới khi vo.
黑|hēi|Hắc|đen|Khói từ lửa phía dưới làm ô tường phía trên đen lại lúc tối.
黹|zhǐ|Chỉ|may thêu|Các mũi chỉ dày nằm trên tấm vải trong góc bàn thêu.
黽|mǐn|Mãnh|ếch; cóc|Con ếch thân bè, chân gấp đối xứng, nằm sát bờ ao ban đêm.
鼎|dǐng|Đỉnh|vạc ba chân|Chiếc vạc lớn có hai quai cao, chân chắc đặt giữa sân.
鼓|gǔ|Cổ|trống|Chiếc trống bên trái, tay cầm dùi bên phải gõ báo giờ học.
鼠|shǔ|Thử|chuột|Chuột rúc đầu vào góc bếp, đuôi dài kéo phía dưới khi đêm xuống.
鼻|bí|Tỵ|mũi|Phần 自 ở trên gợi chiếc mũi, phía dưới là đường thở trong tưởng tượng.
齊|qí|Tề|đều; cùng nhau|Xếp mọi người thành hàng ngay ngắn dưới mái sân trường.
齒|chǐ|Xỉ|răng|Hai hàng răng nhỏ nằm trong khung miệng, soi gương để đếm.
龍|lóng|Long|rồng|Rồng ngẩng đầu bên trái, thân nhiều đốt uốn dài sang phải giữa mây.
龜|guī|Quy|rùa|Rùa có đầu nhô trên mai nhiều ô, chân và đuôi thu bên dưới.
龠|yuè|Dược|sáo cổ|Dưới mái hộp là hàng lỗ sáo và các ống dài: thổi nhạc vào buổi tối.
"""

VARIANTS = {4: '乀', 5: '乚 乛', 9: '亻', 12: '丷', 18: '刂', 26: '㔾',
    43: '尣', 47: '川 巜', 58: '彑', 61: '忄 㣺', 64: '扌', 66: '攵',
    71: '旡', 78: '歺', 85: '氵 氺', 86: '灬', 87: '爫', 93: '牜',
    94: '犭', 96: '王 ⺩', 113: '礻', 118: '⺮', 120: '糹', 122: '罒 罓',
    123: '⺶', 125: '耂', 130: '月 ⺼', 140: '艹', 145: '衤', 146: '覀 西',
    162: '辶', 163: '阝 (bên phải)', 167: '釒', 170: '阝 (bên trái)', 184: '飠'}
NOTES = {
    10: '儿 là bộ chân người; đừng nhầm với chữ giản thể 儿 thay cho 兒 (trẻ nhỏ).',
    16: 'Ở đây 几 là bàn nhỏ, đọc jī; chữ 幾 trong phồn thể có nghĩa khác.',
    22: '匚 là khung hộp mở bên phải; 匸 (#23) có nét trên vươn che phần dưới.',
    23: 'Phân biệt 匸 với 匚 (#22) theo hình mẫu phông chữ; hai dạng rất gần nhau.',
    30: '口 là miệng; 囗 (#31) là khung bao bên ngoài, thường chứa thành phần khác.',
    31: 'Ví dụ 國 dùng khung 囗 bên ngoài, không phải bộ 口.',
    34: '夂 và 夊 (#35) là hai bộ riêng, hình rất gần nhau; không gộp khi tra cứu.',
    35: 'Giữ riêng với 夂 (#34), dù cả hai đều có liên tưởng bước chân.',
    51: '干 không thay thế mọi nghĩa của chữ phồn thể 乾 hoặc 幹.',
    71: '无 là dạng bộ truyền thống trong danh mục Khang Hy; chữ thông dụng phồn thể là 無.',
    72: '日 là mặt trời/ngày; 曰 (#73) là nói rằng. Tỷ lệ cao/rộng phụ thuộc phông chữ.',
    74: '月 còn có nghĩa tháng. Thành phần trông như 月 cũng có thể là dạng của 肉 (#130).',
    80: '毋 (wú, chớ) khác 母 (mǔ, mẹ); không dùng chung Pinyin.',
    90: '爿 còn có cách đọc pán trong một số ngữ cảnh; đây dùng tên bộ qiáng.',
    96: '王 khi làm dạng bộ ngọc cần phân biệt với chữ 王 (wáng, vua).',
    103: '疋 có nhiều cách đọc: pǐ (tấm vải), shū (chân, nghĩa cổ), yǎ (dạng cổ).',
    120: '糸 còn đọc sī khi mang nghĩa tơ; giữ dạng 糸/糹 cho học phồn thể.',
    130: '月 trong 肚, 腿 thuộc bộ thịt 肉; 月 trong 明 gắn với mặt trăng. Không đoán chỉ theo hình.',
    146: 'Tên bộ 襾 đọc yà; dạng 西 trong bộ này không mặc định đọc yà trong từ thông dụng.',
    162: '辶 có cách thể hiện số chấm khác nhau tùy phông và quy chuẩn chữ.',
    163: '阝 bên phải như trong 都 là 邑 (ấp); 阝 bên trái như trong 院 là 阜 (gò đất).',
    170: '阝 bên trái là 阜, không phải 邑 (#163) bên phải.',
    171: 'Bộ 隶 vẫn có trong danh mục Khang Hy; chữ phồn thể thông dụng tương ứng là 隸.',
    190: 'Bộ 髟 đọc biāo; 彡 (#59) chỉ là một phần hình dạng của bộ này.',
    205: '黽 có nhiều âm theo nghĩa/ngữ cảnh; mǐn được dùng ở đây cho nghĩa ếch/cóc.',
}

GROUPS = {'space': 'Không gian & chuyển động', 'time': 'Thời gian & thiên nhiên',
          'body': 'Con người & cơ thể', 'life': 'Nhà cửa & đồ dùng',
          'nature': 'Động vật & cây cỏ', 'culture': 'Ngôn ngữ & văn hóa'}
GROUP_IDS = {
    'space': {1,2,4,5,6,7,8,11,12,13,14,17,20,22,23,27,31,34,35,37,40,42,46,47,53,54,60,70,77,90,91,102,105,112,116,133,136,138,144,150,156,157,159,162,163,166,168,169,170,183,189},
    'time': {3,15,32,36,71,72,74,84,85,86,95,106,139,155,161,173,174,182,192,201,203},
    'body': {9,10,19,28,29,30,33,38,39,41,43,44,49,55,61,64,76,78,80,81,82,83,87,88,92,104,107,109,125,126,128,130,131,132,134,135,143,147,151,154,158,160,181,185,188,194,206,209,210,211},
    'nature': {45,52,59,65,73,75,89,93,94,97,99,100,115,117,118,119,120,123,124,137,140,141,142,152,153,165,172,186,187,195,196,197,198,199,200,202,204,208,212,213},
    'culture': {24,25,26,48,56,62,63,66,67,79,103,110,111,113,127,148,149,164,175,180,191,207,214},
}

def get_radicals():
    rows = []
    bounds = [(6,1),(29,2),(60,3),(94,4),(117,5),(146,6),(166,7),(175,8),
              (186,9),(194,10),(200,11),(204,12),(208,13),(210,14),(211,15),(213,16),(214,17)]
    for number, line in enumerate(RAW.strip().splitlines(), 1):
        char, pinyin, name, meaning, mnemonic = line.split('|')
        group = next((key for key, ids in GROUP_IDS.items() if number in ids), 'life')
        rows.append(dict(id=number, char=char, pinyin=pinyin, name=name, meaning=meaning,
                         mnemonic=mnemonic, group=group, strokes=next(n for end,n in bounds if number<=end),
                         variants=VARIANTS.get(number,''), note=NOTES.get(number,'')))
    if len(rows) != 214:
        raise ValueError('Phải đủ 214 bộ thủ')
    for row in rows:
        # Unicode chuẩn hóa bộ #174 thành 靑; dùng 青 là dạng hiện hành tại Đài Loan.
        expected = '青' if row['id'] == 174 else unicodedata.normalize('NFKC', chr(0x2F00 + row['id'] - 1))
        if row['char'] != expected:
            raise ValueError(f"Sai thứ tự bộ {row['id']}: {row['char']} != {expected}")
    return rows
