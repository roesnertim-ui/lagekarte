import json, random, math
random.seed(3)
NAVY='#13243b'; GOLD='#b59a5b'; GOLDD='#8f7740'; GOLDL='#e3d3a6'; CHAR='#3d3d3c'; GREY='#7a7a78'; BG='#f8f6f1'; RED='#a8232b'; GREENT='#ffffff'
M=json.load(open('mapdata.json'))
ST={
'schloss':('★','Kurfürstliches Schloss','schloss_winter','Start & Ziel','Treffpunkt der Gruppe. Erbaut Ende des 18. Jh. für den letzten Trierer Kurfürsten.'),
'schaengel':('1','Schängel&shy;brunnen','schaengelbrunnen','10 Min.','Der Koblenzer Lausbub spuckt ab und zu Wasser. Im Winter evtl. abgestellt.'),
'vier':('2','Vier Türme','vier_tuerme','5 Min.','Vier Eckhäuser mit kunstvoll verzierten Erkern aus dem 17. Jahrhundert.'),
'liebfrauen':('3','Liebfrauen&shy;kirche','liebfrauenkirche','2–3 Min.','Barocke Zwiebeltürme. Drinnen ruhig und warm – gut für eine Pause.'),
'kastor':('4','Basilika St. Kastor','st_kastor','10 Min.','Älteste Kirche der Stadt, geweiht 836. Davor der Kastorbrunnen.'),
'eck':('5','Deutsches Eck','deutsches_eck','5 Min.','Hier mündet die Mosel in den Rhein. Denkmal nur über Treppen.'),
}
WALK='<svg class="ic" viewBox="0 0 24 24"><circle cx="13" cy="4" r="2.2" fill="currentColor"/><path d="M10.5 8.5l-3 2.2-1 4M10.5 8.5l2.5.8 1.8 3.2 2.7 1M10.5 8.5l-1 5.5 3 3 1 5M9.5 14l-2.3 3.6-2.7 4.4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
STAR='<svg class="ic" viewBox="0 0 24 24"><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5L2.5 9.3l6.6-.8z" fill="currentColor"/></svg>'
def card(k):
    b,n,img,leg,t=ST[k]; s=k=='schloss'
    return f'''<div class="card{' start' if s else ''}"><div class="ph"><img src="img/{img}.jpg"><div class="chip">{b}</div></div><div class="cb"><div class="leg">{STAR if s else WALK}{leg}</div><h2>{n}</h2><p>{t}</p></div></div>'''
pts=M['pts']; W,H=M['w'],M['h']
route=' '.join(f'{x},{y}' for x,y in M['route'])
mk=''
for k,(x,y) in pts.items():
    b=ST[k][0]; s=k=='schloss'
    mk+=f'<g transform="translate({x},{y})"><circle r="21" fill="#fff" opacity=".9"/><circle r="17" fill="{NAVY if s else GOLD}"/><text y="7.5" text-anchor="middle" font-size="{24 if s else 20}" font-weight="700" fill="#fff" font-family="Inter">{b}</text></g>'
MK=M['markets']
OFF={'Jesuitenplatz':(18,-46,'start'),'Am Plan':(-4,44,'middle'),'Görresplatz':(-6,48,'middle'),'Münzplatz':(-34,-4,'end'),'Rathaushof':(36,8,'start'),'Zentralplatz':(0,44,'middle'),'An der Liebfrauenkirche':(-8,-66,'middle')}
NAME={'Zentralplatz':'Zentralplatz · Tourist-Info','Görresplatz':'Görresplatz','Rathaushof':'Rathaushof','An der Liebfrauenkirche':'Liebfrauenkirche'}
halo=''.join(f'<circle cx="{x}" cy="{y}" r="26" fill="{RED}" opacity=".16"/><circle cx="{x}" cy="{y}" r="26" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3" opacity=".55"/>' for k,(x,y) in MK.items())
def tree(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><path d="M0-9L-5-2H-2.5L-6.5 4H6.5L2.5-2H5Z" fill="{GREENT}"/><rect x="-1.2" y="4" width="2.4" height="3" fill="#6b4a26"/><circle cx="0" cy="-9.5" r="1.6" fill="{GOLD}"/></g>'
lab=''
for k,(x,y) in MK.items():
    dx,dy,a=OFF[k]; n=NAME.get(k,k); w=len(n)*8.6+30
    bx={'middle':x+dx-w/2,'start':x+dx,'end':x+dx-w}[a]
    ax={'middle':x+dx,'start':x+dx+4,'end':x+dx-4}[a]
    lab+=f'<line x1="{x}" y1="{y}" x2="{ax:.1f}" y2="{y+dy}" stroke="{RED}" stroke-width="1.6"/><circle cx="{x}" cy="{y}" r="3" fill="{RED}"/>'
    lab+=f'<g><rect x="{bx:.1f}" y="{y+dy-13:.1f}" width="{w:.1f}" height="26" rx="13" fill="{RED}" stroke="#fff" stroke-width="2"/>{tree(bx+14,y+dy,1)}<text x="{bx+25:.1f}" y="{y+dy+5:.1f}" font-size="14.5" font-weight="600" fill="#fff" font-family="Inter">{n}</text></g>'
mapsvg=f'''<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" class="ov">{halo}<polyline points="{route}" fill="none" stroke="#fff" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="{route}" fill="none" stroke="{NAVY}" stroke-width="6.5" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="{route}" fill="none" stroke="{GOLDL}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="0.1 9"/>{mk}{lab}</svg>'''
# festive header: bokeh + hanging stars + fir sprigs
bok=''.join(f'<circle cx="{random.uniform(0,210):.1f}" cy="{random.uniform(0,48):.1f}" r="{random.choice([.6,1,1.4,2,3]):.1f}" fill="{random.choice([GOLD,GOLDL,"#fff"])}" opacity="{random.uniform(.15,.5):.2f}"/>' for _ in range(60))
def star(cx,cy,r,f):
    p=' '.join(f'{cx+(r if i%2==0 else r*.4)*math.sin(i*math.pi/5):.2f},{cy-(r if i%2==0 else r*.4)*math.cos(i*math.pi/5):.2f}' for i in range(10))
    return f'<polygon points="{p}" fill="{f}"/>'
hang=''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{l}" stroke="{GOLDL}" stroke-width=".25" opacity=".7"/>'+star(x,l+r,r,'url(#gg)') for x,l,r in [(14,6,2.6),(24,13,1.8),(33,4,1.4),(177,5,1.5),(187,12,2.8),(198,7,1.9)])
def sprig(x,y,rot,sc):
    n=''.join(f'<line x1="{i}" y1="0" x2="{i+3}" y2="{s*4.5}" />' for i in range(0,22,2) for s in (1,-1))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({sc})" stroke="#2f5d43" stroke-width=".9" stroke-linecap="round"><line x1="0" y1="0" x2="24" y2="0" stroke="#5b4a2a" stroke-width="1"/>{n}</g>'
deco=sprig(-2,47,-12,1.2)+sprig(212,47,-168,1.2)+f'<circle cx="25" cy="42" r="2.3" fill="#b0262c"/><circle cx="29" cy="44.5" r="1.8" fill="{GOLD}"/><circle cx="185" cy="42" r="2.3" fill="#b0262c"/><circle cx="181" cy="44.5" r="1.8" fill="{GOLD}"/>'
head=f'''<header><svg class="hd" viewBox="0 0 210 48" preserveAspectRatio="none"><defs><linearGradient id="gg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3e4b5"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLDD}"/></linearGradient></defs>{bok}{hang}{deco}</svg>
<div class="eyebrow">Hufeland-Klinik Bad Ems · Gruppenausflug</div><h1>Weihnachtlicher Rundweg</h1><div class="sub">durch die Koblenzer Altstadt</div></header>'''
info=f'''<div class="info"><div class="pill">{WALK}<b>ca. 4 km</b><span>· rund 1 Std. Gehzeit</span></div><div class="pill">{STAR}<b>Start &amp; Ziel:</b><span>Schloss</span></div>
<div class="pill fill"><b>Zurück um</b><i></i><b>Uhr</b></div><div class="pill fill"><b>Tel.</b><i class="w"></i></div></div>'''
css=f'''@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,sans-serif;color:{CHAR};-webkit-font-smoothing:antialiased}}
.page{{width:210mm;height:297mm;background:{BG};position:relative;overflow:hidden}}
header{{height:48mm;background:radial-gradient(120% 140% at 50% 0%,#22385a 0%,{NAVY} 55%,#0b1626 100%);color:#fff;text-align:center;position:relative;padding-top:12.5mm}}
.hd{{position:absolute;inset:0;width:100%;height:100%}}header>div,header>h1{{position:relative}}
.eyebrow{{font-size:7.5pt;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:{GOLDL}}}
h1{{font-family:"Inter Display",Inter;font-weight:700;font-size:27pt;letter-spacing:-.02em;margin:1.2mm 0 0;line-height:1;background:linear-gradient(180deg,#fff 30%,#f1e3b8 100%);-webkit-background-clip:text;color:transparent}}
.sub{{font-family:"Inter Display",Inter;font-weight:300;font-size:13pt;color:{GOLDL};margin-top:1.4mm}}
.info{{display:flex;gap:2.5mm;margin:-4.5mm 14mm 0;position:relative}}
.pill{{background:#fff;border-radius:3mm;box-shadow:0 .3mm 1.2mm rgba(19,36,59,.12);padding:2mm 3mm;display:flex;align-items:center;gap:1.6mm;font-size:8pt;white-space:nowrap}}
.pill b{{color:{NAVY};font-weight:600}}.pill span{{color:{GREY}}}.pill .ic{{width:4mm;height:4mm;color:{GOLD}}}
.pill.fill i{{display:block;width:11mm;border-bottom:.25mm solid {GREY};height:3.5mm}}.pill.fill i.w{{width:28mm}}.pill.fill:last-child{{flex:1}}.pill.fill:last-child i{{flex:1}}
.cards{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3mm;margin:3.5mm 14mm 0;align-items:start}}
.card{{background:#fff;border-radius:3.2mm;overflow:hidden;box-shadow:0 .3mm 1.5mm rgba(19,36,59,.12)}}
.card{{display:flex;align-items:center;gap:2.5mm;padding:2mm}}.ph{{position:relative;line-height:0;flex:0 0 28mm}}.ph img{{width:28mm;height:auto;display:block;border-radius:2mm}}
.chip{{position:absolute;left:-1mm;top:-1mm;width:6.5mm;height:6.5mm;border-radius:50%;background:{GOLD};color:#fff;font-weight:700;font-size:10pt;display:flex;align-items:center;justify-content:center;line-height:1;box-shadow:0 0 0 .6mm rgba(255,255,255,.85)}}
.start .chip{{background:{NAVY}}}
.cb{{flex:1;padding:.5mm .5mm .5mm 0}}.leg{{display:flex;align-items:center;gap:1mm;font-size:7.2pt;font-weight:600;color:{GOLDD};text-transform:uppercase;letter-spacing:.05em}}.leg .ic{{width:3.3mm;height:3.3mm}}
.start .leg{{color:{NAVY}}}
h2{{font-family:"Inter Display",Inter;font-size:10.2pt;font-weight:700;color:{NAVY};margin:.6mm 0 .5mm;line-height:1.1;letter-spacing:-.01em}}
p{{font-size:7.8pt;line-height:1.32;margin:0;color:#555}}
.map{{margin:3.5mm 14mm 0;position:relative;border-radius:3.2mm;overflow:hidden;box-shadow:0 .3mm 1.5mm rgba(19,36,59,.15);height:117mm;outline:.35mm solid {GOLDL};outline-offset:-.35mm}}
.map img{{width:100%;height:100%;display:block;object-fit:cover}}.ov{{position:absolute;inset:0;width:100%;height:100%}}
.legend{{position:absolute;left:2.5mm;top:2.5mm;background:rgba(255,255,255,.94);border-radius:2.4mm;padding:1.6mm 3mm;font-size:8pt;color:{NAVY};font-weight:600;display:flex;align-items:center;gap:2mm;box-shadow:0 .2mm 1mm rgba(0,0,0,.12)}}
.lm{{display:flex;align-items:center;gap:1.6mm;margin-left:2mm;color:{RED}}}.lm em{{width:3.6mm;height:3.6mm;border-radius:50%;background:{RED};opacity:.85;box-shadow:0 0 0 .5mm #fff}}.legend span{{display:flex;align-items:center;gap:2mm}}.legend i{{display:inline-block;width:9mm;height:1.6mm;border-radius:1mm;background:{NAVY};box-shadow:0 0 0 .5mm #fff,0 0 0 .7mm #ddd}}
.attr{{position:absolute;right:1.5mm;bottom:1mm;font-size:5.8pt;background:rgba(255,255,255,.85);padding:.3mm 1.2mm;border-radius:1mm;color:{GREY}}}
footer{{position:absolute;bottom:3mm;left:14mm;right:14mm;text-align:center;font-size:7.3pt;color:{GREY};line-height:1.4}}footer b{{color:{NAVY}}}
.wish{{font-family:"Inter Display",Inter;font-weight:300;font-size:10.5pt;color:{GOLDD};margin-bottom:.8mm;letter-spacing:.02em}}
.stars{{position:absolute;left:0;right:0;bottom:0;height:20mm;width:100%}}.tipp{{margin:3mm 14mm 0;background:radial-gradient(140% 220% at 0% 0%,#22385a,{NAVY} 60%);border-radius:3.2mm;color:#fff;display:flex;align-items:center;gap:4mm;padding:2.2mm 5mm;position:relative;overflow:hidden;box-shadow:0 .3mm 1.5mm rgba(19,36,59,.2)}}
.tipp .ts{{flex:0 0 9mm;height:9mm}}.tipp .tl{{font-size:7pt;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:{GOLDL}}}
.tipp h3{{font-family:"Inter Display",Inter;font-size:12pt;font-weight:700;margin:.4mm 0 .3mm;letter-spacing:-.01em}}.tipp .td{{font-size:8pt;color:#d7dce4;line-height:1.35}}
.tipp .tr{{margin-left:auto;text-align:right;font-size:8pt;line-height:1.45;color:#d7dce4;white-space:nowrap}}.tipp .tr b{{color:#fff;font-size:10pt}}.tipp .bk{{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}}
.credits{{font-size:5.5pt;color:#9a9a98;margin-top:.4mm}}'''
foot=f'<footer><div class="wish">✦ Wir wünschen Ihnen einen schönen Ausflug und frohe Weihnachten ✦</div><div class="credits">Karte © OpenStreetMap-Mitwirkende (ODbL) · Fotos: Wikimedia Commons – Rolf Kranz, CC BY-SA 4.0 (★, 1) · Holger Weinandt, CC BY-SA 3.0 DE (2, 4, 5) · Yair-haklai, CC BY-SA 4.0 (3)</div></footer>'
fstars='<svg class="stars" viewBox="0 0 210 20" preserveAspectRatio="none"><defs><linearGradient id="g2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3e4b5"/><stop offset="1" stop-color="'+GOLDD+'"/></linearGradient></defs>'+''.join(star(x,y,r,'url(#g2)') for x,y,r in [(8,9,1.6),(16,15,1),(22,6,.8),(188,6,.8),(195,14,1.1),(203,8,1.6)])+'</svg>'
tbok=''.join(f'<circle cx="{random.uniform(0,182):.1f}" cy="{random.uniform(0,16):.1f}" r="{random.choice([.4,.6,.9,1.2]):.1f}" fill="{random.choice([GOLD,GOLDL,"#fff"])}" opacity="{random.uniform(.15,.45):.2f}"/>' for _ in range(30))
tipp=f'''<div class="tipp"><svg class="bk" viewBox="0 0 182 16" preserveAspectRatio="none">{tbok}</svg>
<svg class="ts" viewBox="-12 -12 24 24"><defs><linearGradient id="g3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3e4b5"/><stop offset="1" stop-color="{GOLDD}"/></linearGradient></defs>{star(0,0,11,'url(#g3)')}</svg>
<div><div class="tl">Unser Tipp</div><h3>Weihnachtliche Führung</h3><div class="td">Stadtgeschichte und weihnachtliche Anekdoten über den Weihnachtsmarkt,<br>zum Abschluss ein Glühwein · ca. 2 Stunden</div></div>
<div class="tr"><b>samstags 16:00 Uhr</b><br>bis 19.12.2026 · 11 € p. P.<br>Info &amp; Buchung: Tourist-Information<br>Forum Confluentes · 0261 129-1610</div></div>'''
top=''.join(card(k) for k in ['liebfrauen','kastor','eck']); bot=''.join(card(k) for k in ['vier','schaengel','schloss'])
mapdiv=f'<div class="map"><img src="img/stadtplan.png">{mapsvg}<div class="legend"><span><i></i>Rundweg&nbsp; ★ → 1 → 2 → 3 → 4 → 5 → ★</span><span class="lm"><em></em>Weihnachtsmarkt-Plätze</span></div><div class="attr">© OpenStreetMap-Mitwirkende</div></div>'
open('/home/user/lagekarte/flyer/flyer.html','w').write(f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Weihnachtlicher Rundweg Koblenz</title><style>{css}</style></head><body><div class="page">{head}{info}<div class="cards">{top}</div>{mapdiv}{tipp}<div class="cards">{bot}</div>{fstars}{foot}</div></body></html>')
