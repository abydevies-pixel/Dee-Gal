#!/usr/bin/env python3
"""Episode 3 config. Run: python3 build.py (the shared engine in ../engine.py does the work)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from channel import FIG, YOU, CAST, ORGANS, SCENES, OUTFITS
from engine import build

TITLE = "When Did Yawning Become Rude?"
PDF = "Yawning_Script_Beats_Prompts.pdf"
# Episode-only characters: same chunky figure style, period clothes for the history chapters.
EP = {
 'MANAGER': f"your manager ({FIG}, short neat grey-streaked hair, thin black-rimmed glasses, a charcoal blazer over a lilac shirt)",
 'GREEK': f"an ancient Greek physician ({FIG}, a short curly grey beard, a white draped chiton with a blue border and leather sandals)",
 'VILLAGER': f"a medieval villager ({FIG}, a brown wool tunic, a rope belt and a linen cap)",
 'VILLAGER_IN': f"a villager in old India ({FIG}, a cream kurta and an orange turban)",
 'MONTAIGNE': f"the 16th-century French writer Michel de Montaigne ({FIG}, a neat short dark beard, a large white pleated ruff collar, a black doublet and a small black cap)",
 'NOBLE': f"a Renaissance gentleman ({FIG}, a burgundy velvet doublet with puffed sleeves and a black feathered cap)",
 'WASHINGTON': f"teenage George Washington ({FIG}, reddish-brown hair tied back with a black ribbon, a dark-green 18th-century coat with brass buttons, a white cravat and breeches)",
 'VICTORIAN': f"a Victorian lady ({FIG}, hair in a neat bun, a high-collared plum dress and a cameo brooch)",
 'GORTER': f"an 18th-century Dutch physician ({FIG}, a white powdered wig, a long dark-brown coat with gold buttons and a lace cravat)",
 'PROVINE': f"a psychologist in 1987 ({FIG}, short side-parted brown hair, a neat moustache, big 1980s glasses and a tan corduroy jacket over a pale-blue shirt)",
 'STUDENT': f"a student volunteer ({FIG}, a short black afro, a red 1980s sweatshirt and jeans)",
 'PARA': f"a paratrooper ({FIG}, an olive-green jumpsuit, a helmet and a parachute pack)",
 'VIOLINIST': f"a violinist ({FIG}, hair in a sleek low bun and a long black concert dress)",
 'ATHLETE': f"a sprinter ({FIG}, a blue running vest with a race number, black shorts and red spikes)",
 'DOG': "your dog (a friendly golden-brown cartoon dog with floppy ears, big white eyes and a blue collar)",
}
C = {'YOU': YOU, **{k: CAST[k] for k in ('COWORKER', 'DOCTOR', 'RESEARCHER')}, **EP, **{k: ORGANS[k] for k in ('BRAIN', 'LUNGS')}}
SHORT = {'YOU': 'you', 'COWORKER': 'your coworker', 'DOCTOR': 'the doctor', 'RESEARCHER': 'the researcher', 'MANAGER': 'your manager',
         'GREEK': 'the Greek physician', 'VILLAGER': 'the villager', 'VILLAGER_IN': 'the villager', 'MONTAIGNE': 'Montaigne', 'NOBLE': 'the gentleman',
         'WASHINGTON': 'young Washington', 'VICTORIAN': 'the Victorian lady', 'GORTER': 'de Gorter', 'PROVINE': 'Provine', 'STUDENT': 'the student volunteer',
         'PARA': 'the paratrooper', 'VIOLINIST': 'the violinist', 'ATHLETE': 'the sprinter', 'DOG': 'your dog', 'BRAIN': 'Brain', 'LUNGS': 'Lungs'}
# Suit for the meeting and office, weekend clothes at home and at the clinic, pyjamas in bed.
DEFAULT_OUTFIT = 'work'
OUTFIT = {'livingroom': 'weekend', 'clinic': 'weekend', 'bedroom': 'bed'}
S = {**SCENES,
 'meeting': ("a bright modern meeting room with a long white table, office chairs, coffee cups, a big wall screen showing a slide and a window onto the city", "bright afternoon daylight, slightly flat office tint"),
 'livingroom': ("a cosy modern living room with a soft sofa, cushions, a TV, a floor lamp, a rug and a dog bed", "soft warm daylight"),
 'clinic': ("a bright, friendly doctor's surgery with a desk, two chairs, a medical poster and an ultrasound monitor", "bright clean daylight, fresh tint"),
 'greece': ("a sunny ancient Greek courtyard with white marble columns, olive trees, clay pots and scrolls on a stone bench", "bright Mediterranean sunlight, warm golden tint"),
 'folk': ("an old European village square at dusk with thatched cottages, a stone well and glowing lanterns", "dusky purple twilight with warm lantern glow"),
 'india': ("a historical Indian village courtyard at dusk with mud-brick houses, marigold garlands, brass pots and a large banyan tree", "warm dusky orange light"),
 'plague': ("a medieval European town street with timber-framed houses, cobblestones, closed shutters and a church spire", "muted grey overcast light, dull greenish tint"),
 'study16': ("a 16th-century round tower library with wooden beams, curved shelves of books, a writing desk, a quill and a candle", "warm candle and window light"),
 'venice': ("Renaissance Venice with canals, gondolas, grand stone buildings and a busy print workshop with a wooden printing press", "bright warm daylight, golden tint"),
 'virginia': ("a 1740s colonial Virginia room with a wooden desk, a quill and inkwell, a candle and a window onto green fields", "warm soft daylight"),
 'parlour': ("a Victorian parlour with patterned wallpaper, velvet armchairs, a tea set, gas lamps and stacks of etiquette books", "warm amber lamplight"),
 'study18': ("an 18th-century Dutch physician's study with a globe, anatomy charts, leather books and tall windows onto a canal", "soft warm window light"),
 'lab87': ("a 1980s university psychology lab with a beige computer, tall gas cylinders, breathing masks, an exercise bike and a clipboard", "bright fluorescent light, slightly warm retro tint"),
 'lab': ("a bright modern university research office with desks, charts on the walls and a whiteboard", "bright even light, clean white"),
 'desert': ("an Arizona town street with cacti, low adobe buildings and distant red mountains", "bright sunlight with heat shimmer on one side and cool winter light on the other"),
 'vienna': ("a pleasant Vienna street with ornate cream buildings, a café terrace and leafy trees", "soft mild summer sunlight"),
 'plane': ("inside a military transport plane in flight with an open side door, clouds and sky rushing past", "bright cool daylight, sky-blue tint"),
 'stage': ("the wings of a concert stage with a red velvet curtain, music stands and stage lights beyond", "warm stage spill light with soft shadows"),
 'stadium': ("an athletics stadium with a red running track, starting blocks and crowded stands", "bright daylight, fresh tint"),
 'cafe': ("a busy Italian café with small round tables, an espresso machine, pastries and big windows onto a piazza", "warm daylight, soft amber tint"),
}
SHAKE_AT = ("Too late.", '"You\'re boring me."', "Neither happened.")
FADE_AT = ("A yawn isn't just", "Let's go back", "Fast forward", "In 1755", "One of the most interesting", "Now, be honest", "You can't really stop", "Yawning didn't become", "Now I'm curious")
LOCK = [("All people", FIG),
        ("You", "short tufty black curly hair; outfit fits the scenario: " + OUTFITS['work'] + " in the meeting and office, " + OUTFITS['weekend'] + " at home and at the clinic, " + OUTFITS['bed'] + " in bed"),
        ("Your manager", EP['MANAGER'].split('(', 1)[1].rstrip(')')),
        ("Your coworker", CAST['COWORKER'].split('(', 1)[1].rstrip(')')),
        ("History cast", "same figure style in period clothes: Greek physician (white chiton, grey beard), villagers, Montaigne (white ruff, black cap), Renaissance gentleman (burgundy doublet), young Washington (dark-green coat, ribbon ponytail), Victorian lady (plum dress), de Gorter (powdered wig), Provine (1980s glasses, corduroy jacket)"),
        ("Your dog", EP['DOG'].split('(', 1)[1].rstrip(')')),
        ("Organ characters", "flat cartoon organs with thick dark-plum outlines, true natural colours, big white eyes, thin limbs and small brown shoes; Brain wears a headset, Lungs share a sky-blue scarf (full list in ../CHARACTER_SHEET.md)")]
build(globals())
