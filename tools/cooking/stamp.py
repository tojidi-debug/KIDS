# 레시피 장 마지막 도장: 백이가 콩콩 걸어와 발자국을 찍고, 작은 발자국이 '소담이네'로 바뀐다.
# python3 stamp.py 레시피.png out.mp4 [light|dark]   (소리는 pops()를 join.py가 섞는다)
import sys,subprocess as sp,numpy as np
from PIL import Image,ImageDraw,ImageFont
from sign import paw,FD
RT=5.0;FPS=30;STEP=[.70,.88,1.06,1.24];BIG=1.48;LET=[1.95,2.07,2.19,2.31]
E='-c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360'.split()
def pops(SR=44100):
  y=np.zeros(int(RT*SR))
  def hit(t,f,a,d):
    n=int(d*SR);k=np.arange(n)/SR;s=np.sin(2*np.pi*(f*k+f*.5*.02*(1-np.exp(-k/.02))))*np.exp(-k/(d/5))*np.minimum(k/.002,1);i=int(t*SR);y[i:i+n]+=a*s
  for i,t in enumerate(STEP):hit(t,520+60*(i%2),.35,.12)
  hit(BIG+.08,300,.8,.22)
  for t,f in zip(LET,(784,880,988,1175)):hit(t,f,.28,.35)
  return y
def ease(u):  # 통통 튀어 제자리로
  u=np.clip(u,0,1);return 1+np.exp(-5*u)*np.cos(u*13)*-1*(u<1)
def build(page,out,light=True):
  B=Image.open(page).convert('RGBA');W,H=B.size
  ink=(255,244,228) if light else (104,74,62);pk=(250,160,172) if light else (238,140,152)
  f=ImageFont.truetype(FD+'NanumPenScript-Regular.ttf',180);Z=3;T='소담이네';f0=f
  tw=f.getlength(T)/Z;X0=W-36-tw;CY=H-62;PX=X0-44;G=[]
  for i,c in enumerate(T):
    im=Image.new('RGBA',(240,260),(0,0,0,0));ImageDraw.Draw(im).text((120-f.getlength(c)/2,130),c,font=f,fill=ink+(255,),anchor='lm');G.append((im,X0+(f.getlength(T[:i])+f.getlength(c)/2)/Z))
  big=paw(300,pk);sm=paw(120,pk,seed=5)
  def put(o,im,cx,cy,s,a=0,sq=1):
    w,h=max(1,int(im.width*s*(2-sq))),max(1,int(im.height*s*sq));g=im.resize((w,h),Image.LANCZOS)
    if a:g=g.rotate(a,expand=True,resample=Image.BICUBIC)
    o.alpha_composite(g,(int(cx-g.width/2),int(cy-g.height/2)))
  p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',*E,out],stdin=sp.PIPE)
  last=None
  for n in range(int(RT*FPS)):
    t=n/FPS
    if last is not None and t>LET[-1]+.75:p.stdin.write(last);continue
    o=B.copy()
    for i,(g,cx) in enumerate(G):
      k=3-i  # 오른쪽부터 걸어온다
      if STEP[k]<=t<LET[i]:put(o,sm,cx,CY+(-9 if k%2 else 9),.27*min(1.15,.5+(t-STEP[k])*8) if t<STEP[k]+.08 else .27,62+(-10 if k%2 else 10))
      if t>=LET[i]:
        u=(t-LET[i])/.6;s=max(.05,ease(u));put(o,g,cx,CY+4-10*max(0,1-u*2.2),s/Z)
    if t>=BIG:
      u=(t-BIG)
      if u<.09:put(o,big,PX,CY-46*(1-u/.09)**1,.27,14)
      else:
        v=min(1,(u-.09)/.55);put(o,big,PX,CY,.215,14,1-.28*np.exp(-5*v)*np.cos(v*14))
    last=o.convert('RGB').tobytes();p.stdin.write(last)
  p.stdin.close();p.wait();o.convert('RGB').save(out[:-4]+'_end.png')
if __name__=='__main__':build(sys.argv[1],sys.argv[2],(sys.argv[3:] or ['light'])[0]=='light')
