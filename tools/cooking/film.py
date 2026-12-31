import sys,math,subprocess,numpy as np,cv2,soundfile as sf
sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/kit');sys.argv=[sys.argv[0]]+sys.argv[1:]
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfiltfilt
import snd
FD='/home/claude/tojidi-debug/kids/tools/'
import glob
GD=[f for f in glob.glob(FD+'**/*',recursive=True) if 'owun' in f and f.endswith('ttf')][0]
W,H,FPS=1080,1920,30;PV='pv' in sys.argv
# name, dur, (cx0,cx1), (cy0,cy1), (z0,z1), effects, caption
S=[('d29b83db',3.8,(560,330),(512,512),(1.0,1.03),dict(glint=(675,440,820,60),sun=(668,418),snow=26),'새해 첫 해'),
('fbaa1dd9',2.7,(300,400),(512,512),(1.0,1.07),dict(snow=60,glint=(350,330,560,190)),'집으로 가는 길'),
('968143f0',3.3,(400,430),(520,540),(1.0,1.09),dict(snow=46),'텃밭 대파 한 단'),
('14b7aab2',3.4,(500,330),(512,540),(1.0,1.05),dict(dust=1),'가래떡은 어슷하게'),
('153a8323',3.0,(430,460),(512,540),(1.0,1.07),dict(flow=(508,110,455,470,17,1),ring=(590,650,120,34),oil=(430,680,300,110)),'물에 살살 헹구고'),
('9cd9257f',2.8,(400,440),(530,560),(1.1,1.0),dict(steam=(400,520,250,430),oil=(385,570,210,110)),'소고기 달달 볶고'),
('fb3b54af',3.5,(420,390),(512,545),(1.0,1.09),dict(flow=(498,245,492,455,13,0),steam=(390,430,300,420),oil=(400,610,300,170)),'달걀은 사르르'),
('27c20460',3.1,(480,450),(560,600),(1.0,1.1),dict(steam=(420,650,230,380),flow=(505,530,488,655,9,0),oil=(410,700,200,80)),'따끈하게 담아서'),
('6407a577',4.6,(300,520),(512,512),(1.0,1.0),dict(steam=(430,500,140,330),dust=1),'다 같이 떡국 한 그릇'),
('63d097b7',2.9,(350,320),(540,512),(1.08,1.0),dict(snow=40,steam=(262,515,40,120)),'천천히, 올 한 해도'),
('recipe',5.2,None,None,None,dict(steam=(545,1250,330,420)),None)]
XF=.17
def grade(a):
  h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]=np.clip(h[...,1]*1.08,0,255);a=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
  return np.clip(a.astype(np.float32)*1.03,0,255).astype(np.uint8)
def tex(seed,n=512):
  r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32)
  for s,w in((48,1),(24,.6),(12,.3)):
    f=np.fft.fft2(r.normal(size=(n,n)));k=np.fft.fftfreq(n)[:,None]**2+np.fft.fftfreq(n)[None]**2;g=np.real(np.fft.ifft2(f*np.exp(-k*(2*math.pi**2)*(s/2.5)**2)));o+=w*g/g.std()
  o=(o-o.min())/(o.max()-o.min());return o
T1,T2=tex(1),tex(2)
def smooth(u):return u*u*(3-2*u)
class Sc:
  def __init__(s,i):
    s.n,s.d,s.cx,s.cy,s.z,s.fx,s.cap=S[i];s.r=np.random.default_rng(i+5)
    if s.n=='recipe':s.im=cv2.imread('떡국 레시피 한 장.png');s.k=1
    else:
      a=cv2.imread(f'up/{s.n}_esrgan-thick.png');a=cv2.fastNlMeansDenoisingColored(a,None,6,8,5,15);a=cv2.bilateralFilter(a,7,14,3);s.im=cv2.resize(grade(a),None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(s.im,(0,0),2.4);s.im=cv2.addWeighted(s.im,1.7,b,-.7,0)
    N=s.fx.get('snow',0);s.sn=s.r.random((N,5))
    s.g=s.r.random((70,4));s.du=s.r.random((26,5))
  def M(s,t):
    if s.n=='recipe':return 1.,0.,0.
    u=smooth(min(1,max(0,t/s.d)))*.9+.1*t/s.d
    z=s.z[0]+(s.z[1]-s.z[0])*u;c=1920/1024*z;cx=s.cx[0]+(s.cx[1]-s.cx[0])*u;cy=s.cy[0]+(s.cy[1]-s.cy[0])*u
    wv,hv=540/c,960/c;W0=s.im.shape[1]/2;cx=min(max(cx,wv+1),W0-wv-1);cy=min(max(cy,hv),1024-hv)
    return c,540-cx*c,960-cy*c
  def frame(s,t):
    c,ox,oy=s.M(t)
    if s.n=='recipe':f=s.im.astype(np.float32).copy()
    else:f=cv2.warpAffine(s.im,np.float32([[c/2,0,ox],[0,c/2,oy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    P=lambda x,y:(x*c+ox,y*c+oy);x4=4
    lay=np.zeros((H//x4,W//x4),np.float32)
    if 'steam' in s.fx:
      x,y,rx,ry=s.fx['steam'];X,Y=P(x,y);RX,RY=rx*c,ry*c;gy,gx=np.mgrid[0:H:x4,0:W:x4].astype(np.float32)
      v=(Y-gy)/RY;hs=np.clip(v,0,1);sp=RX*(.62+.45*hs);sway=RX*.10*np.sin(gy/170+t*1.1)*hs
      m=np.exp(-(((gx-X-sway)/sp)**2)*2.2)*np.clip(v*5,0,1)*np.clip(1-hs,0,1)**1.25*(v>0)
      a=cv2.remap(T1,(gx*.42+sway*.2)%511,(gy*.34+t*62)%511,cv2.INTER_LINEAR);b=cv2.remap(T2,(gx*.55+40+t*7)%511,(gy*.5+t*95)%511,cv2.INTER_LINEAR)
      lay+=m*np.clip(a*b*4.2-.72,0,1)*.62
    if lay.max()>0:
      L=cv2.resize(cv2.GaussianBlur(lay,(0,0),2),(W,H),interpolation=cv2.INTER_CUBIC)[...,None].clip(0,.7);f=f*(1-L)+np.array([246,250,255],np.float32)*L
    if 'sun' in s.fx:
      X,Y=P(*s.fx['sun']);gy,gx=np.mgrid[0:H:x4,0:W:x4].astype(np.float32);r=np.hypot(gx-X,gy-Y);k=.26+.05*math.sin(t*1.7)+.10*t/s.d
      L=cv2.resize(np.exp(-(r/330)**2)*k+np.exp(-(r/90)**2)*.25,(W,H))[...,None];f=f+(np.array([150,215,255],np.float32)-f*.35)*L
    def dots(pts,col,bl):
      nonlocal f
      if not pts:return
      l=np.zeros((H//2,W//2),np.float32)
      for x,y,rx,ry,a in pts:
        if -30<x<W+30 and -30<y<H+30:
          q=np.zeros_like(l[:1]) if 0 else None;cv2.ellipse(l,(int(x*8),int(y*8)),(max(8,int(rx*8)),max(8,int(ry*8))),0,0,360,float(a),-1,cv2.LINE_AA,4)
      l=cv2.resize(cv2.GaussianBlur(l,(0,0),bl),(W,H))[...,None];f=f*(1-l)+np.array(col,np.float32)*l
    if 'glint' in s.fx:
      x0,y0,y1,sw=s.fx['glint'];p=[]
      for a,b,e,h in s.g:
        y=y0+(y1-y0)*b;X,Y=P(x0+(a-.5)*2*sw*(.35+.9*b),y);w=max(0,math.sin(t*(1.6+2.2*e)+h*6.28))**5
        if w>.02:p.append((X,Y,(5+16*b),(1.1+1.2*b),.85*w))
      dots(p,(214,240,255),.9)
    if 'oil' in s.fx:
      x0,y0,rx,ry=s.fx['oil'];p=[]
      for a,b,e,h in s.g:
        R=math.sqrt(a);X,Y=P(x0+rx*R*math.cos(b*6.28),y0+ry*R*math.sin(b*6.28));w=max(0,math.sin(t*(2.2+3.5*e)+h*6.28))**9
        if w>.02:p.append((X,Y,2.3+2*h,1.8+1.4*h,.9*w))
      dots(p,(225,248,255),1.0)
    if 'flow' in s.fx:
      xa,ya,xb,yb,w,wt=s.fx['flow'];p=[]
      for a,b,e,h in s.g[:46]:
        u=(b+t*(1.5+.5*e))%1;v=.75*u*u+.25*u;X,Y=P(xa+(xb-xa)*v+(a-.5)*w,ya+(yb-ya)*v);p.append((X,Y,1.5+1.5*e,8+15*u,.50*math.sin(math.pi*u)*(.5+.5*h)))
      dots(p,(255,252,246) if wt else (205,250,255),1.2)
    if 'ring' in s.fx:
      x0,y0,rx,ry=s.fx['ring'];l=np.zeros((H//2,W//2),np.float32);X,Y=P(x0,y0)
      for q in range(3):
        u=(t*.55+q/3)%1;cv2.ellipse(l,(int(X*8),int(Y*8)),(int((8+rx*c*u)*8),int((3+ry*c*u)*8)),0,0,360,float(.38*math.sin(math.pi*u)),2,cv2.LINE_AA,4)
      l=cv2.resize(cv2.GaussianBlur(l,(0,0),1.3),(W,H))[...,None];f=f*(1-l)+255*l
    if 'dust' in s.fx:
      p=[((a*W+14*math.sin(t*.8+e*6))%W,(b*H-t*(8+16*h))%H,1.6+2.6*g_,1.6+2.6*g_,.34*(.5+.5*math.sin(t*1.3+e*9))) for a,b,e,h,g_ in s.du];dots(p,(205,236,255),1.6)
    if len(s.sn):
      p=[]
      for a,b,e,h,g_ in s.sn:
        d=.35+.65*g_;x=(a*1.2*W-.1*W+26*math.sin(t*(.7+.6*e)+h*6.28)+t*14*d);y=((b*1.15*H+t*(95+190*d))%(1.1*H))-.05*H;p.append((x,y,1.5+4.6*d,1.5+4.6*d,.45+.4*d))
      dots(p,(255,253,250),1.1)
    return f
def capimg(t):
  z=54;f=ImageFont.truetype(GD,z);w=int(f.getlength(t));I=Image.new('RGBA',(w+160,170));d=ImageDraw.Draw(I);d.text((80,47),t,font=f,fill=(255,253,247,255),stroke_width=1,stroke_fill=(255,253,247,255))
  a=np.array(I);sh=cv2.GaussianBlur(a[...,3],(0,0),13).astype(np.float32)/255*1.5;sh=np.clip(sh,0,.8);return a[...,3].astype(np.float32)/255,sh
st=[];x=0
for s in S:st.append(x);x+=s[1]-XF
TT=x+XF
if 'plan' not in sys.argv:C=[capimg(s[6]) if s[6] else None for s in S];SC=[Sc(i) for i in range(len(S))]
lab=Image.new('L',(320,40));ImageDraw.Draw(lab).text((0,0),'AI 이미지 · Figma',font=ImageFont.truetype(GD,22),fill=255);lab=np.array(lab).astype(np.float32)/255
def one(i,t):
  f=SC[i].frame(t)
  if C[i]:
    al=min(1,max(0,(t-.45)/.5))*min(1,max(0,(S[i][1]-.35-t)/.4));al=smooth(al);a,sh=C[i];h,w=a.shape;X=(W-w)//2;Y={'968143f0':1660,'6407a577':1745,'153a8323':1690}.get(S[i][0],1500)
    r=f[Y:Y+h,X:X+w];r=r*(1-sh[...,None]*al*.8)+np.array([40,55,75],np.float32)*sh[...,None]*al*.8;f[Y:Y+h,X:X+w]=r*(1-a[...,None]*al)+np.array([247,253,255],np.float32)*a[...,None]*al
    r=f[34:74,40:360];l=lab[...,None]*.72;q=250 if r.mean()<175 else 70;f[34:74,40:360]=r*(1-l)+q*l
  return f
def at(T):
  i=max(k for k in range(len(S)) if st[k]<=T+1e-6);f=one(i,T-st[i])
  if i and T-st[i]<XF:
    u=smooth((T-st[i])/XF);f=one(i-1,T-st[i-1])*(1-u)+f*u
  return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
  if PV:
    sh=np.zeros((2*640,len(S)*360,3),np.uint8)
    for i in range(len(S)):
      for j,q in enumerate((.25,.75)):
        sh[j*640:j*640+640,i*360:i*360+360]=cv2.resize(at(st[i]+S[i][1]*q),(360,640),interpolation=cv2.INTER_AREA)
    cv2.imwrite('/tmp/pv.jpg',sh);print(TT);sys.exit()
  N=int(TT*FPS);p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p film_v.mp4'.split(),stdin=subprocess.PIPE)
  from multiprocessing import Pool
  cv2.setNumThreads(1)
  with Pool(2) as po:
    for f in po.imap(at,[k/FPS for k in range(N)],4):p.stdin.write(f.tobytes())
  p.stdin.close();p.wait();print(N,TT)
