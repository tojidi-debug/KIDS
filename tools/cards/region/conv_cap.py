import sys,glob,os
from PIL import Image,ImageEnhance
# usage: conv.py key=hash ...  -> copies tmp png by hash suffix, rotates back, saves img/key.jpg (1080x1350)
D='/tmp/claude-tool-results/16a7aaff-04e5-580a-a54b-82b8574f2027/'
for a in sys.argv[1:]:
    k,h=a.split('='); sh=0
    if ':' in h: h,sh=h.split(':'); sh=float(sh)
    f=glob.glob(D+'*'+h+'.png')[0]
    im=Image.open(f).convert('RGB').rotate(90,expand=True)
    w,h2=im.size
    # trim any black edge
    im=im.crop((2,2,w-2,h2-2)); w,h2=im.size
    t=w*1350/1080
    if h2>t: im=im.crop((0,int((h2-t)*(1-sh)),w,int((h2-t)*(1-sh)+t)))   # keep bottom, trim sky
    else:
        nw=h2*1080/1350; x=(w-nw)/2; im=im.crop((int(x),0,int(x+nw),h2))
    im=im.resize((1080,1350),Image.LANCZOS)
    im=ImageEnhance.Color(im).enhance(1.12)
    im.save(f'img/{k}.jpg',quality=93); print(k,im.size)
