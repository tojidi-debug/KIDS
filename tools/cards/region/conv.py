import sys,glob,os
from PIL import Image,ImageEnhance
import numpy as np
# 낮 그림은 종이색(아이보리)을 없애 하얗게 한다. 저녁 그림은 EVE에 적힌 이름이면 그대로 둔다
EVE=set(open('eve.txt').read().split()) if os.path.exists('eve.txt') else set()
def white(im):
    a=np.asarray(im).astype(np.float32);h=a.shape[0];s=np.median(a[:int(h*.3)].reshape(-1,3),0)
    b=np.clip(a/s*255,0,255);l=b.min(2,keepdims=True);t=np.clip((l-226)/22,0,1)
    return Image.fromarray((b*(1-t)+255*t).astype(np.uint8))
# usage: conv.py key=hash ...  -> copies tmp png by hash suffix, rotates back, saves img/key.jpg (1080x1350)
D='/tmp/claude-tool-results/16a7aaff-04e5-580a-a54b-82b8574f2027/'
import os
D2='/home/claude/capold/'
for a in sys.argv[1:]:
    k,h=a.split('=')
    f=(glob.glob(D+'*'+h+'.png')+glob.glob(D2+'*'+h+'.png'))[0]
    im=Image.open(f).convert('RGB').rotate(-90,expand=True)
    w,h2=im.size
    # trim any black edge
    im=im.crop((2,2,w-2,h2-2)); w,h2=im.size
    t=w*1350/1080
    if h2>t: im=im.crop((0,int(h2-t),w,h2))   # keep bottom, trim sky
    else:
        nw=h2*1080/1350; x=(w-nw)/2; im=im.crop((int(x),0,int(x+nw),h2))
    im=im.resize((1080,1350),Image.LANCZOS)
    im=ImageEnhance.Color(im).enhance(1.12)
    im=im if k in EVE else white(im)
    im.save(f'img/{k}.jpg',quality=93); print(k,im.size)
