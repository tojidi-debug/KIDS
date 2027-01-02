# 이미 올린 카드로 지역별 세로 영상 3개씩(맛집, 카페, 가볼 만한 곳): 표지 + 10곳 + 전체 리스트, 음악, 유튜브 글(해시태그)
# 순서(지영 1/2 확정): 표지(1), 표지(2), (1)의 5곳, (2)의 5곳, 10곳 이름 목록표, 10곳 상세 정리
# python3 region_all.py still|video [앞글자 ...]
import sys,os,re,glob,types,importlib.util,json
K='/home/claude/tojidi-debug/kids'; RG=K+'/tools/cards/region'; sys.path[:0]=[RG]
import numpy as np
from PIL import Image,ImageDraw
import place_video as V,music2
from mk10 import F,INK,CORAL,WHITE,wavy,star,heart
M=K+'/media/'; W,H=1080,1920
# 앞글자: (이름, 카드 폴더, 음높이, 빠르기, 지역 해시태그)
REG={'dm':('경기 두물머리',M,0,.96,'두물머리 양평'),'yp':('경기 양평',M,2,1,'양평 양평여행'),'gp':('경기 가평',M,-1,1.04,'가평 가평여행'),'gh':('서울 광화문',M,1,.98,'광화문 서울여행'),
'md':('서울 목동',M+'story/md/',-2,1.02,'목동 양천구'),'cc':('강원 춘천',M+'story/cc/',3,.97,'춘천 춘천여행'),'cj':('서울 충정로',M,0,1.03,'충정로 서울여행'),'sc':('강원 속초',M,-2,.94,'속초 속초여행'),
'mg':('서울 명동',M+'region/',2,1.02,'명동 서울여행'),'sd':('서울 서대문',M+'region/',-1,.98,'서대문 연희동'),'is':('경기 일산','/home/claude/ms/out/',1,1,'일산 고양시')}
# 가장 추천하는 2곳(지영 1/2 요청). 널리 알려진 곳 위주로 Claude가 고름. 지영이 바꾸면 여기만 고친다
BEST=dict(dm_f=(1,3),dm_c=(2,6),dm_g=(1,2),yp_f=(1,4),yp_c=(1,2),yp_g=(1,6),gp_f=(7,8),gp_c=(1,6),gp_g=(1,7),gh_f=(1,6),gh_c=(6,7),gh_g=(1,10),md_f=(2,3),md_c=(1,4),md_g=(2,3),cc_f=(1,4),cc_c=(1,9),cc_g=(1,6),
cj_f=(1,2),cj_c=(1,7),cj_g=(1,6),sc_f=(2,5),sc_c=(1,3),sc_g=(1,5),mg_f=(1,2),mg_c=(1,9),mg_g=(1,7),sd_f=(3,4),sd_c=(2,5),sd_g=(1,5),is_g=(1,2))
def ostar(im,x,y,r):   # 모서리가 둥근 귀여운 오렌지색 별
    import math
    k=4; n=int(r*1.6); L=Image.new('RGBA',(2*n*k,2*n*k),(0,0,0,0)); d=ImageDraw.Draw(L); c=n*k
    for g,col in((1.22,(255,255,255,255)),(1,(255,150,40,255))):
        R=r*k; p=[(c+(R if i%2==0 else R*.52)*math.sin(math.pi*i/5)*.86,c-(R if i%2==0 else R*.52)*math.cos(math.pi*i/5)*.86) for i in range(10)]; d.polygon(p,fill=col); w=int(R*(.30 if g==1 else .62)); d.line(p+p[:2],fill=col,width=w,joint='curve'); [d.ellipse([a-w/2,b-w/2,a+w/2,b+w/2],fill=col) for a,b in p]
    L=L.resize((2*n,2*n),Image.LANCZOS); im.paste(L,(int(x-n),int(y-n)),L)
def starx(im):   # 이름 옆 테두리 별의 가로 자리를 찾는다
    import math
    g=np.asarray(im.convert('L').resize((1080,1350))).astype(float); m=Image.new('L',(40,40),0); p=[(20+(15 if i%2==0 else 6.75)*math.sin(math.pi*i/5),20-(15 if i%2==0 else 6.75)*math.cos(math.pi*i/5)) for i in range(11)]; ImageDraw.Draw(m).line(p,fill=255,width=3,joint='curve'); m=np.asarray(m)>100
    sc=[(g[120:160,x-20:x+20][~m].mean()-g[120:160,x-20:x+20][m].mean(),x) for x in range(160,800)]; v,x=max(sc); return (x,v)
KN={'f':('추천 맛집','맛집'),'c':('추천 카페','카페'),'g':('가볼 만한 곳','가볼만한곳')}
def load():
    D={}
    for f in('data_md','data_cc','data_cj','data_sc'):
        m=importlib.util.spec_from_file_location(f,f'{RG}/{f}.py'); x=importlib.util.module_from_spec(m); m.loader.exec_module(x); D.update({k:v[2] for k,v in x.P.items()})
    sys.path.insert(0,'/home/claude/ms'); import data; D.update({k:v[2] for k,v in data.P.items()})
    for f in('posts','posts_gh'):
        s=open(f'{RG}/{f}.py').read(); a=s.index('P={'); b=s.index('\n}',a)+2
        g={'KG':'','KT':'','KD':'','KO':'','C':'(가기 전 확인)','R':0,'G':0,'V':0,'D':0}; exec(s[a:b],g); D.update({k:v[-1] for k,v in g['P'].items()})
    import mk10; old=(mk10.card,mk10.cover); cur={}   # 두물머리와 양평 가볼 만한 곳은 card() 호출에서 글만 뽑는다
    def card(src,out,tags,n,addr,t,rows,bub,lab,*a,**k): cur[os.path.basename(out)[:-4]]=(n,tags,addr,rows,bub,lab,k.get('tip') or '')
    mk10.card=card; mk10.cover=lambda *a,**k:None
    os.chdir('/home/claude/film/dumul')
    for f in sorted(glob.glob('post_*.py')):
        try: exec(compile(open(f).read(),f,'exec'),{'__name__':'x'})
        except Exception as e: print(f,type(e).__name__,str(e)[:80])
    mk10.card,mk10.cover=old; os.chdir('/home/claude/zip')
    for k in {x[:-2] for x in cur}:
        D.setdefault(k,[cur[f'{k}_{i}'] for i in range(1,6) if f'{k}_{i}' in cur])
    return D
TOP=250; INT=2.27; FD=.48; LAST=8.0   # 춘천 영상 모양(지영 1/2 "이 춘천 스타일이 좋아"): 그림은 그대로, 위아래는 카드 색으로 잇고, 한 장 2.27초(지영 1/3: 10% 빠르게, 예전 2.52), 0.48초 겹쳐 바뀜. 기존 표지 2장 + 카드 10장 + 총정리
def clean(im):   # 서대문, 일산: 지영이 고른 Claude 보정(하얀 바탕, 또렷한 선, 맑은 색)
    from scipy.ndimage import gaussian_filter as gf
    a=np.asarray(im.convert('RGB').resize((1080,1350))).astype(np.float32); b=np.clip(a/med(a[:30]),0,1); w=np.clip((np.arange(1350)-570)/70,0,1)[:,None,None]
    c=np.clip((b-.03)/.97,0,1)**1.06; g=c.mean(2,keepdims=True); c=np.clip(g+(c-g)*1.22,0,1); b=c; y=c.mean(2); c=np.clip(c+((y-gf(y,1.2))*.9+(y-gf(y,14))*.22)[...,None],0,1); b=b*(1-w)+c*w
    l=b.min(2,keepdims=True); t=np.clip((l-.885)/.075,0,1); t=t*t*(3-2*t); return Image.fromarray(((b*(1-t)+t)*255).astype(np.uint8))
def tone(im,pre):   # 명동은 그대로. 다른 지역은 아이보리가 진한 장만 명동, 춘천 정도의 옅은 분홍빛으로
    a=np.asarray(im.convert('RGB').resize((1080,1350))).astype(np.float32); t=med(a[:30])
    if pre in('sd','is'): return clean(im) if t[0]-t[2]>3 or pre=='sd' else im.convert('RGB')
    if pre!='mg' and t.min()>185 and (t[0]-t[2]>37 or t[1]-t[2]>18 and t[0]-t[2]>28): a=np.clip(a/t*np.array([253,243,235]),0,255)
    return Image.fromarray(a.astype(np.uint8))
med=lambda a:np.median(a.reshape(-1,3),0)
def stage(card):   # 1080x1350 카드를 세로 화면에 꽉 차게
    c=np.asarray(card.convert('RGB').resize((1080,1350))).astype(np.float32); im=np.zeros((H,W,3),np.float32); t=med(c[:12]); b=med(c[-60:-25])
    im[:TOP]=t; im[TOP:TOP+1350]=c; im[TOP+1350:]=b
    k=np.linspace(0,1,45)[:,None,None]; im[TOP:TOP+45]=t*(1-k)+c[:45]*k
    k=np.linspace(0,1,42)[:,None,None]; z=c[-42:]; im[TOP+1308:TOP+1350]=z*(1-k)+b*k
    return Image.fromarray(im.clip(0,255).astype(np.uint8)),b
def foot(im,b):
    d=ImageDraw.Draw(im); s='AI 이미지 · 실제와 다를 수 있어요'; f=F(25); col=(255,250,245) if b.mean()<165 else (125,105,92); d.text(((W-d.textlength(s,font=f))/2,1696),s,font=f,fill=col); return im
def page(f,pre,cv=False,best=False):   # 올렸던 그림 그대로(머리글, 번호 없음). 표지의 "옆으로 넘겨 보세요"만 영상에 맞는 말로
    im=tone(Image.open(f),pre)
    if cv:
        d=ImageDraw.Draw(im); z=F(34); w=d.textlength('옆으로 넘겨 보세요',font=z); x0=W-w-150; y0=1220; d.rounded_rectangle([x0-34,y0-18,W-38,y0+62],40,fill='white'); t='하나씩 보여 드려요'; q=d.textlength(t,font=z); d.text(((x0-34+W-38-q)/2,y0),t,font=z,fill=INK)
    if best: x,v=starx(Image.open(f)); ostar(im,*((x+2,141,25) if v>45 else (653,117,22)))
    return stage(im)[0]
def listpage(place,kind,names,src,pre,best):   # 끝에서 둘째 장: 표지 그림에 10곳 이름을 한꺼번에. 추천 2곳은 별
    a=np.asarray(tone(Image.open(src),pre)).astype(np.float32); t=med(a[:12]); m=med(a[600:640]); y=np.arange(1350)
    sky=(t+(m-t)*np.clip(y/620,0,1)[:,None])[:,None,:]; c0=735 if pre+kind=='ghc' else 640; k=np.clip((y-c0)/(50 if c0>700 else 110),0,1); k=(k*k*(3-2*k))[:,None,None]; a=sky*(1-k)+a*k
    im=stage(Image.fromarray(a.clip(0,255).astype(np.uint8)))[0]; d=ImageDraw.Draw(im); c=(196,112,104)
    f=F(80); w=d.textlength(place,font=f); x=(W-w)/2+26; y=170; d.text((x,y),place,font=f,fill=c,stroke_width=1,stroke_fill=c); cx,cy=x-48,y+50; d.ellipse([cx-21,cy-31,cx+21,cy+11],fill=CORAL); d.polygon([(cx-17,cy+3),(cx+17,cy+3),(cx,cy+34)],fill=CORAL); d.ellipse([cx-8,cy-18,cx+8,cy-2],fill=WHITE)
    s=f'{KN[kind][0]} {len(names)}곳'; f=F(100); w=d.textlength(s,font=f); d.text(((W-w)/2,284),s,font=f,fill=INK,stroke_width=2,stroke_fill=INK); wavy(d,(W-w)/2,(W+w)/2,422,w=5,a=5,f=.6); star(d,(W-w)/2-44,312,17); heart(d,(W+w)/2+42,306,13,col=CORAL,w=4)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); e=ImageDraw.Draw(L); n=len(names); h=(n+1)//2; e.rounded_rectangle([60,466,1020,466+h*68+36],34,fill=(255,255,255,205)); im=Image.alpha_composite(im.convert('RGBA'),L).convert('RGB'); d=ImageDraw.Draw(im); g=F(22)
    for i,nm in enumerate(names):
        x=92 if i<h else 560; y=488+(i%h)*68; d.ellipse([x,y+3,x+36,y+39],fill=CORAL); k=str(i+1); d.text((x+18-d.textlength(k,font=g)/2,y+7),k,font=g,fill=WHITE); b=i+1 in best; z=V.fit(d,nm,34,385-(40 if b else 0)); d.text((x+48,y+(34-z.size)//2),nm,font=z,fill=INK)
        if b: ostar(im,x+48+d.textlength(nm,font=z)+24,y+21,17)
    z=F(34); w=d.textlength('옆으로 넘겨 보세요',font=z); x0=W-w-150; y0=1220+TOP; d.rounded_rectangle([x0-34,y0-18,W-38,y0+62],40,fill='white'); t='특히 추천해요'; q=d.textlength(t,font=z); xx=(x0-34+W-38-q-44)/2; ostar(im,xx+16,y0+22,18); d.text((xx+44,y0),t,font=z,fill=INK); return im
def lastpage(place,kind,LL,best):
    im=np.asarray(V.allpage(place,kind,LL,best,ostar)).astype(np.float32); return Image.fromarray((im*np.array([252,247,243])/255).astype(np.uint8))
def render(S,out,mood,wav):   # 겹쳐 바뀌는 전환. 정지 구간은 같은 장면을 되풀이
    import subprocess,wave
    n=len(S); st=[i*INT for i in range(n-1)]; st.append(st[-1]+4.0); tot=st[-1]+LAST; N=int(tot*30)
    m=np.asarray(music2.music(mood,N/30,soft=True)); m=m if m.shape[0]==2 else m.T; m=m/np.sqrt((m**2).mean())*10**(-29/20); m=np.clip(m,-.9,.9)
    w=wave.open(wav,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100); w.writeframes((m.T*32767).astype('<i2').tobytes()); w.close()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',wav,'-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    B=[x.tobytes() for x in S]; G=[x.astype(np.float32) for x in S]
    for q in range(N):
        t=q/30; j=max(i for i,x in enumerate(st) if t>=x-1e-6); u=(t-(st[j+1]-FD))/FD if j<n-1 else 0
        if u<=0: p.stdin.write(B[j])
        else: u=u*u*(3-2*u); p.stdin.write((G[j]*(1-u)+G[j+1]*u+.5).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); assert p.returncode==0
def text(place,pre,kind,L):
    t,k2=KN[kind]; reg=place.split()[1]; cl=lambda s:re.sub(r'[^0-9A-Za-z가-힣]','',s); tg=[]
    def ad(s):
        s=cl(s)
        if s and not s.isdigit() and s not in tg: tg.append(s)
    for s in (reg+k2,cl(place)+k2): ad(s)
    for s in REG[pre][4].split(): ad(s)
    for x in L: ad(x[0])
    for x in L:
        for s in x[1]:
            if s!='본점': ad(s)
    assert len(tg)<=58,(place,len(tg))
    o=f'[제목]\n{place} {t} {len(L)}곳 #{reg}{k2}\n\n[설명]\n{place} {t} {len(L)}곳을 모았어요. 마지막 장에 전체 리스트가 있어요.\n\n'
    b=o.split('[설명]\n')[1]
    for i,x in enumerate(L,1): b+=f'{i}. {x[0]}{" ★ 추천" if i in BEST[f"{pre}_{kind}"] else ""}\n{x[2]} | {", ".join(x[1])}\n{" / ".join(x[3])}\n\n'
    b+='영업시간과 쉬는 날은 바뀔 수 있으니 가기 전에 한 번 더 확인하세요.\n이 영상의 그림은 AI로 만들었습니다.\n\n'+' '.join('#'+s for s in tg)
    assert len(b.encode())<5000 and not re.search('[<>]',b),(place,kind,len(b.encode()))
    return o.split('[설명]\n')[0]+'[설명]\n'+b+'\n',len(tg)
def job(a):
    pre,kind,mode=a; place,d,ky,bp,_=REG[pre]; D=load_cache; ks=[f'{pre}_{kind}{n}' for n in'12' if os.path.exists(f'{d}{pre}_{kind}{n}_1.jpg') and not(pre=='is' and kind!='g')]
    if not ks: return
    L=[x for k in ks for x in D[k]]; n=len(L); assert n==5*len(ks),(ks,n)
    im=[page(f'{d}{k}_0.jpg',pre,True) for k in ks]+[page(f'{d}{k}_{i}.jpg',pre,best=j*5+i in BEST[f'{pre}_{kind}']) for j,k in enumerate(ks) for i in range(1,6)]
    im.append(listpage(place,kind,[x[0] for x in L],f'{d}{ks[0]}_0.jpg',pre,BEST[f'{pre}_{kind}'])); V.T[kind]=(KN[kind][0],f'{n}곳'); im.append(lastpage(place,kind,L,BEST[f'{pre}_{kind}'])); nm=f'{place} {KN[kind][0]}'; o=f'out/{place}'; os.makedirs(o,exist_ok=True)
    tx,c=text(place,pre,kind,L); open(f'{o}/{nm} (유튜브 글).txt'.replace(' (유튜브 글)',' 유튜브 글'),'w').write(tx); os.makedirs('still',exist_ok=True); S=Image.new('RGB',(len(im)*270,480),'gray')
    for i,x in enumerate(im): S.paste(x.resize((266,473),Image.LANCZOS),(i*270,3))
    S.save(f'still/{pre}_{kind}.jpg',quality=88); im[0].save(f'{o}/{nm} 표지.jpg',quality=93)
    if mode=='video':
        m=V.MOOD[kind]; b,key,ch,ml=music2.S[m]; music2.S[m+pre]=(b*bp*1.0,key+ky,ch,ml); music2.PAD=music2.PAD+(m+pre,)
        render([np.asarray(x) for x in im],f'{o}/_{nm}.tmp.mp4',m+pre,f'/tmp/pv{pre}{kind}.wav'); os.rename(f'{o}/_{nm}.tmp.mp4',f'{o}/{nm}.mp4')
    return nm,n,c
if __name__=='__main__':
    from multiprocessing import Pool
    load_cache=load(); w=sys.argv[2:] or list(REG); J=[(p,k,sys.argv[1]) for p in w for k in'fcg']
    with Pool(max(1,min(4,os.cpu_count()))) as p:
        for r in p.imap(job,J,1): r and print(*r,flush=True)
