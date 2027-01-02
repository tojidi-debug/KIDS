# 모모의 퇴근 5분 전: Gemini 영상 3개를 이어 붙이고 음악, 효과음, 손글씨를 넣는다(24프레임 그대로, 1440x2560)
# A는 fixA.py로 노트북을 닫힌 모습으로 고친 그림(fx/)을 쓴다. python3 mk2.py out.mp4
import sys,subprocess as sp,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/recipe'); import music2 as M
from scipy.signal import butter,sosfilt
from PIL import Image,ImageDraw,ImageFont
OUT=sys.argv[1]; SR=44100; hz=M.hz; FPS=24; W,H=1440,2560
sp.run('ffmpeg -v error -y -framerate 24 -start_number 1 -i fx/%03d.png -i A.mp4 -map 0:v -map 1:a -c:v libx264 -crf 8 -preset veryfast -pix_fmt yuv420p -c:a copy Afix.mp4'.split(),check=True)
A0,B0,C0=15/24,0.,5/24; SEG=[('Afix.mp4',A0,A0+8.25),('v17.mp4',B0,8.75),('v18.mp4',C0,C0+9.5)]
K=[round((b-a)*FPS) for _,a,b in SEG]; st=np.cumsum([0]+K)/FPS; T=float(st[-1])
a=lambda s:s-A0; b=lambda s:st[1]+s-B0; c=lambda s:st[2]+s-C0       # 원본 시각 -> 완성본 시각
CAP=[('퇴근 5분 전',.2,a(2.7),600,0),('퇴근이다!',a(4.25),a(5.65),590,1),('어...?',a(6.7),st[1]-.05,600,0),('그래도 집에 갈래',b(.25),b(1.75),250,0),('왜 올라가...',b(2.1),b(4.6),250,0),('하아...',b(6.0),b(8.3),250,0),('결국 다시 자리로',c(.45),c(2.7),250,0),('5분만...',c(4.9),T,250,1)]
def cap(t,f,y,big):
    s=W/1080; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); z=ImageFont.truetype('Gaegu-Bold.ttf',int((116 if big else 86)*s)); w=d.textlength(t,font=z); d.text(((W-w)/2,y*s),t,font=z,fill=(84,58,44,255),stroke_width=12,stroke_fill=(255,255,255,235)); im.save(f)
inp=[];fc='';n=3
for i,(p,s,e) in enumerate(SEG):
    inp+=['-i',p]; k=K[i]
    fc+=f'[{i}:v]trim=start_frame={round(s*FPS)}:end_frame={round(s*FPS)+k},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4,setsar=1[v{i}];[{i}:a]atrim={s}:{s+k/FPS},asetpts=PTS-STARTPTS,aresample={SR},aformat=channel_layouts=stereo,apad,atrim=0:{k/FPS},afade=t=in:d=0.05,afade=t=out:st={k/FPS-.07}:d=0.07[a{i}];'
fc+=''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[x0][au];'
for i,(t,s,e,y,g) in enumerate(CAP): cap(t,f'c{i}.png',y,g); inp+=['-loop','1','-framerate','24','-t',str(T),'-i',f'c{i}.png']; fc+=f"[x{i}][{n+i}:v]overlay=enable='between(t,{s:.3f},{e:.3f})'[x{i+1}];"
fc+=f"[x{len(CAP)}]drawtext=fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc:text=AI 영상 · Gemini:x=48:y=58:fontsize=32:fontcolor=white@0.85:borderw=2:bordercolor=black@0.3,format=yuv420p[v]"
if '--sound' not in sys.argv:
    sp.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[au]','-t',str(T),'-r','24','-c:v','libx264','-crf','16','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','pcm_s16le','m2.mov'],check=True)
# 소리
N=int(T*SR); sp.run('ffmpeg -v error -y -i m2.mov -vn m2g.wav'.split(),check=True); g,_=sf.read('m2g.wav',always_2d=True); g=np.pad(g,((0,max(0,N-len(g))),(0,0)))[:N].T; g=g/(np.sqrt((g**2).mean())+1e-9)*.045; g=np.tanh(g/.25)*.25; q=np.arange(N)/SR; g=g*np.interp(q,[a(5.75),a(5.85),a(8.95),a(9)],[1,.33,.33,1])   # 진동 소리 줄이기
m=np.zeros((2,N+4*SR)); e=np.zeros((2,N+4*SR)); r=np.random.default_rng(3)
def ad(o,y,t,v,p=.5):
    i=int(t*SR); k=min(len(y),o.shape[1]-i)
    if k>0: o[0,i:i+k]+=y[:k]*v*np.sqrt(1-p); o[1,i:i+k]+=y[:k]*v*np.sqrt(p)
def groove(s,f,bpm,ch,mel,v=1):
    q=60/bpm; t=s; i=0
    while t<f-.12:
        x=ch[(i//4)%len(ch)]; d=min(1.2,f-t+.1); ad(m,M.guitar(hz(KEY+(x[0]-12 if i%2==0 else x[1+(i//2)%2])),d,r),t,.25*v,.42)
        if i%2: ad(m,M.guitar(hz(KEY+x[2]),min(.7,d),r),t,.14*v,.6)
        y=mel[i%len(mel)]
        if y is not None: ad(m,M.box(hz(KEY+12+y),min(1.1,d+.15)),t,.24*v,.58)
        t+=q/2; i+=1
KEY=65; I,V,vi,IV=(0,4,7),(-5,2,7),(-3,4,9),(-7,5,9)
ARM=a(4.3); RING=a(5.67)
groove(.15,a(3.7),100,[I,vi],[4,None,None,None,7,None,None,None],.8)                                   # 퇴근 기다리기: 조심조심
groove(ARM+.3,RING-.02,138,[IV,V],[9,12,11,7],1.05)                                                 # 만세: 신나다가 알림음에 뚝
groove(b(.1),b(2.1),126,[I,V],[0,None,4,None,7,None,4,None],.9)                                     # 종종걸음
for t,x in ((b(4.7),7),(b(5.2),5),(b(5.7),4)): ad(m,M.box(hz(KEY+12+x),1.6),t,.22,.5)
for t,x in ((b(6.9),4),(b(7.4),3),(b(7.9),0)): ad(m,M.guitar(hz(KEY+x),1.3,r),t,.30,.5)                 # 축 처짐
lull=[(0,I,4),(1,None,7),(2,None,9),(3,vi,7),(4,None,4),(5,None,0),(6,IV,5),(7,None,9),(8,None,7),(9,V,2),(10,None,4),(11,None,0)]   # 자장가
for j,ch,x in lull:
    t=c(.5)+j*.72
    if ch:
        for q,z in enumerate(ch): ad(m,M.guitar(hz(KEY+z),2.2,r),t+.05*q,.17,.35+.15*q)
    ad(m,M.box(hz(KEY+12+x),2.2),t,.25,.58)
def env(d,a0=.005,rl=.05): t=np.arange(int(d*SR))/SR; return t,np.minimum(1,t/a0)*np.clip((d-t)/rl,0,1)
def noise(d,lo,hi,dec): t,w=env(d,.001,.01); return sosfilt(butter(2,(lo,hi),'band',fs=SR,output='sos'),r.normal(size=len(t)))*w*np.exp(-t/dec)
def tone(f,d,dec): t,w=env(d,.002,.03); return np.sin(2*np.pi*f*t)*w*np.exp(-t/dec)
def mix(x,y): z=np.zeros(max(len(x),len(y))); z[:len(x)]+=x; z[:len(y)]+=y; return z
def slide(f0,f1,d): t,w=env(d,.03,.1); f=f0*(f1/f0)**(t/d); return (np.sin(2*np.pi*np.cumsum(f)/SR)+.2*np.sin(4*np.pi*np.cumsum(f)/SR))*w
for j in range(6):                                                                                 # 똑딱
    t=.1+j*.5
    if t<a(3.5): ad(e,mix(tone(1900 if j%2==0 else 1450,.06,.012),.5*noise(.05,1500,5000,.01)),t,.27,.4+.2*(j%2))
ad(e,slide(500,760,.16),a(1.0),.16)                                                                 # 어? 시계
ad(e,mix(noise(.12,300,2500,.03)*2,tone(170,.16,.05)),a(3.78),.75)                                       # 탁
for j,x in enumerate((0,4,7,12,16)): ad(e,M.box(hz(KEY+12+x),1.4),ARM+.06*j,.50,.3+.1*j)               # 만세 팡파르
for s in (RING,RING+.95,RING+1.9):                                                                  # 띠링
    for q,x in ((0,88),(.11,92),(.22,95)): ad(e,mix(tone(hz(x),.5,.16),.3*tone(2*hz(x),.3,.06)),min(s+q,st[1]-.3),.34,.35)
ad(e,slide(380,250,.3),a(6.95),.20)                                                                 # 어...?
for j in range(9): ad(e,mix(tone(620 if j%2==0 else 540,.07,.02),.6*noise(.05,800,3000,.012)),b(.3+j*.19),.26,.35+.04*j)   # 종종종
for q,x in ((0,84),(.28,79)): ad(e,mix(tone(hz(x),1.1,.35),.3*tone(2.76*hz(x),.5,.1)),b(2.15)+q,.34,.65)       # 띵 동
ad(e,slide(560,300,.6),b(6.15),.13); t,w=env(.8,.15,.5); ad(e,sosfilt(butter(2,(500,2200),'band',fs=SR,output='sos'),r.normal(size=len(t)))*w,b(6.1),.30)  # 하아
ad(e,slide(240,140,.35),b(7.0),.20)                                                                 # 어깨 축
for s in (1.05,1.3,1.55,1.8): ad(e,mix(noise(.07,500,3500,.018)*1.4,tone(330,.06,.02)),c(s),.34,.45)       # 메모지 톡톡
ad(e,noise(.25,250,1200,.07)*1.2,c(3.5),.45)                                                         # 폭
for s in (4.5,6.45,8.1):                                                                            # 새근, 포근한 숨과 작은 방울
    for d,o,lo,hi,v in ((.6,0,700,1800,.20),(.7,.75,400,1100,.24)):
        t,w=env(d,.25,.3); ad(e,sosfilt(butter(2,(lo,hi),'band',fs=SR,output='sos'),r.normal(size=len(t)))*w,c(s)+o,v)
    for j,x in enumerate((7,12,16)): ad(e,M.box(hz(KEY+24+x),.9),c(s)+.75+.1*j,.10,.6)
m=m[:,:N];e=e[:,:N]; m=np.stack([M.hp(x,110) for x in m]); m=m/np.sqrt((m**2).mean())*.030; e=e*.17
y=(g+m+e)*np.clip(np.arange(N)/SR/.08,0,1)*np.clip((T-np.arange(N)/SR)/.9,0,1); sf.write('m2.wav',(y/np.abs(y).max()*.8).T,SR)
sp.run(['ffmpeg','-v','error','-y','-i','m2.mov','-i','m2.wav','-map','0:v','-map','1:a','-c:v','copy','-af','acompressor=threshold=0.09:ratio=3.5:attack=4:release=140:makeup=1.6,loudnorm=I=-18:TP=-2:LRA=9,alimiter=limit=0.75:level=disabled','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True)
print(OUT,round(T,2),[round(float(x),2) for x in st]); [print(t,round(float(s),2),round(float(f),2)) for t,s,f,_,_ in CAP]
