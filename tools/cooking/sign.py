# 시그니처: 백이 분홍 발자국 + 소담이네. sign(kind,w) -> RGBA
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
FD='/home/claude/recipe/fonts/'
PINK=(238,140,152);DEEP=(214,104,122);INK=(104,74,62)
def paw(s,col=PINK,tex=True,seed=3):
  Z=4;S=s*Z;m=Image.new('L',(S,S),0);d=ImageDraw.Draw(m)
  def el(cx,cy,rx,ry,a):
    e=Image.new('L',(S,S),0);ImageDraw.Draw(e).ellipse((S*(cx-rx),S*(cy-ry),S*(cx+rx),S*(cy+ry)),fill=255);m.paste(255,(0,0),e.rotate(a,center=(S*cx,S*cy),resample=Image.BICUBIC))
  el(.17,.45,.088,.118,22);el(.37,.235,.095,.13,7);el(.63,.235,.095,.13,-7);el(.83,.45,.088,.118,-22)
  el(.5,.64,.2,.17,0);el(.35,.745,.135,.115,-18);el(.65,.745,.135,.115,18);el(.5,.74,.2,.115,0)
  m=m.filter(ImageFilter.GaussianBlur(S*.026)).point(lambda v:max(0,min(255,int((v-118)*12))))
  m=m.resize((s,s),Image.LANCZOS);a=np.asarray(m).astype(float)
  if tex:
    r=np.random.default_rng(seed);k=max(6,s//7);n=np.asarray(Image.fromarray((r.random((k,k))*255).astype('uint8')).resize((s,s),Image.BICUBIC)).astype(float)/255
    a*=.80+.2*n
  o=np.zeros((s,s,4),'uint8');o[...,:3]=col;o[...,3]=a.clip(0,255);return Image.fromarray(o)
def text(t,font,size,col):
  f=ImageFont.truetype(FD+font,size);b=f.getbbox(t);im=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8),(0,0,0,0));ImageDraw.Draw(im).text((4-b[0],4-b[1]),t,font=f,fill=col+(255,));return im
def sign(kind,s=3,light=False):
  # light=True: 어두운 바탕(나무 식탁)용 크림색 글씨
  INK=(255,244,228) if light else (104,74,62);PINK=(250,160,172) if light and kind!='B' else (238,140,152)
  q=lambda v:int(v*s)
  if kind=='A':   # 발자국 옆 글씨
    p=paw(q(62),PINK).rotate(14,expand=True,resample=Image.BICUBIC);t=text('소담이네','NanumPenScript-Regular.ttf',q(60),INK)
    o=Image.new('RGBA',(p.width+t.width+q(8),max(p.height,t.height)),(0,0,0,0));o.alpha_composite(p,(0,(o.height-p.height)//2));o.alpha_composite(t,(p.width+q(6),(o.height-t.height)//2+q(4)));return o
  if kind=='B':   # 동그란 도장
    D=q(128);Z=4;o=Image.new('RGBA',(D,D),(0,0,0,0));r=Image.new('RGBA',(D*Z,D*Z),(255,250,244,0));e=q(4)*Z;ImageDraw.Draw(r).ellipse((e,e,D*Z-e,D*Z-e),fill=(255,250,244,225),outline=PINK+(255,),width=q(2.6)*Z);o=r.resize((D,D),Image.LANCZOS)
    p=paw(q(58));o.alpha_composite(p,((D-p.width)//2,q(15)));t=text('소담이네','NanumPenScript-Regular.ttf',q(37),DEEP);o.alpha_composite(t,((D-t.width)//2,q(76)));return o.rotate(8,resample=Image.BICUBIC,expand=True)
  if kind=='C':   # 글씨 아래 콩콩 두 발자국
    t=text('소담이네','NanumBrushScript-Regular.ttf',q(64),INK);o=Image.new('RGBA',(t.width+q(64),t.height+q(34)),(0,0,0,0));o.alpha_composite(t,(0,q(26)))
    p=paw(q(40),PINK).rotate(-22,expand=True,resample=Image.BICUBIC);o.alpha_composite(p,(t.width+q(2),0));p=paw(q(32),PINK,seed=5).rotate(-34,expand=True,resample=Image.BICUBIC);o.alpha_composite(p,(t.width-q(6),q(44)));return o
if __name__=='__main__':
  W=Image.new('RGB',(1500,620),(253,249,240));x=70
  for k in 'ABC':
    g=sign(k,3);g.save(f'sign_{k}.png');g=g.resize((400,int(g.height*400/g.width)),Image.LANCZOS) if k!='B' else g;W.paste(g,(x,300-g.height//2),g);ImageDraw.Draw(W).text((x+180,540),k,font=ImageFont.truetype(FD+'Gaegu-Bold.ttf',48),fill=INK);x+=480
  W.save('clips/sign_all.jpg')
