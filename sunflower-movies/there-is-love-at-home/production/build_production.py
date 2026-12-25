"""Build the character bible, voice script and shot prompts. Change STYLE to change the look everywhere."""
import json,csv,pathlib,re
H=pathlib.Path(__file__).parent
V=json.loads((H/'voice_lines.json').read_text()); L={v['id']:v for v in V}
STYLE=("photorealistic cinematic film still from a contemporary Nigerian family drama, natural skin texture, true-to-life deep brown skin tones, "
 "soft motivated light, gentle film grain, shallow depth of field, warm restrained colour grade, 16:9 frame, no text, no captions, no watermark")
# key: (name, look, wardrobe default, voice)
C={
'AMARA':("Amara Effiong, 30","a 30-year-old Nigerian woman, slim, oval face, high cheekbones, deep brown skin, large watchful almond eyes, a tiny mole under the left eye, long black braids","plain well-cut clothes in cream, olive and charcoal, small gold studs","Low, controlled, precise. Calabar professional woman, soft Nigerian accent. Short breaths when hurt. Warmth leaks out only when she laughs."),
'DAVID':("David Ekanem, 33","a 33-year-old Nigerian man, tall, broad-shouldered, medium brown skin, open friendly face, short neat beard, low fade haircut, laugh lines","rolled-sleeve cotton shirts in blue and white, a plain steel watch","Warm mid-baritone, unhurried, a smile inside the voice. Soft Nigerian accent. Gets quieter, never louder, when upset."),
'MARGARET':("Margaret Ekanem, 60","a 60-year-old Nigerian woman, full figure, round kind face, warm brown skin, short silver-grey natural hair, reading glasses on a beaded chain","elegant printed boubou gowns in indigo and gold","Rich, slow, rounded. A retired principal: clear diction, gentle authority, dry humour. Nigerian accent."),
'ELIZABETH':("Elizabeth Ekanem-Udo, 36","a 36-year-old Nigerian woman, tall, strong jaw, warm brown skin, tired intelligent eyes, hair in a neat low bun","simple blouses and trousers, or a pressed white nurse's uniform at work","Direct, level alto, brisk. No sugar, but no malice. Nigerian accent."),
'SAMUEL':("Samuel Ekanem, 31","a 31-year-old Nigerian man, lean, medium brown skin, mischievous eyes, clean-shaven, short twists","bright patterned short-sleeve shirts","Quick, playful tenor with comic timing. Drops lower and slower when serious. Nigerian accent."),
'RUTH':("Ruth Ekanem, 26","a 26-year-old Nigerian woman, petite, warm brown skin, dimples, big expressive eyes, short curly afro","colourful casual clothes, a camera strap across her body","Bright, fast, musical. Audibly wounded when hurt. Nigerian accent."),
'BEATRICE':("Beatrice Effiong, 57","a 57-year-old Nigerian woman, thin, upright, deep brown skin, sharp cheekbones like Amara's, deep lines beside the mouth, greying hair under a tightly tied scarf","faded but perfectly pressed wrapper and blouse","Dry, clipped, flat. Statements land like receipts. Almost never raises her voice. Stronger Nigerian accent."),
'TARA':("Tara Udo, 8","an 8-year-old Nigerian girl, round cheeks, warm brown skin, a missing front tooth, two puffs with yellow ribbons","a yellow cotton dress, or a green-checked school uniform","Clear, curious, matter-of-fact child. Never cute on purpose."),
'INE':("Ine, 29","a 29-year-old Nigerian woman, curvy, dark brown skin, bold round glasses, short copper-tinted hair","bold prints with a tape measure round her neck","Lively, teasing, frank. Softens when it matters. Nigerian accent."),
'MRS. ETIM':("Mrs. Etim, 45","a 45-year-old Nigerian woman, composed, medium brown skin, cropped natural hair, calm steady gaze","a plain teal dress and simple pearl earrings","Even, quiet, spacious. Leaves room after every question."),
'MRS. OKON':("Mrs. Okon, 50s","a Nigerian woman in her fifties, short and stout, broad smile, dark brown skin, headscarf tied sideways","mismatched wrapper and T-shirt","Loud, sunny, breathless. Strong Nigerian accent."),
'CHIEF MRS. BASSEY':("Chief Mrs. Bassey, 60s","a Nigerian woman in her sixties, stately, dark brown skin, silver hair in an elegant wrap, coral beads","a tailored burgundy lace outfit","Slow, regal, curious."),
'YOUNG BEATRICE':("Beatrice, 36 (flashback)","a 36-year-old Nigerian woman, thin, upright, deep brown skin, sharp cheekbones, black hair tied back, exhausted eyes","a worn cotton blouse and wrapper","Same voice as Beatrice, slightly lighter."),
'FATHER':("Amara's father, 40s (flashback)","a Nigerian man in his forties, thin moustache, tired eyes, deep brown skin","a short-sleeved office shirt with a pen in the pocket","Distracted, flat, already half out of the room."),
'YOUNG AMARA':("Amara, age 9 (flashback)","a 9-year-old Nigerian girl, slim, oval face, deep brown skin, large watchful eyes, a tiny mole under the left eye, plain cornrows","a faded blue cotton dress","Small, hopeful, careful."),
'TEENAGE AMARA':("Amara, age 16-17 (flashback)","a teenage Nigerian girl, slim, oval face, deep brown skin, large watchful eyes, a tiny mole under the left eye, short plaited hair","a white-and-navy school uniform","Guarded, eager to please."),
}
MINOR={'CLERK':"Helpful, bored office voice.",'CLIENT':"Confident businesswoman on a phone line.",'SUPPLIER':"Busy market trader on a phone line.",'HOTEL MANAGER':"Polished host at a microphone.",'VOICE':"A woman's voice with no face, echoing from above. Same actor as Beatrice.",'EVERYBODY':"Four overlapping, delighted voices: Margaret, Elizabeth, Samuel, Ruth."}
LOC={
'suite':"a modest bridal suite in a Calabar family compound, cream walls, one tall window, an ivory wedding dress hanging beside it",
'reception':"an outdoor Nigerian wedding reception under a white canopy, coral and teal fabrics, round tables, palm trees",
'apt':"a small stylish Calabar apartment sitting room, cream walls, wooden shelf with framed photographs, olive curtains, low coffee table",
'dining':"Margaret's dining room, a long worn wooden table for eight, yellow walls crowded with family photographs, lace curtains, a sideboard with her late husband's framed portrait, a doorway to the kitchen",
'bath':"a small tiled apartment bathroom, white tiles, olive towel",
'bed':"a small apartment bedroom, low wooden bed, rust-coloured bedspread, one bedside lamp",
'kitchen':"a compact modern apartment kitchen, cream cupboards, small refrigerator, narrow counter",
'studio':"a stylish interior design studio in Calabar, fabric rolls on racks, big worktable, tall windows, mood boards",
'child':"a cramped 1990s Nigerian kitchen, green painted walls, a wooden table, a doorway into a brighter room",
'site':"a half-built concrete office block in Calabar, puddles, scaffolding",
'living':"Margaret's sitting room, deep brown sofas with crocheted covers, family photographs, louvred windows",
'beat':"Beatrice's small sitting room, bare pale walls, two hard chairs, a wall clock, everything spotless",
'bkitchen':"Beatrice's narrow kitchen, pale green walls, high shelf of pots, a single tap",
'bdoor':"the front step of Beatrice's small bungalow, metal door, bare bulb",
'oldbed':"Beatrice's plain bedroom, iron bed, one window, folded laundry",
'oldroom':"a tiny childhood bedroom, narrow iron bed, boxes stacked to the window, one bulb",
'car':"the inside of a small grey car",
'market':"a crowded Calabar fabric market, walls of bright folded cloth",
'marina':"the Calabar waterfront, wooden jetty, fishing boats, wide river",
'resto':"an open-air roadside restaurant in Calabar, plastic tables, charcoal grill, passing traffic",
'mkitchen':"Margaret's old-fashioned kitchen, yellow cupboards, terracotta floor tiles, a small radio on the windowsill",
'office':"a calm counsellor's office, pale green walls, grey sofa, a plant, a low table",
'veranda':"the front of Margaret's yellow bungalow, a wide veranda with potted plants and cane chairs, a small yard with a gate",
'board':"a modern hotel boardroom, long polished table, glass walls",
'er':"a Nigerian hospital emergency ward, green curtains, trolleys, nurses' station",
'corridor':"a long Nigerian hospital corridor, pale green walls, plastic chairs, a payment window",
'ward':"a quiet hospital ward, metal bed, monitor, plastic chair, thin curtains",
'flat':"a bachelor's sitting room, big sofa, football on a silent television, shoes on the floor",
'office_block':"the front of a finished modern office block in Calabar with one wide window set in the middle of its concrete wall, a low wall outside",
'lobby':"an elegant hotel lobby, natural wood, woven textures, burnt-orange curtains, a single chair facing the entrance",
'lobbyout':"the paved entrance outside an elegant hotel, glass doors glowing",
}
# scene: (mood, {character: delivery})
M=dict(x.split('|',1) for x in '''1|confrontation, breath held|AMARA=shaking, controlled, dangerous;MARGARET=quiet warning
2|cold tenderness, nerves|AMARA=hopeful, then guarded;BEATRICE=brisk, critical;RUTH=bubbly, sensitive
3|joy, laughter|SAMUEL=playful toast, pauses for laughs;MARGARET=heartfelt, then teasing
4|intimate, sleepy, then a small chill|DAVID=tender, teasing;AMARA=relaxed, later tense
5|warm bustle around one closed person|AMARA=polite, stiff;MARGARET=easy, welcoming;TARA=innocent
6|domestic strain|DAVID=patient, puzzled;AMARA=suspicious, flat
7|private, secretive|DAVID=gentle through a door;AMARA=quiet, almost softened
8|brisk work talk with an edge|INE=amused, then pointed;AMARA=defensive;MARGARET=light, cheerful voice note
9|wariness over a small kindness|AMARA=clipped;DAVID=careful;BEATRICE=accusing, echoing
10|romantic comedy in the rain|AMARA=combative, then surprised;DAVID=mock-formal, charmed
11|cosy, playful, then a sudden hush|SAMUEL=showman;RUTH=eager;AMARA=laughs once, then shuts down;MARGARET=nostalgic
12|midnight suspicion|DAVID=half asleep, tender;AMARA=hollow whisper
13|confrontation met with an apology|AMARA=sharp, shaking;MARGARET=startled, humble;DAVID=apologetic, firm
14|old guilt|BEATRICE=wounded sarcasm;AMARA=tired, dutiful
15|sunny, then awkward|RUTH=cheerful, then stung;AMARA=amused, then cold
16|quiet self-sabotage|AMARA=silent
17|sunset tenderness|AMARA=slow, confessing;DAVID=soft, steady
18|excitement soured by doubt|INE=thrilled, then honest;AMARA=controlled, prickly
19|disarming lunch|SAMUEL=easy, straightforward;AMARA=probing, slowly amused
20|tender comedy|AMARA=wary, then gentle;ELIZABETH=urgent, later exhausted;TARA=solemn, factual
21|a visit full of pinpricks|BEATRICE=needling;DAVID=courteous, then firm;AMARA=tense
22|quiet after the visit|AMARA=torn, vulnerable;DAVID=low, careful
23|unbearable tension, then kindness|MARGARET=calm, hiding hurt;AMARA=hoarse, disbelieving
24|affectionate family planning|RUTH=eager, then uncertain;MARGARET=wise, light;ELIZABETH=practical
25|celebration that breaks|AMARA=rising panic turned to attack;RUTH=apologetic, tearful;MARGARET=steady boundary;DAVID=warning, low
26|marital argument, no shouting|DAVID=tired, firm;AMARA=cornered
27|morning after|RUTH=subdued;MARGARET=clear, loving;DAVID=ashamed
28|careful counselling|MRS. ETIM=measured;AMARA=resistant, then honest;DAVID=earnest
29|a child's honesty, a first apology|TARA=direct;AMARA=humbled;RUTH=polite, hurt
30|remembrance, a test passed|MARGARET=wistful;SAMUEL=fond, comic;AMARA=curious, then alarmed;ELIZABETH=kind, plain
31|poisoned advice, new doubt|BEATRICE=ominous;AMARA=searching
32|triumph crosscut with dread|AMARA=calm, visionary;CHIEF MRS. BASSEY=intrigued
33|medical urgency|ELIZABETH=calm command;BEATRICE=faint, confused;SAMUEL=breathless;DAVID=panicked on a bad line
34|fear and relief|AMARA=breathless, guilty;ELIZABETH=gentle, exact;DAVID=soothing, evasive
35|hushed pre-dawn truth|MARGARET=almost whispering;BEATRICE=weak, suspicious, then bare
36|hushed voices, false cheer|ELIZABETH=urgent, low;DAVID=evasive;MARGARET=too bright;SAMUEL=forced cheer;RUTH=nervous;AMARA=pleasant, cold
37|secret listening, terrible relief|AMARA=whispered, laughing into tears;SAMUEL=worried;DAVID=low, evasive;ELIZABETH=unhappy, frank;MARGARET=concerned, breaking off mid-sentence
38|discovery and betrayal|AMARA=icy, hurt;DAVID=caught, sincere;BEATRICE=bitter
39|the explosion|AMARA=hard, level, then vicious;MARGARET=wounded, quiet authority;RUTH=betrayed, furious;SAMUEL=stunned, hurt;ELIZABETH=fair but angry;DAVID=pleading
40|heartbreak on the steps|DAVID=crying, controlled;AMARA=panicking
41|leaving|FATHER=flat;AMARA=barely a whisper
42|cold welcome|BEATRICE=flat, a flicker of worry
43|brothers at midnight|DAVID=broken, wry;SAMUEL=soft, truthful
44|an emptied table|MARGARET=honest, weary;RUTH=protective
45|a friend tells the truth|INE=blunt, loving;AMARA=numb, then breaking
46|seeing the pattern from outside|BEATRICE=dismissive, later secretly happy;AMARA=dawning realisation;MRS. OKON=cheerful, then hurt
47|discovery alone|AMARA=wondering whisper
48|the truth, overheard|AMARA=eyes wet, barely breathing;MARGARET=tired, certain, full of love;RUTH=small, worn out;DAVID=anxious, loving;ELIZABETH=firm;SAMUEL=quiet;TARA=innocent, practical
49|breakthrough|AMARA=raw, slow;MRS. ETIM=very gentle
50|mother and daughter, finally|AMARA=calm, brave;BEATRICE=defensive, then breaking as she sees herself
51|reconciliation, honest and unhurried|AMARA=plain, steady, no excuses;DAVID=hurt, loving
52|a proud woman confesses|BEATRICE=rehearsed, then breaking;MARGARET=still, very gentle
53|the apology, and an old mystery solved|AMARA=trembling, direct;MARGARET=honest, tender
54|facing everyone|AMARA=humble, clear;ELIZABETH=frank;SAMUEL=gentle humour;RUTH=guarded;MARGARET=warm, dry
55|victory shared|AMARA=joyful;INE=ecstatic;DAVID=booming with pride;RUTH=cautious, professional
56|ordinary happiness|AMARA=easy, surprised at herself;MARGARET=light;DAVID=hopeful comedy
57|pride and homecoming|AMARA=open;RUTH=moved;SAMUEL=teasing;BEATRICE=stiff, curious;MRS. OKON=gleeful
58|public celebration, small thaw|AMARA=self-assured;MARGARET=gracious;BEATRICE=reluctant, sincere at the end
59|a place at the table|MARGARET=tender;SAMUEL=theatrical;AMARA=unguarded
60|peace|AMARA=soft, happy;DAVID=loving, amused;MARGARET=moved'''.split('\n'))
rows=[]
for v in V:
    mood,ds=M[str(v['scene'])].split('|'); d=dict(x.split('=') for x in ds.split(';'))
    dirn=', '.join(x for x in (v['cue'],d.get(v['character'],mood)) if x)
    if v['source']=='phone or memory': dirn+=' (filtered: phone line, voice note or memory echo)'
    if v['source']=='off screen': dirn+=' (muffled, from another room)'
    rows.append([v['id'],v['character'],dirn,v['text'],round(max(1,len(v['text'].split())/140*60),1)])
with open(H/'voice_script.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['line_id','character','direction','text','est_seconds']); w.writerows(rows)
# ---- bible
b=['# There Is Love at Home: character and voice bible','',
 'Everyone here is fictional. Generate the reference portrait first, pick one, and attach that image to every shot the character is in. Text prompts alone will not keep a face the same.','',
 f'**Style lock:** {STYLE}','']
for k,(n,look,wd,vo) in C.items():
    c=sum(v['character']==k for v in V); ch=sum(len(v['text']) for v in V if v['character']==k)
    b+=[f'## {n}','',f'**Reference portrait prompt:** Character reference, front view and three-quarter view, chest up, neutral expression, plain grey background. {look[0].upper()+look[1:]}, wearing {wd}. Style: {STYLE}','',f'**Voice:** {vo}','',f'**Lines:** {c} ({ch:,} characters)','']
b+=['## Small voice parts','']+[f'- **{k.title()}:** {v}' for k,v in MINOR.items()]
(H/'character_bible.md').write_text('\n'.join(b)+'\n')
# ---- shots
WEAR={(2,'AMARA'):'an ivory silk robe, bridal makeup half finished',(2,'RUTH'):'a teal bridesmaid dress',(2,'BEATRICE'):'a stiff bronze lace outfit and headtie',
(3,'AMARA'):'a delicate ivory wedding dress',(3,'DAVID'):'an embroidered white traditional outfit with coral beads',(3,'MARGARET'):'a gold lace gown and teal headtie',(3,'SAMUEL'):'a teal embroidered outfit',(3,'BEATRICE'):'a stiff bronze lace outfit and headtie',(3,'RUTH'):'a teal bridesmaid dress',(3,'ELIZABETH'):'a teal lace gown',
(4,'AMARA'):'an oversized white T-shirt, bridal makeup still on',(4,'DAVID'):'a white vest and the trousers of his wedding outfit',
(5,'AMARA'):'a buttoned cream blouse and charcoal skirt',(5,'DAVID'):'a rolled-sleeve pale blue shirt',(5,'MARGARET'):'an indigo and gold boubou',(5,'ELIZABETH'):'a simple rust blouse',(5,'SAMUEL'):'a bright patterned short-sleeve shirt',(5,'RUTH'):'an orange sundress',(5,'TARA'):'a yellow cotton dress',
(1,'AMARA'):'a sharp charcoal dress buttoned to the neck',(1,'DAVID'):'a white rolled-sleeve shirt',(1,'MARGARET'):'a deep green printed boubou',(1,'ELIZABETH'):'a navy blouse',(1,'SAMUEL'):'a patterned short-sleeve shirt',(1,'RUTH'):'a mustard dress',(1,'TARA'):'a yellow cotton dress'}
SC={1:('dining','hard bright Sunday light, deep shadows'),2:('suite','soft golden morning window light'),3:('reception','bright late-afternoon sun through white canopy'),4:('apt','one warm lamp at night, wedding clothes over the chairs'),5:('dining','bright Sunday noon light through lace')}
FR={'W':'Wide shot','M':'Medium shot','MC':'Medium close-up','C':'Close-up','X':'Extreme close-up','2':'Medium two-shot','G':'Medium group shot','O':'High-angle shot','I':'Insert shot','P':'Point-of-view shot','L':'Low-angle medium shot'}
MV={'W':'Very slow push in','M':'Slow drift','MC':'Slow push in','C':'Static, slight breath of movement','X':'Static','2':'Static','G':'Slow drift','O':'Slow descend','I':'Slow push in','P':'Hold still','L':'Slow push in'}
AB={'A':'AMARA','D':'DAVID','M':'MARGARET','E':'ELIZABETH','S':'SAMUEL','R':'RUTH','B':'BEATRICE','T':'TARA','I':'INE','ME':'MRS. ETIM','MO':'MRS. OKON','CB':'CHIEF MRS. BASSEY','YB':'YOUNG BEATRICE','F':'FATHER','YA':'YOUNG AMARA','TA':'TEENAGE AMARA'}
shots=[];cnt={}
def secs(ids): return round(max(3,sum(len(L[i]['text'].split()) for i in ids)/140*60+.8*len(ids)+.5),1)
def shot(s,fr,cs,desc,ids,mv,loc,li,wear,sec=None,cont=None):
    cnt[s]=cnt.get(s,0)+1
    who='. '.join(f"{C[c][0].split(',')[0]}: {C[c][1]}, wearing {wear.get(c,C[c][2])}" for c in cs)
    shots.append(dict(id=f'S{s:02d}-shot{cnt[s]:02d}',scene=s,ids=ids,cont=cont,move=mv,refs=cs,sec=sec or secs(ids),
      prompt=f"{fr}. {desc}. "+(who+'. ' if who else '')+f"Setting: {LOC[loc]}. Light: {li}. Style: {STYLE}"))
def rng(s,ls):
    ids=[]
    for p in filter(None,ls.split(',')):
        a,_,z=p.partition('-'); ids+=[f'S{s:02d}-{i:03d}' for i in range(int(a),int(z or a)+1)]
    for i in ids: assert i in L,i
    return ids
for l in (H/'shots_01-05.txt').read_text().split('\n'):
    if not l.strip(): continue
    s,fr,ch,desc,ls,mv=[x.strip() for x in l.split('|')]; s=int(s)
    shot(s,fr,[c for c in ch.split(',') if c],desc,rng(s,ls),mv,*SC[s],{c:w for (n,c),w in WEAR.items() if n==s})
def wardrobe(t):
    if t=='@1': return {c:w for (n,c),w in WEAR.items() if n==1}
    return {AB[k]:v for k,v in (x.split(':',1) for x in t.split(';') if x)}
def feel(s,c):
    m,d=M[str(s)].split('|'); return dict(x.split('=') for x in d.split(';')).get(c,'quiet, attentive, eyes full')
def listener(s,cs,sp):
    o=[c for c in cs if c!=sp]; return o[0] if o else None
for l in (H/'shots_06-60.txt').read_text().split('\n'):
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    if p[0][0]=='=': s=int(p[0][1:]); loc,li,wear=p[1],p[2],wardrobe(p[3]); continue
    if p[0][0]=='@': loc,li,wear=p[0][1:],p[1],wardrobe(p[2]); continue
    k,ch,desc,ls=p; cs=[AB[c] for c in ch.split(',') if c]; ids=rng(s,ls); g=(loc,li,wear)
    # keep the written shot to about 9 seconds, then cut to the speakers
    head=ids[:1]
    while len(head)<len(ids) and secs(ids[:len(head)+1])<=9: head=ids[:len(head)+1]
    groups=[head]; rest=ids[len(head):]
    while rest:
        sp=L[rest[0]]['character']; n=1
        while n<len(rest) and secs(rest[:n+1])<=7: n+=1
        groups.append(rest[:n]); rest=rest[n:]
    for gi,q in enumerate(groups):
        first=L[q[0]] if q else None; sp=first['character'] if q else None
        if gi==0: f,c2,d2,m2=FR[k],cs,desc,MV[k]
        else:
            off=first['source']!='on screen' or sp not in C
            if off:
                w=cs[0]; f,c2,d2,m2='Close-up',[w],f"{C[w][0].split(',')[0].split()[0]} listens, {feel(s,w)}",'Static'
            else:
                nm=C[sp][0].split(',')[0]; nm=nm if nm.startswith(('Mrs','Chief')) else nm.split()[0]
                ot=listener(s,cs,sp); f='Over-the-shoulder close-up' if ot else 'Close-up'
                c2,m2=[sp],MV['C']; d2=f"{nm} speaks to someone just off camera; expression: {feel(s,sp)}"
        t=secs(q) if q else 4
        lis=listener(s,cs,sp) if q else None
        if t>13:
            # a long speech: cut between speaker and listener while the voice continues
            n=-(-t//8); n=int(n); part=round(t/n,1)
            shot(s,f,c2,d2,q,m2,*g,sec=part)
            for z in range(1,n):
                who=lis if (z%2 and lis) else (sp if sp in cs else (cs[0] if cs else None))
                if who is None: shot(s,'Slow detail shot',[],desc,[],'Slow drift',*g,sec=part,cont=q[-1]); continue
                nm=C[who][0].split(',')[0]; nm=nm if nm.startswith(('Mrs','Chief')) else nm.split()[0]
                verb='speaks' if who==sp and first['source']=='on screen' else 'listens without interrupting'
                shot(s,'Tight close-up' if z%2==0 or not lis else 'Close-up',[who],f"{nm} {verb}; expression: {feel(s,who)}",[],'Very slow push in',*g,sec=part,cont=q[-1])
        else: shot(s,f,c2,d2,q,m2,*g,sec=t)
assert all(v['character'] in C or v['character'] in MINOR for v in V)
assert set(M)=={str(i) for i in range(1,61)}
used=[i for x in shots for i in x['ids']]; want=[v['id'] for v in V]
assert used==want,(sorted(set(want)-set(used)),[(a,b) for a,b in zip(used,want) if a!=b][:3])
for f in H.glob('shot_prompts*.*'): f.unlink()
D=H/'shot_prompts'; D.mkdir(exist_ok=True)
for lo,hi in ((1,14),(15,31),(32,41),(42,60)):
    part=[x for x in shots if lo<=x['scene']<=hi]
    o=[f'# Shot prompts: scenes {lo} to {hi}','',f"{len(part)} shots, about {sum(x['sec'] for x in part)/60:.0f} minutes. Attach the reference portrait of each character named in a shot. Add phone screens, handwriting and signs in the edit, because image tools misspell text.",'']
    for x in part:
        if x['id'].endswith('shot01'): o+=[f"# Scene {x['scene']}",'']
        o+=[f"## {x['id']} ({x['sec']} s)",'',f"**Image prompt:** {x['prompt']}",'',f"**Movement:** {x['move']}",'',f"**References:** {', '.join(C[c][0].split(',')[0] for c in x['refs']) or 'none'}",'']
        if x['ids']: o+=['**Voice:**','']+[f"- `{i}` {L[i]['character'].title()}: {L[i]['text']}" for i in x['ids']]+['']
        else: o+=[f"**Voice:** `{x['cont']}` continues over this shot" if x['cont'] else '**Voice:** none, music and room sound','']
    (D/f'scenes_{lo:02d}-{hi:02d}.md').write_text('\n'.join(o))
with open(H/'all_shots.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['shot_id','seconds','image_prompt','movement','references','voice_lines'])
    for x in shots: w.writerow([x['id'],x['sec'],x['prompt'],x['move'],'; '.join(x['refs']),' '.join(x['ids']) or (x['cont']+' (continues)' if x['cont'] else '')])
print(len(shots),'shots',round(sum(x['sec'] for x in shots)/60,1),'min; max',max(x['sec'] for x in shots),'>14s:',sum(x['sec']>14 for x in shots),'auto:',sum('off camera' in x['prompt'] or 'listens' in x['prompt'] for x in shots))
