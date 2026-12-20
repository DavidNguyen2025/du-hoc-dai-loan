"""Hình vector tự vẽ và dữ liệu âm đọc cho 214 bộ; không dùng ảnh bên ngoài.

Hình là ký hiệu minh họa mẹo nhớ, không phải phục dựng chữ cổ.
Chữ mang âm dùng để tổng hợp những bộ cổ không được TTS nhận diện ổn định.
"""
from html import escape
from pathlib import Path
from radicals import get_radicals

# Nét vẽ trong hệ tọa độ 100x100, các thành phần được phối vào từng cảnh.
SHAPES = {
 'line': '<path d="M12 52H88"/>',
 'vertical': '<path d="M50 10V90"/>',
 'dot': '<circle cx="50" cy="50" r="9" fill="#d62839" stroke="none"/>',
 'slash': '<path d="M80 15Q58 55 20 85"/>',
 'bend': '<path d="M20 24H75Q88 28 70 45L30 75Q15 90 78 80"/>',
 'hook': '<path d="M60 12V70Q60 98 35 80"/>',
 'two': '<path d="M20 32H80M12 68H88"/>',
 'lid': '<path d="M18 60Q50 26 82 60ZM44 39V27H56V39" fill="#f2a541"/>',
 'person': '<circle cx="50" cy="19" r="10" fill="#f6cca6"/><path d="M50 30V62M50 38L25 50M50 38L75 50M50 62L30 88M50 62L70 88"/>',
 'legs': '<path d="M38 15V55L21 88H40M62 15V55L80 88H62"/>',
 'arrow': '<path d="M12 50H85M64 30L85 50L64 70" stroke="#d62839"/>',
 'gate': '<path d="M18 90V20H82V90M10 20H90M18 28H82"/><path d="M30 90H70" stroke-dasharray="4 6"/>',
 'cloth': '<path d="M12 30Q50 20 88 30L80 80Q50 68 20 80Z" fill="#d6ece8"/><path d="M30 35L35 66M70 35L65 66"/>',
 'ice': '<path d="M16 24L40 18L47 48L22 54ZM59 54L82 47L90 79L64 85Z" fill="#c6e7f5"/>',
 'table': '<path d="M10 30H90V42H10ZM22 42V90M78 42V90" fill="#dfbb8a"/>',
 'box': '<path d="M18 28V82H82V28M18 55H82" fill="#f5dfb6"/><path d="M18 28L5 15M82 28L95 15"/>',
 'knife': '<path d="M40 14H62V50Q62 72 35 90V50H40Z" fill="#d8e3ec"/><path d="M40 14V37H62" fill="#b78864"/>',
 'arm': '<path d="M15 73L30 22L50 19L58 35L43 45L38 59Q60 38 82 60Q98 89 58 88H15Z" fill="#f6cca6"/>',
 'wrap': '<path d="M14 50L50 20L86 50L50 85Z" fill="#e4b9b8"/><path d="M50 20V85M14 50H86M35 15Q50 0 50 20Q50 0 65 15"/>',
 'spoon': '<ellipse cx="50" cy="29" rx="18" ry="23" fill="#f2a541"/><path d="M50 52V90"/>',
 'cupboard': '<path d="M80 15H18V85H80M18 48H70" fill="#dfbb8a"/><path d="M80 15L95 24V92L80 85Z" fill="#f5dfb6"/>',
 'letter': '<rect x="14" y="26" width="72" height="48" rx="4" fill="#fff5da"/><path d="M14 26L50 55L86 26"/>',
 'cross': '<path d="M50 14V86M14 50H86" stroke="#d62839"/>',
 'crack': '<path d="M16 16H84V84H16Z" fill="#efdcbd"/><path d="M52 17L42 35L59 45L45 61L57 83" stroke="#d62839"/>',
 'stamp': '<path d="M24 66H76V85H24ZM37 66V40Q20 10 50 10Q80 10 63 40V66" fill="#eeb6ae"/>',
 'cliff': '<path d="M10 20H87L57 45L42 90H10" fill="#becbbf"/><path d="M10 45H56M10 65H48"/>',
 'lock': '<rect x="24" y="40" width="52" height="45" rx="7" fill="#f2a541"/><path d="M34 40V25Q50 0 66 25V40M50 58V70"/>',
 'hand': '<path d="M30 60V30Q30 20 37 28V50V15Q37 4 45 14V47V10Q45 0 53 10V47V17Q53 7 61 17V53L73 40Q83 31 85 44L72 72Q62 96 43 87L19 64Q10 52 21 51Z" fill="#f6cca6"/>',
 'mouth': '<path d="M12 42Q50 13 88 42Q50 96 12 42Z" fill="#e9a8a0"/><path d="M15 42H85"/><path d="M29 42H71L62 55H37Z" fill="#fff"/>',
 'wall': '<path d="M14 14H86V86H14ZM25 25V75H75V25Z" fill="#dbb69b"/><path d="M14 38H25M75 61H86M42 14V25M60 75V86"/>',
 'soil': '<path d="M10 48H90V88H10Z" fill="#d5ac7e"/><path d="M10 63H90M10 77H90" stroke-dasharray="5 7"/>',
 'book': '<path d="M50 23Q30 10 10 20V78Q30 68 50 82Q70 68 90 78V20Q70 10 50 23V82" fill="#fff3d8"/><path d="M20 36L39 38M20 50L39 52M61 38L80 36M61 52L80 50"/>',
 'foot': '<path d="M36 16Q35 3 48 7Q62 10 57 28L49 53Q60 71 53 87Q40 99 28 83Q23 68 31 50Z" fill="#f6cca6"/>',
 'moon': '<path d="M65 10A40 40 0 1 0 86 72A34 34 0 0 1 65 10Z" fill="#f2ca69" stroke="#af8744"/>',
 'woman': '<circle cx="50" cy="17" r="10" fill="#f6cca6"/><path d="M37 12Q48 -4 63 12L68 31H32Z" fill="#695947"/><path d="M50 29L26 70H74ZM38 70V90M62 70V90M40 42L17 54M60 42L83 54" fill="#e8b8a7"/>',
 'child': '<circle cx="50" cy="28" r="14" fill="#f6cca6"/><path d="M50 43V68M50 50L20 36M50 50L80 36M50 68L35 87M50 68L65 87"/>',
 'roof': '<path d="M8 46L50 12L92 46M18 48H82M27 47V90H73V47" fill="#f1d8ac"/><path d="M43 90V67H57V90"/>',
 'ruler': '<path d="M10 35H90V65H10Z" fill="#f2ca69"/><path d="M22 35V48M34 35V55M46 35V48M58 35V55M70 35V48M82 35V55"/>',
 'small': '<circle cx="50" cy="55" r="6" fill="#d62839"/><path d="M20 37L35 48M80 37L65 48" stroke="#d62839"/>',
 'cane': '<path d="M62 90V26Q62 3 42 10Q28 14 38 26"/>',
 'bed': '<path d="M14 25V90M14 58H88V90M14 75H88"/><path d="M18 37H39V57H18ZM39 32H85V57H39Z" fill="#d6ece8"/>',
 'sprout': '<path d="M50 88V42"/><path d="M50 55Q5 60 18 25Q50 23 50 55ZM50 42Q92 43 83 10Q50 12 50 42Z" fill="#8fc3a8"/>',
 'mountain': '<path d="M4 88L28 33L44 61L63 12L96 88Z" fill="#8cb6ad"/><path d="M50 41L63 12L76 40L64 34Z" fill="#fff9ed"/>',
 'river': '<path d="M25 5Q65 20 35 43Q5 63 40 95H77Q40 68 64 48Q90 23 62 5" fill="#a8d7e7" stroke="#5696a7"/>',
 'beam': '<path d="M12 15H88V28H12ZM45 28H55V75H45ZM12 75H88V88H12Z" fill="#c6a784"/>',
 'mirror': '<ellipse cx="50" cy="41" rx="30" ry="36" fill="#cce5ec"/><path d="M50 77V91M30 91H70M32 32L50 15M33 49L65 19"/>',
 'shield': '<path d="M15 17L50 7L85 17V52Q85 73 50 93Q15 73 15 52Z" fill="#c1d6d9"/><path d="M50 10V85M20 40H80"/>',
 'thread': '<path d="M27 20Q70 0 73 26Q73 54 27 47Q4 39 18 28M27 47Q75 33 75 62Q75 87 31 79Q8 72 22 60M73 75Q96 70 88 95" stroke="#be7979"/>',
 'shelter': '<path d="M8 40L70 15H93M16 39V90M85 18V90"/><path d="M12 90H94"/>',
 'bow': '<path d="M30 10Q96 50 30 90Z" fill="#e7cba3"/><path d="M12 50H92M79 38L92 50L79 62"/>',
 'pig': '<ellipse cx="53" cy="50" rx="31" ry="23" fill="#ecb9ae"/><circle cx="26" cy="45" r="17" fill="#ecb9ae"/><path d="M16 30L16 13L32 29M40 70V88M70 70V88M83 47Q105 30 87 25"/><ellipse cx="20" cy="49" rx="11" ry="8" fill="#df9a95"/><path d="M17 47V51M24 47V51"/>',
 'feather': '<path d="M20 90Q35 0 83 10Q90 60 20 90Z" fill="#cce0df"/><path d="M20 90L75 20M39 66L38 40M49 52L72 49"/>',
 'heart': '<path d="M50 88L12 48Q-5 9 30 12Q45 13 50 28Q57 5 78 13Q110 29 85 56Z" fill="#e7a5a0" stroke="#bc6765"/>',
 'halberd': '<path d="M34 92L65 8M52 44L90 27L83 50Z" fill="#c5d5dd"/>',
 'door': '<path d="M20 90V10H80V90M28 90V18H72V90" fill="#d9b68d"/><circle cx="60" cy="55" r="3"/>',
 'branch': '<path d="M18 90L68 10M43 50L20 25M54 34L83 38"/><path d="M24 31Q2 15 15 7Q36 11 24 31ZM65 20Q85 -1 90 13Q85 28 65 20" fill="#9ec6a7"/>',
 'pattern': '<path d="M15 15H85V85H15Z" fill="#f5e3bd"/><path d="M23 30L39 47L23 65M43 25L61 45L43 65M63 30L79 47L63 65" stroke="#b77668"/>',
 'ladle': '<path d="M65 5V55M65 55Q90 62 68 82Q40 97 21 73Q11 56 65 55Z" fill="#d9b687"/>',
 'axe': '<path d="M39 90L60 7M53 15Q75 0 91 18L86 46Q62 41 48 34Z" fill="#bdcbd2"/>',
 'compass': '<circle cx="50" cy="50" r="37" fill="#fff7e4"/><path d="M50 15L64 65L50 57L36 65Z" fill="#d68074"/><path d="M50 8V18M92 50H82M50 92V82M8 50H18"/>',
 'empty': '<path d="M15 25H85V85H15Z" fill="#fff7e4"/><path d="M25 74L75 36" stroke-dasharray="5 7"/>',
 'sun': '<circle cx="50" cy="50" r="23" fill="#f2ca69" stroke="#b68b43"/><path d="M50 7V17M50 83V93M7 50H17M83 50H93M18 18L25 25M75 75L82 82M18 82L25 75M75 25L82 18" stroke="#b68b43"/>',
 'speech': '<path d="M12 16H88V66H45L26 86V66H12Z" fill="#fff9ec"/><path d="M25 33H75M25 49H62"/>',
 'tree': '<path d="M46 90V58H54V90" fill="#b99066"/><path d="M50 10Q76 5 77 30Q106 49 78 65Q61 80 50 66Q27 82 16 61Q-4 39 25 28Q21 7 50 10Z" fill="#8fc3a8"/>',
 'bone': '<path d="M25 14Q10 0 6 18Q3 30 17 34L65 81Q66 99 81 93Q98 85 85 72Q102 59 88 51Q76 47 71 61L35 25Q48 5 34 4Q26 4 25 14Z" fill="#f5ead6"/>',
 'club': '<path d="M24 90L70 15Q82 -5 92 10Q101 22 83 31L34 95Z" fill="#c49a70"/>',
 'ban': '<circle cx="50" cy="50" r="35" stroke="#d07970"/><path d="M25 25L75 75" stroke="#d07970"/>',
 'fur': '<path d="M15 17L28 25L40 12L53 25L67 14L78 29L89 25L79 86H19Z" fill="#cab28b"/><path d="M30 42L27 61M48 35L44 70M66 41L62 66"/>',
 'family': '<path d="M50 18V40M20 55V40H80V55M50 40V55"/><circle cx="50" cy="13" r="9" fill="#d6b590"/><circle cx="20" cy="68" r="13" fill="#d6b590"/><circle cx="50" cy="68" r="13" fill="#d6b590"/><circle cx="80" cy="68" r="13" fill="#d6b590"/>',
 'steam': '<path d="M25 90Q5 70 25 52Q45 32 25 10M50 90Q30 70 50 52Q70 32 50 10M75 90Q55 70 75 52Q95 32 75 10" stroke="#6a9eaa"/>',
 'water': '<path d="M50 6Q15 49 15 65A35 29 0 0 0 85 65Q85 49 50 6Z" fill="#a3d2e2" stroke="#5696a7"/><path d="M29 65Q27 78 43 81"/>',
 'fire': '<path d="M49 7Q65 24 59 40Q77 30 81 53Q101 89 54 93Q1 94 17 55Q32 35 35 24Q52 41 49 7Z" fill="#e9a25e" stroke="#b67d47"/><path d="M50 51Q78 86 52 88Q30 87 50 51Z" fill="#f7d881"/>',
 'claw': '<path d="M15 25L30 45L25 75L35 82M50 15V45L46 85L56 91M82 25L70 45L75 75L65 82"/>',
 'sticks': '<path d="M20 17L80 43M80 17L20 43M20 57L80 83M80 57L20 83"/>',
 'wood': '<path d="M20 10H80V90H20Z" fill="#dfbb8a"/><path d="M35 16Q51 40 35 65L40 83M64 16Q47 38 64 60L60 84"/>',
 'tooth': '<path d="M18 17Q27 1 50 13Q76 0 84 21Q88 38 71 52L64 85Q56 104 50 64Q41 103 34 85L27 53Q10 36 18 17Z" fill="#fff9ee"/>',
 'cow': '<path d="M24 29L8 10M76 29L92 10"/><path d="M20 20L32 31H68L80 20L76 71Q50 97 24 71Z" fill="#e3d4be"/><ellipse cx="50" cy="67" rx="23" ry="14" fill="#d5ac98"/><path d="M35 45H37M63 45H65M40 65V69M60 65V69"/>',
 'dog': '<path d="M31 43L20 12L49 29Q68 14 76 37L87 45L76 57V85H63V63H41L30 85H19L28 53Q5 67 8 43" fill="#d3ae7c"/><circle cx="64" cy="34" r="3"/>',
 'jade': '<path d="M50 7L88 32L71 82H29L12 32Z" fill="#a1ccb0"/><path d="M12 32H88M30 32L50 7L70 32L50 82Z"/>',
 'melon': '<ellipse cx="50" cy="51" rx="39" ry="32" fill="#9ec4a0"/><path d="M43 20Q22 52 43 82M59 20Q78 52 59 82M50 18Q47 1 65 5"/>',
 'tile': '<path d="M12 36Q50 2 88 36L78 86Q48 58 20 86Z" fill="#c3957c"/><path d="M25 37Q50 19 75 37M24 53Q50 35 80 55"/>',
 'candy': '<circle cx="50" cy="50" r="22" fill="#efbd8a"/><path d="M28 40L9 22L13 70L28 60M72 40L91 22L87 70L72 60" fill="#ead0c1"/>',
 'tools': '<path d="M10 40H90V86H10ZM32 40V22H68V40M10 57H90M43 57V67H57V57" fill="#c4d7d5"/>',
 'field': '<path d="M12 17H88V85H12ZM12 51H88M50 17V85" fill="#aecb92"/>',
 'clothroll': '<path d="M25 25H75V80H25Z" fill="#d0dedc"/><ellipse cx="50" cy="25" rx="25" ry="15" fill="#fff4df"/><ellipse cx="50" cy="25" rx="10" ry="5"/>',
 'dish': '<ellipse cx="50" cy="62" rx="42" ry="19" fill="#d9e7e9"/><ellipse cx="50" cy="59" rx="28" ry="11"/>',
 'eye': '<path d="M5 50Q50 2 95 50Q50 98 5 50Z" fill="#fffaf1"/><circle cx="50" cy="50" r="18" fill="#91b7ad"/><circle cx="50" cy="50" r="6" fill="#294f5a"/>',
 'spear': '<path d="M50 93V30M50 5L65 30H35Z" fill="#c4d6dc"/>',
 'stone': '<path d="M8 63L25 31L63 17L87 35L94 77L65 87L21 81Z" fill="#c3c9c0"/><path d="M25 31L48 54L87 35M48 54L65 87"/>',
 'altar': '<path d="M10 45H90V58H10ZM24 58V90M76 58V90" fill="#d0ae87"/><path d="M30 44V25M70 44V25"/><path d="M26 20L30 8L34 20ZM66 20L70 8L74 20Z" fill="#e5b45f"/>',
 'paw': '<ellipse cx="50" cy="65" rx="26" ry="20" fill="#c7b08e"/><ellipse cx="20" cy="35" rx="9" ry="13" fill="#c7b08e"/><ellipse cx="42" cy="22" rx="9" ry="13" fill="#c7b08e"/><ellipse cx="66" cy="25" rx="9" ry="13" fill="#c7b08e"/><ellipse cx="84" cy="43" rx="9" ry="13" fill="#c7b08e"/>',
 'wheat': '<path d="M50 93V15M50 70L28 57M50 58L70 43M50 44L32 31M50 30L65 16"/><path d="M50 69Q17 75 21 49Q42 47 50 69M50 55Q80 61 78 35Q58 34 50 55M50 42Q20 48 25 21Q46 22 50 42M50 28Q75 28 68 6Q49 9 50 28" fill="#e6c471"/>',
 'cave': '<path d="M5 88Q10 5 50 12Q95 2 97 88Z" fill="#b8c1b2"/><path d="M28 88Q29 40 53 40Q76 40 79 88Z" fill="#526b68"/>',
 'bamboo': '<path d="M36 92V10M64 92V10M28 30H43M57 48H71M28 70H43M57 80H71" stroke="#6d9a75"/><path d="M36 42Q6 30 10 16Q34 20 36 42M64 59Q96 45 92 29Q68 34 64 59" fill="#a8cca0"/>',
 'grain': '<ellipse cx="35" cy="33" rx="8" ry="16" transform="rotate(-30 35 33)" fill="#f4e3b1"/><ellipse cx="66" cy="27" rx="8" ry="16" transform="rotate(25 66 27)" fill="#f4e3b1"/><ellipse cx="26" cy="69" rx="8" ry="16" transform="rotate(35 26 69)" fill="#f4e3b1"/><ellipse cx="61" cy="67" rx="8" ry="16" transform="rotate(-25 61 67)" fill="#f4e3b1"/>',
 'jar': '<path d="M36 10H64V27Q90 40 81 75Q79 94 50 94Q21 94 19 75Q10 40 36 27Z" fill="#d7ae85"/><path d="M35 10H65M31 43H69"/>',
 'net': '<path d="M10 10H90V90H10ZM10 10L90 90M30 10L90 70M50 10L90 50M70 10L90 30M10 30L70 90M10 50L50 90M10 70L30 90M90 10L10 90M70 10L10 70M50 10L10 50M30 10L10 30M90 30L30 90M90 50L50 90M90 70L70 90"/>',
 'sheep': '<path d="M20 32Q0 8 20 10Q34 10 32 28M80 32Q100 8 80 10Q66 10 68 28"/><path d="M27 27Q50 10 73 27L80 60Q70 94 50 88Q30 94 20 60Z" fill="#f5ead6"/><path d="M36 49H38M62 49H64M47 68H53L50 74Z"/>',
 'wing': '<path d="M12 85Q8 10 87 7L63 33L78 28L51 56L64 51L36 77Z" fill="#f0dfc0"/><path d="M12 85L63 33"/>',
 'beard': '<path d="M20 22Q50 40 80 22L75 60L50 92L25 60Z" fill="#d9d7c7"/><path d="M35 42L41 68M50 40V80M65 42L59 68"/>',
 'plow': '<path d="M14 19L57 74H90M57 74L40 91M41 54L77 37"/><path d="M10 17L25 9M75 34L88 44"/>',
 'ear': '<path d="M28 28Q35 -1 66 12Q94 26 72 52L57 65Q56 90 36 85Q20 81 30 65M40 33Q49 18 63 31Q73 45 51 48L45 60"/>',
 'brush': '<path d="M30 75L64 8L77 15L43 82Z" fill="#c9a46f"/><path d="M30 75Q7 77 10 96Q42 102 43 82Z" fill="#5e6660"/>',
 'meat': '<path d="M20 15Q66 -3 87 38Q92 86 50 90Q4 84 13 49Z" fill="#d99a8c"/><path d="M27 27Q62 11 73 41Q79 72 50 75Q21 72 25 48Z" fill="#efd8b5"/><path d="M35 38Q60 22 65 50Q65 67 42 62Z" fill="#d99a8c"/>',
 'hat': '<path d="M8 61L50 23L92 61L50 80ZM30 73V88H70V73" fill="#587f83"/>',
 'nose': '<path d="M44 13Q49 36 28 64Q15 83 36 84M44 13Q74 65 73 73Q69 90 50 83M31 73Q39 64 46 76M53 77Q61 66 69 74"/>',
 'target': '<circle cx="50" cy="50" r="39" fill="#fff7e8"/><circle cx="50" cy="50" r="25" stroke="#cf897d"/><circle cx="50" cy="50" r="9" fill="#cf897d"/>',
 'mortar': '<path d="M14 42H86Q85 86 50 88Q15 86 14 42Z" fill="#b8bfb4"/><path d="M20 42L80 42M49 42L69 9L80 14L60 44"/>',
 'tongue': '<path d="M10 38Q50 9 90 38L77 67H23Z" fill="#7e5954"/><path d="M30 45H70V72Q50 100 30 72Z" fill="#e7a5a0"/><path d="M50 49V72"/>',
 'boat': '<path d="M8 62H92L77 87H26ZM48 62V10L83 53H48M48 15L18 53H48" fill="#d8bb8d"/>',
 'palette': '<path d="M48 12Q95 9 93 49Q94 86 54 89Q30 90 41 69Q45 58 30 64Q-4 74 10 40Q19 17 48 12Z" fill="#e8d2ae"/><circle cx="32" cy="33" r="7" fill="#d08071"/><circle cx="58" cy="28" r="7" fill="#719c9e"/><circle cx="76" cy="47" r="7" fill="#e6bc62"/><circle cx="66" cy="70" r="7" fill="#8fb989"/>',
 'grass': '<path d="M50 90Q42 47 28 30L35 85Q14 60 10 67L28 90M50 90Q58 47 72 30L65 85Q86 60 90 67L72 90" fill="#96bc8a"/>',
 'tiger': '<path d="M17 35L13 10L36 24M83 35L87 10L64 24" fill="#e5b768"/><path d="M17 33Q50 4 83 33L86 66Q50 104 14 66Z" fill="#e5b768"/><path d="M50 18V40M36 25L42 40M64 25L58 40M20 45L35 53M80 45L65 53M20 63L33 65M80 63L67 65M44 65H56L50 72Z"/>',
 'bug': '<ellipse cx="50" cy="57" rx="22" ry="30" fill="#a9c297"/><path d="M50 29V87M32 40L12 25M28 57H8M32 75L12 87M68 40L88 25M72 57H92M68 75L88 87M40 29L34 10M60 29L66 10"/>',
 'road': '<path d="M28 95L43 5H57L87 95" fill="#becfc9"/><path d="M54 20L56 35M58 48L62 65M64 78L68 93" stroke="#fff8e5"/>',
 'shirt': '<path d="M30 12L10 28L2 48L23 58L30 43V90H70V43L77 58L98 48L90 28L70 12Q50 30 30 12Z" fill="#b7d5d3"/>',
 'horn': '<path d="M20 86Q77 81 80 9Q63 46 26 51Z" fill="#d5bd92"/><path d="M28 53L44 71M43 47L57 61M55 38L67 48"/>',
 'beans': '<ellipse cx="34" cy="40" rx="15" ry="23" transform="rotate(-25 34 40)" fill="#cab487"/><ellipse cx="68" cy="63" rx="15" ry="23" transform="rotate(30 68 63)" fill="#cab487"/><path d="M33 30Q24 40 37 51M70 51Q60 60 67 73"/>',
 'shell': '<path d="M50 84Q4 67 10 33Q20 0 50 22Q83 0 90 33Q99 67 50 84Z" fill="#eac7a2"/><path d="M50 80L24 27M50 80V23M50 80L76 27M50 80L10 46M50 80L90 46"/>',
 'cart': '<path d="M14 23H90L77 66H29ZM29 66L19 9H5M29 78H76" fill="#d0dbd8"/><circle cx="34" cy="86" r="7"/><circle cx="72" cy="86" r="7"/>',
 'pepper': '<path d="M66 21Q93 41 66 62Q35 85 9 83Q52 65 46 38Q42 19 66 21Z" fill="#d7846d"/><path d="M65 22Q59 1 82 9" stroke="#789b79"/>',
 'wine': '<path d="M40 10H60V35Q85 42 80 87H20Q15 42 40 35Z" fill="#b4cac1"/><path d="M23 62H77V85H23Z" fill="#c69a87"/>',
 'gold': '<path d="M23 30H76L90 70H8ZM28 38L16 62H80L70 38Z" fill="#edca70"/>',
 'coat': '<path d="M35 12H65L85 35L74 58L66 45L76 92H24L34 45L26 58L15 35ZM50 14V90M36 15L50 37L64 15" fill="#c4d7c9"/>',
 'hill': '<path d="M4 91Q30 3 69 27Q86 42 96 91Z" fill="#b0c69a"/><path d="M32 91L38 75H50L55 60H65L70 47H79"/>',
 'bird': '<path d="M12 62Q24 38 49 45Q59 10 77 26L93 34L78 41Q80 77 44 82L15 88L25 69Z" fill="#b4d0c7"/><path d="M39 52Q69 39 61 67Q47 77 39 52M43 82V95M58 82V95"/><circle cx="75" cy="30" r="2"/>',
 'rain': '<path d="M15 43Q0 19 26 23Q38 0 58 19Q89 8 90 39Q98 54 74 56H25Q10 57 15 43Z" fill="#c6dce1"/><path d="M26 67L20 81M51 68L45 82M76 67L70 81" stroke="#6f9da9"/>',
 'face': '<ellipse cx="50" cy="49" rx="33" ry="40" fill="#f1c9a6"/><path d="M32 40H37M63 40H68M48 45L43 59H54M35 71Q50 80 65 71"/>',
 'leather': '<path d="M12 21L26 8L48 20L71 9L89 23L78 47L88 80L68 92L50 81L29 91L11 77L24 48Z" fill="#c7a17f"/>',
 'belt': '<path d="M8 37H92V63H8Z" fill="#bb936a"/><path d="M25 30H54V70H25ZM32 50H65" fill="#daca9b"/>',
 'sound': '<path d="M15 38H32L54 15V85L32 62H15Z" fill="#c0d5ce"/><path d="M65 33Q83 50 65 67M77 18Q108 50 77 82" stroke="#739e9e"/>',
 'wind': '<path d="M8 30H65Q90 30 85 15Q80 2 65 13M6 49H78Q103 49 91 71Q83 83 71 69M10 67H44Q65 67 58 88Q51 98 40 87" stroke="#76a4a6"/>',
 'food': '<path d="M9 48H91Q82 92 50 92Q18 92 9 48Z" fill="#b3cccf"/><path d="M12 48Q11 28 33 30Q44 13 60 28Q84 23 88 48" fill="#f0dfb6"/><path d="M62 6L48 43M76 10L58 44"/>',
 'horse': '<path d="M20 85L30 50L24 25L43 8L58 15L58 39L85 53L76 75H39L31 89M43 8L36 35M45 75V93M72 75V93M84 54Q105 44 95 81" fill="#c4a485"/><circle cx="43" cy="22" r="2"/>',
 'tower': '<path d="M30 90V30H70V90M20 30L50 8L80 30M18 90H82" fill="#e1c7a0"/><path d="M43 90V70H57V90M42 45H58M42 57H58"/>',
 'hair': '<path d="M25 85Q3 10 50 7Q98 6 77 85L62 68V32Q50 19 39 32V69Z" fill="#8e7764"/><path d="M28 29Q15 55 31 74M75 27Q88 53 72 78"/>',
 'pot': '<path d="M21 26H79V59Q80 80 50 80Q20 80 21 59ZM21 32Q0 21 5 48Q8 59 21 54M79 32Q100 21 95 48Q92 59 79 54M32 77L26 94M68 77L74 94M50 80V96" fill="#b7c3b6"/>',
 'ghost': '<path d="M17 89V41Q18 3 50 10Q83 3 84 41V89L67 77L50 91L34 77Z" fill="#f1e9d6"/><ellipse cx="37" cy="43" rx="5" ry="8"/><ellipse cx="64" cy="43" rx="5" ry="8"/><circle cx="50" cy="67" r="7"/>',
 'fish': '<path d="M18 50Q49 2 83 45L97 26V76L83 58Q49 98 18 50Z" fill="#a4c8ca"/><path d="M49 24L57 45L49 75"/><circle cx="33" cy="44" r="3"/>',
 'salt': '<path d="M20 30H80V87H20ZM20 18H80V30H20Z" fill="#d7e8e6"/><path d="M27 65L39 52L47 66L59 53L73 68V82H27Z" fill="#fff9ea"/><path d="M36 23H40M47 23H51M58 23H62"/>',
 'deer': '<path d="M33 36L22 15M22 15L9 12M22 15L26 3M67 36L78 15M78 15L91 12M78 15L74 3M25 36Q50 21 75 36L65 74L50 89L35 74Z" fill="#d4b28c"/><path d="M36 52H39M61 52H64M45 75H55"/>',
 'needle': '<path d="M20 88L75 13Q90 -1 90 12Q92 20 80 31ZM78 16L84 12"/><path d="M89 16Q121 57 67 55Q34 56 51 89" stroke="#bf827b"/>',
 'frog': '<ellipse cx="50" cy="57" rx="27" ry="25" fill="#a8c190"/><circle cx="32" cy="28" r="12" fill="#a8c190"/><circle cx="68" cy="28" r="12" fill="#a8c190"/><path d="M32 27V30M68 27V30M34 62Q50 73 66 62M27 65L6 83H28M73 65L94 83H72"/>',
 'drum': '<ellipse cx="50" cy="27" rx="34" ry="15" fill="#f1d3a7"/><path d="M16 27V72Q50 98 84 72V27M19 45L34 72L50 46L67 73L81 44" fill="#c9917d"/><path d="M8 11L34 27M92 7L65 26"/>',
 'mouse': '<ellipse cx="53" cy="61" rx="30" ry="22" fill="#bbb5a7"/><circle cx="28" cy="52" r="18" fill="#bbb5a7"/><circle cx="24" cy="32" r="12" fill="#e5c4b5"/><path d="M83 60Q112 40 92 20M13 54H2M17 66L4 75"/><circle cx="24" cy="52" r="2"/>',
 'teeth': '<path d="M10 30H90V72H10ZM10 51H90M28 30V72M50 30V72M72 30V72" fill="#fff7e6"/>',
 'dragon': '<path d="M15 33L25 12L36 25L55 14L50 39Q91 28 86 60Q82 94 52 82Q28 73 55 60Q80 49 92 78" fill="#b1c59d"/><path d="M25 14L20 3M46 19L54 3M41 36L54 40M77 45L87 32M46 76L34 88M69 83L75 96"/><circle cx="30" cy="29" r="2"/>',
 'turtle': '<path d="M25 70L13 85M76 70L88 85M25 40L13 28M76 40L88 28"/><ellipse cx="50" cy="55" rx="33" ry="29" fill="#a6bc93"/><ellipse cx="50" cy="15" rx="12" ry="14" fill="#b8ce9d"/><path d="M50 28L66 44L60 66H40L34 44ZM34 44L19 46M66 44L81 46M40 66L31 79M60 66L69 79M50 85V96"/>',
 'flute': '<path d="M22 13H35V91H22ZM44 23H57V91H44ZM66 36H79V91H66Z" fill="#d5bd88"/><path d="M18 55H83M18 65H83"/><circle cx="28" cy="28" r="2"/><circle cx="50" cy="38" r="2"/><circle cx="72" cy="47" r="2"/>',
}

# Cảnh: một vật chính + vật phụ nhỏ. Mỗi dòng ứng với một bộ theo thứ tự.
SCENES = """
line table
vertical flag
dot letter
slash feather
bend road
hook wrap
two cupboard
lid box
person road
legs table
door arrow
two arrow
gate person
cloth box
ice window
table book
box arrow
knife table
arm rope
wrap cloth
spoon dish
cupboard arrow
letter shelter
cross clock
crack book
stamp letter
cliff person
lock letter
hand book
mouth speech
wall tree
soil sprout
person book
foot arrow
foot clock
moon window
person arrow
woman mirror
child door
roof person
ruler hand
small grain
person cane
bed cloth
sprout soil
mountain sun
river mountain
beam tools
mirror book
cloth beam
shield gate
thread needle
shelter rain
foot road
hand dish
arrow rope
bow target
pig mouth
feather wind
foot ruler
heart moon
halberd gate
door person
hand brush
branch roof
hand club
pattern letter
ladle grain
axe wood
compass field
empty person
sun window
speech mouth
moon clock
tree soil
mouth moon
foot ban
bone soil
club hand
ban road
person ruler
fur hand
family roof
steam sun
water stone
fire wood
claw bird
person tools
sticks table
wood axe
wood knife
tooth mirror
cow field
dog person
thread moon
jade dot
melon knife
tile rain
candy mouth
sprout sun
tools hand
field road
clothroll legs
bed water
legs arrow
window sun
leather hand
dish table
eye mirror
spear gate
arrow target
stone cliff
altar fire
paw soil
wheat sun
cave mountain
person soil
bamboo wind
grain dish
thread clothroll
jar lid
net fish
sheep field
wing feather
person cane
beard face
plow field
ear sound
brush hand
meat knife
person hat
nose mirror
target arrow
mortar grain
tongue mouth
legs compass
boat river
person mountain
palette brush
grass soil
tiger tree
bug branch
water dish
road foot
shirt hook
lid box
eye legs
horn cow
speech mouth
mountain road
beans dish
pig soil
dog tree
shell wave
fire soil
person foot
foot ruler
person mirror
cart road
pepper mouth
sun roof
foot ban
roof gate
wine clock
grain ruler
field roof
gold jade
coat legs
door door
hill foot
hand water
bird branch
rain window
sprout water
two ban
face mirror
leather beam
belt box
grass field
sound person
face book
wind feather
bird wing
food table
face hat
wheat sun
horse road
bone person
tower roof
hair wind
person person
wine branch
pot fire
ghost door
fish water
bird tree
salt sun
deer tree
wheat field
branch shelter
field sun
wheat water
fire wall
needle cloth
frog river
pot gate
drum clock
mouse roof
nose face
person ruler
teeth mirror
dragon wind
turtle water
flute sound
"""
# Biểu tượng ngữ cảnh tự vẽ, không phụ thuộc font emoji của thiết bị.
SHAPES.update({
 'window': '<path d="M12 12H88V88H12ZM50 12V88M12 50H88" fill="#e5f0ed"/>',
 'flag': '<path d="M25 95V8H82L70 30L82 52H25" fill="#e7b3a3"/>',
 'clock': '<circle cx="50" cy="50" r="36" fill="#fff6e2"/><path d="M50 25V50L68 62M50 14V19M50 81V86M14 50H19M81 50H86"/>',
 'rope': '<path d="M16 20Q84 4 83 38Q87 70 18 55Q-4 50 13 89" stroke="#c09d6a"/>',
 'wave': '<path d="M8 28Q20 12 35 28T65 28T95 28M8 52Q20 36 35 52T65 52T95 52M8 76Q20 60 35 76T65 76T95 76" stroke="#74a5b2"/>',
})

# Chữ mang âm tương ứng Pinyin (kể cả thanh điệu).
# Chữ đồng âm giúp tổng hợp các dạng cổ TTS không nhận diện ổn định.
SOUND_OVERRIDES = {
 'gǔn':'滾','zhǔ':'主','piě':'撇','jué':'決','tóu':'頭','rén':'人','jiōng':'扃',
 'mì':'密','bīng':'冰','jī':'雞','kǎn':'砍','bāo':'包','xǐ':'喜','bǔ':'補',
 'jié':'節','hǎn':'喊','sī':'絲','wéi':'圍','zhǐ':'紙','suī':'雖','mián':'棉',
 'wāng':'汪','shī':'詩','chè':'徹','chuān':'穿','yāo':'腰','yǎn':'眼','yǐn':'引',
 'gǒng':'拱','yì':'意','jì':'記','chì':'翅','pū':'撲','wú':'吳','yuē':'約',
 'shū':'書','qì':'氣','zhǎo':'找','yáo':'搖','qiáng':'牆','pǐ':'匹','nè':'訥',
 'bō':'波','mǐn':'敏','róu':'柔','fǒu':'否','wǎng':'往','lěi':'壘','yù':'玉',
 'zhì':'志','chuǎn':'喘','gèn':'亙','cǎo':'草','hū':'呼','yà':'亞','chuò':'綽',
 'yǒu':'有','biàn':'變','lì':'力','zhuī':'追','biāo':'標','chàng':'唱','lǔ':'魯',
 'guī':'龜','yuè':'月','cháng':'長','xíng':'行','xuè':'血','dòu':'豆',
}

def media_rows():
    scenes = [line.split() for line in SCENES.strip().splitlines()]
    rows = get_radicals()
    if len(scenes) != len(rows):
        raise ValueError(f'Sai số cảnh: {len(scenes)}')
    for row, (main, support) in zip(rows, scenes):
        if main not in SHAPES or support not in SHAPES:
            raise ValueError((row['id'], main, support))
        row.update(main=main, support=support,
                   speech=SOUND_OVERRIDES.get(row['pinyin'], row['char']))
    return rows

def illustration(row):
    """Một cảnh bố cục riêng, có vật chính, vật phụ và mốc ngày/đêm."""
    night = any(word in row['mnemonic'].lower() for word in ('đêm','tối','trăng'))
    sky, ground = ('#e3e7ed','#c5cdd6') if night else ('#f8f1e5','#dde7da')
    time_icon = 'moon' if night else 'sun'
    def symbol(name, x, y, size):
        return f'<g transform="translate({x} {y}) scale({size/100})">{SHAPES[name]}</g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" role="img" aria-labelledby="title desc">
<title id="title">{escape(row['name'])}: {escape(row['meaning'])}</title>
<desc id="desc">Minh họa liên tưởng: {escape(row['mnemonic'])}</desc>
<rect width="480" height="300" rx="20" fill="{sky}"/>
<path d="M0 231Q120 209 240 232T480 222V300H0Z" fill="{ground}"/>
<g fill="none" stroke="#426166" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
{symbol(time_icon,397,16,45)}
<path d="M26 253H454" stroke="#a9bcb0" stroke-width="2"/>
<ellipse cx="215" cy="249" rx="96" ry="9" fill="#7d9e91" fill-opacity=".12" stroke="none"/>
{symbol(row['support'],34,154,88)}
{symbol(row['main'],130,40,218)}
<path d="M343 163Q376 147 398 175M386 158L398 175L378 177" stroke="#c18a52" stroke-width="3" stroke-dasharray="4 6"/>
<rect x="379" y="188" width="72" height="67" rx="14" fill="#fff9ed" stroke="#e1c496"/>
</g><text x="415" y="235" text-anchor="middle" font-family="Microsoft JhengHei, Noto Serif TC, serif" font-size="42" fill="#b95045">{row['char']}</text></svg>'''

def build_illustrations(site):
    target = Path(site) / 'assets' / 'img' / 'radicals'
    target.mkdir(parents=True, exist_ok=True)
    for row in media_rows():
        (target / f"{row['id']:03}.svg").write_text(illustration(row), encoding='utf-8')
