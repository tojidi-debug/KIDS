import cv2,numpy as np,subprocess as sp,sys
from puppet import *
S=np.sin;pi=np.pi
I=cv2.imread('ref/up/kite.jpg').astype('float32');H0,W=I.shape[:2];TOP=263
# --- 연 오려내기
Y,X=np.mgrid[0:H0,0:W].astype('float32')
poly=np.array([[625,105],[778,30],[880,150],[800,225],[835,330],[822,400],[752,466],[715,455],[700,410],[670,486],[610,470],[575,425],[660,250]],'int32')
M=np.zeros((H0,W),'uint8');cv2.fillPoly(M,[poly],255)
hsv=cv2.cvtColor(I.astype('uint8'),cv2.COLOR_BGR2HSV)
sky=(Y<540)&(hsv[...,0]>100)&(hsv[...,0]<116)&(hsv[...,1]>110)
ok=sky&(cv2.dilate(M,np.ones((15,15)))==0)
A=lambda x,y:np.stack([np.ones_like(x),x,y,x*y,x*x,y*y],-1)
xs=X/W;ys=Y/H0;c=np.stack([np.linalg.lstsq(A(xs[ok],ys[ok])[::37],I[...,k][ok][::37],rcond=None)[0] for k in range(3)],-1);SK=A(xs,ys)@c
diff=np.abs(I-SK).sum(-1);K=((diff>34)&(M>0)&~((Y>225)&(Y<330)&(X>np.interp(Y,[225,250,270,290,310,330],[775,780,790,801,812,822])))).astype('uint8')*255
K=cv2.morphologyEx(K,cv2.MORPH_CLOSE,np.ones((7,7)));n,l,st,_=cv2.connectedComponentsWithStats(K);K=np.where(np.isin(l,[i for i in range(1,n) if st[i,4]>900]),255,0).astype('uint8')
# 안쪽 구멍 채우기(연 종이)
ct,_=cv2.findContours(K,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);F=np.zeros_like(K);cv2.drawContours(F,ct,-1,255,-1)
K=cv2.GaussianBlur(cv2.erode(F,np.ones((3,3))),(0,0),.8)
cv2.imwrite('ep6/k.png',np.dstack([I.astype('uint8'),K]))
# --- 배경판: 연과 실 지우기
rng=np.random.default_rng(1);noise=(I-cv2.GaussianBlur(I,(0,0),3))[0:200,150:600];noise=np.tile(noise,(3,3,1))[:H0,:W] if False else np.pad(noise,((0,max(0,500-200)),(0,W-450),(0,0)),mode='reflect')[:500]
BG=I.copy();m=cv2.GaussianBlur(cv2.dilate(F,np.ones((17,17))),(0,0),3).astype('float32')[...,None]/255;G=SK.copy();G[:500]+=noise;BG=BG*(1-m)+G*m
L=np.zeros((H0,W),'uint8');
br=(I-SK).sum(-1)
pts=[]
for yy in range(215,690,3):
  xg=686-(yy-192)*(686-387)/498;a0=int(xg-26);row=(I[yy].min(-1)-cv2.GaussianBlur(I[yy].min(-1)[None],(0,0),9)[0])[a0:a0+52];pts.append((a0+int(row.argmax()),yy))
pts=np.array(pts);fit=np.polyfit(pts[:,1],pts[:,0],2)
for _ in range(4):
  e=np.abs(np.polyval(fit,pts[:,1])-pts[:,0]);g=e<max(3,np.median(e)*2);fit=np.polyfit(pts[g,1],pts[g,0],2)
yy=np.arange(188,700);cv2.polylines(L,[np.stack([np.polyval(fit,yy),yy],-1).astype('int32')],False,255,15);print('실',fit,g.mean());L[693:]=0
L2=L.copy();BG=cv2.inpaint(BG.clip(0,255).astype('uint8'),L2,5,cv2.INPAINT_TELEA)
# 위쪽 하늘 늘리기
ext=np.repeat(cv2.GaussianBlur(BG,(0,0),25)[6:7].astype('float32'),TOP,0);e=np.linspace(-9,0,TOP)[:,None,None];ext=ext+e+np.pad(noise,((0,0),(0,0),(0,0)))[:TOP];BG=np.vstack([ext.clip(0,255).astype('uint8'),BG]);H=H0+TOP
cv2.imwrite('ep6/bg.png',BG)
T0=TOP;o=lambda y:y+T0
w=lambda a,f,p=0:(lambda t:a*S(2*pi*f*t+p))
bump=lambda t,f,p=0:abs(S(pi*f*t+p))
parts=[
 # 소담: 고개, 머리끝, 목도리, 실 당기는 손
 part(215,o(690),165,o(560),175,190,w(1.9,.32)),
 part(110,o(640),62,o(745),80,140,lambda t:(7,2*pi*.7*t,.028),'wave'),
 part(150,o(720),45,o(830),95,150,lambda t:(10,2*pi*.85*t,.035),'wave'),
 part(330,o(790),335,o(745),105,100,lambda t:(3*S(2*pi*.9*t),7*S(2*pi*.9*t)),'move'),
 # 엄마: 고개, 손뼉
 part(770,o(700),785,o(590),150,140,w(2.3,.42,1)),
 part(690,o(790),683,o(735),75,95,lambda t:(0,-9*bump(t,2.1)),'move'),
 # 백이: 깡충, 두 발 번갈아 잡기
 part(320,o(1215),335,o(1060),170,210,lambda t:(5*S(2*pi*.55*t),-15*bump(t,1.1)),'move'),
 part(385,o(1030),408,o(988),48,56,w(17,1.1)),
 part(365,o(1065),378,o(1030),36,36,w(-13,1.1)),
 part(255,o(1160),232,o(1115),50,75,w(11,.8)),
 # 아기 고양이: 흉내
 part(465,o(1200),463,o(1130),90,105,lambda t:(4*S(2*pi*.7*t+1),-12*bump(t,1.4,.9)),'move'),
 part(490,o(1095),498,o(1068),28,34,w(11,1.4,1)),
 part(430,o(1160),413,o(1150),30,38,w(14,1.2)),
 # 강아지: 뛰기, 꼬리 살랑
 part(610,o(1130),590,o(1015),165,175,lambda t:(5*S(2*pi*.6*t),-20*bump(t,1.25,.5)),'move'),
 part(640,o(1060),666,o(1052),42,50,w(20,2.6)),
 part(520,o(965),502,o(950),40,45,w(15,1.25)),
 # 나뭇가지
 part(0,o(430),80,o(420),150,120,w(1.3,.3)),part(800,o(1300),790,o(1210),150,130,w(1.2,.4,2)),
 # 구름
 part(0,0,110,o(285),190,75,lambda t:(2.2*t,0),'move'),part(0,0,870,o(385),150,150,lambda t:(2*t,0),'move'),
]
B=Puppet(BG,parts)
# 연 조각: 실 묶인 곳을 축으로 기울고, 꼬리는 물결
kx0,ky0=560,20;k=np.dstack([I.astype('uint8'),K])[ky0:500,kx0:900];pad=90;k=cv2.copyMakeBorder(k,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=(0,0,0,0));k=k.astype('float32');k[...,:3]*=k[...,3:]/255
hh,ww=k.shape[:2];KY,KX=np.mgrid[0:hh,0:ww].astype('float32');piv=(686-kx0+pad,192-ky0+pad)
def kite(t):
  s=np.clip((KY-(250-ky0+pad))/230,0,1);ph=2*pi*1.15*t
  dx=s**1.1*(20*S(KY*.026-ph)+6*S(KY*.05-ph*1.7));dy=s*5*S(KY*.03-ph+1)
  q=cv2.remap(k,KX+dx.astype('float32'),KY+dy.astype('float32'),cv2.INTER_CUBIC,borderValue=(0,0,0,0))
  cx=700+46*S(2*pi*.17*t)+12*S(2*pi*.5*t);cy=300+34*S(2*pi*.23*t+1)+9*S(2*pi*.7*t);a=7*S(2*pi*.21*t+.6)+2.5*S(2*pi*.8*t)
  R=cv2.getRotationMatrix2D(piv,a,1.0);R[:,2]+=(cx-piv[0],cy-piv[1]);return cv2.warpAffine(q,R,(W,H),flags=cv2.INTER_CUBIC),(cx,cy)
sea=((Y>600)&(Y<770)&(I.min(-1)>190)&(X>380)&(X<660)).astype('float32');sea=np.vstack([np.zeros((TOP,W),'float32'),sea])
r2=np.random.default_rng(4);tw=cv2.resize(r2.random((60,40)).astype('float32')*6.28,(W,H),interpolation=cv2.INTER_NEAREST)
fl=[(r2.random()*W,r2.random()*H,r2.uniform(1.2,2.8),r2.uniform(28,55),r2.random()*6) for _ in range(0)]
def frame(t):
  f=B.frame(t).astype('float32');f+=(sea*26*S(2*pi*.9*t+tw))[...,None]
  q,(cx,cy)=kite(t);hx=387+3*S(2*pi*.9*t);hy=o(688)+7*S(2*pi*.9*t)
  u=np.linspace(0,1,60);sag=10+5*S(2*pi*.4*t);px=hx+(cx-hx)*u+sag*S(pi*u)*.8;py=hy+(cy-hy)*u+sag*S(pi*u);ln=np.zeros((H*2,W*2),'uint8');cv2.polylines(ln,[np.stack([px,py],-1).__mul__(2).astype('int32')],False,255,6,cv2.LINE_AA);ln=cv2.resize(ln,(W,H),interpolation=cv2.INTER_AREA).astype('float32')[...,None]/255
  f=f*(1-ln*.92)+np.array([244,248,250])*ln*.92
  f=f*(1-q[...,3:]/255)+q[...,:3]
  f=f.clip(0,255).astype('uint8')
  for x,y,s,v,p in fl:cv2.circle(f,(int((x+14*S(t+p)+12*t)%W*8),int((y+v*t)%H*8)),int(s*8),(255,255,255),-1,cv2.LINE_AA,3)
  return f
if __name__=='__main__':
  if sys.argv[1]=='test':
    cv2.imwrite('clips/k6.jpg',np.hstack([cv2.resize(frame(t),(461,820)) for t in(0,.45,1.3,2.2)]))
  else:
    D=float(sys.argv[2]);A0=float(sys.argv[3]) if len(sys.argv)>3 else 0;cv2.setNumThreads(1);p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,drawtext=fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc:text=AI 이미지 · ChatGPT:x=36:y=44:fontsize=24:fontcolor=white@0.85:borderw=2:bordercolor=black@0.35,format=yuv420p',*'-c:v libx264 -crf 17 -preset veryfast -video_track_timescale 15360'.split(),sys.argv[1]],stdin=sp.PIPE)
    for n in range(int(D*30)):p.stdin.write(frame(A0+n/30).tobytes())
    p.stdin.close();p.wait()
