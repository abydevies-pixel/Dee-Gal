"""Put the portraits and every shot prompt into one PDF. Run after build_production.py."""
import csv,json,re,pathlib
from xml.sax.saxutils import escape as e
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor as X
from reportlab.lib.styles import ParagraphStyle as PS
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import *
H=pathlib.Path(__file__).parent
F='/usr/share/fonts/truetype/liberation/LiberationSans-'
for n,f in(('L','Regular'),('LB','Bold'),('LI','Italic')): pdfmetrics.registerFont(TTFont(n,F+f+'.ttf'))
pdfmetrics.registerFontFamily('L',normal='L',bold='LB',italic='LI',boldItalic='LB')
R=list(csv.DictReader(open(H/'all_shots.csv',encoding='utf-8-sig')))
V={v['id']:v for v in json.loads((H/'voice_lines.json').read_text())}
head={int(a):b for a,b in re.findall(r'(?m)^(\d+)\. ((?:INT|EXT).*) \([\d.]+ MIN\)$',(H.parent/'screenplay_v3.txt').read_text())}
INK,MUT,ACC=X('#23201c'),X('#6d665c'),X('#a8570a')
T=PS('t',fontName='LB',fontSize=26,leading=32,textColor=INK); SUB=PS('s',fontName='L',fontSize=11.5,leading=17,textColor=INK,spaceAfter=7)
H1=PS('h',fontName='LB',fontSize=16,leading=20,textColor=INK,spaceAfter=3); META=PS('m',fontName='L',fontSize=9,leading=12.5,textColor=MUT)
ID=PS('i',fontName='LB',fontSize=11,leading=14,textColor=ACC,spaceBefore=11,spaceAfter=2); P=PS('p',fontName='L',fontSize=9.5,leading=13,textColor=INK,spaceAfter=3)
VO=PS('v',parent=META,leftIndent=9,textColor=INK); TOC=PS('c',fontName='L',fontSize=9.5,leading=13.4,textColor=INK)
class Doc(BaseDocTemplate):
    def afterFlowable(s,f):
        k=getattr(f,'bm',None)
        if k: s.canv.bookmarkPage(k[0]); s.canv.addOutlineEntry(k[1],k[0],0,True)
def foot(c,d):
    c.setFont('L',8.5); c.setFillColor(MUT); c.drawString(48,28,'There Is Love at Home: image prompts'); c.drawRightString(A4[0]-48,28,str(d.page))
out=H/'There_Is_Love_at_Home_Image_Prompts.pdf'
d=Doc(str(out),pagesize=A4,leftMargin=48,rightMargin=48,topMargin=46,bottomMargin=50,title='There Is Love at Home: Image Prompts',author='Sunflower Movies')
d.addPageTemplates(PageTemplate('a',[Frame(48,50,A4[0]-96,A4[1]-96,0,0,0,0)],onPage=foot))
def h(t,k,o):
    p=Paragraph(e(t),H1); p.bm=(k,o); return p
S={}
for r in R: S.setdefault(int(r['shot_id'][1:3]),[]).append(r)
mins=sum(float(r['seconds']) for r in R)/60
st=[Paragraph('There Is Love at Home',T),Spacer(1,4),Paragraph(f'Image prompts for the full film: {len(R):,} shots, 60 scenes, about {mins:.0f} minutes',SUB),
 Paragraph('<b>1.</b> Make the character portraits first and choose one face for each person.',SUB),
 Paragraph('<b>2.</b> For each shot, copy the prompt and attach the portraits named beside the shot number.',SUB),
 Paragraph('<b>3.</b> Add phone screens, handwriting and signs in the edit, because image tools misspell text.',SUB),
 Spacer(1,8),h('Contents','toc','Contents'),Paragraph('<a href="#cast">Character portraits</a>',TOC)]
link=lambda n:Paragraph(f'<a href="#s{n}">{n}. {e(head[n].title().replace(chr(8217)+"S",chr(8217)+"s").replace(chr(39)+"S",chr(39)+"s"))}</a>',PS('c2',parent=TOC,fontSize=8.5,leading=11))
st+=[Table([[link(n),link(n+30)] for n in range(1,31)],colWidths=[(A4[0]-96)/2]*2,style=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]),PageBreak(),h('Character portraits','cast','Character portraits')]
b=(H/'character_bible.md').read_text()
for n,p in re.findall(r'## (.+?)\n\n\*\*Reference portrait prompt:\*\* (.+)',b): st.append(KeepTogether([Paragraph(e(n),ID),Paragraph(e(p),P)]))
for n,rows in S.items():
    st+=[PageBreak()]
    top=[h(f'Scene {n}',f's{n}',f'Scene {n}: {head[n].title()}'),Paragraph(e(head[n]),META),Paragraph(f"{len(rows)} shots, about {sum(float(r['seconds']) for r in rows)/60:.1f} minutes",META)]
    for i,r in enumerate(rows):
        refs=', '.join(x.title() for x in r['references'].split('; ') if x) or 'no characters'
        c=[Paragraph(f"{r['shot_id'].replace('-shot',' · Shot ')} <font name='L' size='9' color='#6d665c'>&nbsp; {r['seconds']} s &nbsp;|&nbsp; Portraits: {e(refs)}</font>",ID),Paragraph(e(r['image_prompt']),P),Paragraph(f"<b>Movement:</b> {e(r['movement'])}",META)]
        vl=r['voice_lines']
        if 'continues' in vl: c.append(Paragraph(f"<b>Voice:</b> {vl.split()[0]} continues over this shot",META))
        elif vl: c+=[Paragraph(f"<b>{e(V[i2]['character'].title())}:</b> {e(V[i2]['text'])} <font color='#6d665c'>({i2})</font>",VO) for i2 in vl.split()]
        else: c.append(Paragraph('<b>Voice:</b> none',META))
        st.append(KeepTogether((top if i==0 else [])+c))
d.build(st); print(out.name,d.page,'pages')
