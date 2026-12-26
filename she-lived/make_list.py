from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
W = {
1:("Nangeli","Kerala, India, early 1800s","By local tradition, cut off her breasts in protest at the 'breast tax' on lower-caste women; her husband threw himself on her pyre."),
2:("Rukhmabai","India, 1864–1955","Married at 11, refused to live with her husband and fought him in court; the case fed into the 1891 Age of Consent Act. Became a doctor."),
3:("Anandibai Joshi","India, 1865–1887","Married at 9, lost a baby at 14, sailed to America and became one of the first Indian women doctors; died at 21."),
4:("Qiu Jin","China, 1875–1907","Unbound her feet, wore men's clothes, fought foot-binding; executed for revolution."),
5:("Pandita Ramabai","India, 1858–1922","Widowed Sanskrit scholar who opened a refuge and school for shunned child widows."),
6:("Savitribai Phule","India, 1831–1897","One of India's first female teachers; carried a spare sari because people threw dung at her."),
7:("Tarabai Shinde","India, 1882","Wrote one of India's first feminist texts comparing how society judged men and women."),
8:("Huda Sha'arawi","Egypt, 1923","Removed her face veil in public at a Cairo train station."),
9:("Efua Dorkenoo","Ghana and UK","Lifelong campaigner against FGM who made it a global issue."),
10:("Elizabeth Freeman","USA, 1781","Heard 'all men are born free', sued for her freedom and won, helping end slavery in Massachusetts."),
11:("Margaret Garner","USA, 1856","Escaped slave who, when cornered, chose death for her daughter over slavery; inspired Beloved."),
12:("Harriet Jacobs","USA","Hid about seven years in a crawl space too low to stand in, to escape her enslaver."),
13:("Ellen Craft","USA, 1848","Escaped slavery disguised as a white male planter, her husband posing as her servant."),
14:("Elizabeth Jennings Graham","New York, 1854","Thrown off a whites-only streetcar 100 years before Rosa Parks; sued and won. Her lawyer later became president."),
15:("Claudette Colvin","USA, 1955","Refused to give up her bus seat at 15, months before Rosa Parks; record cleared in 2021."),
16:("Fannie Lou Hamer","USA","Sterilised without consent, turned that rage into civil rights leadership."),
17:("Caroline Norton","UK, 1830s","Kept from her children by her husband; her campaign changed British custody law."),
18:("Anna Göldi","Switzerland, 1782","One of the last 'witches' executed in Europe; officially cleared in 2008."),
19:("Mary Prince","Bermuda and UK, 1831","First woman to publish an account of slavery in Britain, fuelling abolition."),
20:("Truganini","Tasmania, 1800s","Lived through the near-destruction of her people; her bones were displayed against her wishes for about 100 years."),
21:("Sophia Duleep Singh","UK","Indian princess and goddaughter of Queen Victoria who became a militant suffragette."),
22:("Begum Rokeya","Bengal, 1905","In purdah, wrote Sultana's Dream, a sci-fi story where men are kept indoors."),
23:("Kusunose Kita","Japan, 1878","Argued that paying taxes meant she should vote; 'mother of women's suffrage' in Japan."),
24:("Kate Sheppard","New Zealand, 1893","Her petition was unrolled across Parliament; New Zealand became the first country to give women the vote."),
25:("Mary Slessor","Scotland and Nigeria","Mill girl who went to Calabar and helped end the killing of twins."),
26:("Cartimandua","Britain, 1st century AD","Queen who divorced her husband for his armour-bearer; her ex went to war over it."),
27:("Nwanyeruwa","Nigeria, 1929","Quarrel with a census man over her goats grew into the Aba Women's War."),
28:("Funmilayo Ransome-Kuti","Nigeria, 1940s","Led market women in a tax revolt that forced a king to step down."),
29:("Yaa Asantewaa","Ghana, 1900","Led the war to protect the Golden Stool when the men hesitated."),
30:("Mbuya Nehanda","Zimbabwe, 1898","Spirit medium hanged by colonists; 'my bones will rise again'."),
31:("Bartolina Sisa","Bolivia, 1781","Aymara uprising leader; Indigenous Women's Day marks her execution."),
32:("Minerva Mirabal","Dominican Republic, 1960","Defied a dictator with her sisters and was murdered; their date became the UN day against violence towards women."),
33:("Yu Gwan-sun","Korea, 1919","Organised an independence protest at 16, died in prison at 17."),
34:("Kanno Sugako","Japan, 1911","Journalist and anarchist, the only woman executed in the treason case."),
35:("Lalla Fatma N'Soumer","Algeria, 1850s","Led the resistance against French conquest."),
36:("Dihya, 'the Kahina'","North Africa, 7th century","Berber warrior queen who resisted the Arab conquest."),
37:("Trưng Trắc","Vietnam, AD 40","With her sister drove out the Chinese and ruled as queen."),
38:("Lady Triệu","Vietnam, 3rd century","Rebel leader said to ride into battle on an elephant."),
39:("Policarpa Salavarrieta","Colombia, 1817","Independence spy who taunted her firing squad."),
40:("Olympe de Gouges","France, 1791","Wrote the Declaration of the Rights of Woman; guillotined two years later."),
41:("Te Puea Hērangi","New Zealand","Māori leader who rebuilt her community and resisted conscription."),
42:("Zitkala-Ša","USA","Survived a boarding school built to erase Native culture, then co-wrote the first Native American opera."),
43:("Sarah Winnemucca","USA","First Native American woman to publish an autobiography."),
44:("Kittur Chennamma","India, 1824","Queen who fought the British decades before the Rani of Jhansi."),
45:("Rani Velu Nachiyar","India, 1780","Beat the British and won back her kingdom; the Kuyili legend adds a twist."),
46:("Lise Meitner","Austria and Sweden","Explained nuclear fission; the 1944 Nobel went to Otto Hahn."),
47:("Chien-Shiung Wu","China and USA","Ran the experiment that overturned a law of physics; two men took the Nobel."),
48:("Nettie Stevens","USA, 1905","Discovered X and Y chromosomes decide sex; textbooks credited men."),
49:("Esther Lederberg","USA","Genetics pioneer; her husband took the Nobel."),
50:("Marthe Gautier","France, 1959","Found the cause of Down syndrome; a male colleague got the credit."),
51:("Alice Ball","USA","Created the best leprosy treatment of her time, died at 24; a man published her work."),
52:("Margaret Knight","USA, 1871","Invented a paper-bag machine and beat the man who stole it in court."),
53:("Elizabeth Magie","USA, 1904","Invented the game that became Monopoly; a man sold it and got rich."),
54:("Martha Coston","USA, 1859","Perfected signal flares but patented them in her late husband's name."),
55:("Cecilia Payne-Gaposchkin","UK and USA, 1925","Discovered what stars are made of, was told she was wrong, then a man published it."),
56:("Jocelyn Bell Burnell","UK","Discovered pulsars as a student; her supervisor won the Nobel."),
57:("Trotula of Salerno","Italy, 12th century","Medieval woman doctor later claimed by scholars to be a man."),
58:("Mileva Marić","Serbia and Switzerland","Einstein's first wife; how much she contributed is still debated."),
59:("Hertha Ayrton","UK","Inventor whose work had to be presented to the Royal Society by a man."),
60:("Henrietta Lacks","USA","Cells taken without consent built an industry; her family got nothing for decades."),
61:("Khutulun","Mongol Empire","Wrestler princess who would only marry a man who could beat her; said to have won thousands of horses."),
62:("Fu Hao","China, about 1200 BC","Queen and general whose untouched tomb was found in 1976."),
63:("Tomyris","Central Asia","Queen who, per Herodotus, defeated and killed Cyrus the Great."),
64:("Artemisia I of Caria","Persian Empire","Naval commander; Xerxes said 'my men have become women'."),
65:("Zenobia","Palmyra","Rebelled against Rome and built her own empire."),
66:("Shajar al-Durr","Egypt, 13th century","Hid her husband's death to win a war against the Crusaders, then ruled."),
67:("Razia Sultana","Delhi, 1230s","Only woman to rule the Delhi Sultanate; insisted on 'sultan'."),
68:("Mai Bhago","Punjab, 1705","Shamed deserting soldiers into returning and led them into battle."),
69:("Jeanne de Clisson","France, 1340s","After her husband's execution, became a pirate hunting French ships."),
70:("Zheng Yi Sao","China, early 1800s","Commanded tens of thousands of pirates and retired on her own terms."),
71:("Laskarina Bouboulina","Greece, 1820s","Widow who became an admiral in the war of independence."),
72:("Nadezhda Durova","Russia","Disguised as a man, fought as a cavalry officer against Napoleon."),
73:("Juana Azurduy","Bolivia","Guerrilla commander who lost four children to the war and kept fighting."),
74:("Lozen","Apache, USA","Warrior and seer believed to sense where the enemy was."),
75:("Nawi","Dahomey (Benin)","Last known Agojie woman soldier, died in 1979."),
76:("Taytu Betul","Ethiopia, 1896","Empress who helped defeat Italy at Adwa."),
77:("Malalai of Maiwand","Afghanistan, 1880","Rallied troops at Maiwand; a national heroine."),
78:("Manuela Sáenz","Ecuador","Saved Bolívar from assassination; 'Liberator of the Liberator'."),
79:("Enheduanna","Mesopotamia, about 2300 BC","The first named author in history."),
80:("Fatima al-Fihri","Morocco, 859","Founded what is often called the world's oldest existing university."),
81:("Hipparchia of Maroneia","Greece","Gave up wealth to live on the streets as a philosopher."),
82:("Ban Zhao","China, 1st century","Finished a dynastic history yet wrote a guide teaching women obedience."),
83:("Wang Zhenyi","China, 1700s","Self-taught astronomer who explained eclipses."),
84:("Heo Nanseolheon","Korea, 1500s","Poet who asked for her work to be burned; her brother saved some."),
85:("Nana Asma'u","Sokoto, Nigeria, 1800s","Scholar who trained a network of women teachers."),
86:("Christine de Pizan","France, 1405","Europe's first professional woman writer, who wrote back at men who mocked women."),
87:("Sor Juana Inés de la Cruz","Mexico","Nun and genius eventually silenced by the Church."),
88:("Phillis Wheatley","USA, 1772","Enslaved poet who had to prove to 18 men she wrote her own poems."),
89:("Hatshepsut","Egypt","Successful pharaoh whose successor tried to erase her."),
90:("Hypatia","Egypt","Remembered for her murder; the real story is what she taught."),
91:("Agnodice","Greece","Said to have disguised herself as a man to practise medicine; may be legend."),
92:("Artemisia Gentileschi","Italy, 1612","Tortured with thumbscrews during her own rape trial, then painted her revenge."),
93:("Grace O'Malley","Ireland, 1593","Pirate queen who met Elizabeth I and refused to bow."),
94:("Irena Sendler","Poland","Smuggled about 2,500 children out of the Warsaw Ghetto; nearly forgotten."),
95:("Lyudmila Pavlichenko","USSR","Sniper who toured America and was asked about her make-up."),
96:("Noor Inayat Khan","India and UK","Princess, children's author and spy executed at Dachau."),
97:("Mary Seacole","Jamaica and UK","Nursed soldiers at the Crimean front; overshadowed for 150 years."),
98:("Rabia al-Adawiyya","Iraq, 8th century","Former slave who became a great Sufi mystic."),
99:("Moremi Ajasoro","Yoruba legend","Queen who let herself be captured to learn the enemy's secrets."),
100:("Queen Amina of Zazzau","Nigeria, 16th century","Warrior queen whose walls still carry her name."),
101:("Kaʻahumanu","Hawaii, 1819","Ate with men, breaking a sacred taboo, and helped end the kapu system."),
102:("Liliʻuokalani","Hawaii","Last queen of Hawaii, overthrown and imprisoned in her own palace."),
103:("Bridget Cleary","Ireland, 1895","Burned by her husband, who believed she was a fairy changeling."),
104:("Táhirih","Persia, 1848","Unveiled in public and was executed four years later."),
105:("Kimpa Vita","Kingdom of Kongo, 1706","Young prophet who led a movement and was burned at the stake."),
106:("Mekatilili wa Menza","Kenya, 1913","Led the Giriama against British rule."),
107:("Muthoni wa Kirima","Kenya","Mau Mau field marshal who vowed not to cut her dreadlocks until independence."),
108:("Mantatisi","Southern Africa, 1820s","Warrior queen who led her people through war."),
109:("Queen Idia","Benin Kingdom","Queen mother behind the famous ivory mask."),
110:("Sayyida al-Hurra","Morocco, 1500s","Pirate queen of the Mediterranean."),
111:("Arwa al-Sulayhi","Yemen","Ruled for decades; the Friday sermon was said in her name."),
112:("Kösem Sultan","Ottoman Empire","Effectively ran the empire for decades before being murdered."),
113:("Izumo no Okuni","Japan, about 1603","Created kabuki, then women were banned from performing it."),
114:("Kim Man-deok","Korea, 1795","Jeju merchant who spent her fortune feeding the island in a famine."),
115:("Seondeok of Silla","Korea","First reigning queen in Korean history."),
116:("Princess Pingyang","China, Tang dynasty","Raised her own 'Army of the Lady'."),
117:("Liang Hongyu","China, Song dynasty","Drummed battle signals for her troops under fire."),
118:("Sophie Germain","France","Mathematician who wrote to scholars as 'Monsieur LeBlanc'."),
119:("Émilie du Châtelet","France","Translated Newton; remembered mostly as Voltaire's lover."),
120:("Elena Cornaro Piscopia","Italy, 1678","First woman known to earn a doctorate."),
121:("Milunka Savić","Serbia","Disguised as a man, became one of the most decorated women soldiers."),
122:("Mary Whiton Calkins","USA","Completed a Harvard PhD and was refused the degree."),
123:("Ida Noddack","Germany","Suggested nuclear fission years early and was ignored."),
124:("Mary Sherman Morgan","USA","Invented the rocket fuel behind America's first satellite, with almost no credit."),
125:("Candace Pert","USA","Discovered the opiate receptor; her boss got a major prize."),
126:("Mary Edwards Walker","USA","Only woman awarded the Medal of Honor; arrested for wearing trousers."),
127:("Rebecca Lee Crumpler","USA, 1864","First Black woman in the US to earn a medical degree."),
128:("Mary Ann Shadd Cary","Canada, 1853","First Black woman in North America to publish a newspaper."),
129:("Elizabeth Packard","USA, 1860","Committed to an asylum by her husband for disagreeing, then changed the laws."),
130:("Tituba","Salem, 1692","Enslaved woman among the first accused in the witch trials."),
}

CULT = [
("C1","Foot-binding (China)","Oh no","Girls' feet broken and bound for about a thousand years; some women alive in the 2000s still had bound feet."),
("C2","The scold's bridle (Britain)","Oh no","An iron cage locked over a woman's head, a metal bit on her tongue, as punishment for 'nagging'."),
("C3","Wife selling (England)","Oh no","Husbands led wives to market on a halter and sold them, into the 1800s."),
("C4","Coverture (England and USA)","Oh no","Once married, a woman legally stopped existing; property, wages and children were her husband's."),
("C5","The Magdalene Laundries (Ireland)","Oh no","'Fallen women' locked away doing unpaid labour; the last one closed in 1996."),
("C6","Chhaupadi (Nepal)","Oh no","Women banished to huts during their periods; banned 2005, criminalised 2017, still practised."),
("C7","Leblouh (Mauritania)","Oh no","Girls force-fed to become plump enough for marriage."),
("C8","Trokosi (Ghana and Togo)","Oh no","Girls given to shrines to atone for a relative's crime."),
("C9","Bride kidnapping (Kyrgyzstan)","Oh no","Women snatched off the street and pressured into marriage; illegal but still practised."),
("C10","Breast ironing (Cameroon)","Oh no","Mothers flatten daughters' chests with hot stones, believing it protects them."),
("C11","Sati (India)","Oh no","Widows burned on their husbands' funeral pyres, and how it was banned in 1829."),
("C12","Witch hunts (Europe)","Oh no","Tens of thousands executed, most of them women: who was accused, and why."),
("C13","'Hysteria' and the asylum (Victorian era)","Oh no","Husbands could have inconvenient wives committed."),
("C14","Comfort women (WWII Asia)","Oh no","Women forced into military brothels, and the decades-long fight for an apology."),
("C15","The Radium Girls (USA)","Oh no","Factory workers told to lick radium-painted brushes, who glowed and then died."),
("C16","The Mosuo (China)","Wow","'The kingdom of women': no husbands, and 'walking marriages' where partners visit at night."),
("C17","The Minangkabau (Indonesia)","Wow","The world's largest matrilineal society; homes and land pass mother to daughter."),
("C18","The Khasi (India)","Wow","The youngest daughter inherits everything."),
("C19","Haudenosaunee Clan Mothers (Iroquois)","Wow","Women chose chiefs and could remove them; they inspired early American suffragists."),
("C20","The Agojie (Dahomey)","Wow","A real all-female army that terrified European soldiers."),
("C21","The Haenyeo (Jeju, Korea)","Wow","Women free-divers, some in their 80s, who were their families' breadwinners."),
("C22","Nüshu (China)","Wow","A secret script only women could read, passed between 'sworn sisters' for centuries."),
("C23","Women in ancient Egypt","Wow","Could own property, sign contracts, divorce and sue, thousands of years ago."),
("C24","Spartan women","Wow","Owned much of the land, trained athletically, and were mocked by other Greeks for their freedom."),
("C25","The Kandakes of Kush (Sudan)","Wow","Warrior queens, one of whom faced down Rome."),
("C26","Scythian warrior women","Wow","Women buried with weapons, possibly the real Amazons."),
("C27","The Tuareg (Sahara)","Wow","Men wear the veil, women own the tents, and divorce is celebrated with a party."),
("C28","Divorce temples (Edo Japan)","Wow","A wife could run to a temple and, after about two years, be legally divorced."),
("C29","The Lex Oppia protest (Rome, 195 BC)","Wow","Women flooded the streets until a law restricting them was repealed."),
("C30","The Beguines (medieval Europe)","Wow","Communities of independent women living without husbands or nuns' vows."),
("C31","Bletchley Park (WWII Britain)","Wow","About three-quarters of the codebreaking staff were women."),
("C32","Albania's sworn virgins","What the","Women who swore celibacy and then lived legally and socially as men."),
("C33","'Sitting on a man' (Igbo, Nigeria)","What the","Women surrounded an abusive man's hut, singing insults and banging on it until he apologised."),
("C34","Husband-and-wife trial by combat (medieval Germany)","What the","Fencing manuals show the husband waist-deep in a pit with one arm tied, the wife with a stone in a sack."),
("C35","Ghost marriage (China)","What the","Women who died unmarried were married off after death, sometimes to dead men."),
("C36","Chastity belts","What the","Mostly a myth: who invented the story, and why everyone still believes it."),
("C37","Ohaguro (Japan)","What the","Blackened teeth as the height of beauty, for men too in some periods."),
("C38","Venetian chopines","What the","Platform shoes up to about 50 cm tall; women needed servants to walk."),
("C39","Victorian beauty","What the","Arsenic wafers, belladonna eye drops and lead make-up: beauty that could kill."),
("C40","Medieval hairlines","What the","Women plucked their foreheads bald to look more beautiful."),
("C41","Fattening rooms (Efik, Nigeria)","What the","Brides spent weeks resting and eating, then were celebrated as a mark of status."),
("C42","The 'wandering womb' (ancient Greece)","What the","Doctors believed the womb roamed the body, and treated it with smells."),
("C43","The Vestal Virgins (Rome)","What the","Priestesses buried alive if they broke their vow."),
("C44","The leap year proposal","What the","The legend that women may propose on 29 February, and where it really came from."),
("C45","The Babylonian marriage auction","What the","Herodotus claimed brides were auctioned and the money given to the plainest. Is it true?"),
("C46","Tang dynasty China","Era","Women played polo, rode horses and wore men's clothes, and one became emperor."),
("C47","Heian Japan","Era","Court women wrote Japan's great literature while men wrote in Chinese."),
("C48","The Sultanate of Women (Ottoman Empire)","Era","About 130 years when women effectively ran the empire."),
("C49","Song dynasty China","Era","Foot-binding spread and widows were rewarded for never remarrying."),
("C50","The Abbasid qiyan (Baghdad)","Era","Enslaved singing girls who became the celebrated poets and stars of their age."),
("C51","Viking women","Era","Could divorce, own land and run farms, plus the 'shieldmaiden' debate."),
("C52","Medieval Wales","Era","The laws of Hywel Dda gave women divorce and property rights ahead of England."),
("C53","Joseon Korea","Era","Women hid under cloaks in public, yet some ran businesses behind the scenes."),
]
PICKS=[1,2,3,11,20,22,24,27,28,33,37,38,42,45,48,49,51,53,54,57,62,66,67,68,71,75,76,77,79,80,82,88,89,90,92,93,94,99,100]
BACK=[n for n in W if n not in PICKS]
PLUM=RGBColor(0x6B,0x2D,0x5C)
d=Document()
st=d.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(10)
for s in d.sections: s.left_margin=s.right_margin=Cm(1.8); s.top_margin=s.bottom_margin=Cm(1.6)
def shade(cell,hexc):
    tc=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),hexc); tc.append(sh)
def table(nums):
    t=d.add_table(rows=1,cols=4); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for c,h in zip(t.rows[0].cells,["#","Woman","Place and era","Story angle"]):
        c.text=''; r=c.paragraphs[0].add_run(h); r.bold=True; r.font.color.rgb=RGBColor(255,255,255); shade(c,'6B2D5C')
    for n in nums:
        name,place,angle=W[n]; row=t.add_row().cells
        row[0].text=str(n); row[1].text=''; rr=row[1].paragraphs[0].add_run(name); rr.bold=True; row[2].text=place; row[3].text=angle
    for row in t.rows:
        for c,w in zip(row.cells,[Cm(1.1),Cm(3.8),Cm(3.6),Cm(9.0)]): c.width=w
h=d.add_heading('She Lived — Story List',0); h.runs[0].font.color.rgb=PLUM
d.add_paragraph('Numbers stay fixed, so you can ask for any woman by number. Legends and debated stories are marked in the angle.')
x=d.add_heading(f'List 1: Chosen ({len(PICKS)} women)',1); x.runs[0].font.color.rgb=PLUM
table(PICKS)
d.add_page_break()
x=d.add_heading(f'List 2: Backlog ({len(BACK)} women)',1); x.runs[0].font.color.rgb=PLUM
table(BACK)
d.add_page_break()
x=d.add_heading(f'List 3: Cultures, eras and dynasties ({len(CULT)} topics)',1); x.runs[0].font.color.rgb=PLUM
d.add_paragraph('Reaction: Oh no = terrible, Wow = amazing, What the = bizarre, Era = whole era or dynasty.')
t=d.add_table(rows=1,cols=4); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for c,h in zip(t.rows[0].cells,["#","Topic","Reaction","Hook"]):
    c.text=''; r=c.paragraphs[0].add_run(h); r.bold=True; r.font.color.rgb=RGBColor(255,255,255); shade(c,'6B2D5C')
for n,topic,react,hook in CULT:
    row=t.add_row().cells; row[0].text=n; row[1].text=''; rr=row[1].paragraphs[0].add_run(topic); rr.bold=True; row[2].text=react; row[3].text=hook
for row in t.rows:
    for c,w in zip(row.cells,[Cm(1.2),Cm(4.6),Cm(2.0),Cm(9.7)]): c.width=w
d.save('/home/user/Dee-Gal/she-lived/She_Lived_Women_List.docx'); print(len(PICKS),len(BACK),len(CULT))
