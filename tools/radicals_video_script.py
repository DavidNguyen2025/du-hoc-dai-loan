"""Kịch bản video giới thiệu bộ thủ (tập 1: 10 bộ nền tảng).

Lời dẫn tiếng Việt viết để đọc thành tiếng: câu ngắn, mỗi câu một ý.
Phần nguồn gốc chỉ nêu điều phổ biến trong sách chữ Hán (chữ cổ là hình vẽ sự vật);
cần giáo viên Hoa ngữ duyệt trước khi đăng công khai.
Mẹo nhớ lấy từ dữ liệu học liệu (tools/radicals.py) để video khớp với website.
"""

TITLE = '10 bộ thủ đầu tiên nên học'
SUBTITLE = 'Chữ Hán bắt đầu từ những hình vẽ'

INTRO = [
    'Hơn ba nghìn năm trước, người Trung Hoa khắc chữ lên mai rùa và xương thú.',
    'Họ viết bằng cách vẽ: núi là ba đỉnh nhọn, nước là dòng chảy, mặt trời là một vòng tròn.',
    'Những hình vẽ ấy trở thành bộ thủ, viên gạch xây nên chữ Hán.',
]

# Hai cảnh sau phần mở đầu: lý do học bộ thủ trước, rồi phương pháp nhớ lâu.
# Mỗi ý: say = lời đọc (không chứa chữ Hán, vì giọng Việt bỏ chữ Hán), title/glyph/note = chữ trên thẻ.
WHY = dict(
    heading='Vì sao học bộ thủ trước?',
    lead='Vì sao người mới học tiếng Trung nên học bộ thủ trước khi học chữ?',
    points=[
        dict(title='Bộ thủ gợi nghĩa', glyph='氵 + 可 → 河', note='nước + phần gợi âm → sông',
             say='Thứ nhất, phần lớn chữ Hán là chữ hình thanh: một phần gợi nghĩa, một phần gợi âm. '
                 'Phần gợi nghĩa thường chính là bộ thủ. Thấy ba chấm thủy, bạn đoán ngay chữ ấy liên quan đến nước.'),
        dict(title='Học ít, hiểu nhiều', glyph='河 海 洗 湖', note='cùng bộ Thủy, đều về nước',
             say='Thứ hai, chỉ có hai trăm mười bốn bộ thủ, nhưng chúng lặp lại trong hàng nghìn chữ. '
                 'Học một bộ, bạn nhận ra cả chục chữ.'),
        dict(title='Tra được từ điển', glyph='部首', note='từ điển xếp chữ theo bộ thủ',
             say='Thứ ba, từ điển chữ Hán xếp chữ theo bộ thủ. '
                 'Biết bộ thủ, bạn tra được cả những chữ chưa biết cách đọc.'),
    ])

METHOD = dict(
    heading='Cách nhớ lâu: 4 bước',
    lead='Để nhớ lâu, mỗi bộ thủ trong video này đi qua bốn bước.',
    points=[
        dict(title='Nhìn hình', glyph='⛰ → 山', note='mỗi bộ là một hình vẽ',
             say='Một: nhìn hình. Nhớ hình vẽ gốc thì chữ tự hiện ra trong đầu.'),
        dict(title='Nghe, đọc to', glyph='shān', note='nghe 2 lần, đọc theo',
             say='Hai: nghe và đọc to theo. Mắt nhìn, tai nghe, miệng đọc, nhớ chắc hơn chỉ nhìn.'),
        dict(title='Gắn vào từ', glyph='河 → 河流', note='chữ thật, từ hay dùng',
             say='Ba: gắn bộ thủ vào chữ và từ hay dùng hằng ngày, để bộ thủ có chỗ bám trong trí nhớ.'),
        dict(title='Ôn giãn cách', glyph='1 · 3 · 7', note='ôn sau 1, 3, 7 ngày',
             say='Bốn: ôn lại sau một ngày, ba ngày, rồi một tuần. Mỗi lần ôn đúng lúc sắp quên, trí nhớ giữ được lâu hơn.'),
    ])

# Câu giới thiệu tập, đọc trên màn hình tên tập.
INTRO_TITLE = 'Hôm nay, mười bộ thủ đầu tiên nên học. Đi từ thiên nhiên, đến con người.'

# Chương nhỏ để người xem biết đang ở đâu.
CHAPTERS = {72: 'Thiên nhiên', 9: 'Con người'}

# history: lời dẫn trong lúc hình biến thành chữ.
# examples: (chữ phồn thể, pinyin, Hán Việt, nghĩa) — chữ đều thuộc bộ đó theo Khang Hy.
# caution: lưu ý dễ nhầm (tùy chọn).
RADICALS = [
    dict(id=72,
         history='Chữ cổ vẽ mặt trời là một vòng tròn, có chấm ở giữa. Khi viết bằng bút lông, vòng tròn thành khung vuông, chấm thành nét ngang.',
         examples=[('明', 'míng', 'minh', 'sáng'), ('早', 'zǎo', 'tảo', 'sớm'), ('時', 'shí', 'thời', 'giờ, thời gian')],
         caution='Đừng nhầm với bộ Viết 曰, nghĩa là nói, dáng thấp và rộng hơn.'),
    dict(id=74,
         history='Chữ cổ vẽ vầng trăng khuyết. Trăng tròn rồi khuyết theo chu kỳ, nên 月 còn có nghĩa là tháng.',
         examples=[('期', 'qī', 'kỳ', 'kỳ, thời hạn'), ('朗', 'lǎng', 'lãng', 'sáng sủa'), ('望', 'wàng', 'vọng', 'trông ngóng')],
         caution='月 bên trái các chữ chỉ cơ thể như 肚 bụng, 腿 chân, thường là dạng của bộ Nhục 肉, nghĩa là thịt.'),
    dict(id=46,
         history='Chữ cổ vẽ ba ngọn núi nhô lên liền nhau. Hơn ba nghìn năm sau, chữ hôm nay vẫn giữ nguyên dáng ấy.',
         examples=[('島', 'dǎo', 'đảo', 'hòn đảo'), ('峰', 'fēng', 'phong', 'đỉnh núi'), ('岸', 'àn', 'ngạn', 'bờ')]),
    dict(id=85,
         history='Chữ cổ vẽ dòng nước chảy ở giữa, các giọt nước bắn hai bên. Khi đứng bên trái chữ khác, nó thu gọn thành ba chấm thủy.',
         examples=[('河', 'hé', 'hà', 'sông'), ('海', 'hǎi', 'hải', 'biển'), ('洗', 'xǐ', 'tẩy', 'rửa')]),
    dict(id=86,
         history='Chữ cổ vẽ ngọn lửa bốc lên nhiều đầu. Khi nằm dưới đáy chữ, lửa thành bốn chấm hỏa.',
         examples=[('炒', 'chǎo', 'sao', 'xào'), ('熱', 'rè', 'nhiệt', 'nóng'), ('燈', 'dēng', 'đăng', 'đèn')]),
    dict(id=75,
         history='Chữ cổ vẽ một cái cây: cành vươn lên trên, rễ tỏa xuống dưới, thân ở giữa.',
         examples=[('林', 'lín', 'lâm', 'rừng'), ('森', 'sēn', 'sâm', 'rừng rậm'), ('樹', 'shù', 'thụ', 'cây')]),
    dict(id=9,
         history='Chữ cổ vẽ một người nhìn nghiêng, hơi cúi, tay buông xuống. Đứng bên trái chữ khác, nó thành nhân đứng.',
         examples=[('你', 'nǐ', 'nễ', 'bạn'), ('他', 'tā', 'tha', 'anh ấy'), ('休', 'xiū', 'hưu', 'nghỉ ngơi')],
         caution='Chữ 休: một người tựa vào gốc cây, nghĩa là nghỉ ngơi.'),
    dict(id=30,
         history='Chữ cổ vẽ một cái miệng đang mở. Khi viết bằng bút lông, nét cong được kéo vuông lại.',
         examples=[('吃', 'chī', 'cật', 'ăn'), ('喝', 'hē', 'hát', 'uống'), ('問', 'wèn', 'vấn', 'hỏi')],
         caution='Đừng nhầm với bộ Vi 囗, khung lớn bao quanh chữ, như trong 國 nước.'),
    dict(id=64,
         history='Chữ cổ khắc trên đồ đồng vẽ bàn tay xòe năm ngón. Đứng bên trái chữ khác, tay thành ba nét gọn, gọi là tài gảy.',
         examples=[('打', 'dǎ', 'đả', 'đánh'), ('拿', 'ná', 'nã', 'cầm'), ('找', 'zhǎo', 'trảo', 'tìm')]),
    dict(id=61,
         history='Chữ cổ vẽ hình quả tim. Người xưa cho rằng tim là nơi suy nghĩ và cảm xúc, nên chữ về tình cảm, ý nghĩ thường có bộ Tâm.',
         examples=[('想', 'xiǎng', 'tưởng', 'nghĩ, nhớ'), ('愛', 'ài', 'ái', 'yêu'), ('情', 'qíng', 'tình', 'tình cảm')]),
]

# Từ thông dụng (dùng ở Đài Loan, chữ phồn thể) cho mỗi chữ ví dụ: chữ → (từ, pinyin, nghĩa).
# Giọng Hoa đọc chữ rồi đọc từ; thẻ ví dụ hiện từ dưới chữ.
WORDS = {
    '明': ('明天', 'míngtiān', 'ngày mai'), '早': ('早安', "zǎo'ān", 'chào buổi sáng'), '時': ('時間', 'shíjiān', 'thời gian'),
    '期': ('星期', 'xīngqí', 'tuần'), '朗': ('開朗', 'kāilǎng', 'cởi mở, vui vẻ'), '望': ('希望', 'xīwàng', 'hy vọng'),
    '島': ('島嶼', 'dǎoyǔ', 'hải đảo'), '峰': ('高峰', 'gāofēng', 'đỉnh cao'), '岸': ('海岸', "hǎi'àn", 'bờ biển'),
    '河': ('河流', 'héliú', 'sông ngòi'), '海': ('海邊', 'hǎibiān', 'bờ biển'), '洗': ('洗手', 'xǐshǒu', 'rửa tay'),
    '炒': ('炒飯', 'chǎofàn', 'cơm rang'), '熱': ('熱水', 'rèshuǐ', 'nước nóng'), '燈': ('電燈', 'diàndēng', 'đèn điện'),
    '林': ('樹林', 'shùlín', 'rừng cây'), '森': ('森林', 'sēnlín', 'rừng rậm'), '樹': ('大樹', 'dàshù', 'cây lớn'),
    '你': ('你好', 'nǐhǎo', 'xin chào'), '他': ('他們', 'tāmen', 'họ'), '休': ('休息', 'xiūxí', 'nghỉ ngơi'),
    '吃': ('吃飯', 'chīfàn', 'ăn cơm'), '喝': ('喝茶', 'hēchá', 'uống trà'), '問': ('問題', 'wèntí', 'câu hỏi'),
    '打': ('打電話', 'dǎ diànhuà', 'gọi điện'), '拿': ('拿走', 'názǒu', 'cầm đi'), '找': ('找工作', 'zhǎo gōngzuò', 'tìm việc'),
    '想': ('想念', 'xiǎngniàn', 'nhớ nhung'), '愛': ('愛情', 'àiqíng', 'tình yêu'), '情': ('心情', 'xīnqíng', 'tâm trạng'),
}

OUTRO = [
    'Mười bộ thủ, mười hình vẽ từ ba nghìn năm trước.',
    'Lần sau gặp một chữ lạ, hãy tìm xem bên trong có núi, có nước, có người hay có trái tim.',
    'Học đủ 214 bộ thủ, có hình minh họa và phát âm, tại Du Học Khai Trí.',
]

# ---------------------------------------------------------------------------
# Các tập sau (2–21): mỗi tập một file trong tools/radicals_video_episodes/epNN.py, khai báo EPISODE gồm
#   hook: một câu giới thiệu chủ đề tập
#   radicals: dict(id, history, examples=[(chữ, pinyin, Hán Việt, nghĩa, từ, pinyin từ, nghĩa từ)], caution)
# Tên tập đặt ở đây để phần kết của mỗi tập giới thiệu được tập sau.
EPISODE_TITLES = {
    1: TITLE,
    2: 'Con người và gia đình', 3: 'Khuôn mặt và giác quan', 4: 'Tay chân và cử động',
    5: 'Cơ thể và sức khỏe', 6: 'Đất trời và thời tiết', 7: 'Màu sắc và hương vị',
    8: 'Cây cỏ và mùa màng', 9: 'Vật nuôi, chim và cá', 10: 'Thú rừng và linh vật',
    11: 'Nhà cửa và địa hình', 12: 'Ăn uống và đồ bếp', 13: 'Quần áo và đồ dùng',
    14: 'Công cụ và vũ khí', 15: 'Chữ viết, lời nói và lễ nghi', 16: 'Đi lại và phương hướng',
    17: 'Số đếm và nét cơ bản', 18: 'Khung bao và che phủ', 19: 'Phủ định, so sánh và địa chi',
    20: 'Của cải, công việc và chức quyền', 21: 'Những bộ cuối cùng',
}
NUMBER_WORDS = {8: 'tám', 9: 'chín', 10: 'mười', 11: 'mười một', 12: 'mười hai'}


def episode_numbers():
    return sorted(EPISODE_TITLES)


def get_episode(no):
    """Trả về nội dung một tập ở dạng chung để công cụ dựng dùng."""
    if no not in EPISODE_TITLES:
        raise SystemExit(f'Không có tập {no}. Các tập: {episode_numbers()}')
    nxt = EPISODE_TITLES.get(no + 1)
    if no == 1:
        radicals = [dict(item, examples=[(c, p, hv, m) + WORDS[c] for c, p, hv, m in item['examples']])
                    for item in RADICALS]
        return dict(no=1, title=TITLE, subtitle='Thiên nhiên  →  Con người', chapters=CHAPTERS, radicals=radicals,
                    intro=INTRO, outro=OUTRO, tagline='Gặp chữ lạ? Tìm núi, nước, người, trái tim bên trong.',
                    thumb_title='10 bộ thủ đầu tiên nên học', thumb_id=46, intro_morph=[46, 85, 72])
    import importlib
    ep = importlib.import_module(f'radicals_video_episodes.ep{no:02}').EPISODE
    n = len(ep['radicals'])
    count = NUMBER_WORDS.get(n, str(n))
    title = EPISODE_TITLES[no]
    return dict(
        no=no, title=title, subtitle=ep.get('subtitle', ''), chapters={}, radicals=ep['radicals'],
        intro=[f'Tập {no}: {title.lower()}.', ep['hook'],
               'Mỗi bộ đi qua bốn bước: nhìn hình, nghe và đọc to, gắn vào từ, rồi ôn giãn cách.'],
        outro=[f'Vậy là bạn đã làm quen {count} bộ thủ của tập {no}.',
               'Hãy ôn lại sau một ngày, ba ngày và một tuần.' + (f' Tập sau: {nxt.lower()}.' if nxt else
                                                                  ' Bạn đã học đủ 214 bộ thủ. Chúc mừng bạn!'),
               OUTRO[-1]],
        tagline='Ôn lại sau 1 ngày · 3 ngày · 7 ngày' + (f'   ·   Tập sau: {nxt}' if nxt else ''),
        thumb_title=f'{count.capitalize()} bộ thủ: {title.lower()}', thumb_id=ep.get('thumb_id', ep['radicals'][0]['id']),
        intro_morph=[])
