import segno, urllib.parse, html, json
NAVY='#14233b'; CREAM='#f4e8c8'; GOLD='#f2b84b'; RED='#a3161f'; GREEN='#1f5a37'
M=json.load(open('mapdata.json'))
def qr(q):
    url="https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote_plus(q)
    return segno.make(url,error='m').svg_inline(scale=4,border=0,dark=NAVY)
ST={
'schloss':('★','Kurfürstliches Schloss','Kurfürstliches Schloss Koblenz','schloss_winter','Start &amp; Ziel','Treffpunkt der Gruppe. Erbaut Ende des 18. Jh. für den letzten Trierer Kurfürsten.',True),
'schaengel':('1','Schängel&shy;brunnen','Schängelbrunnen Koblenz','schaengelbrunnen','ca. 10 Min. ab Schloss','Der Koblenzer Lausbub spuckt ab und zu Wasser. Im Winter evtl. abgestellt.',False),
'vier':('2','Vier Türme','Vier Türme Koblenz','vier_tuerme','ca. 5 Min.','Vier Eckhäuser mit verzierten Erkern aus dem 17. Jahrhundert.',False),
'liebfrauen':('3','Liebfrauen&shy;kirche','Liebfrauenkirche Koblenz','liebfrauenkirche','ca. 2–3 Min.','Barocke Zwiebeltürme. Drinnen ruhig und warm – gut für eine Pause.',False),
'kastor':('4','Basilika St. Kastor','Basilika St. Kastor Koblenz','st_kastor','ca. 10 Min.','Älteste Kirche der Stadt, geweiht 836. Davor der Kastorbrunnen.',False),
'eck':('5','Deutsches Eck','Deutsches Eck Koblenz','deutsches_eck','ca. 5 Min.','Hier mündet die Mosel in den Rhein. Denkmal nur über Treppen.',False),
}
def card(k):
    b,n,q,img,leg,t,start=ST[k]
    return f'''<div class="card{' start' if start else ''}"><div class="top"><img src="img/{img}.jpg"><div class="tt"><div class="b">{b}</div><h2>{n}</h2><div class="leg">{leg}</div></div></div>
<div class="bot"><p>{t}</p><div class="qr">{qr(q)}</div></div></div>'''
pts=M['pts']; W,H=M['w'],M['h']
route=' '.join(f'{x},{y}' for x,y in M['route'])
mk=''
for k,(x,y) in pts.items():
    b=ST[k][0]; col=GREEN if k=='schloss' else RED
    mk+=f'<g transform="translate({x},{y})"><circle r="19" fill="{col}" stroke="{GOLD}" stroke-width="4"/><text y="8" text-anchor="middle" font-size="{26 if b=="★" else 23}" font-weight="700" fill="#fff" font-family="Inter">{b}</text></g>'
mapsvg=f'''<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" class="ov"><polyline points="{route}" fill="none" stroke="#fff" stroke-width="11" stroke-linejoin="round" stroke-linecap="round" opacity=".9"/>
<polyline points="{route}" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="14 7"/>{mk}</svg>'''
lights=''.join(f'<circle cx="{10+i*20}" cy="{6+14*(1-((i*20-100)/100)**2)*0.9:.1f}" r="3.2" fill="{["#f2b84b","#e24a4a","#7fd08a","#ffffff"][i%4]}"/>' for i in range(11))
def flake(x,y,s,o):
    return f'<svg class="fl" style="left:{x}mm;top:{y}mm;width:{s}mm;opacity:{o}" viewBox="-10 -10 20 20"><g stroke="#c9d6e4" stroke-width="1.3" stroke-linecap="round">'+''.join(f'<g transform="rotate({a})"><line y1="0" y2="-9"/><line x1="0" y1="-5" x2="-3" y2="-8"/><line x1="0" y1="-5" x2="3" y2="-8"/></g>' for a in range(0,360,60))+'</g></svg>'
head=f'''<header><svg class="lights" viewBox="0 0 220 26" preserveAspectRatio="none"><path d="M10 6 Q110 33 210 6" fill="none" stroke="#5d6f8d" stroke-width=".8"/>{lights}</svg>
{flake(174,8,10,.5)}{flake(189,21,6,.4)}{flake(13,20,7,.35)}
<div class="kick">Gruppenausflug · Hufeland-Klinik Bad Ems</div><h1>Weihnachtlicher Rundweg Koblenz</h1>
<div class="sub">Vom Schloss über den Weihnachtsmarkt zum Deutschen Eck und zurück · rund 4 km</div></header>
<div class="how"><div><b>QR-Code scannen</b> → Google Maps mit Infos und <b>„Route“</b></div><div class="meetl"><b>Zurück am Schloss:</b><i></i><b>Uhr</b><b style="margin-left:4mm">Tel.&nbsp;Begleitung:</b><i class="w"></i></div></div>'''
css=f'''@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,sans-serif;color:{NAVY}}}
.page{{width:210mm;height:297mm;background:#fbf6ec;position:relative;overflow:hidden}}
header{{background:linear-gradient(180deg,#0d1a2e,#1d3354);color:#fff;padding:9mm 14mm 2.5mm;position:relative;text-align:center}}
.lights{{position:absolute;left:0;top:0;width:210mm;height:11mm}}.fl{{position:absolute}}
.kick{{font-size:7.5pt;letter-spacing:.14em;text-transform:uppercase;color:{GOLD};font-weight:600}}
h1{{font-family:Caladea,serif;font-size:23pt;margin:.3mm 0 0;font-weight:700}}
.sub{{font-family:Caladea,serif;font-style:italic;font-size:11pt;color:{CREAM}}}
.how{{margin:2mm 14mm 0;font-size:8.5pt;display:flex;justify-content:space-between;align-items:flex-end;gap:4mm}}
.meetl{{white-space:nowrap;display:flex;align-items:flex-end;gap:1.5mm}}.meetl i{{width:16mm;border-bottom:1px solid {NAVY};height:3.5mm}}.meetl i.w{{width:30mm}}
.cards{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3mm;margin:2.5mm 14mm 0}}
.card{{background:#fff;border-radius:2.5mm;box-shadow:0 .4mm 1.2mm rgba(20,35,59,.18);padding:2mm;border-top:1.2mm solid {RED}}}
.card.start{{border-top-color:{GREEN};background:#fffdf7}}
.top{{display:flex;gap:2mm;align-items:flex-start}}.top img{{width:25mm;height:auto;border-radius:1.2mm;display:block;flex:0 0 25mm}}
.tt{{flex:1}}.b{{width:6.5mm;height:6.5mm;border-radius:50%;background:{RED};color:#fff;font-weight:700;font-size:9.5pt;display:flex;align-items:center;justify-content:center;border:.5mm solid {GOLD};margin-bottom:.8mm}}
.start .b{{background:{GREEN}}}
h2{{font-family:Caladea,serif;color:{RED};font-size:10.8pt;margin:0;line-height:1.05;hyphens:manual}}.start h2{{color:{GREEN}}}
.leg{{font-size:7.3pt;color:{GREEN};font-weight:700;margin-top:.6mm}}
.bot{{display:flex;gap:2mm;align-items:flex-end;margin-top:1.6mm}}p{{font-size:8.2pt;line-height:1.28;margin:0;flex:1;align-self:flex-start}}
.qr svg{{width:17mm;height:17mm;display:block}}
.map{{margin:3mm 14mm 0;position:relative;border-radius:2.5mm;overflow:hidden;box-shadow:0 .4mm 1.5mm rgba(20,35,59,.25);border:1mm solid #fff;height:141mm}}
.map img{{width:100%;height:100%;display:block;object-fit:cover}}.ov{{position:absolute;inset:0;width:100%;height:100%}}
.attr{{position:absolute;right:1.5mm;bottom:1mm;font-size:6pt;background:rgba(255,255,255,.85);padding:.3mm 1.2mm;border-radius:1mm}}
.mtitle{{position:absolute;left:2mm;top:2mm;background:{NAVY};color:#fff;font-family:Caladea,serif;font-size:10.5pt;padding:1mm 3mm;border-radius:1.5mm}}
footer{{position:absolute;bottom:2.5mm;left:14mm;right:14mm;text-align:center;font-size:7.2pt;color:#5a6470;line-height:1.35}}footer b{{color:{RED}}}
.credits{{font-size:5.5pt;color:#8a929b;margin-top:.4mm}}'''
foot='<footer>Gehzeiten laut OpenStreetMap-Routing, in ruhigem Tempo länger · Festes Schuhwerk · Notfall: Begleitung anrufen, Notruf <b>112</b><div class="credits">Karte © OpenStreetMap-Mitwirkende (ODbL) · Fotos: Wikimedia Commons – Rolf Kranz, CC BY-SA 4.0 (★, 1) · Holger Weinandt, CC BY-SA 3.0 DE (2, 4, 5) · Yair-haklai, CC BY-SA 4.0 (3) · Angaben ohne Gewähr</div></footer>'
top=''.join(card(k) for k in ['liebfrauen','kastor','eck']); bot=''.join(card(k) for k in ['vier','schaengel','schloss'])
mapdiv=f'<div class="map"><img src="img/stadtplan.png">{mapsvg}<div class="mtitle">Rundweg ★ → 1 → 2 → 3 → 4 → 5 → ★</div><div class="attr">© OpenStreetMap-Mitwirkende</div></div>'
open('/home/user/lagekarte/flyer/flyer.html','w').write(f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Rundweg Weihnachtsmarkt Koblenz</title><style>{css}</style></head><body><div class="page">{head}<div class="cards">{top}</div>{mapdiv}<div class="cards">{bot}</div>{foot}</div></body></html>')
