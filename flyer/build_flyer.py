import segno, urllib.parse, html, random, math
random.seed(7)
NAVY='#14233b'; CREAM='#f4e8c8'; GOLD='#f2b84b'; RED='#a3161f'; GREEN='#1f5a37'
def qr(q):
    url="https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote_plus(q)
    return segno.make(url,error='m').svg_inline(scale=4,border=0,dark=NAVY)
STOPS=[
("Schängelbrunnen","Schängelbrunnen Koblenz","schaengelbrunnen","Rathaushof am Jesuitenplatz","Der Koblenzer Lausbub spuckt ab und zu Wasser – Abstand halten! Im Winter kann der Brunnen abgestellt sein.","ca. 10 Min."),
("Vier Türme","Vier Türme Koblenz","vier_tuerme","Löhrstraße / Altengraben / Marktstraße","Vier Eckhäuser mit kunstvoll verzierten Erkern aus dem 17. Jahrhundert – ein Wahrzeichen der Altstadt.","ca. 3–5 Min."),
("Liebfrauenkirche","Liebfrauenkirche Koblenz","liebfrauenkirche","Höchster Punkt der Altstadt","Erkennbar an den barocken Zwiebeltürmen. Drinnen ruhig und warm – ideal für eine kleine Pause.","ca. 2–3 Min."),
("Basilika St. Kastor","Basilika St. Kastor Koblenz","st_kastor","Kastorhof, nahe Rheinufer","Älteste erhaltene Kirche der Stadt, geweiht 836. Davor der Kastorbrunnen mit napoleonischer Inschrift.","ca. 10 Min."),
("Deutsches Eck","Deutsches Eck Koblenz","deutsches_eck","Mündung der Mosel in den Rhein","Reiterstandbild Kaiser Wilhelms I. Der Platz ist eben, das Denkmal nur über Treppen erreichbar.","ca. 5 Min."),
]
def leg(t,last=False): return f'<div class="leg"><span>{t}</span>{"<em>am Rheinufer entlang zurück zum Schloss</em>" if last else ""}</div>'
def row(badge,cls,title,q,img,ort,text,extra=''):
    return f'''<div class="row {cls}"><div class="badge">{badge}</div><div class="card"><img src="img/{img}.jpg"><div class="bt"><h2>{title}</h2><div class="ort">{ort}</div><p>{text}</p>{extra}</div><div class="qr">{qr(q)}<span>Infos &amp; Route</span></div></div></div>'''
body=row('<svg viewBox="0 0 20 20"><path d="M10 2l2.4 5 5.4.6-4 3.7 1.1 5.3L10 14l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z" fill="#fff"/></svg>','start','Start &amp; Ziel: Kurfürstliches Schloss','Kurfürstliches Schloss Koblenz','schloss_winter','Treffpunkt der Gruppe','Hier beginnt und endet der Rundweg. Klassizistisches Schloss des letzten Trierer Kurfürsten, Ende des 18. Jahrhunderts erbaut.',
 '<div class="meetl"><span>Zurück am Schloss um</span><i></i><span>Uhr</span></div><div class="meetl"><span>Telefon Begleitung</span><i></i></div>')
for i,(n,q,img,o,t,w) in enumerate(STOPS,1):
    body+=leg(w)+row(str(i),'',html.escape(n),q,img,html.escape(o),html.escape(t))
body+=leg('ca. 20 Min.',True)
lights=''.join(f'<circle cx="{10+i*20}" cy="{6+14*(1-((i*20-100)/100)**2)*0.9:.1f}" r="3.2" fill="{["#f2b84b","#e24a4a","#7fd08a","#ffffff"][i%4]}"/>' for i in range(11))
def flake(x,y,s,o):
    return f'<svg class="fl" style="left:{x}mm;top:{y}mm;width:{s}mm;opacity:{o}" viewBox="-10 -10 20 20"><g stroke="#c9d6e4" stroke-width="1.3" stroke-linecap="round">'+''.join(f'<g transform="rotate({a})"><line y1="0" y2="-9"/><line x1="0" y1="-5" x2="-3" y2="-8"/><line x1="0" y1="-5" x2="3" y2="-8"/></g>' for a in range(0,360,60))+'</g></svg>'
head=f'''<header><svg class="lights" viewBox="0 0 220 26" preserveAspectRatio="none"><path d="M10 6 Q110 33 210 6" fill="none" stroke="#5d6f8d" stroke-width=".8"/>{lights}</svg>
{flake(172,9,11,.5)}{flake(188,23,6,.4)}{flake(14,24,8,.35)}
<div class="kick">Gruppenausflug · Hufeland-Klinik Bad Ems</div><h1>Weihnachtlicher Rundweg Koblenz</h1>
<div class="sub">Vom Schloss über den Weihnachtsmarkt zum Deutschen Eck und zurück</div></header>
<div class="how"><b>Rund 3 km · reine Gehzeit ca. 50–60 Min.</b> plus Zeit für Markt und Pausen<br>QR-Code mit der Handykamera scannen – Google Maps zeigt Infos, Fotos und über <b>„Route“</b> den Fußweg.</div>'''
css=f'''@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,sans-serif;color:{NAVY}}}
.page{{width:210mm;height:297mm;background:#fbf6ec;position:relative;overflow:hidden}}
header{{background:linear-gradient(180deg,#0d1a2e,#1d3354);color:#fff;padding:10mm 14mm 3mm;position:relative;text-align:center}}
.lights{{position:absolute;left:0;top:0;width:210mm;height:12mm}}.fl{{position:absolute}}
.kick{{font-size:8pt;letter-spacing:.14em;text-transform:uppercase;color:{GOLD};font-weight:600}}
h1{{font-family:Caladea,serif;font-size:25pt;margin:.5mm 0 0;font-weight:700}}
.sub{{font-family:Caladea,serif;font-style:italic;font-size:12pt;color:{CREAM}}}
.how{{margin:2.5mm 14mm 0;font-size:9pt;line-height:1.35;text-align:center}}
.route{{position:relative;margin:2.5mm 14mm 0 12mm}}
.route:before{{content:"";position:absolute;left:5mm;top:19mm;bottom:5mm;border-left:.8mm dashed {RED}}}
.row{{display:flex;align-items:center;gap:3mm;position:relative}}
.badge{{flex:0 0 10mm;height:10mm;border-radius:50%;background:{RED};color:#fff;font-weight:700;font-size:13pt;display:flex;align-items:center;justify-content:center;border:.6mm solid {GOLD};z-index:1}}
.badge svg{{width:5.5mm}}.start .badge{{background:{GREEN}}}
.card{{flex:1;background:#fff;border-radius:2.5mm;box-shadow:0 .4mm 1.2mm rgba(20,35,59,.18);display:flex;align-items:center;gap:3.5mm;padding:2mm 2.5mm 2mm 2mm;border-left:1.2mm solid {RED}}}
.start .card{{border-left-color:{GREEN};background:#fffdf7}}
.card img{{width:44mm;height:auto;border-radius:1.5mm;display:block;flex:0 0 44mm}}
.bt{{flex:1}}h2{{font-family:Caladea,serif;color:{RED};font-size:13.5pt;margin:0;line-height:1.1}}.start h2{{color:{GREEN}}}
.ort{{font-size:8pt;color:#5a6470;margin:.4mm 0 1mm}}p{{font-size:9pt;line-height:1.3;margin:0}}
.qr{{flex:0 0 21mm;text-align:center}}.qr svg{{width:20mm;height:20mm;display:block;margin:0 auto}}.qr span{{font-size:6.5pt;color:#5a6470}}
.meetl{{display:flex;align-items:flex-end;gap:1.5mm;font-size:8.5pt;margin-top:1.6mm;font-weight:600}}.meetl i{{flex:1;border-bottom:1px solid {NAVY};height:4mm;max-width:34mm}}
.leg{{height:5.6mm;display:flex;align-items:center;padding-left:13mm;font-size:8pt;color:{GREEN};font-weight:700;gap:2mm}}
.leg span:before{{content:"▼ ";color:{RED};font-size:6.5pt}}.leg em{{font-weight:400;color:#5a6470}}
footer{{position:absolute;bottom:3mm;left:14mm;right:14mm;text-align:center;font-size:7.5pt;color:#5a6470;line-height:1.4}}footer b{{color:{RED}}}
.credits{{font-size:5.6pt;color:#8a929b;margin-top:.6mm}}'''
foot='<footer>Gehzeiten grob geschätzt, in ruhigem Tempo ggf. länger · Kopfsteinpflaster – festes Schuhwerk, ggf. Gehhilfe<br>Bei Unwohlsein Begleitung anrufen · Notruf <b>112</b><div class="credits">Fotos: Wikimedia Commons – Rolf Kranz, CC BY-SA 4.0 (Schloss, 1) · Holger Weinandt, CC BY-SA 3.0 DE (2, 4, 5) · Yair-haklai, CC BY-SA 4.0 (3) · Angaben ohne Gewähr</div></footer>'
open('/home/user/lagekarte/flyer/flyer.html','w').write(f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Rundweg Weihnachtsmarkt Koblenz</title><style>{css}</style></head><body><div class="page">{head}<div class="route">{body}</div>{foot}</div></body></html>')
