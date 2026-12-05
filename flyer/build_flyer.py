import segno, urllib.parse, html, random
random.seed(7)
NAVY='#14233b'; CREAM='#f4e8c8'; GOLD='#f2b84b'; RED='#a3161f'; GREEN='#1f5a37'
def sky(w=300,h=110,flakes=28):
    s=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1a2e"/><stop offset="1" stop-color="#26406a"/></linearGradient></defs><rect x="-30" width="360" height="{h}" fill="url(#g)"/>'
    for _ in range(flakes):
        x,y,r=random.uniform(-30,w+30),random.uniform(0,h-15),random.choice([.7,.9,1.2,1.5])
        s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" opacity="{random.uniform(.45,.95):.2f}"/>'
    return s
def ground(): return '<path d="M-30 96 Q0 92 40 96 T120 95 T200 97 T280 94 T330 95 V110 H-30Z" fill="#eef3f8"/>'
def win(x,y,w=6,h=10): return f'<path d="M{x} {y+h}V{y+w/2}a{w/2} {w/2} 0 0 1 {w} 0V{y+h}Z" fill="{GOLD}"/>'
def star(cx,cy,r=5,c=GOLD):
    import math
    p=[]
    for i in range(10):
        a=math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.42
        p.append(f'{cx+rr*math.cos(a):.1f},{cy-rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(p)}" fill="{c}"/>'
def svg(body): return f'<svg viewBox="-30 0 360 110" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">{sky()}{body}</svg>'

liebfrauen=svg(f'''{star(40,22,4)}{star(262,30,3)}
<path d="M112 96V62L150 44L188 62V96Z" fill="{CREAM}"/>
<g fill="{CREAM}"><rect x="118" y="34" width="22" height="62"/><rect x="160" y="34" width="22" height="62"/>
<path d="M116 34C116 26 124 24 129 15C134 24 142 26 142 34Z"/><path d="M158 34C158 26 166 24 171 15C176 24 184 26 184 34Z"/></g>
<g stroke="{CREAM}" stroke-width="1.6"><line x1="129" y1="15" x2="129" y2="5"/><line x1="171" y1="15" x2="171" y2="5"/></g>
{win(126,44)}{win(168,44)}{win(126,66)}{win(168,66)}{win(147,62,6,14)}
<path d="M144 96V84a6 6 0 0 1 12 0V96Z" fill="#7a4a1e"/>{ground()}''')

kastor=svg(f'''{star(250,20,4)}{star(55,35,3)}
<g fill="{CREAM}"><path d="M98 96V58H202V96Z"/><path d="M128 58L150 38L172 58Z"/>
<rect x="100" y="30" width="26" height="66"/><rect x="174" y="30" width="26" height="66"/>
<path d="M100 30L113 8L126 30Z"/><path d="M174 30L187 8L200 30Z"/></g>
{win(110,38)}{win(184,38)}{win(110,58)}{win(184,58)}{win(138,62)}{win(147,62)}{win(156,62)}
<path d="M142 96V83a8 8 0 0 1 16 0V96Z" fill="#7a4a1e"/>{ground()}''')

schaengel=svg(f'''{star(40,24,4)}{star(258,22,3)}
<path d="M30 14 Q150 40 270 14" fill="none" stroke="#3a4d6b" stroke-width="1"/>
{"".join(f'<circle cx="{30+i*20}" cy="{14+26*(1-((i*20-120)/120)**2)*0.83:.1f}" r="2.6" fill="{["#f2b84b","#e24a4a","#7fd08a","#f2b84b"][i%4]}"/>' for i in range(13))}
<ellipse cx="150" cy="92" rx="62" ry="8" fill="#c9d3df"/><path d="M90 92V82H210V92Z" fill="{CREAM}"/>
<ellipse cx="150" cy="82" rx="60" ry="6" fill="#e9dcb8"/>
<rect x="141" y="58" width="18" height="24" fill="{CREAM}"/>
<g fill="{CREAM}"><circle cx="150" cy="34" r="7"/><path d="M142 41H158L160 52H140Z"/><rect x="142" y="52" width="6" height="7"/><rect x="152" y="52" width="6" height="7"/></g>
<path d="M156 35 Q182 34 192 78" fill="none" stroke="#8fc6ee" stroke-width="2.2" stroke-dasharray="4 3"/>
{ground()}''')

eck=svg(f'''{star(40,20,4)}{star(260,30,3)}
<path d="M-30 88 Q15 84 60 88 T120 88 V110 H-30Z" fill="#3b6a9a"/><path d="M180 88 Q210 84 240 88 T330 88 V110 H180Z" fill="#3b6a9a"/>
<g fill="{CREAM}"><path d="M108 100L118 70H182L192 100Z"/><rect x="128" y="52" width="44" height="18"/>
<ellipse cx="150" cy="40" rx="15" ry="6"/><rect x="138" y="42" width="3" height="10"/><rect x="159" y="42" width="3" height="10"/>
<path d="M162 38L170 28L174 30L168 42Z"/><path d="M135 38 L128 44 L130 46 L138 41Z"/>
<rect x="146" y="22" width="7" height="14" rx="2"/><circle cx="149.5" cy="18" r="4"/></g>
<g fill="{GOLD}"><rect x="118" y="76" width="64" height="2"/><rect x="113" y="86" width="74" height="2"/></g>
<path d="M120 102 Q150 98 180 102" fill="none" stroke="#eef3f8" stroke-width="3"/>''')

seilbahn=svg(f'''{star(40,20,4)}{star(120,14,3)}
<path d="M150 110 Q190 50 230 42 L330 40 V110Z" fill="#203a5c"/>
<g fill="{CREAM}"><path d="M205 44V30H214V34H220V30H229V34H235V30H244V34H250V30H259V34H265V30H274V44Z"/></g>
{win(222,36,5,7)}{win(246,36,5,7)}
<path d="M-30 92 Q20 88 80 92 T160 92 V110 H-30Z" fill="#3b6a9a"/>
<line x1="30" y1="88" x2="215" y2="46" stroke="#cfd8e3" stroke-width="1.2"/><line x1="30" y1="93" x2="215" y2="51" stroke="#cfd8e3" stroke-width="1"/>
<line x1="118" y1="68" x2="118" y2="74" stroke="{CREAM}" stroke-width="1.6"/>
<rect x="106" y="74" width="24" height="16" rx="3" fill="{RED}"/><rect x="109" y="77" width="18" height="6" rx="1" fill="{GOLD}"/>
<rect x="18" y="84" width="22" height="14" fill="{CREAM}"/>''')

tree=svg(f'''{star(150,14,7)}
<g fill="{GREEN}"><path d="M150 18L128 50H172Z"/><path d="M150 34L120 70H180Z"/><path d="M150 52L112 92H188Z"/></g>
<rect x="144" y="92" width="12" height="8" fill="#7a4a1e"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{c}"/>' for x,y,c in [(142,44,'#e24a4a'),(158,40,GOLD),(136,62,GOLD),(162,60,'#e24a4a'),(150,56,'#7fd08a'),(128,84,'#e24a4a'),(146,78,GOLD),(170,82,'#7fd08a'),(158,86,'#e24a4a')])}
{ground()}''')

def garland():
    import math
    pts=' '.join(f'{x},{4+10*math.sin(math.pi*x/300):.1f}' for x in range(0,301,10))
    bb=''.join(f'<line x1="{x}" y1="{4+10*math.sin(math.pi*x/300):.1f}" x2="{x}" y2="{11+10*math.sin(math.pi*x/300):.1f}" stroke="{GOLD}" stroke-width=".6"/><circle cx="{x}" cy="{14+10*math.sin(math.pi*x/300):.1f}" r="2.6" fill="{c}" stroke="#fff" stroke-width=".5"/>' for x,c in [(40,RED),(95,GOLD),(150,RED),(205,GOLD),(260,RED)])
    return f'<svg class="gar" viewBox="0 0 300 22" preserveAspectRatio="none"><polyline points="{pts}" fill="none" stroke="#173f27" stroke-width="5.5" stroke-linecap="round"/><polyline points="{pts}" fill="none" stroke="#2f7a46" stroke-width="4" stroke-dasharray="1.2 1.6" stroke-linecap="round"/>{bb}</svg>'
def photo(f,pos): return f'<img class="ph" src="img/{f}.jpg" style="object-position:{pos}">'+garland()
S=[
("Schängelbrunnen","Schängelbrunnen Koblenz","Rathaushof, mitten im Weihnachtsmarkt","ca. 10 Min.","Der Koblenzer Lausbub spuckt ab und zu Wasser – Abstand halten! Im Winter kann der Brunnen abgestellt sein.",photo('schaengelbrunnen','40% 62%')),
("Liebfrauenkirche","Liebfrauenkirche Koblenz","Höchster Punkt der Altstadt","ca. 10–15 Min.","Erkennbar an den barocken Zwiebeltürmen. Drinnen ruhig und warm – ideal für eine kleine Pause.",photo('liebfrauenkirche','50% 25%')),
("Basilika St. Kastor","Basilika St. Kastor Koblenz","Kastorhof, nahe Rheinufer","ca. 15 Min.","Älteste erhaltene Kirche der Stadt, geweiht 836. Davor der Kastorbrunnen mit napoleonischer Inschrift.",photo('st_kastor','50% 0%')),
("Deutsches Eck","Deutsches Eck Koblenz","Mündung der Mosel in den Rhein","ca. 15–20 Min.","Reiterstandbild Kaiser Wilhelms I. Der Platz ist eben, das Denkmal nur über Treppen erreichbar.",photo('deutsches_eck','50% 60%')),
("Seilbahn zur Festung","Seilbahn Koblenz Talstation","Talstation am Rheinufer bei St. Kastor","ca. 10–15 Min.","Über den Rhein hinauf zur Festung Ehrenbreitstein mit Blick aufs Deutsche Eck. Winter-Betriebszeiten vorher prüfen.",photo('seilbahn','50% 55%')),
]
cards=[]
for i,(n,q,o,w,t,img) in enumerate(S,1):
    url="https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote_plus(q)
    qr=segno.make(url,error='m').svg_inline(scale=4,border=0,dark=NAVY)
    cards.append(f'''<div class="card"><div class="img">{img}<div class="num">{i}</div></div><div class="body"><h2>{html.escape(n)}</h2>
<div class="ort">{html.escape(o)} · <b>{w if "Markt" in w else w+" zu Fuß"}</b></div><div class="row"><p>{html.escape(t)}</p><div class="qr">{qr}<span>Infos &amp; Route</span></div></div></div></div>''')
cards.append(f'''<div class="card meet"><div class="img">{tree}</div><div class="body"><h2>Treffpunkt &amp; Kontakt</h2>
<div class="line"><span>Treffpunkt</span><i></i></div><div class="line"><span>Uhrzeit</span><i></i></div><div class="line"><span>Telefon</span><i></i></div></div></div>''')
def flake(x,y,s,o):
    return f'<svg class="fl" style="left:{x}mm;top:{y}mm;width:{s}mm;opacity:{o}" viewBox="-10 -10 20 20"><g stroke="#c9d6e4" stroke-width="1.3" stroke-linecap="round">'+''.join(f'<g transform="rotate({a})"><line y1="0" y2="-9"/><line x1="0" y1="-5" x2="-3" y2="-8"/><line x1="0" y1="-5" x2="3" y2="-8"/></g>' for a in range(0,360,60))+'</g></svg>'
lights=''.join(f'<circle cx="{10+i*20}" cy="{6+14*(1-((i*20-100)/100)**2)*0.9:.1f}" r="3.2" fill="{["#f2b84b","#e24a4a","#7fd08a","#ffffff"][i%4]}"/>' for i in range(11))
head=f'''<header><svg class="lights" viewBox="0 0 220 26" preserveAspectRatio="none"><path d="M10 6 Q110 33 210 6" fill="none" stroke="#5d6f8d" stroke-width=".8"/>{lights}</svg>
{flake(170,10,12,.5)}{flake(186,26,7,.4)}{flake(14,30,8,.35)}
<div class="kick">Gruppenausflug · Hufeland-Klinik Bad Ems</div><h1>Weihnachtliches Koblenz</h1>
<div class="sub">Fünf Sehenswürdigkeiten rund um den Weihnachtsmarkt</div></header>
<div class="how"><b>Start: Kurfürstliches Schloss</b> – alle Gehzeiten ab dort.<br><b>So geht’s:</b> Handykamera auf den QR-Code richten und Link antippen – Google Maps zeigt Infos, Fotos und über <b>„Route“</b> den Fußweg.</div>'''
css=f'''@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,sans-serif;color:{NAVY}}}
.page{{width:210mm;height:297mm;background:#fbf6ec;position:relative;overflow:hidden}}
header{{background:linear-gradient(180deg,#0d1a2e,#1d3354);color:#fff;padding:13mm 14mm 6mm;position:relative;text-align:center}}
.lights{{position:absolute;left:0;top:0;width:210mm;height:13mm}}.fl{{position:absolute}}
.kick{{font-size:8.5pt;letter-spacing:.14em;text-transform:uppercase;color:{GOLD};font-weight:600}}
h1{{font-family:Caladea,serif;font-size:31pt;margin:1mm 0 0;font-weight:700;letter-spacing:.01em}}
.sub{{font-family:Caladea,serif;font-style:italic;font-size:13.5pt;color:{CREAM}}}
.how{{margin:4mm 14mm 0;font-size:9.5pt;line-height:1.35;text-align:center;border-bottom:1.5px dashed {RED};padding-bottom:3mm}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:4mm;padding:4mm 14mm 0}}
.card{{background:#fff;border-radius:3mm;overflow:hidden;box-shadow:0 .4mm 1.2mm rgba(20,35,59,.18);height:68mm;display:flex;flex-direction:column}}
.img{{height:28.5mm;position:relative}}.img>svg{{width:100%;height:100%;display:block}}.img .ph{{width:100%;height:100%;object-fit:cover;display:block}}.img svg.gar{{position:absolute;left:0;top:0;width:100%;height:5mm}}.credits{{font-size:5.8pt;color:#8a929b;margin-top:1mm}}
.num{{position:absolute;left:3mm;top:auto;bottom:2.5mm;width:8mm;height:8mm;border-radius:50%;background:{RED};color:#fff;font-weight:700;font-size:11pt;display:flex;align-items:center;justify-content:center;border:.5mm solid {GOLD}}}
.body{{padding:2.4mm 3.5mm 2.5mm;flex:1;display:flex;flex-direction:column}}
h2{{font-family:Caladea,serif;color:{RED};font-size:14pt;margin:0;line-height:1.1}}
.ort{{font-size:8pt;color:#5a6470;margin:.6mm 0 1.4mm}}.ort b{{color:{GREEN}}}
.row{{display:flex;gap:3mm;align-items:flex-end;flex:1}}p{{font-size:9.3pt;line-height:1.33;margin:0;flex:1;align-self:flex-start}}
.qr{{flex:0 0 23mm;text-align:center}}.qr svg{{width:22mm;height:22mm;display:block;margin:0 auto}}.qr span{{font-size:6.8pt;color:#5a6470}}
.meet .body{{justify-content:space-around}}.line{{display:flex;align-items:flex-end;gap:2mm;font-size:10pt}}.line i{{flex:1;border-bottom:1px solid {NAVY};height:5mm}}
footer{{position:absolute;bottom:3.5mm;left:14mm;right:14mm;text-align:center;font-size:8pt;color:#5a6470;line-height:1.4}}footer b{{color:{RED}}}'''
foot='<footer>Gehzeiten grob geschätzt, in ruhigem Tempo ggf. länger · Kopfsteinpflaster – festes Schuhwerk, ggf. Gehhilfe<br>Bei Unwohlsein Begleitung anrufen · Notruf <b>112</b> · Angaben ohne Gewähr<div class="credits">Fotos (zugeschnitten), Wikimedia Commons: Rolf Kranz, CC BY-SA 4.0 (1) · Yair-haklai, CC BY-SA 4.0 (2) · Holger Weinandt, CC BY-SA 3.0 DE (3, 4) · Mathieu Chollet, CC BY-SA 4.0 (5)</div></footer>'
open('/home/user/lagekarte/flyer/flyer.html','w').write(f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Flyer Weihnachtsmarkt Koblenz</title><style>{css}</style></head><body><div class="page">{head}<div class="grid">{"".join(cards)}</div>{foot}</div></body></html>')
