"""English script for the radicals videos (translation of radicals_video_script.py).

Only the translated text lives here and in radicals_video_episodes_en/epNN.py. Characters, pinyin,
example characters and words are taken from the Vietnamese files, so both versions always match.
The narration is read by an English voice with Chinese characters stripped out, so write sentences
that still read well without them (put the English name before the character: "the Sun radical 日").
Hán Việt readings are left out: they only help Vietnamese learners.
Have a native English speaker and a Chinese teacher review before publishing.
"""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import radicals_video_script as VI  # noqa: E402

BRAND = 'KhaitriTech'
# Cách đọc tên cho giọng tiếng Anh (chữ trên hình và phụ đề vẫn ghi BRAND).
SPEAK_FIX = {BRAND: 'Khai Tri Tech'}
TITLE = 'The first 10 radicals to learn'

INTRO = [
    'More than three thousand years ago, people in China carved writing into turtle shells and animal bones.',
    'They wrote by drawing: a mountain was three sharp peaks, water was a flowing stream, the sun was a circle.',
    'Those drawings became radicals, the building blocks of Chinese characters.',
]

WHY = dict(
    heading='Why learn radicals first?',
    lead='Why should beginners learn radicals before learning characters?',
    points=[
        dict(title='Radicals hint at meaning', glyph='氵 + 可 → 河', note='water + sound part → river',
             say='First, most Chinese characters are phono-semantic: one part hints at the meaning, one part hints at the sound. '
                 'The meaning part is usually the radical. See the three dots of water, and you can guess the character has to do with water.'),
        dict(title='Learn a little, understand a lot', glyph='河 海 洗 湖', note='all with the Water radical',
             say='Second, there are only two hundred and fourteen radicals, but they appear again and again in thousands of characters. '
                 'Learn one radical, and you recognize dozens of characters.'),
        dict(title='Use a dictionary', glyph='部首', note='dictionaries sort characters by radical',
             say='Third, Chinese dictionaries sort characters by radical. '
                 'Know the radicals, and you can look up characters even when you cannot pronounce them yet.'),
    ])

METHOD = dict(
    heading='Remember for good: 4 steps',
    lead='To make it stick, every radical in this video goes through four steps.',
    points=[
        dict(title='See the picture', glyph='⛰ → 山', note='each radical is a drawing',
             say='One: see the picture. Remember the original drawing, and the character comes back to you.'),
        dict(title='Listen, say it aloud', glyph='shān', note='hear it twice, repeat',
             say='Two: listen and say it out loud. Eyes, ears and mouth together remember better than eyes alone.'),
        dict(title='Link it to words', glyph='河 → 河流', note='real characters, common words',
             say='Three: link the radical to characters and everyday words, so it has something to hold on to in your memory.'),
        dict(title='Spaced review', glyph='1 · 3 · 7', note='review after 1, 3, 7 days',
             say='Four: review after one day, three days, and one week. Each review, just before you forget, makes the memory last longer.'),
    ])

INTRO_TITLE = 'Today: the first ten radicals to learn. From nature, to people.'
CHAPTERS = {72: 'Nature', 9: 'People'}

# Episode 1: radical id → history, caution, and (meaning, word meaning) for each example, in the same order
# as RADICALS / WORDS in radicals_video_script.py.
RADICALS = {
    72: dict(history='The ancient character drew the sun as a circle with a dot in the middle. Written with a brush, the circle became a square and the dot a horizontal stroke.',
             examples=[('bright', 'tomorrow'), ('early', 'good morning'), ('time', 'time')],
             caution='Do not confuse it with the Say radical 曰, meaning to say, which is shorter and wider.'),
    74: dict(history='The ancient character drew a crescent moon. The moon waxes and wanes in a cycle, so 月 also means month.',
             examples=[('period', 'week'), ('bright, clear', 'cheerful'), ('to look toward', 'hope')],
             caution='The 月 on the left of body words such as 肚 belly and 腿 leg is usually a form of the Meat radical 肉.'),
    46: dict(history='The ancient character drew three peaks rising side by side. More than three thousand years later, the character still keeps that shape.',
             examples=[('island', 'islands'), ('peak', 'summit, peak'), ('shore', 'coast')]),
    85: dict(history='The ancient character drew a stream flowing in the middle, with drops splashing on both sides. On the left of another character, it shrinks to three dots of water.',
             examples=[('river', 'rivers'), ('sea', 'seaside'), ('to wash', 'wash your hands')]),
    86: dict(history='The ancient character drew a flame with several tongues rising up. At the bottom of a character, fire becomes four dots.',
             examples=[('to stir-fry', 'fried rice'), ('hot', 'hot water'), ('lamp', 'electric light')]),
    75: dict(history='The ancient character drew a tree: branches reaching up, roots spreading down, the trunk in the middle.',
             examples=[('woods', 'grove, woods'), ('dense forest', 'forest'), ('tree', 'big tree')]),
    9: dict(history='The ancient character drew a person from the side, slightly bent, arms hanging down. On the left of another character, it becomes the standing person.',
            examples=[('you', 'hello'), ('he', 'they'), ('to rest', 'to rest')],
            caution='The character 休: a person leaning against a tree, which means to rest.'),
    30: dict(history='The ancient character drew an open mouth. Written with a brush, the curve was pulled into a square.',
             examples=[('to eat', 'to have a meal'), ('to drink', 'to drink tea'), ('to ask', 'question')],
             caution='Do not confuse it with the Enclosure radical 囗, the big frame around a character, as in 國 country.'),
    64: dict(history='The ancient character cast on bronze drew a hand with five fingers spread. On the left of another character, the hand becomes three neat strokes, called the hand side.',
             examples=[('to hit', 'to make a phone call'), ('to hold', 'to take away'), ('to look for', 'to look for a job')]),
    61: dict(history='The ancient character drew a heart. People long ago believed the heart was where we think and feel, so characters about feelings and thoughts often have the Heart radical.',
             examples=[('to think, to miss', 'to miss someone'), ('to love', 'romantic love'), ('feeling', 'mood')]),
}

OUTRO = [
    'Ten radicals, ten drawings from three thousand years ago.',
    'Next time you meet a new character, look inside for a mountain, water, a person, or a heart.',
    f'Learn all 214 radicals, with pictures and pronunciation, at {BRAND}.',
]

EPISODE_TITLES = {
    1: TITLE,
    2: 'People and family', 3: 'The face and the senses', 4: 'Hands, feet and movement',
    5: 'The body and health', 6: 'Earth, sky and weather', 7: 'Colors and flavors',
    8: 'Plants and harvest', 9: 'Farm animals, birds and fish', 10: 'Wild animals and legendary creatures',
    11: 'Houses and landforms', 12: 'Food and the kitchen', 13: 'Clothing and everyday things',
    14: 'Tools and weapons', 15: 'Writing, speech and ritual', 16: 'Travel and direction',
    17: 'Numbers and basic strokes', 18: 'Frames and covers', 19: 'Negation, comparison and the Earthly Branches',
    20: 'Wealth, work and rank', 21: 'The last radicals',
}
NUMBER_WORDS = {8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve'}

# Text the renderer and narration templates need (Vietnamese equivalents are in make_radicals_video.py / player.js).
UI = dict(
    brand=BRAND,
    episode='Episode', strokes='strokes', radical_prefix='', radical_suffix=' radical', variants='Other forms:',
    mnemonic='💡 Memory tip', caution='⚠ Watch out', hv=None,
    stages=['1 Picture', '2 Simplified', '3 Strokes', '4 Radical'],
    intro0a='Over 3,000 years ago', intro0b='writing was carved into turtle shells and animal bones',
    intro1='People wrote by drawing', intro2='Drawing → radical → character',
    thumb_kicker='EPISODE {no} · CHINESE RADICALS', thumb_line1='From pictures', thumb_line2='to characters',
    end_line='All 214 radicals · pictures · Taiwan Mandarin pronunciation',
)


def say_name(r):
    return f'The {r["name"]} radical. It means {r["meaning"].replace(";", ",")}. Say it:'


def say_tip(r):
    return 'Memory tip: ' + r['mnemonic']


def say_found_in(r):
    return f'You will find the {r["name"]} radical in:'


def say_example(e):
    return f'{e["meaning"]}.', f"{e['char']} {e['pinyin']} · {e['meaning']}"


def say_word(e):
    return f'As in: {e["word_meaning"]}.'


def say_caution(text):
    return 'Watch out: ' + text


def say_chapter(no, title):
    return f'Part {"one" if no == 1 else "two"}. {title}.', f'PART {no}'


def grid_heading(n):
    return f'Today: {n} radicals'


GRID_NOTE = 'See it  ·  Say it  ·  Link it to words  ·  Review'


def episode_numbers():
    return VI.episode_numbers()


def _merge(vi_radicals, en_radicals):
    """Vietnamese item (characters, pinyin) + English text → item in the shape make_radicals_video expects."""
    out = []
    for item in vi_radicals:
        en = en_radicals.get(item['id'])
        if en is None:
            raise SystemExit(f'Missing English text for radical {item["id"]}')
        if len(en['examples']) != len(item['examples']):
            raise SystemExit(f'Radical {item["id"]}: {len(item["examples"])} examples in Vietnamese, '
                             f'{len(en["examples"])} in English')
        if bool(item.get('caution')) != bool(en.get('caution')):
            raise SystemExit(f'Radical {item["id"]}: caution present in only one language')
        examples = [(c, p, None, m, w, wp, wm) for (c, p, _hv, _m, w, wp, _wm), (m, wm)
                    in zip(item['examples'], en['examples'])]
        out.append(dict(id=item['id'], history=en['history'], examples=examples, caution=en.get('caution')))
    return out


def get_episode(no):
    vi = VI.get_episode(no)
    nxt = EPISODE_TITLES.get(no + 1)
    if no == 1:
        return dict(no=1, title=TITLE, subtitle='Nature  →  People', chapters=CHAPTERS,
                    radicals=_merge(vi['radicals'], RADICALS), intro=INTRO, outro=OUTRO,
                    tagline='New character? Look for a mountain, water, a person, a heart inside.',
                    thumb_title='The first 10 radicals to learn', thumb_id=46, intro_morph=[46, 85, 72])
    ep = importlib.import_module(f'radicals_video_episodes_en.ep{no:02}').EPISODE
    n = len(vi['radicals'])
    count = NUMBER_WORDS.get(n, str(n))
    title = EPISODE_TITLES[no]
    return dict(
        no=no, title=title, subtitle=vi['subtitle'], chapters={}, radicals=_merge(vi['radicals'], ep['radicals']),
        intro=[f'Episode {no}: {title.lower()}.', ep['hook'],
               'Each radical goes through four steps: see the picture, listen and say it aloud, link it to words, then review.'],
        outro=[f'You have now met the {count} radicals of episode {no}.',
               'Review them after one day, three days and one week.' + (f' Next episode: {nxt.lower()}.' if nxt else
                                                                         ' You have learned all 214 radicals. Congratulations!'),
               OUTRO[-1]],
        tagline='Review after 1 day · 3 days · 7 days' + (f'   ·   Next: {nxt}' if nxt else ''),
        thumb_title=f'{count.capitalize()} radicals: {title.lower()}', thumb_id=vi['thumb_id'], intro_morph=[])
