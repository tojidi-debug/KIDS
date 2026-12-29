# 사용: python3 fin.py story.json  (README.md 참고)
import sys,os,json,glob,subprocess,math,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from snd import SR,G,fx,music,H
W,HH,FPS=1080,1920,30
FT=[(set(TTFont(f).getBestCmap()),f) for f in sorted(glob.glob(H+'/font/*.ttf'))]
NT=next(iter(glob.glob('/usr/share/fonts/**/NotoSansCJK-Regular.ttc',recursive=True)),None);_f={}
def fo(c,z):
    p=next((f for m,f in FT if ord(c) in m),NT);k=(p,z)
    if k not in _f:_f[k]=ImageFont.truetype(p,z,index=1 if p==NT else 0)
    return _f[k]
def cap(s,z=66,pad=24):
    s=s.replace('…','...');w=sum(fo(c,z).getlength(c) for c in s);I=Image.new('RGBA',(int(w+2*pad),int(z*1.35+2*pad)))
    d=ImageDraw.Draw(I)
    for ly in(0,1):
        x=pad
        for i,c in enumerate(s):
            f=fo(c,z);d.text((x,pad+z+3*math.sin(i*2.1)),c,font=f,anchor='ls',fill=('#fffaf0','#3b2a1c')[ly],stroke_width=(6,0)[ly],stroke_fill='#fffaf0');x+=f.getlength(c)
    return I
def cover(I):
    r=max(W/I.width,HH/I.height);I=I.resize((round(I.width*r),round(I.height*r)),Image.LANCZOS);x=(I.width-W)//2;y=(I.height-HH)//2;return I.crop((x,y,x+W,y+HH))
def frames(s):
    n=round(s['dur']*FPS)
    if s['src'].endswith(('.jpg','.png')):   # 정지 이미지: 아주 약한 다가가기
        I=cover(Image.open(s['src']).convert('RGB'))
        for i in range(n):
            z=1+.035*i/max(1,n);w,h=W/z,HH/z;yield I.resize((W,HH),Image.BICUBIC,box=((W-w)/2,(HH-h)/2,(W+w)/2,(HH+h)/2))
    else:
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(s.get('ss',0)),'-i',s['src'],'-r',str(FPS),'-frames:v',str(n),'-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:.5','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout
        F=np.frombuffer(raw,'uint8').reshape(-1,HH,W,3)
        for i in range(n):yield Image.fromarray(F[min(i,len(F)-1)])
def main(p):
    d=json.load(open(p));o=d['out'];sh=d['shots']+[dict(src=d['main'],dur=1.4)];T=sum(s['dur'] for s in sh);N=sum(round(s['dur']*FPS) for s in sh)
    lab=ImageFont.truetype(NT,24,index=1) if NT else ImageFont.load_default();B=[(a,b,cap(t),y) for a,b,t,y in d['caps']]+[(T-1.35,T+1,cap(d['title'],72),d.get('title_y',330))]
    P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p',o+'.v.mp4'],stdin=subprocess.PIPE)
    ck=[];every=max(1,N//11);i=0
    for s in sh:
        for I in frames(s):
            t=i/FPS;I=I.copy();dark=np.asarray(I.crop((40,30,300,70)).convert('L')).mean()<140
            q0=Image.new('RGBA',(400,60));ImageDraw.Draw(q0).text((0,0),d['label'],font=lab,fill=(255,255,255,190) if dark else (90,78,66,190));I.paste(q0,(40,34),q0)
            for a,b,c,y in B:
                if a<=t<b:
                    q=min(1,(t-a)/.14);z=.86+.14*(1-(1-q)**3)+.03*math.sin(math.pi*q);k=c.resize((int(c.width*z),int(c.height*z)),Image.LANCZOS)
                    if q<1:k.putalpha(k.getchannel('A').point(lambda x:int(x*min(1,q*1.6))))
                    I.paste(k,(540-k.width//2,y-k.height//2),k)
            P.stdin.write(np.asarray(I).tobytes())
            if i%every==every//2:ck.append(I.resize((270,480)))
            i+=1
    P.stdin.close();P.wait();S=Image.new('RGB',(6*276,2*486))
    for j,I in enumerate(ck[:12]):S.paste(I,(j%6*276,j//6*486))
    S.save(o+'_check.jpg');M=int(T*SR);m=music(d.get('music',1),M,d.get('beat',.45))*.032;f=np.zeros(M)
    for t,x,g in d['sfx']:
        z=fx(x);k0=int(t*SR);k=min(len(z),M-k0);f[k0:k0+k]+=z[:k]*.12*g*G.get(x,1)
    m=np.tanh((m+f)*1.6/.9)*.9*np.clip((T-np.arange(M)/SR)/.4,0,1);sf.write(o+'.wav',m.T,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.v.mp4','-i',o+'.wav','-c:v','copy','-af','loudnorm=I=-18:TP=-1.5:LRA=9','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart',o+'.mp4'],check=True);print(o+'.mp4',round(T,1),'초')
main(sys.argv[1])
