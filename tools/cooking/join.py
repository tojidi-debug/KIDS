# python3 join.py A.mp4 B.mp4 C.mp4 레시피.png out.mp4 '새해아침'
# 잘라 붙이기만 한다(페이드 없음). Gemini 소리는 살리고 음악은 작게 깐다.
import sys,subprocess as sp,numpy as np,soundfile as sf,re,types
A,B,C,R,OUT,MOOD=sys.argv[1:7];RT=5.0
dur=lambda p:float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def cuts(p):
  o=sp.run(['ffmpeg','-i',p,'-vf',"select='gt(scene,0.25)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
  return [float(x) for x in re.findall(r'pts_time:([\d.]+)',o) if float(x)>.5]
V='scale=1080:1920:flags=lanczos,unsharp=5:5:0.45,fps=30,drawtext=fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc:text=AI 영상 · Gemini:x=36:y=44:fontsize=24:fontcolor=white@0.85:borderw=2:bordercolor=black@0.35,format=yuv420p'
E='-c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360'.split()
# 추가 인자 예: keepA=1,2,4 -> A에서 1,2,4번째 장면만 쓴다(한 편 20~30초 맞추기)
def keep(p,name,ids):
  e=[0]+cuts(p)+[min(10.0,dur(p))];f=''.join(f"[0:v]trim={e[i-1]:.4f}:{e[i]:.4f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={e[i-1]:.4f}:{e[i]:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03[a{k}];" for k,i in enumerate(ids))
  f+=''.join(f'[v{k}][a{k}]' for k in range(len(ids)))+f'concat=n={len(ids)}:v=1:a=1[v][a]';o=f'keep{name}.mp4';sp.run(['ffmpeg','-v','error','-y','-i',p,'-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','veryfast','-c:a','aac','-b:a','256k',o],check=True);return o
for z in [z for z in sys.argv[7:] if z.startswith('keep')]:
  n=z[4];ids=[int(x) for x in z[6:].split(',')]
  if n=='A':A=keep(A,n,ids)
  if n=='B':B=keep(B,n,ids)
  if n=='C':C=keep(C,n,ids)
sys.argv=[z for z in sys.argv if not z.startswith('keep')]
T=0;parts=[];au=[];seg=[]
for i,p in enumerate((A,B,C)):
  if p=='-':continue
  d=min(10.0,dur(p));k=cuts(p);seg+=[T+x for x in [0]+k];print(p,round(d,2),'컷',k);vf=V
  # 추가 인자 예: C3=0.78 -> C의 3번째 컷을 78%만 남기고 확대(종이 테두리 자르기)
  for z in sys.argv[7:]:
    if z[0]=='ABC'[i]:
      n=int(z[1])-1;q,o=(z[3:].split(',')+['.5'])[:2];q=float(q);e=[0]+k+[99]
      vf=f"split[a][b];[b]crop=iw*{q}:ih*{q}:iw*{(1-q)/2}:ih*{(1-q)*float(o)},scale=720:1280:flags=lanczos[b2];[a][b2]overlay=enable='between(t,{e[n]-.01},{e[n+1]-.02})',"+vf
  sp.run(['ffmpeg','-v','error','-y','-i',p,'-t',str(d),'-an','-filter_complex',vf,*E,f'p{i}.mp4'],check=True)
  sp.run(['ffmpeg','-v','error','-y','-i',p,'-t',str(d),'-vn','-ac','2','-ar','44100',f'p{i}.wav'],check=False);parts.append(f'p{i}.mp4');au.append((T,f'p{i}.wav'));T+=dur(f'p{i}.mp4')
(sp.run(['cp',R,'p3.mp4'],check=True) if R.endswith('.mp4') else sp.run(['ffmpeg','-v','error','-y','-framerate','30','-i',R,'-vf',f'format=yuv420p,loop=-1:1,trim=duration={RT}',*E,'p3.mp4'],check=True));parts.append('p3.mp4')
import pawstamp as PS,os
from PIL import Image
L=parts[-2];d=dur(L);t0=max(0,d-PS.LEN);sp.run(['ffmpeg','-v','error','-y','-ss',str(max(0,d-.5)),'-i',L,'-frames:v','1','ls.png'],check=True)
_a=np.asarray(Image.open('ls.png').convert('L')).astype(float)[-120:,-260:];LIGHT=_a.mean()<150
os.makedirs('pw',exist_ok=True);[o.save(f'pw/{i:03d}.png',compress_level=1) for i,o in enumerate(PS.overlay(1080,1920,30,LIGHT))]
sp.run(['ffmpeg','-v','error','-y','-i',L,'-itsoffset',f'{t0:.4f}','-framerate','30','-i','pw/%03d.png','-filter_complex','[0][1]overlay=eof_action=repeat,format=yuv420p',*E,'ps.mp4'],check=True);os.replace('ps.mp4',L);PT=T-PS.LEN
T+=RT
open('l.txt','w').write(''.join(f"file '{p}'\n" for p in parts));sp.run('ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy pv.mp4'.split(),check=True)
SR=44100;M=int(T*SR);F=np.zeros((2,M))
for t,p in au:
  try:x,_=sf.read(p,always_2d=True)
  except Exception:continue
  x=x.T;x=x if len(x)==2 else np.vstack([x,x]);n=min(x.shape[1],M-int(t*SR));w=np.ones(n);f=int(.04*SR);w[:f]=np.linspace(0,1,f);w[-f:]=np.linspace(1,0,f);F[:,int(t*SR):int(t*SR)+n]+=x[:,:n]*w
# 컷마다 소리 크기를 고르게(튀는 컷은 낮추고 작은 컷은 조금 올림)
G=np.ones(M);b=[int(x*SR) for x in seg+[T-RT]];r=[np.sqrt((F[:,p:q]**2).mean())+1e-6 for p,q in zip(b,b[1:])];md=np.median(r)
for p,q,v in zip(b,b[1:],r):G[p:q]=np.clip((md/v)**.75,.25,2.0)
h=np.hanning(int(.12*SR));G=np.convolve(np.pad(G,len(h)//2,mode='edge'),h/h.sum(),'same')[len(h)//2:len(h)//2+M];F*=G
g=np.sqrt((F**2).mean())+1e-9;F=np.tanh(F/g*.035/.3)*.3
ARG=sys.argv;sys.argv=['x','plan'];src=open('sound.py').read().split('# 장면 이름')[0].replace('import film,','import ').replace('T=film.TT','T=%f'%T)
ns={};exec(src,ns);exec(open('sound.py').read()[open('sound.py').read().index('# --- 음악'):].split("if __name__")[0],ns);m=ns['music'](MOOD)*.026
tt=np.arange(M)/SR;P=np.zeros(M)
q=PS.press_sound(SR);i=int(PT*SR);n=min(len(q),M-i);P[i:i+n]=q[:n]*.1
y=(m+F+P)*np.clip(tt/.3,0,1)*np.clip((T-tt)/1.2,0,1);y*=.8/np.abs(y).max();sf.write('pa.wav',y.T,SR)
sp.run(['ffmpeg','-v','error','-y','-i','pv.mp4','-i','pa.wav','-c:v','copy','-af','loudnorm=I=-17:TP=-2:LRA=9,aresample=176400,alimiter=limit=0.76:level=disabled:attack=2:release=60,aresample=44100','-ar','44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True);print(OUT,round(T,2))
