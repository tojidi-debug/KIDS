import sys,glob
from PIL import Image,ImageEnhance,ImageFilter
D='/tmp/claude-tool-results/16a7aaff-04e5-580a-a54b-82b8574f2027/'
for a in sys.argv[1:]:
    k,h=a.split('='); sh=0
    if ':' in h: h,sh=h.split(':'); sh=float(sh)
    f=(glob.glob(D+'*'+h+'.jpg')+glob.glob('/home/claude/capold/*'+h+'.jpg'))[0]
    im=Image.open(f).convert('RGB'); W,H=im.size
    im=im.crop((0,0,int(round(H*1.5))-1,H)).rotate(90,expand=True)
    w,h2=im.size; im=im.crop((2,2,w-2,h2-2)); w,h2=im.size
    t=w*1350/1080
    if h2>t: top=int((h2-t)*(1-sh)); im=im.crop((0,top,w,int(top+t)))
    im=im.resize((1080,1350),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=70,threshold=2))
    im=ImageEnhance.Color(im).enhance(1.08)
    im.save(f'img/{k}.jpg',quality=93); print(k,(W,H))
