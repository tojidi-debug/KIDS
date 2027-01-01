# 레시피 바로 앞 장면의 끝: 백이 발이 아래에서 살짝 나와 콩 찍고 내려가면 그 자리에 소담이네 도장이 남는다.
# overlay(W,H,FPS,light) -> (RGBA 프레임 목록, 길이)   press_sound(SR) -> 소리
import numpy as np
from PIL import Image,ImageFilter
from sign import sign
LEN=2.5;UP=(.05,.45);DOWN=.72;OFF=(.98,1.36)   # 나오기, 콩, 빠지기
def paw_img(w):
  a=np.asarray(Image.open('/home/claude/recipe/ref/paw_green.png').convert('RGB')).astype(float)[:892]
  r,g,b=a[...,0],a[...,1],a[...,2];k=np.clip((g-np.maximum(r,b))/235,0,1);al=np.clip((1-k-.06)/.9,0,1)
  c=a.copy();c[...,1]=np.minimum(g,np.maximum(r,b)*1.0);c=np.where(al[...,None]>.02,np.clip(c/np.maximum(al[...,None],.25) if False else c,0,255),0)
  # 반투명 가장자리는 갈색 선 색으로 통일(초록 기운 제거)
  e=(al>.0)&(al<.9);c[e]=[112,76,54]
  im=Image.fromarray(np.dstack([c,al*255]).astype('uint8'));im=im.crop((225,205,660,892));return im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
def smooth(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def overlay(W=1080,H=1920,FPS=30,light=True):
  s=sign('A',W/1080,light=light);al=s.split()[3]
  h=Image.new('RGBA',s.size,((70,46,34) if light else (255,250,242))+(0,));h.putalpha(al.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v:int(v*(.5 if light else .8))));h.alpha_composite(s);s=h
  sx,sy=W-s.width-36,H-s.height-26;cx,cy=sx+s.width/2,sy+s.height/2;pw=int(s.width*1.0);P=paw_img(pw);top=cy-P.width*.40;out=[]
  for n in range(int(LEN*FPS)):
    t=n/FPS;o=Image.new('RGBA',(W,H),(0,0,0,0))
    if t>=OFF[0]+.03:o.alpha_composite(s,(int(sx),int(sy)))
    hide=H+12;y=None;sq=1;dx=0
    if UP[0]<=t<OFF[1]:
      if t<DOWN-.1:
        u=(t-UP[0])/(UP[1]-UP[0]);y=hide+(top-34-hide)*smooth(u);dx=5*np.sin((t-UP[0])*17)*(u>.6)
      elif t<DOWN:y=top-34+34*((t-DOWN+.1)/.1)**2
      elif t<OFF[0]:v=t-DOWN;y=top;sq=1-.10*np.exp(-9*v)*np.cos(v*22)
      else:y=top+(hide-top)*smooth((t-OFF[0])/(OFF[1]-OFF[0]))
      p=P.resize((int(P.width*(2-sq)),int(P.height*sq)),Image.LANCZOS) if sq!=1 else P
      o.alpha_composite(p,(int(min(cx-p.width/2+dx,W-p.width)),int(y+(P.width*.5)*(1-sq)))) if y<H else None
    out.append(o)
  return out
def press_sound(SR=44100):
  y=np.zeros(int(LEN*SR))
  def hit(t,f,a,d):
    n=int(d*SR);k=np.arange(n)/SR;i=int(t*SR);y[i:i+n]+=a*np.sin(2*np.pi*f*k)*np.exp(-k/(d/5))*np.minimum(k/.003,1)
  hit(DOWN,260,.9,.22);hit(OFF[0]+.18,880,.28,.4);hit(OFF[0]+.30,1175,.24,.5);return y
