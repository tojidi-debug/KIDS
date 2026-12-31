# A.mp4 첫 장면의 두 번째 흰 고양이만 지운다
import cv2,numpy as np,subprocess as sp
c=cv2.VideoCapture('clips/A.mp4');fr=[]
while 1:
  ok,f=c.read()
  if not ok:break
  fr.append(f)
N=67;X0,X1,Y0,Y1=380,720,700,950
ref=fr[33].copy()
# 고양이 영역(ref 좌표): x 508..546, y 730+97..730+137
m=np.zeros(ref.shape[:2],np.uint8)
poly=np.array([[509,834],[508,828],[512,826],[520,829],[525,830],[529,838],[533,850],[537,852],[539,844],[544,846],[545,856],[538,866],[526,867],[512,866],[510,858],[511,848],[508,842]])
cv2.fillPoly(m,[poly],255);m=cv2.dilate(m,np.ones((7,7),np.uint8))

S=5;ox,oy=460,790;big=cv2.resize(ref[790:900,460:600],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
def col(x,y,r=6):return np.median(big[y-r:y+r,x-r:x+r].reshape(-1,3),0)
P=big.copy()
def poly_(p,c,line=None):
  cv2.fillPoly(P,[np.array(p)],tuple(map(float,c)),cv2.LINE_AA)
  if line:cv2.polylines(P,[np.array(p)],True,line,3,cv2.LINE_AA)
dk=(62,92,128)
floor=np.array([90,130,172.]);wall=col(315,150);post=col(362,150);post1=col(266,120);rail=col(440,312)
poly_([(236,300),(470,322),(470,384),(236,384)],floor)
for x in (262,330,400):cv2.line(P,(x+40,312),(x-20,384),tuple(map(float,floor*.8)),2,cv2.LINE_AA)
poly_([(236,170),(284,170),(284,306),(236,300)],post1)
poly_([(284,170),(344,170),(344,284),(284,279)],wall)
poly_([(384,170),(420,170),(420,292),(384,287)],wall)
poly_([(284,279),(420,292),(420,318),(284,306)],rail);cv2.line(P,(284,279),(420,292),dk,2,cv2.LINE_AA);cv2.line(P,(236,301),(420,318),dk,2,cv2.LINE_AA)
poly_([(344,170),(384,170),(384,318),(344,314)],post)
for x in (284,344,384):cv2.line(P,(x,170),(x,300 if x==284 else 316),dk,3,cv2.LINE_AA)
# 숄 가장자리
sh=col(228,250)
poly_([(225,170),(249,184),(254,230),(262,290),(262,345),(240,348),(225,330)],sh)
cv2.polylines(P,[np.array([(249,170),(251,205),(256,250),(263,300),(262,343),(243,349)])],False,(110,150,175),3,cv2.LINE_AA)
P=cv2.GaussianBlur(P,(0,0),2.2);n=np.random.default_rng(1).normal(0,3,P.shape[:2]);P=np.clip(P+cv2.GaussianBlur(n,(0,0),2)[...,None]*2,0,255).astype(np.uint8)
clean=ref.copy();pm=cv2.resize(P,(140,110),interpolation=cv2.INTER_AREA)
a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.0)[...,None]
full=ref.copy();full[790:900,460:600]=pm
clean=(ref*(1-a)+full*a).astype(np.uint8)
cv2.imwrite('clips/clean.png',cv2.resize(clean[790:900,460:600],None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC))
g=lambda f:cv2.cvtColor(f[Y0:Y1,X0:X1],6)
hold=np.ones((Y1-Y0,X1-X0),np.uint8)*255;hold[60:220,60:180]=0
out=[]
W=np.eye(2,3,dtype=np.float32);res={}
def run(i,W):
  _,W=cv2.findTransformECC(g(ref),g(fr[i]),W,cv2.MOTION_AFFINE,(3,80,1e-5),hold,5);return W
W=np.eye(2,3,dtype=np.float32)
for i in range(33,N):W=run(i,W.copy());res[i]=W
W=np.eye(2,3,dtype=np.float32)
for i in range(32,-1,-1):W=run(i,W.copy());res[i]=W
for i in range(N):
  sz=(X1-X0,Y1-Y0);w=lambda z:cv2.warpAffine(z,res[i],sz,flags=cv2.INTER_LINEAR|0)
  # res: ref->cur 좌표
  Pc=w(full[Y0:Y1,X0:X1]);ac=w(a[Y0:Y1,X0:X1,0])[...,None]
  f=fr[i].astype(np.float32);f[Y0:Y1,X0:X1]=f[Y0:Y1,X0:X1]*(1-ac)+Pc*ac;fr[i]=np.clip(f,0,255).astype(np.uint8)
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-i','clips/A.mp4','-map','0:v','-map','1:a','-c:a','copy','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','clips/A2.mp4'],stdin=sp.PIPE)
for f in fr:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
cv2.imwrite('clips/chk.png',np.hstack([cv2.resize(fr[i][770:910,450:610],None,fx=3,fy=3) for i in (0,16,45,66)]))
