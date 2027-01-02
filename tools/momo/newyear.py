# 모모의 새해 운동: Gemini 영상 3개를 잘라 이어 붙이고 음악, 효과음, 손글씨를 넣는다(겹침 없이 바로 이어짐)
# python3 mk.py A(New Year Sunrise).mp4 B(Morning Wheel).mp4 C(Belly Wobble).mp4 out.mp4
import sys,subprocess as sp,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/recipe'); import music2 as M
from PIL import Image,ImageDraw,ImageFont
A,B,C,OUT=sys.argv[1:5]; SR=44100; hz=M.hz
SEG=[(B,0,3.9),(A,2.2,3.97),(A,4.03,6.97),(B,4.0,7.47),(B,7.53,9.97),(C,0,2.97),(C,3.03,5.93),(C,5.99,9.97)]
st=np.cumsum([0]+[round((b-a)*30)/30 for _,a,b in SEG]); T=float(st[-1]); JUMP=st[2]+1.43
CAP=[('새해 첫 해가 떴어요',.9,st[1]-.1),('결심했어!',JUMP,st[3]-.05),('첫째 날',st[3]+.2,st[4]-.1),('둘째 날',st[4]+.2,st[4]+1.25),('음, 다 했다',st[4]+1.35,st[5]-.05),('내일 하지 뭐...',st[5]+.9,st[6]-.1),('어라?',st[6]+1.3,st[7]-.05),('잉...',st[7]+2.0,T)]
def cap(t,f,big=0):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); z=ImageFont.truetype('Gaegu-Bold.ttf',118 if big else 84); w=d.textlength(t,font=z); d.text(((1080-w)/2,250),t,font=z,fill=(84,58,44,255),stroke_width=9,stroke_fill=(255,255,255,235)); im.save(f)
inp=[];fc='';n=len(SEG)
for i,(p,a,b) in enumerate(SEG):
    inp+=['-i',p]; k=round((b-a)*30)
    fc+=f'[{i}:v]trim={a}:{b+.1},setpts=PTS-STARTPTS,fps=30,trim=end_frame={k},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,setsar=1[v{i}];[{i}:a]atrim={a}:{a+k/30},asetpts=PTS-STARTPTS,aresample={SR},aformat=channel_layouts=stereo,apad,atrim=0:{k/30},afade=t=in:d=0.05,afade=t=out:st={k/30-.07}:d=0.07[a{i}];'
fc+=''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[x0][au];'
for i,(t,a,b) in enumerate(CAP): cap(t,f'c{i}.png',t in('결심했어!','잉...')); inp+=['-loop','1','-t',str(T),'-i',f'c{i}.png']; fc+=f"[x{i}][{n+i}:v]overlay=enable='between(t,{a:.3f},{b:.3f})'[x{i+1}];"
fc+=f"[x{len(CAP)}]drawtext=fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc:text=AI 영상 · Gemini:x=36:y=44:fontsize=24:fontcolor=white@0.85:borderw=2:bordercolor=black@0.3,format=yuv420p[v]"
sp.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[au]','-t',str(T),'-c:v','libx264','-crf','17','-preset','veryfast','-c:a','pcm_s16le','/tmp/mo.mov'],check=True)
# 소리: Gemini 소리 + 음악(장면 기분에 맞게 바뀜) + 작은 효과음
N=int(T*SR); sp.run(['ffmpeg','-v','error','-y','-i','/tmp/mo.mov','-vn','/tmp/mo.wav'],check=True); g,_=sf.read('/tmp/mo.wav',always_2d=True); g=np.pad(g,((0,max(0,N-len(g))),(0,0)))[:N].T; g=g/(np.sqrt((g**2).mean())+1e-9)*.05; g=np.tanh(g/.3)*.3
m=np.zeros((2,N+4*SR)); r=np.random.default_rng(3)
def ad(o,y,t,v,p=.5):
    i=int(t*SR); k=min(len(y),o.shape[1]-i)
    if k>0: o[0,i:i+k]+=y[:k]*v*np.sqrt(1-p); o[1,i:i+k]+=y[:k]*v*np.sqrt(p)
def pad(f,d): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f*k*t)/k**2 for k in(1,2,3))*np.clip(t/1,0,1)*np.clip((d-t)/1,0,1)
K=65
for x in(-12,0,7,16): ad(m,pad(hz(K+x),st[2]+.9),0,.10)                                     # 일출: 넓고 잔잔하게
for t,x in((.6,12),(1.5,16),(2.4,19),(3.3,24),(4.3,21),(5.2,19),(6.1,16)): ad(m,M.box(hz(K+x),2.6),t,.30,.6)
def groove(a,b,bpm,ch,mel,v=1):
    q=60/bpm; t=a; i=0
    while t<b-.12:
        c=ch[(i//4)%len(ch)]; ad(m,M.guitar(hz(K+(c[0]-12 if i%2==0 else c[1+(i//2)%2])),min(1.2,b-t+.3),r),t,.25*v,.42)
        if i%2: ad(m,M.guitar(hz(K+c[2]),.7,r),t,.14*v,.6)
        x=mel[i%len(mel)]
        if x is not None: ad(m,M.box(hz(K+12+x),1.1),t+r.normal()*.005,.24*v,.58)
        t+=q/2; i+=1
I,V,vi,IV=(0,4,7),(-5,2,7),(-3,4,9),(-7,5,9)
groove(JUMP+.55,st[4],126,[I,V,vi,IV],[7,None,9,7,4,None,7,None,12,None,11,9,7,None,2,None])   # 첫째 날: 통통 신나게
groove(st[4]+.1,st[5],104,[IV,I],[9,None,7,None,4,None,None,None],.85)                       # 둘째 날: 살짝 느긋
groove(st[5],st[6]+.9,76,[I,vi],[4,None,None,0,None,None,2,None],.8)                          # 미루기: 나른하게
for t,x in((st[7]+.3,9),(st[7]+1.1,8),(st[7]+1.9,5),(st[7]+2.7,4)): ad(m,M.box(hz(K+12+x),2.2),t,.26,.5)   # 잉…
for x in(-15,-3,4,9): ad(m,pad(hz(K+x),T-st[7]),st[7],.07)
e=np.zeros((2,N+4*SR))
for j,x in enumerate((0,4,7,12)): ad(e,M.box(hz(K+12+x),1.6),JUMP+.07*j,.55,.35+.1*j)            # 결심했어! 반짝 팡파르
for x in(0,4,7,12): ad(e,M.guitar(hz(K+x),1.3,r),JUMP+.28,.35)
def slide(a,b,d): t=np.arange(int(d*SR))/SR; f=a*(b/a)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.02)*np.clip((d-t)/.08,0,1)
ad(e,slide(520,880,.16),st[4]+1.3,.16); ad(e,slide(330,150,.34),st[6]+1.25,.30); ad(e,slide(620,430,.55),st[7]+2.05,.10)   # 톡, 뽀잉, 잉
m=m[:,:N];e=e[:,:N]; m=np.stack([M.hp(x,110) for x in m]); m=m/np.sqrt((m**2).mean())*.030; e=e*.10
y=(g+m+e)*np.clip(np.arange(N)/SR/.4,0,1)*np.clip((T-np.arange(N)/SR)/.9,0,1); sf.write('/tmp/mo2.wav',(y/np.abs(y).max()*.8).T,SR)
sp.run(['ffmpeg','-v','error','-y','-i','/tmp/mo.mov','-i','/tmp/mo2.wav','-map','0:v','-map','1:a','-c:v','copy','-af','acompressor=threshold=0.09:ratio=3.5:attack=4:release=140:makeup=1.6,loudnorm=I=-18:TP=-2:LRA=7,alimiter=limit=0.75:level=disabled','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True); print(OUT,round(T,2),'결심',round(float(JUMP),2),[round(float(x),2) for x in st])
