# 장소 추천 세로 영상: 표지 + 10곳 카드가 옆으로 넘어간다(페이드·겹침·흐림 없음).
# 총 12장: 표지 + 10곳 + 10곳 내용을 모은 전체 리스트(마지막, 저장해서 보기 좋게). 배경음악 포함
# python3 place_video.py <작업폴더> '경기 일산' is_g [음악이름]   → out/<앞글자_분류>.mp4, 표지 jpg
import sys,os,subprocess,importlib,wave
R='/home/claude/tojidi-debug/kids/tools'; sys.path[:0]=[R+'/cards',R+'/cards/region',R+'/cooking']
import numpy as np
from PIL import Image,ImageDraw
import mk10; from mk10 import F,INK,CORAL,WHITE,wavy,star,heart
import posts_gen as G
W,H=1080,1920; FPS=30; TOP=230; HOLD=3.24; COVER=2.7; SL=0.9; LAST=8.0
T={'f':('추천 맛집','10곳'),'c':('추천 카페','10곳'),'g':('가볼 만한 곳','10곳')}
MOOD={'g':'숲길산책','c':'카페오후','f':'따뜻한식탁'}   # 장소에 어울리는 잔잔한 곡
def frame(card):   # 4:5 카드를 세로 화면에. 위아래는 카드 배경과 같은 색으로 이어 붙인다
    a=np.asarray(card.convert('RGB')); im=np.zeros((H,W,3),np.uint8); im[:TOP]=np.median(a[:6].reshape(-1,3),0); im[TOP:TOP+1350]=a
    b=np.median(a[-4:].reshape(-1,3),0); im[TOP+1350:]=b; return Image.fromarray(im)
def cover(place,kind,names,src,evening=False):
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); t,n=T[kind]
    p=Image.open(src).convert('RGB'); p=p.crop((0,540,1080,1350)); im.paste(p,(0,H-340-810))
    d=ImageDraw.Draw(im); c=(196,112,104)
    f=F(64); w=d.textlength(place,font=f); x=(W-w)/2+20; y=250; d.text((x,y),place,font=f,fill=c,stroke_width=1,stroke_fill=c)
    cx,cy=x-38,y+40; d.ellipse([cx-17,cy-25,cx+17,cy+9],fill=CORAL); d.polygon([(cx-14,cy+2),(cx+14,cy+2),(cx,cy+27)],fill=CORAL); d.ellipse([cx-6,cy-14,cx+6,cy-2],fill=WHITE)
    s=f'{t} {n}'; f=F(112); w=d.textlength(s,font=f); d.text(((W-w)/2,345),s,font=f,fill=INK,stroke_width=2,stroke_fill=INK); wavy(d,(W-w)/2,(W+w)/2,498,w=5,a=5,f=.6); star(d,(W-w)/2-46,378,17); heart(d,(W+w)/2+40,372,14,col=CORAL,w=4)
    f=F(31); g=F(21); y=545
    for i,nm in enumerate(names):   # 두 줄 목록
        x=90+(i%2)*470; yy=y+(i//2)*54; d.ellipse([x,yy+4,x+34,yy+38],fill=CORAL); k=str(i+1); nw=d.textlength(k,font=g); d.text((x+17-nw/2,yy+8),k,font=g,fill=WHITE)
        q=f
        while d.textlength(nm,font=q)>410: q=F(q.size-1)
        d.text((x+44,yy),nm,font=q,fill=INK)
    return im
def fit(d,t,z,w):
    f=F(z)
    while d.textlength(t,font=f)>w and z>18: z-=1; f=F(z)
    return f
def allpage(place,kind,L,best=(),star2=None):   # 마지막 장: 10곳의 이름, 특징, 주소, 알아두기를 한꺼번에
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); t,n=T[kind]; c=(196,112,104)
    s=f'{place} {t} {n}'; f=fit(d,s,58,900); w=d.textlength(s,font=f); d.text(((W-w)/2,112),s,font=f,fill=INK,stroke_width=1,stroke_fill=INK); wavy(d,(W-w)/2,(W+w)/2,196,w=4,a=4)
    y0=236 if len(L)>6 else 300; rh=150 if len(L)>6 else 185
    for i,(nm,tags,addr,rows,bub,lab,tip) in enumerate(L):
        y=y0+i*rh
        if i: 
            for x in range(70,1010,16): d.line([(x,y-(rh-106)//2-1),(x+7,y-(rh-106)//2-1)],fill=(214,202,194),width=2)
        d.ellipse([66,y+4,108,y+46],fill=CORAL); k=str(i+1); g=F(25); d.text((87-d.textlength(k,font=g)/2,y+9),k,font=g,fill=WHITE)
        f=fit(d,nm,37,470); d.text((124,y),nm,font=f,fill=INK,stroke_width=1,stroke_fill=INK); x=124+d.textlength(nm,font=f)+20
        if i+1 in best: star2(im,x+12,y+22,17); x+=42
        m=', '.join(tags[:3]); d.text((x,y+7),m,font=fit(d,m,27,1012-x),fill=c)
        rows=list(rows); ad=addr
        if d.textlength(' / '.join(rows),font=F(24))>888: ad+=' / '+rows.pop(0)   # 길면 첫 줄을 주소 옆으로
        d.text((124,y+47),ad,font=fit(d,ad,25,880),fill=(120,104,94))
        r=' / '.join(rows); d.text((124,y+80),r,font=fit(d,r,25,888),fill=INK)
    e='영업시간과 쉬는 날은 가기 전에 한 번 더 확인하세요'; f=F(25); d.text(((W-d.textlength(e,font=f))/2,y0+len(L)*rh+2),e,font=f,fill=c)
    return im
def main(dirn,place,pre,mood=''):
    mood=mood or MOOD[pre[-1]]
    os.chdir(dirn); sys.path.insert(0,dirn); ks=[pre+'1',pre+'2']; G.run(dirn,place,ks); P=importlib.import_module('data').P; kind=pre[-1]
    names=[x[0] for k in ks for x in P[k][2]]; cards=[]
    for k in ks:
        for i in range(1,6):
            f=f'out/{k}_{i}.jpg'
            if not os.path.exists(f): sys.exit('카드 없음 '+f)
            cards.append(frame(Image.open(f)))
    cv=cover(place,kind,names,f'img/{ks[0]}_0.jpg'); LL=[x for k in ks for x in P[k][2]]; al=allpage(place,kind,LL); al.save(f'out/{pre}_all.jpg',quality=93); cards.append(al); S=[np.asarray(x) for x in [cv]+cards]; cv.save(f'out/{pre}_cover.jpg',quality=93)
    render(S,f'out/{pre}.mp4',mood)
def render(S,out,mood,wav='/tmp/pv.wav'):   # 1초 동안 천천히 출발해 천천히 멈추는 옆 넘김
    cards=S[1:]; tot=COVER+(len(cards)-1)*(HOLD+SL)+SL+LAST; N=int(tot*FPS)
    import music2
    m=music2.music(mood,N/FPS); m=np.asarray(m); m=m/np.abs(m).max()*.55; m=m if m.shape[0]==2 else m.T
    wv=wave.open(wav,'wb'); wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(44100); wv.writeframes((m.T*32767).astype('<i2').tobytes()); wv.close()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    st=[0]+[COVER+SL+i*(HOLD+SL) for i in range(len(cards))]
    for n in range(N):
        t=n/FPS; j=max(i for i,x in enumerate(st) if t>=x-(SL if i else 0)); 
        u=1 if j==0 else min(1,(t-(st[j]-SL))/SL); u=u*u*u*(u*(6*u-15)+10); dx=int(round(W*u))
        fr=S[j] if dx>=W else np.concatenate([S[j-1][:,dx:],S[j][:,:dx]],1); p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); print(out,round(tot,1),'초')
if __name__=='__main__': main(*sys.argv[1:])
