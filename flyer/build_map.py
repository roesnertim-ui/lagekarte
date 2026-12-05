import json,math,urllib.request,time,os
from PIL import Image,ImageEnhance
Z=16; UA={'User-Agent':'KoblenzFlyerScript/1.0 (one-off print flyer)'}
route=json.load(open('route.json')); c=json.load(open('coords.json'))
lons=[p[0] for p in route]+[v[1] for v in c.values()]; lats=[p[1] for p in route]+[v[0] for v in c.values()]
def px(lat,lon):
    n=2**Z*256; x=(lon+180)/360*n; y=(1-math.log(math.tan(math.radians(lat))+1/math.cos(math.radians(lat)))/math.pi)/2*n; return x,y
xs,ys=zip(*[px(a,b) for a,b in zip(lats,lons)])
W_MM,H_MM=180,117; pad=70
x0,x1,y0,y1=min(xs)-pad,max(xs)+pad,min(ys)-pad,max(ys)+pad
w,h=x1-x0,y1-y0; asp=W_MM/H_MM
if w/h<asp: d=h*asp-w; x0-=d/2; x1+=d/2
else: d=w/asp-h; y0-=d/2; y1+=d/2
print('px',round(x1-x0),round(y1-y0))
T=lambda v:int(v//256)
img=Image.new('RGB',((T(x1)-T(x0)+1)*256,(T(y1)-T(y0)+1)*256))
for tx in range(T(x0),T(x1)+1):
    for ty in range(T(y0),T(y1)+1):
        fn=f'tiles/{Z}_{tx}_{ty}.png'
        if not os.path.exists(fn):
            open(fn,'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://tile.openstreetmap.org/{Z}/{tx}/{ty}.png',headers=UA),timeout=30).read()); time.sleep(.3)
        img.paste(Image.open(fn).convert('RGB'),((tx-T(x0))*256,(ty-T(y0))*256))
ox,oy=T(x0)*256,T(y0)*256
img=img.crop((round(x0-ox),round(y0-oy),round(x1-ox),round(y1-oy)))
img=ImageEnhance.Color(img).enhance(0.3); img=ImageEnhance.Brightness(img).enhance(1.03)
img.save('/home/user/lagekarte/flyer/img/stadtplan.png')
P=lambda lat,lon:(round(px(lat,lon)[0]-x0,1),round(px(lat,lon)[1]-y0,1))
mk=json.load(open('markets.json'))
json.dump(dict(markets={k:P(*v) for k,v in mk.items()},w=img.width,h=img.height,route=[P(b,a) for a,b in route],pts={k:P(*v) for k,v in c.items()}),open('mapdata.json','w'))
