import sys,subprocess,json
sys.path.insert(0,'/home/claude/kids/tools/kit')
s=open('/home/claude/kids/tools/kit/fin.py').read().replace('main(sys.argv[1])',''); exec(compile(s,'fin','exec'))
from PIL import ImageFilter
sys.path.insert(0,'/home/claude/kids/tools/cards'); import mk10; GF=mk10.F
NAMES={'md':'서울 목동','cc':'강원 춘천'}; KIND={'f':'맛집','c':'카페','g':'가볼 만한 곳'}
def tall(p):
    import os
    n=os.path.basename(p)[:-4]; k,c,i=n.split('_'); I=Image.open(p).convert('RGB'); d=ImageDraw.Draw(I)
    if i=='0':
        d.rounded_rectangle((636,1206,1020,1282),38,fill=(255,253,250)); t='하나씩 보여 드려요'; f=GF(30); d.text((828-d.textlength(t,font=f)/2,1228),t,font=f,fill=(110,88,78))
    top=300; a=np.asarray(I).astype('float32'); C=np.zeros((1920,1080,3),'float32')
    tc=np.median(a[4:40].reshape(-1,3),0); bc=np.median(a[1300:1345].reshape(-1,3),0)*.75+np.array([255,250,244])*.25
    C[:top+60]=tc; C[top+1350-60:]=bc
    m=np.ones((1350,1,1),'float32'); m[:60,0,0]=np.linspace(0,1,60); m[-60:,0,0]=np.linspace(1,0,60)
    C[top:top+1350]=a*m+C[top:top+1350]*(1-m) if False else a*m+np.concatenate([np.repeat(tc[None,None],675,0),np.repeat(bc[None,None],675,0)]).astype('float32')*(1-m)
    R=Image.fromarray(C.clip(0,255).astype('uint8'))
    if i!='0':
        d=ImageDraw.Draw(R); t=NAMES[k]+' '+KIND[c[0]]; f=GF(46); w=d.textlength(t,font=f); d.text((540-w/2,215),t,font=f,fill=(196,112,104),stroke_width=1,stroke_fill=(196,112,104))
    d=ImageDraw.Draw(R); t='AI 이미지 · '+('ChatGPT' if k=='md' else 'ChatGPT, Gemini')+' · 실제와 다를 수 있어요'; f=GF(26); lum=C[1800,540].mean(); d.text((540-d.textlength(t,font=f)/2,1690),t,font=f,fill=(255,250,244) if lum<150 else (112,84,66))
    return R
def make(k,out,mus):
    d='/home/claude/'+k+'/out/'; S=[]
    for c in ('f1','c1','g1'): S+=[(d+f'{k}_{c}_{i}.jpg',1.5 if i==0 else 1.9) for i in range(6)]
    P=[(np.asarray(tall(p)).astype('float32'),t) for p,t in S]; F=30; X=11
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p',out+'.v.mp4'],stdin=subprocess.PIPE); n=0
    for j,(A,t) in enumerate(P):
        N=round(t*F); B=A.astype('uint8').tobytes()
        nx=P[j+1][0] if j+1<len(P) else None
        for i in range(N):
            q=(i-(N-X))/X
            if nx is not None and q>=0: q=q*q*(3-2*q); pr.stdin.write((A*(1-q)+nx*q).astype('uint8').tobytes())
            else: pr.stdin.write(B)
            n+=1
    pr.stdin.close(); pr.wait(); T=n/F; M=int(T*SR); m=music(mus,M,.45)*.032; m=np.tanh(m*1.6/.9)*.9*np.clip((T-np.arange(M)/SR)/.6,0,1); sf.write(out+'.wav',m.T,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.v.mp4','-i',out+'.wav','-c:v','copy','-af','loudnorm=I=-18:TP=-1.5:LRA=9','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart',out+'.mp4'],check=True); Image.fromarray(P[0][0].astype('uint8')).save(out+'_cover.jpg',quality=92); print(out,T)
if __name__=='__main__': make('md','/home/claude/vid/mokdong',2); make('cc','/home/claude/vid/chuncheon',5)
