# Burgundy/sand breadth edition: 41 stories, Friday 4 Dec 2026.
from PIL import Image, ImageDraw, ImageFont
W=H=1024
BURG=(61,10,20); BURG2=(92,18,32); DARK=(38,5,12); SAND=(234,217,176); SAND2=(217,190,127)
CREAM=(255,248,230); GOLD=(201,151,63); INK=(43,16,18); WHITE=(255,252,244)
SER="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SAN="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; SANB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),SAND); d=ImageDraw.Draw(img)
d.rectangle([0,0,511,1023],fill=BURG); d.rectangle([512,0,1023,1023],fill=SAND)
def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,s,font,fill,maxw,lh,maxlines=9):
    for i,ln in enumerate(wrap(s,font,maxw)[:maxlines]):
        d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+min(len(wrap(s,font,maxw)),maxlines)*lh
# DATE CHECK top-left
d.rectangle([0,0,511,60],fill=DARK); d.rectangle([0,60,511,63],fill=GOLD)
d.text((12,5),"DATE CHECK",font=F(SANB,13),fill=GOLD)
text(12,22,"Not Friday: 1 Hormuz tanker Thu 3 Dec (3-tanker claim Fri, unverified) · Gaza 22,500 tents Thu, child Wed · Houthi debris injuring 4 Thu · Sarov blast Thu night, disclosed Fri",F(SAN,9),CREAM,488,11,3)
# MAP mid-left
d.rectangle([10,70,502,264],fill=(74,16,28),outline=GOLD,width=2)
d.text((18,74),"WHERE IT HAPPENED — 13 MAIN STORIES",font=F(SANB,11),fill=SAND)
polys=[[(35,112),(105,96),(152,112),(140,150),(108,164),(88,184),(62,160),(38,140)],
[(96,196),(128,192),(142,220),(122,254),(106,242),(92,216)],
[(226,104),(266,96),(282,118),(256,134),(230,128)],
[(232,142),(278,138),(296,172),(276,232),(250,236),(234,184)],
[(286,98),(402,90),(458,112),(442,148),(392,162),(352,148),(322,174),(302,138),(282,122)],
[(406,208),(462,202),(472,228),(426,240),(406,226)]]
for p in polys: d.polygon(p,fill=(150,96,74),outline=SAND2)
for cx,cy in [(368,182),(392,192),(418,186),(478,196),(492,188)]:
    d.ellipse([cx-7,cy-4,cx+7,cy+4],fill=(150,96,74),outline=SAND2)
pins=[(1,486,196),(2,332,108),(3,284,118),(4,294,146),(5,324,150),(6,240,110),(7,92,134),(8,354,158),(9,122,122),(10,54,144),(11,434,138),(12,442,124),(13,310,160)]
for n,cx,cy in pins:
    d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=GOLD,outline=DARK,width=1)
    s=str(n); f=F(SANB,9 if n<10 else 8); tw=d.textlength(s,font=f)
    d.text((cx-tw/2,cy-6),s,font=f,fill=DARK)
d.text((18,246),"Pins = main-story locations 1–13",font=F(SAN,9),fill=SAND)
# MASTHEAD sand top-right
d.rectangle([512,0,1023,84],fill=SAND2); d.rectangle([512,84,1023,88],fill=BURG)
d.text((530,6),"THE WORLD IN A DAY",font=F(SER,34),fill=BURG)
d.text((532,50),"FRIDAY 4 DECEMBER 2026  ·  41 STORIES  ·  TWO SOURCES EACH",font=F(SANB,12),fill=INK)
# HEROES right-top
heroes=[
("1","INDONESIA · PAPUA — OFFICIAL","62 dead in Papua, 2 in Kendari","Police said Friday the unrest toll was 64 in total, mainly 1–2 Dec; 69 injured, 11,111 displaced. Wamena recorded 39 dead. Reuters · AP",CREAM,INK),
("5","IRAN · HORMUZ — CLAIM","IRGC claims 3 tankers hit mines","Friday claim: tankers burned overnight, two north of Khasab, one near Musandam. No names or casualties given; not independently verified. AP · Arab News",BURG2,CREAM),
("7","UNITED STATES · JOBS — OFFICIAL","US payrolls fall 6,000 in November","Far below Reuters forecast +90,000. Jobless rate fell 4.1% to 4.0% as workforce shrank; October revised to +144,000. Reuters · BLS",CREAM,INK)]
y=96
for num,kick,head,body,bg,fg in heroes:
    d.rectangle([524,y,1012,y+94],fill=bg,outline=BURG,width=2)
    d.rectangle([524,y,534,y+94],fill=GOLD)
    d.ellipse([544,y+10,584,y+50],fill=BURG if bg==CREAM else GOLD)
    f=F(SANB,20); tw=d.textlength(num,font=f); d.text((564-tw/2,y+18),num,font=f,fill=CREAM if bg==CREAM else DARK)
    d.text((594,y+7),kick,font=F(SANB,10),fill=GOLD if bg!=CREAM else BURG2)
    d.text((594,y+20),head,font=F(SER,19),fill=fg)
    text(594,y+46,body,F(SAN,10.5),fg,406,13,3)
    y+=102
# CHECKER CARDS bottom-right: 10 main stories, 2 cols x 5 rows
cards=[
("2","RUSSIA · NUCLEAR","5 dead at Sarov research centre","Thu night 3 Dec, disclosed Fri. Gunpowder self-exploded at conventional ammo facility; fire out, radiation normal, no public threat. Reuters · AP — OFFICIAL"),
("3","UKRAINE · WAR","Kyiv says it struck explosives plant","Sverdlov plant, Dzerzhinsk, overnight to Fri; also 53rd GRAU Arsenal. Governor: two industrial sites damaged by drones. Reuters · Ukraine General Staff"),
("4","GAZA · AID","Displacement sites 'disaster zones'","Winter Emergency Committee Fri urged move to higher ground. 22,500 flooded/damaged tents announced Thu; boy, 5, drowned Khan Younis Wed. Anadolu · ANTARA"),
("6","RUSSIA · UK/FRANCE","Burnham–Macron transcript row grows","UK envoy Nigel Casey at Russian MFA Fri called transcript fake; France summoned senior Russian official in Paris. Alleged call 16 Oct. Reuters · AP"),
("8","INDIA · RATES","RBI raises repo rate to 6.00%","Up 50bp from 5.50% Fri, MPC 5–1. October retail inflation 6.09%, above 6% cap; stance 'calibrated tightening'. RBI · Reuters — OFFICIAL"),
("9","MARKETS · CRYPTO","Bitcoin tests $50,000 Friday","About $51,100, lowest since Aug 2024 (CoinDesk); US spot Bitcoin ETFs lost $715.6m Thu. Friday snapshot, not close. CoinDesk · Reuters"),
("10","TECH · OPENAI","OpenAI revenue flat near $50bn","WSJ Fri: annualised revenue end-Nov about $50bn, flat ~2 months, nearly 20% below Q4 internal target; Nvidia down ~4% early. WSJ · Investopedia"),
("11","SOUTH KOREA · COURTS","Yoon sentence cut 30 to 23 years","Seoul appeals court Fri, drone-to-North case to create 2024 martial-law pretext. Kim Yong-hyun 23 years, Yeo In-hyung 10. Reuters · Yonhap"),
("12","NORTH KOREA · SUBMARINE","Nuclear sub exterior nearing completion","South Korean intel assessment disclosed Fri: first nuclear-powered sub, said 8,700t, final construction; reactor/operation unclear. Reuters · Yonhap"),
("13","SAUDI ARABIA · HOUTHI","Missile toward Riyadh intercepted","Air defence intercepted Houthi cruise missile Fri, second straight night. Debris injuring four was Thursday. Al Jazeera · Gulf News/SPA")]
for i,(num,kick,head,body) in enumerate(cards):
    col,row=i%2,i//2; x=524+col*248; yy=402+row*114
    dark=(col+row)%2==0; bg=BURG2 if dark else CREAM; fg=CREAM if dark else INK
    d.rectangle([x,yy,x+240,yy+106],fill=bg,outline=BURG,width=2)
    d.ellipse([x+8,yy+7,x+34,yy+33],fill=GOLD)
    f=F(SANB,12); tw=d.textlength(num,font=f); d.text((x+21-tw/2,yy+12),num,font=f,fill=DARK)
    d.text((x+40,yy+9),kick,font=F(SANB,9),fill=GOLD if dark else BURG2)
    text(x+10,yy+27,head,F(SER,14),fg,222,16,2)
    text(x+10,yy+58,body,F(SAN,9),fg,222,11,4)
# ALSO burgundy column left, 28 stories
also=[
"14 OECD raises global growth to 3.2% in 2026, 3.3% in 2027–28, published Fri — OECD · Reuters",
"15 EU anti-subsidy duties Fri: Chinese tyres 23.89–24.01%, light thermal paper 28.8–70.5%, five years — Reuters · MLex",
"16 Mercosur leaders meet Montevideo Fri amid Milei–Lula tension, collective vs solo trade talks — Reuters · CNA",
"17 Abby Choi's ex-husband and two ex-in-laws guilty Fri in Hong Kong, life sentences — AP · BBC",
"18 Ethiopia parliament Fri: amended constitution effective 8 Dec; main amendments Thu 3 Dec — Abay/Fana · EBC",
"19 France and UK lead Paris Fri conference, ~40 nations, Russian 'shadow fleet' sanctions plan — Reuters · Le Monde",
"20 Estonia FM Tsahkna Fri: would close Baltic Sea to Russia if it attacks EU/NATO state — RND/Spiegel · DW",
"21 Kyiv mayor Fri declares mourning; city sometimes only 700MW of 1,600MW needed — Reuters · SRN News",
"22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi, officially training accident — SANA · MEE",
"23 Trump Fri: does not expect Putin at Florida G20 14–15 Dec, Russia to send senior official — AP · NY Post",
"24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 years, $2.25m fine, outcome unconfirmed — Reuters · AP",
"25 Japan weighs 5-year defence budget ~¥70tn ($439bn) vs current ¥43tn plan; undecided — Reuters · Traders Union",
"26 France Fri to back EU authorisation of Tesla assisted driving ahead of 15 Dec vote — Reuters · CryptoBriefing",
"27 Six EU public banks plan at least €500m defence infrastructure fund, two funds possible 2027 — Reuters · Euronext",
"28 Tesla sends assisted-driving upgrade to some China models Fri; activation est. 2–6 weeks — Reuters · CarNewsChina",
"29 Kioxia files draft US listing Fri, buyback up to 25% of shares for ¥2.2tn — Reuters · Morningstar",
"30 AirAsia Fri: mandatory carbon surcharge RM2–RM15, international passengers from 15 Jan — Reuters · AFP",
"31 Sensex closes Fri +429.57 (0.52%) at 83,796.94; Nifty +50.40 to 25,698.90 — BusinessLine · TradeBrains",
"32 European shares open lower Fri, STOXX 600 −0.25% to 654.91 at 08:00 GMT — Reuters · Sharecast",
"33 Brent ~$93, gold ~$3,735/oz in Fri snapshot amid US–Iran tension, safe-haven demand — Moneycontrol · BusinessLine",
"34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i",
"35 Real Madrid Fri extend captain Fede Valverde's contract to 30 June 2031 — Real Madrid · Reuters",
"36 Andhra chase 204/5, beat Punjab 203/8 by 5 wickets, first Syed Mushtaq Ali final Fri — IANS · UniqueScores",
"37 BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka 13–27 Dec — Reuters · ESPNcricinfo",
"38 Captain Amarinder Singh quits BJP, returns to Congress Fri after five years — BusinessLine · Devdiscourse",
"39 Esther Wanja Muthoni back in Kenya with baby Fri; 100-lash Saudi verdict overturned 28 Nov — People Daily · PS Sing'Oei",
"40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Islands, depth 10km — USGS · Earth Alerts",
"41 Baroda beat Vidarbha by 7 wickets, 167/3 chasing 162 Fri; face Andhra in Sunday final — Hollywoodbets · TechWordNews"]
d.rectangle([10,272,502,296],fill=GOLD)
d.text((18,276),"ALSO ON FRIDAY — 28 MORE STORIES (14–41)",font=F(SANB,12),fill=DARK)
yy=300
for i,s in enumerate(also):
    if i%2==0: d.rectangle([10,yy-1,502,yy+22],fill=(74,16,28))
    text(16,yy,s,F(SAN,9),CREAM,480,11,2)
    yy+=23.6
# TICKER strip bottom
d.rectangle([0,972,1023,1023],fill=DARK); d.rectangle([0,972,1023,976],fill=GOLD)
text(14,982,"64 PAPUA TOLL (MAINLY 1–2 DEC) ◆ HORMUZ 3-TANKER CLAIM UNVERIFIED ◆ US PAYROLLS −6,000 ◆ RBI 6.00% ◆ BITCOIN ~$51,100 FRI SNAPSHOT ◆ BRENT ~$93 ◆ GOLD ~$3,735 ◆ SENSEX 83,796.94",F(SANB,12),SAND,996,15,2)
img.save("entry.png")
print("saved entry.png",img.size)
