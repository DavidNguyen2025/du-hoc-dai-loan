"""214 Kangxi radicals in English: name, meaning and memory tip (translated from tools/radicals.py).

Each line: char | English name | meaning | memory tip. Order and characters must match radicals.py.
Names follow the common English radical names (Unicode Kangxi names, lightly adjusted for learners).
Memory tips are learning associations, not etymology. Have a native English speaker review before publishing.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from radicals import get_radicals  # noqa: E402

RAW = """
一|One|one|Draw one line across a table: there is only ONE tabletop.
丨|Line|vertical stroke|Picture a flagpole standing straight in the schoolyard, top to bottom.
丶|Dot|dot|Drop one blot of ink on a single spot of the page.
丿|Slash|left-falling stroke|Imagine a leaf drifting down from upper right to lower left.
乙|Second|second Heavenly Stem; bent stroke|Trace a winding bend on a map to remember the folded shape of 乙.
亅|Hook|hook stroke|Hang a bag on a long hook on the wall, its lower end curling up.
二|Two|two|Two parallel shelves, one above the other.
亠|Lid|top; lid|Set a lid with a knob on the top of a box.
人|Person|person|A person standing with legs apart in the schoolyard.
儿|Legs|human legs; person|Look at the legs under a table: the body is hidden by the tabletop.
入|Enter|to enter|Two paths meet at a doorway: step INTO the house.
八|Eight|eight; to divide|Push two sticks apart, then set them at eight o'clock.
冂|Down Box|outer area; frame|Walk through a wide gate with a roof and two posts, open at the bottom.
冖|Cover|to cover|Drape a cloth over something, both edges hanging down.
冫|Ice|ice|A cold morning: two bits of ice cling to the left of the window.
几|Table|small table|Put a little two-legged table in the corner of the room.
凵|Open Box|pit; open container|Look from the front at a box that is open at the top.
刀|Knife|knife|A kitchen knife hangs on the wall, its long blade curving down.
力|Power|strength; power|An afternoon tug-of-war: you need strength to pull down.
勹|Wrap|to wrap|Roll a blanket from the top to the right to wrap around something.
匕|Spoon|spoon; dagger|Lay a curved-handled spoon beside the breakfast bowl.
匚|Right Open Box|box open on one side|Picture a cabinet whose open side faces right so you can reach in.
匸|Hiding Enclosure|to hide|Hide a letter under a long overhang, open on the right.
十|Ten|ten|At ten o'clock, mark where two lines cross with a plus sign.
卜|Divination|to divine|In an old room, read the cracks to guess what tomorrow will bring.
卩|Seal|seal; joint|Press a seal with a bent handle onto the paper on the desk.
厂|Cliff|cliff|Stand under a cliff with a ledge of rock jutting over your head.
厶|Private|private|Fold a corner of a scarf around something that is yours alone.
又|Again|again; right hand in old script|Reach for a book, then reach AGAIN a second time.
口|Mouth|mouth|Picture a square, open mouth reading aloud in class.
囗|Enclosure|to surround|Walk all the way around a big courtyard wall; there is room inside.
土|Earth|earth; soil|A sprout stands on two layers of soil under your feet.
士|Scholar|scholar; gentleman|A scholar stands at a long desk: the top stroke is longer than the bottom one.
夂|Go|to arrive; step from behind|At the end of class, picture a foot stepping toward the door from behind.
夊|Go Slowly|to walk slowly|Walk slowly over a slippery road, dragging each step.
夕|Evening|evening|In the evening, see a crescent moon with a spot of light inside.
大|Big|big|Spread both arms and legs to take up a really BIG space.
女|Woman|woman|Picture a woman sitting sideways, hands resting in front of her.
子|Child|child|A small child spreads both arms to greet family at the classroom door.
宀|Roof|roof|Stand inside a house and look up at the roof: a peak with two eaves.
寸|Inch|inch; unit of length|Measure a short span on your wrist with one mark.
小|Small|small|One grain in the middle, two tiny crumbs falling to either side.
尢|Lame|weak leg; lame|Picture someone who needs support at the side to stand steady.
尸|Corpse|corpse|In an old story, a cloth covers a body lying still.
屮|Sprout|sprout|A young sprout pushes out of the soil, two leaves opening on top.
山|Mountain|mountain|Look at three distant peaks; the middle one is the tallest.
巛|River|river|Three streams wind side by side down from the mountain.
工|Work|work; craftsman|A workshop with a post joining the floor and the crossbeam.
己|Oneself|oneself|Roll up a diary toward yourself: your own story.
巾|Turban|cloth; towel|Hang a towel over a rack, the middle and both edges hanging down.
干|Dry|shield; to interfere; dry|Stand a shield with a handle and two crossbars at the gate.
幺|Short Thread|tiny; thin thread|A tiny thread wound into two loops on the sewing table.
广|Dotted Cliff|shelter; lean-to|Shelter from the rain under a roof that leans against the wall on the left.
廴|Long Stride|long stride|Take one long stride, then turn along the path stretching under your feet.
廾|Two Hands|two hands lifting|Two hands lift a tray together from below.
弋|Shoot|to shoot with a tethered arrow|An arrow flies across the yard, still tied by a cord.
弓|Bow|bow|A bow with several bends hangs on the wall.
彐|Snout|pig's snout|Picture a pig's snout from the side, like three stacked lines.
彡|Bristle|hair; decorative strokes|Three hairs blow in the same direction in the evening breeze.
彳|Step|short step|Walk in small steps along the left side of the hallway.
心|Heart|heart; mind|Sit quietly at night and listen to your heart: the dots are heartbeats around the curve.
戈|Halberd|long-handled weapon with a side blade|A halberd leans at the gate, its blade sticking out to the side.
戶|Door|single door; household|Open one small door into your own room.
手|Hand|hand|Hold your hand up in front of you: fingers spread around the wrist.
支|Branch|branch; to support|Use your hand to prop up a tent roof with a branch.
攴|Rap|to tap; to strike lightly|Tap gently on a friend's door with a stick when you visit.
文|Script|writing; pattern|In writing class, draw crossing patterns on the paper.
斗|Dipper|dipper; grain measure|Scoop grain with a long-handled dipper; two grains spill at the rim.
斤|Axe|axe; unit of weight|In the workshop, picture an axe blade on a handle chopping down.
方|Square|square; direction|Stand in a square plaza, then choose a direction to walk.
无|Not|not; without|You arrive for a meeting and spread your hands: no one is there.
日|Sun|sun; day|At noon, look at the sun through a high window with a crossbar.
曰|Say|to say|A mouth open wide to speak; it is wider and flatter than 日 in the same font.
月|Moon|moon; month|Each month, watch the moon through a window with two lines of cloud.
木|Tree|tree; wood|A tree in the yard: a crossbar of branches, a trunk, roots spreading down.
欠|Lack|to lack; to yawn|At the end of a long day, you tip your head back and yawn from lack of sleep.
止|Stop|to stop|Put your foot on the line at the crossroads and stop.
歹|Death|bad; death; bare bones|In an old tale, a bit of bone lies on the dark ground.
殳|Weapon|weapon; to strike|A hand below holds a club with a round head on top.
毋|Do Not|do not|A barrier in the middle of the path: do not walk through.
比|Compare|to compare|Two people stand side by side to compare their height.
毛|Fur|fur; hair|Smooth three layers of soft fur down toward a curved tail.
氏|Clan|clan; family name|Look at the family tree hanging in the corner and remember everyone with the same surname.
气|Steam|steam; air|Morning steam rises in layers and finally curls outward.
水|Water|water|A main stream in the middle, water splashing to both sides over the rocks.
火|Fire|fire|At a campfire, two sparks jump to the sides above the central flame.
爪|Claw|claw|A bird's foot swoops down from above, claws spread.
父|Father|father|Picture a father holding tools to fix things in the yard at the weekend.
爻|Trigram Lines|crossed lines of divination|Two pairs of crossed sticks, one above the other, on a fortune-teller's table.
爿|Half Tree Trunk|split wood; half a trunk|Split a log lengthwise and stand the left half against the wall.
片|Slice|slice; flat piece|Stand a thin board to the right of the log you just split.
牙|Fang|tooth; fang|In the mirror in the morning, see a tooth sticking out of the jaw.
牛|Cow|cow; ox|A cow with two horns stands in the field early in the morning.
犬|Dog|dog|A dog leaps with legs spread; the dot on top is a perky ear.
玄|Profound|dark; profound|At night, a twisted cord hangs under the eaves and fades into the dark.
玉|Jade|jade|Three tiers of jade on a string, with one small bead peeking out on the right.
瓜|Melon|melon|Cut open a melon in the kitchen: the rind outside, seeds running down the middle.
瓦|Tile|roof tile|Look at a curved tile on the roof after the rain.
甘|Sweet|sweet|Hold a candy in the middle of your mouth to taste the sweetness.
生|Life|to be born; to live|In the morning, see new shoots growing above the layers of soil.
用|Use|to use|A toolbox with compartments: take out what you need today.
田|Field|field|From above, see four rice paddies divided by two crossing banks.
疋|Bolt of Cloth|bolt of cloth; foot (old meaning)|A roll of cloth hangs above, its end falling all the way to a person's feet.
疒|Sickness|sickness|A sick person lies under a roof, two drops of sweat on the left.
癶|Dotted Tent|legs apart; to set out|Two feet point in opposite directions at the top of the stairs.
白|White|white|Early sunlight hits a window and makes it shine white.
皮|Skin|skin; peel|A hand pulls a layer of skin off something hanging on a rack.
皿|Dish|dish; container|A low tray with compartments sits on the table.
目|Eye|eye|Turn an eye upright; the two middle lines are the eyelids.
矛|Spear|spear|A spear stands in the corner of the yard, its point facing up.
矢|Arrow|arrow|An arrow flies past the crossbar of a target on the practice field.
石|Stone|stone|A square stone lies below a sloping cliff.
示|Spirit|to show; ritual|On an altar, offerings sit on the flat top, the table legs below.
禸|Track|animal track|After the rain, look for small curled paw prints in a patch of soft earth.
禾|Grain|grain; rice plant|A rice plant looks like 木 but with a drooping ear of grain on top.
穴|Cave|cave; hole|Under an earthen roof, a cave entrance splits into two dark sides.
立|Stand|to stand; to set up|A person stands firm on flat ground, head at the top.
竹|Bamboo|bamboo|Two clusters of bamboo leaves hanging from two stalks side by side.
米|Rice|rice|Grains of rice scatter in eight directions from the center of a basket.
糸|Silk|silk; thread|A spool of silk on top, three little thread ends hanging below.
缶|Jar|jar; pot|A jar with a lid on top and a wide body below.
网|Net|net|Hang up a net frame and see two crossed meshes inside.
羊|Sheep|sheep; goat|A sheep with two horns on its head, its body among layers of wool.
羽|Feather|feather; wing|Two wings side by side, each with lines for feathers.
老|Old|old; elderly|In the evening, grandpa sits under a tree remembering the old days.
而|And|and; beard (old meaning)|Picture a beard hanging under a nose, straight strands inside a frame.
耒|Plow|plow|Early in the morning, carry a plow with several crossbars out to the field.
耳|Ear|ear|An ear on the side of the head, like a frame with several folds.
聿|Brush|brush; hand holding a brush|In writing class, a hand grips a long brush handle through the fingers.
肉|Meat|meat|At the butcher's counter, a block with two streaks of grain inside a frame.
臣|Minister|minister; official|An official bows and looks through a window frame in the palace.
自|Self|self; from|Point at your own nose when talking about yourself in front of a mirror.
至|Arrive|to arrive|An arrow hits the ground at the target: you have arrived before dark.
臼|Mortar|mortar|Look down into an open mortar with notches on both sides.
舌|Tongue|tongue|A tongue sticks out above a square mouth during pronunciation practice.
舛|Oppose|contrary; mistaken|Two feet facing opposite ways will never walk the same road.
舟|Boat|boat|Look down on a long boat from above; the dots are the seats.
艮|Stopping|stopping; the Gen trigram|At the foot of a mountain in the evening, turn around and stop.
色|Color|color|Put a palette under the lamp and pick one color for the corner of the page.
艸|Grass|grass|Two clumps of grass grow side by side on the field in the morning.
虍|Tiger|tiger's head; tiger stripes|Imagine a tiger's head from the side, its brow jutting over its eyes.
虫|Insect|insect; worm|A worm with a square head and a curled tail crawls on a leaf.
血|Blood|blood|A drop of blood falls into a dish below.
行|Road|to walk; road|Stand between two rows of buildings and walk down the road in the middle.
衣|Clothes|clothes|A shirt hangs on a hook, its sleeves spreading to both sides.
襾|West|to cover|Put a lid on a box and hold down both edges.
見|See|to see; to look|An eye 目 on top of two legs: step closer to see clearly.
角|Horn|horn; corner|A pointed horn on an animal's head, with segments below.
言|Speech|speech; words|Lines of speech stacked above a mouth 口 in the classroom.
谷|Valley|valley|Two mountain slopes open up, with the entrance to a valley at the bottom.
豆|Bean|bean; footed vessel (old meaning)|Put beans into a tall bowl with a stand on the kitchen table.
豕|Pig|pig|A pig turned sideways, legs and tail spreading under its long body.
豸|Badger|legged beast|A long-backed animal lowers its head and lurks in the dark bushes.
貝|Shell|shell; ancient money|Pick up a shell with two small tips on the beach and keep it like old coins.
赤|Red|red|Fire under the ground makes the earth above glow red at sunset.
走|Run|to walk; to run|A person on top, a foot below running forward.
足|Foot|foot; enough|Look down from a square knee to a foot resting on the floor.
身|Body|body|Check your body sideways in the mirror, from shoulders to feet.
車|Cart|cart; vehicle|From above, see an axle running through the body of a cart and its two wheels.
辛|Bitter|spicy; hardship|At a food stall at night, the spicy taste stops you in your tracks.
辰|Morning|the 5th Earthly Branch; time|Early in the morning, pull back the curtain under the eaves: the day begins.
辵|Walk|to walk; walk and stop|Walk along the road, take a few steps, then stop at the turn.
邑|City|town; settlement|A town with a square gate, a person sitting below it.
酉|Wine|the 10th Earthly Branch; wine jar|In the evening, put an old narrow-necked wine jar in the cupboard.
釆|Distinguish|to distinguish|Spread grains on a tray and use the mark on top to sort them.
里|Village|village; mile; inside|A field 田 on top of earth 土: walk into a village among the fields.
金|Gold|gold; metal|Under the storehouse roof lie bars of metal; the two dots are the glitter.
長|Long|long; to grow|A long robe trails from the shoulders down to the heels as you cross the yard.
門|Gate|double door; gate|Stand before a big gate with two matching doors closed.
阜|Mound|mound; hill|Climb step by step up a high mound on the left of the road.
隶|Slave|to catch up; to be subordinate|A hand from above grabs the lines streaming down and catches up with them.
隹|Short-Tailed Bird|short-tailed bird|A bird perches by a post, its body lined with feathers and a short tail.
雨|Rain|rain|Four raindrops fall under a layer of cloud outside the window.
青|Blue|blue-green|In the morning, see green buds up high and their blue-green reflection in the water.
非|Wrong|not; wrong|Two rows of lines turn away from each other, never facing the same way.
面|Face|face; surface|Look at a face in a square mirror frame in the morning.
革|Leather|leather; to change|A hide stretched on a frame with crossbars, drying in the yard.
韋|Tanned Leather|soft leather; to surround|A soft leather strap wrapped around a box in the middle.
韭|Leek|chives; leek|Two clumps of chives grow straight up from the same flat bed of soil.
音|Sound|sound|Stand 立 and sing one note that lasts all day 日 in your imagination.
頁|Leaf|head; page|A big head on two little legs, like a portrait at the top of a page.
風|Wind|wind|Wind swirls in an open frame, sweeping a small insect inside.
飛|Fly|to fly|Two wings flap again and again as a bird flies over the roof in the morning.
食|Eat|to eat; food|Open the lid of a lunchbox under a shelter at lunchtime.
首|Head|head; first|Hair on top of a face: the head is always highest when you stand.
香|Fragrant|fragrant|Grain 禾 meets the sun 日 and gives off a sweet smell in the fields at noon.
馬|Horse|horse|A horse with a striped mane; the four dots below are four galloping hooves.
骨|Bone|bone|In a body model, the joint is on top and the shaft of the bone below.
高|Tall|tall; high|A tower of many floors, the roof on top far higher than the gate below.
髟|Hair|long hair|Long hair hangs on the left, three locks blowing to the right in the wind.
鬥|Fight|to fight|Two people stand on opposite sides, hands raised to face each other in the ring.
鬯|Sacrificial Wine|fragrant ritual wine|A jar with fragrant grains inside is set on the altar in the evening.
鬲|Cauldron|three-legged pot|A wide-mouthed pot with a divided belly stands on three legs on an old stove.
鬼|Ghost|ghost; demon|In a night-time story, a figure with a big head and bent legs appears by the door.
魚|Fish|fish|A fish with its head on top, scales in the middle, dots below for a flapping tail.
鳥|Bird|bird|A bird with a small head on its body, a wing at the side and feet below.
鹵|Salt|rock salt; brine|Look at salt crystals in a salt pan after a sunny day.
鹿|Deer|deer|A deer stands under the forest canopy, thin legs below.
麥|Wheat|wheat|Ears of wheat stand in rows, a foot stepping in the field below.
麻|Hemp|hemp; hemp fiber|Two bundles of hemp stalks under a shed roof, waiting to be stripped for fiber.
黃|Yellow|yellow|Rice fields ripen yellow, the paddies lying between two banks.
黍|Millet|glutinous millet|Ears of millet above drop their grains into a basin of water as you rinse them.
黑|Black|black|Smoke from the fire below turns the wall above black at night.
黹|Embroidery|sewing; embroidery|Thick stitches lie on a piece of cloth in the corner of an embroidery table.
黽|Frog|frog; toad|A flat-bodied frog, legs folded on both sides, rests by a pond at night.
鼎|Tripod|three-legged cauldron|A large cauldron with two tall handles stands firmly in the courtyard.
鼓|Drum|drum|A drum on the left, a hand on the right holding a stick to beat the class bell.
鼠|Rat|rat; mouse|A rat pokes its head into a corner of the kitchen, a long tail trailing below at night.
鼻|Nose|nose|The 自 on top suggests a nose; below is an imagined airway.
齊|Even|even; together|Line everyone up neatly under the roof of the schoolyard.
齒|Tooth|tooth|Two rows of small teeth inside a mouth frame; count them in the mirror.
龍|Dragon|dragon|A dragon raises its head on the left, its jointed body winding to the right through the clouds.
龜|Turtle|turtle|A turtle's head pokes out above a shell of many plates, legs and tail tucked below.
龠|Flute|ancient flute|Under a box-like roof, a row of flute holes and long pipes: music in the evening.
"""


def get_radicals_en():
    """Same rows as radicals.get_radicals(), with name/meaning/mnemonic in English."""
    lines = RAW.strip().splitlines()
    rows = get_radicals()
    if len(lines) != len(rows):
        raise ValueError(f'radicals_en: need {len(rows)} lines, found {len(lines)}')
    out = []
    for row, line in zip(rows, lines):
        char, name, meaning, mnemonic = line.split('|')
        if char != row['char']:
            raise ValueError(f"radicals_en: line {row['id']} is {char}, expected {row['char']}")
        variants = row['variants'].replace('(bên phải)', '(right side)').replace('(bên trái)', '(left side)')
        out.append(dict(row, name=name, meaning=meaning, mnemonic=mnemonic, variants=variants, note=''))
    return out


if __name__ == '__main__':
    print(len(get_radicals_en()), 'radicals OK')
