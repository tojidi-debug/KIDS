# 장작불 멍: Gemini 영상들을 이어 반복 영상으로. 하늘만 별이 드문드문한 그림으로 바꾸고 눈을 아주 조금. 소리는 firesound3.
# python3 fire_join.py out.mp4 sound.wav 영상:시작:끝 ...
import sys,json,subprocess as P,numpy as np,cv2
out,snd,*C=sys.argv[1:];W,H,FPS=1080,1920,24
cl=cv2.resize(cv2.imread('sky_clean.png'),(W,H),interpolation=cv2.INTER_AREA)
mk=cv2.resize(cv2.imread('sky_mask.png',0),(W,H))>127
base=cv2.imread('/home/claude/recipe/ref/up/fire_main.jpg');s0=cv2.imread('sky_clean.png').shape;K=W/s0[1]
S=[(x*K,y*K,a) for x,y,a in json.load(open('stars.json'))]
inner=cv2.GaussianBlur(cv2.erode(mk.astype(np.uint8),np.ones((9,9))).astype(np.float32),(0,0),3)[...,None]
clips=[c.split(':') for c in C];N=sum(round((float(b)-float(a))*FPS) for _,a,b in clips);T=N/FPS;r=np.random.default_rng(5)
# 별: 저마다 다른 때에 반짝(고리에 맞는 정수 횟수)
star=[]
d=np.clip(base.astype(np.float32)-cl.astype(np.float32),0,255)
for x,y,a in S:
  R=16;x0,y0=max(0,int(x)-R),max(0,int(y)-R);x1,y1=min(W,int(x)+R),min(H,int(y)+R);yy,xx=np.mgrid[y0:y1,x0:x1];w=np.clip(1.3-np.hypot(xx-x,yy-y)/R,0,1)[...,None]
  star.append((x0,y0,x1,y1,d[y0:y1,x0:x1]*w,int(r.integers(round(T/9),round(T/4)+1)),r.uniform(0,6.28)))
# 눈: 아주 적게, 천천히. T초에 정수 번 내려와 이어진다
FL=[(r.uniform(0,W),r.uniform(0,H),int(r.integers(2,4)),r.uniform(1.4,2.8),r.uniform(6,16),r.uniform(0,6.28),r.uniform(.35,.7),int(r.integers(2,5))) for _ in range(26)]
ff=P.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',snd,'-t',f'{T:.4f}','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=P.PIPE)
n=0;X=6                                      # 이음매 6장(0.25초)은 다음 영상의 바로 앞 장면과 섞어 툭 바뀌지 않게
def grab(f,i):
  v=cv2.VideoCapture(f);v.set(1,i);return v.read()[1]
for ci,(f,a,b) in enumerate(clips):
  nf,na,_=clips[(ci+1)%len(clips)];ns=round(float(na)*FPS);cnt=round((float(b)-float(a))*FPS);PR=[grab(nf,ns-X+j) for j in range(X)] if ns>=X else None;q=-1
  v=cv2.VideoCapture(f);fps=v.get(5);want=[float(a)+i/FPS for i in range(round((float(b)-float(a))*FPS))];i=-1;fr=None
  for t in want:
    while i<round(t*fps):
      ok,g=v.read()
      if not ok:break
      fr=g;i+=1
    q+=1;u=fr
    if PR and q>=cnt-X:w=(q-(cnt-X)+1)/(X+1);u=cv2.addWeighted(fr,1-w,PR[q-(cnt-X)],w,0)
    o=cv2.resize(u,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);b0=cv2.GaussianBlur(o,(0,0),1.4);o=np.clip(o+.45*(o-b0),0,255)
    p=n/N;sk=cl.astype(np.float32).copy()
    for x0,y0,x1,y1,g,k,ph in star:
      e=.5+.5*np.sin(2*np.pi*k*p+ph);sk[y0:y1,x0:x1]+=g*(.12+.95*e**2)
    o=o*(1-inner)+np.clip(sk,0,255)*inner;L=np.zeros((H,W),np.float32)
    for x,y,k,z,am,ph,al,kk in FL:
      yy=(y+H*k*p)%H;xx=x+am*np.sin(2*np.pi*kk*p+ph);cv2.circle(L,(int(xx*8),int(yy*8)),int(z*8),al,-1,cv2.LINE_AA,3)
    L=cv2.GaussianBlur(L,(0,0),.8)[...,None];o=o*(1-L)+np.array([255,250,245],np.float32)*L
    ff.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes());n+=1
ff.stdin.close();print('끝',ff.wait(),n,'장',round(T,2),'초')
