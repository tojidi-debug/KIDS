# 장면 목록으로 24프레임 1440x2560 완성본을 만든다: 바로 자르기, 백이 발도장, 레시피 5초, Gemini 소리 + 잔잔한 음악
import subprocess as sp,numpy as np,soundfile as sf,os,sys
sys.path.insert(0,'/home/claude/recipe')
import music2,pawstamp as PS
W,H,F,SR,RT=1440,2560,24,44100,5.0
def make(shots,card,out,mood,D,video=True):
    os.makedirs(D,exist_ok=True);inp=[];fc='';n=len(shots);K=[round((s[2]-s[1])*F) for s in shots]
    for i,s in enumerate(shots):
        z='crop='+s[3]+',' if len(s)>3 else '';k=K[i]/F
        inp+=['-i',s[0]];fc+=f"[{i}:v]trim=start_frame={round(s[1]*F)}:end_frame={round(s[1]*F)+K[i]},setpts=PTS-STARTPTS,{z}scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5,setsar=1[v{i}];"
    v=sum(K)/F;T=v+RT
    for i,o in enumerate(PS.overlay(W,H,F,True)): o.save(f'{D}/p{i:03d}.png',compress_level=1)
    inp+=['-itsoffset',f'{v-PS.LEN:.4f}','-framerate','24','-i',f'{D}/p%03d.png','-loop','1','-framerate','24','-t',str(RT),'-i',card]
    fc+=''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1,fps=24[c];[c][{n}:v]overlay=eof_action=repeat,trim=duration={v},drawtext=fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc:text=AI 영상 · Gemini:x=48:y=58:fontsize=32:fontcolor=white@0.85:borderw=3:bordercolor=black@0.35,format=yuv420p[m];[{n+1}:v]scale={W}:{H}:flags=lanczos,setsar=1,fps=24,format=yuv420p[r];[m][r]concat=n=2:v=1,scale=out_color_matrix=bt709:out_range=tv,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709[o]"
    if video: sp.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[o]','-t',str(T),'-c:v','libx264','-crf','15','-maxrate','22M','-bufsize','44M','-preset','veryfast','-profile:v','high',f'{D}/v.mp4'],check=True)
    M=int(T*SR);X=np.zeros((2,M));t=0;rs=[]
    for s,k in zip(shots,K):
        b=sp.run(['ffmpeg','-v','error','-ss',str(round(s[1]*F)/F),'-i',s[0],'-t',str(k/F),'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
        x=np.frombuffer(b,np.float32).reshape(-1,2).T.astype(float);i=int(t*SR);L=min(x.shape[1],int(k/F*SR));x=x[:,:L];w=np.ones(L);q=int(.05*SR);w[:q]=np.linspace(0,1,q);w[-q:]=np.linspace(1,0,q);rs.append((i,L,np.sqrt((x**2).mean())+1e-6));X[:,i:i+L]+=x*w;t+=k/F
    md=np.median([r[2] for r in rs])
    for i,L,r in rs: X[:,i:i+L]*=np.clip((md/r)**.75,.25,2.)
    X=np.tanh(X/(np.sqrt((X**2).mean())+1e-9)*.035/.3)*.3
    # 튀는 소리 누르기: 0.15초 단위 크기가 기준보다 크면 낮춘다
    from scipy.ndimage import uniform_filter1d as uf,maximum_filter1d as mf
    e=np.sqrt(uf((X**2).mean(0),int(.12*SR))+1e-12);ref=np.sqrt((X**2).mean())*1.15;G=np.minimum(1,(ref/mf(e,int(.1*SR)))**.75);X*=uf(G,int(.06*SR))
    hh=music2.hp(X[:,:int(v*SR)].mean(0),500);LV=max(.010,np.sqrt((hh**2).mean())*.8);m=music2.music(mood,T)*LV
    P=np.zeros(M);q=PS.press_sound(SR);i=int((v-PS.LEN)*SR);P[i:i+len(q)]=q[:M-i]*.1
    tt=np.arange(M)/SR;y=(X+m+P)*np.clip(tt/.2,0,1)*np.clip((T-tt)/1.2,0,1);sf.write(f'{D}/a.wav',(y/np.abs(y).max()*.8).T,SR)
    sp.run(['ffmpeg','-v','error','-y','-i',f'{D}/v.mp4','-i',f'{D}/a.wav','-c:v','copy','-af','loudnorm=I=-17:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.76:level=disabled','-ar','48000','-c:a','aac','-b:a','256k','-movflags','+faststart',out],check=True);print(out,round(v,2),round(T,2),os.path.getsize(out)//10**6,'MB')
