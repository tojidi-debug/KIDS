# 이미 올린 카드로 지역별 세로 영상 3개씩(맛집, 카페, 가볼 만한 곳): 표지 + 10곳 + 전체 리스트, 음악, 유튜브 글(해시태그)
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
'mg':('서울 명동',M+'region/',2,1.02,'명동 서울여행'),'sd':('서울 서대문',M+'region/',-1,.98,'서대문 연희동'),'is':('경기 일산',M+'region/',1,1,'일산 고양시')}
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
def white(im):   # Claude 보정: 아이보리, 살구빛 바탕은 하얗게. 그림 부분(아래쪽)은 선을 또렷하게, 색을 맑게. 파란 하늘과 저녁 하늘은 색을 그대로 둔다
    from scipy.ndimage import gaussian_filter as gf
    a=np.asarray(im.convert('RGB')).astype(np.float32); t0=np.median(a[:30].reshape(-1,3),0); iv=t0.min()>195 and t0[0]-t0[2]>3
    b=np.clip(a/t0,0,1) if iv else a/255; h=a.shape[0]; w=np.clip((np.arange(h)-570)/70,0,1)[:,None,None]
    c=np.clip((b-.03)/.97,0,1)**(1.06 if iv else 1.02); g=c.mean(2,keepdims=True); c=np.clip(g+(c-g)*(1.22 if iv else 1.08),0,1)
    b=c; y=c.mean(2); c=np.clip(c+((y-gf(y,1.2))*(.9 if iv else .6)+(y-gf(y,14))*(.22 if iv else .12))[...,None],0,1); b=b*(1-w)+c*w
    if iv: l=b.min(2,keepdims=True); t=np.clip((l-.885)/.075,0,1); t=t*t*(3-2*t); b=b*(1-t)+t
    return Image.fromarray((b*255).astype(np.uint8))
def paste(im,p,x,y,w,h,r=34):
    p=p.resize((w,h),Image.LANCZOS); m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w*2-1,h*2-1],r*2,fill=255); im.paste(p,(x,y),m.resize((w,h),Image.LANCZOS)); ImageDraw.Draw(im).rounded_rectangle([x,y,x+w-1,y+h-1],r,outline=(236,228,222),width=2)
def page(place,kind,i,n,card):
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); s=f'{place} {KN[kind][0]}'; f=F(46); w=d.textlength(s,font=f); g=F(34); k=f'{i} / {n}'; w2=d.textlength(k,font=g); x=(W-w-w2-28)/2
    d.text((x,160),s,font=f,fill=INK,stroke_width=1,stroke_fill=INK); d.text((x+w+28,170),k,font=g,fill=(196,112,104)); paste(im,white(card),40,245,1000,1250); return im
def cover(place,kind,names,src):
    V.T[kind]=(KN[kind][0],f'{len(names)}곳'); tmp='/tmp/_w.jpg'; im=Image.new('RGB',(W,H),'white')
    Image.new('RGB',(1080,1350),'white').save(f'/tmp/_w{os.getpid()}.jpg'); im=V.cover(place,kind,names,f'/tmp/_w{os.getpid()}.jpg')
    y=545+54*((len(names)+1)//2)+28; h=440 if len(src)>1 else 520
    for s in src: paste(im,white(Image.open(s)).crop((27,1188-(451 if h==440 else 533),1053,1188)),40,y,1000,h); y+=h+22
    return im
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
    for i,x in enumerate(L,1): b+=f'{i}. {x[0]}\n{x[2]} | {", ".join(x[1])}\n{" / ".join(x[3])}\n'
    b+='\n영업시간과 쉬는 날은 바뀔 수 있으니 가기 전에 한 번 더 확인하세요.\n이 영상의 그림은 AI로 만들었습니다.\n\n'+' '.join('#'+s for s in tg)
    assert len(b.encode())<5000 and not re.search('[<>]',b),(place,kind,len(b.encode()))
    return o.split('[설명]\n')[0]+'[설명]\n'+b+'\n',len(tg)
def job(a):
    pre,kind,mode=a; place,d,ky,bp,_=REG[pre]; D=load_cache; ks=[f'{pre}_{kind}{n}' for n in'12' if os.path.exists(f'{d}{pre}_{kind}{n}_1.jpg') and not(pre=='is' and kind!='g')]
    if not ks: return
    L=[x for k in ks for x in D[k]]; n=len(L); assert n==5*len(ks),(ks,n)
    im=[cover(place,kind,[x[0] for x in L],[f'{d}{k}_0.jpg' for k in ks])]+[page(place,kind,j*5+i,n,Image.open(f'{d}{k}_{i}.jpg')) for j,k in enumerate(ks) for i in range(1,6)]
    V.T[kind]=(KN[kind][0],f'{n}곳'); im.append(V.allpage(place,kind,L)); nm=f'{place} {KN[kind][0]}'; o=f'out/{place}'; os.makedirs(o,exist_ok=True)
    tx,c=text(place,pre,kind,L); open(f'{o}/{nm} (유튜브 글).txt'.replace(' (유튜브 글)',' 유튜브 글'),'w').write(tx); os.makedirs('still',exist_ok=True); S=Image.new('RGB',(len(im)*270,480),'gray')
    for i,x in enumerate(im): S.paste(x.resize((266,473),Image.LANCZOS),(i*270,3))
    S.save(f'still/{pre}_{kind}.jpg',quality=88); im[0].save(f'{o}/{nm} 표지.jpg',quality=93)
    if mode=='video':
        m=V.MOOD[kind]; b,key,ch,ml=music2.S[m]; music2.S[m+pre]=(b*bp,key+ky,ch,ml); music2.PAD=music2.PAD+(m+pre,); V.LAST=9.0
        V.render([np.asarray(x) for x in im],f'{o}/_{nm}.tmp.mp4',m+pre,f'/tmp/pv{pre}{kind}.wav'); os.rename(f'{o}/_{nm}.tmp.mp4',f'{o}/{nm}.mp4')
    return nm,n,c
if __name__=='__main__':
    from multiprocessing import Pool
    load_cache=load(); w=sys.argv[2:] or list(REG); J=[(p,k,sys.argv[1]) for p in w for k in'fcg']
    with Pool(max(1,min(4,os.cpu_count()))) as p:
        for r in p.imap(job,J,1): r and print(*r,flush=True)
