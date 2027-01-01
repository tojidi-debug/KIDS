# 단팥죽 편, Claude 방식: 자세가 다른 그림을 넘기는 손그림 애니메이션. 겹쳐 흐리기(페이드) 없이 그 부분만 바로 바꾼다.
import cv2,numpy as np,subprocess as sp,sys
W,H,FPS=1080,1920,30;K=W/756
def up(p):
  i=cv2.resize(cv2.imread(p),(W,H),interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(i,1.45,cv2.GaussianBlur(i,(0,0),2),-.45,0)
I={f'{s}{k}':up(f'cl/{s}{k}.png').astype(np.float32) for s in 'abc' for k in (1,2,3)}
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def box(x0,y0,x1,y1,f=7):
  m=np.zeros((H,W),np.float32);m[int(y0*K):int(y1*K),int(x0*K):int(x1*K)]=1;return cv2.GaussianBlur(m,(0,0),f*K/3)[...,None]
AF=box(180,462,348,662);AC=box(350,780,735,1118);BC=box(0,465,322,716);BH=box(322,480,800,870);CW=box(228,455,702,905)
bl=lambda cx,cy,sx,sy:np.exp(-((xx-cx*K)/(sx*K))**2-((yy-cy*K)/(sy*K))**2)
def warp(i,dx,dy):return cv2.remap(i,(xx-dx).astype(np.float32),(yy-dy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
memo={}
def comp(base,*ps):
  k=(base,)+tuple(n for n,_ in ps)
  if k not in memo:
    o=I[base].copy()
    for n,m in ps:
      if n!=base:o=o*(1-m)+I[n]*m
    memo[k]=o
  return memo[k]
def at(t,tl):return [v for s,v in tl if s<=t][-1]
ez=lambda t,a,d:(lambda u:u*u*(3-2*u))(np.clip((t-a)/d,0,1))
r=np.random.default_rng(4)
def flakes(n,lo,hi):return np.c_[r.uniform(0,W,n),r.uniform(0,H,n),r.uniform(lo,hi,n),r.uniform(70,150,n),r.uniform(0,6.3,n)]
FA=flakes(95,2.2,5.5);FC=flakes(150,1.4,3.0)
def snow(f,t,F,mask=None,v=1):
  L=np.zeros((H,W),np.float32)
  for x,y,s,sp_,p in F:
    cv2.circle(L,(int(((x+14*np.sin(t*1.1+p)+t*12)%W)*16),int(((y+sp_*v*t)%H)*16)),int(s*16),.92,-1,cv2.LINE_AA,4)
  L=cv2.GaussianBlur(L,(0,0),.9)
  if mask is not None:L=L*mask
  return f*(1-L[...,None])+np.array([252,253,255],np.float32)*L[...,None]
def poly(p):m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[(np.array(p)*K).astype(int)],1.);return cv2.GaussianBlur(m,(0,0),1.5)
WB=poly([(0,0),(176,0),(178,318),(0,372)]);WC=poly([(96,165),(374,190),(374,800),(96,812)])
# 눈이 눈사람, 오리, 처마 앞으로 지나가는 것은 자연스럽다. 소담 앞(숟가락 쪽)은 가리지 않는다
def steam(cx,cy,sx,sy,t,a=3.2):
  g=bl(cx,cy,sx,sy);h=np.clip((cy+sy-yy/K)/(2*sy),0,1);return g*h*a*K*np.sin(yy/(34*K)+t*3.0),g*h*a*.5*K*np.sin(yy/(52*K)+t*2.2+1)
def crop(f,cx,cy,z):
  if z==1:return f
  w,h=W/z,H/z;x=np.clip(cx*K-w/2,0,W-w);y=np.clip(cy*K-h/2,0,H-h);M=np.float32([[z,0,-x*z],[0,z,-y*z]]);return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4)
def A(t):
  s2=t>=3.7;u=t-3.7 if s2 else t
  cat=at(u,[(0,'a1'),(.9,'a2'),(1.15,'a1'),(1.45,'a2'),(1.7,'a1'),(2.5,'a2'),(2.8,'a1'),(3.1,'a2')]) if not s2 else at(u,[(0,'a1'),(.35,'a2'),(.6,'a1'),(.85,'a2'),(1.25,'a3')])
  face=at(t,[(0,'a1'),(.55,'a2'),(.67,'a1'),(1.9,'a2'),(3.2,'a1')]) if not s2 else 'a3'
  f=comp('a1',(face,AF),(cat,AC))
  sw=2.2*np.sin(t*2.6)*K;hd=1.6*np.sin(t*2.1)*K
  dx=bl(262,575,90,95)*hd*.5+bl(485,905,55,60)*sw+bl(395,880,35,45)*sw*.8+bl(150,690,40,70)*1.8*K*np.sin(t*1.9)
  dy=bl(262,575,100,110)*hd
  if cat=='a3':dy=dy+bl(590,870,70,60)*1.8*K*np.sin(u*4.2);dx=dx+bl(695,930,25,50)*4*K*np.sin(u*3.4)
  else:dx=dx+bl(706,1000,22,45)*4.5*K*np.sin(t*4)
  f=warp(f,dx,dy);f=snow(f,t,FA);return crop(f,505,860,1.42) if s2 else f
def B(t):
  s2=t>=3.6;u=t-3.6 if s2 else t
  hand='b1' if t<2.5 or s2 and False else 'b3'
  cat=at(t,[(0,'b1'),(.9,'b2'),(1.7,'b1'),(2.1,'b2'),(2.9,'b3')])
  f=comp('b1',(hand,BH),(cat,BC))
  dx,dy=steam(528,200,110,150,t)
  if hand=='b1':   # 굴리기: 위쪽 손과 새알심이 작은 원을 그린다
    w=9.0;g=bl(500,610,105,48);b=bl(436,668,34,34);dx=dx+g*6.5*K*np.cos(w*t);dy=dy+g*2.6*K*np.sin(w*t)+b*1.5*K*np.sin(w*t)
  else:
    p=ez(t,3.0,.35)-ez(t,3.45,.35)+(ez(t,4.6,.35)-ez(t,5.1,.35));dy=dy+bl(470,665,95,50)*3.5*K*p
  dy=dy+bl(215,640,70,60)*1.6*K*np.sin(t*3.2)*(cat=='b3')+bl(528,378,120,28)*1.3*K*np.sin(t*7+xx/(23*K))
  f=warp(f,dx,dy);f=snow(f,t,FA,WB);return crop(f,300,690,1.4) if s2 else f
def C(t):
  s=0 if t<4.1 else 1 if t<6.5 else 2
  w=at(t,[(0,'c1'),(.9,'c2'),(2.3,'c1'),(3.1,'c2'),(4.1,'c1'),(4.35,'c3')])
  f=comp('c1',(w,CW))
  dx,dy=steam(345,800,75,75,t,2.6)
  n=(1.5*np.sin(t*5.5) if w=='c2' else 1.3*np.sin(t*2)) if w!='c3' else -3*ez(t,4.35,.18)+1.2*ez(t,4.6,.3)
  dy=dy+bl(520,560,100,110)*n*K
  br=np.sin(t*2.5);dy=dy-bl(610,1105,105,70)*3.4*K*br;dx=dx+bl(640,1180,45,22)*2.2*K*np.sin(t*1.7)
  f=warp(f,dx,dy);f=snow(f,t,FC,WC*(1-CWm),.55)
  return crop(f,482,514,1.38) if s==0 else crop(f,330,514,1.38) if s==1 else crop(f,560,1060,1.5)
CWm=poly([(372,455),(700,455),(700,905),(235,905),(235,860),(300,770),(372,765)]) 
S={'A':(A,7.0),'B':(B,7.0),'C':(C,9.6)}
if __name__=='__main__':
  for n in sys.argv[1]:
    fn,d=S[n]
    if len(sys.argv)>2:
      o=[cv2.resize(fn(x).clip(0,255).astype(np.uint8),(270,480)) for x in np.linspace(.05,d-.05,int(sys.argv[2]))];cv2.imwrite(f'/tmp/cs/c9{n}.jpg',np.vstack([np.hstack(o[:len(o)//2]),np.hstack(o[len(o)//2:])]));continue
    p=sp.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p cl/{n}v.mp4'.split(),stdin=sp.PIPE)
    for k in range(int(d*FPS)):p.stdin.write(fn(k/FPS).clip(0,255).astype(np.uint8).tobytes())
    p.stdin.close();p.wait();print(n)
