import math
from PIL import Image, ImageDraw, ImageFont
from mk5 import W,H,F,N,base,glow,heart
INK=(98,76,64,255); LINE=(98,76,64,200); CORAL=(236,134,130,255); WHITE=(255,255,255,255); CREAM=(255,251,244,215)
def pill(L,x,y,text,font,fill):
    M=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(M); w=d.textlength(text,font=font)
    d.rounded_rectangle([x,y,x+w+36,y+font.size+18],radius=(font.size+18)//2,fill=fill); d.text((x+18,y+6),text,font=font,fill=WHITE)
    return Image.alpha_composite(L,M),x+w+36
def wavy(d,x0,x1,y,col=CORAL,w=4,a=4,f=0.7):
    n=max(20,int((x1-x0)/8)); d.line([(x0+(x1-x0)*i/n,y+a*math.sin(i*f)) for i in range(n+1)],fill=col,width=w,joint='curve')
def loop(d,x,y,s=1.0,col=LINE,w=3):
    pts=[]
    for i in range(60):
        t=i/59; px=x+150*s*t; py=y+10*s*math.sin(t*math.pi)
        if 0.35<t<0.65:
            u=(t-0.35)/0.3*2*math.pi; px=x+150*s*0.5+18*s*math.sin(u); py=y+8*s-18*s*(1-math.cos(u))/1.0
        pts.append((px,py))
    d.line(pts,fill=col,width=w,joint='curve')
def star(d,x,y,r,col=LINE,w=3,ticks=True):
    pts=[(x+(r if i%2==0 else r*0.45)*math.sin(math.pi*i/5),y-(r if i%2==0 else r*0.45)*math.cos(math.pi*i/5)) for i in range(11)]
    d.line(pts,fill=col,width=w,joint='curve')
    if ticks:
        d.line([(x+r*1.25,y-r*1.1),(x+r*1.6,y-r*1.5)],fill=col,width=w); d.line([(x+r*1.5,y-r*0.5),(x+r*2.0,y-r*0.6)],fill=col,width=w)
def sparkle(d,x,y,r,col=WHITE):
    d.polygon([(x,y-r),(x+r*0.28,y-r*0.28),(x+r,y),(x+r*0.28,y+r*0.28),(x,y+r),(x-r*0.28,y+r*0.28),(x-r,y),(x-r*0.28,y-r*0.28)],fill=col)
def arrow(d,p0,p1,bend=30,col=CORAL,w=3):
    pts=[]
    for i in range(25):
        t=i/24; x=p0[0]+(p1[0]-p0[0])*t; y=p0[1]+(p1[1]-p0[1])*t
        nx=-(p1[1]-p0[1]); ny=(p1[0]-p0[0]); n=math.hypot(nx,ny) or 1
        pts.append((x+nx/n*bend*math.sin(math.pi*t),y+ny/n*bend*math.sin(math.pi*t)))
    d.line(pts,fill=col,width=w,joint='curve'); a=math.atan2(pts[-1][1]-pts[-4][1],pts[-1][0]-pts[-4][0])
    for da in (2.55,-2.55): d.line([p1,(p1[0]+17*math.cos(a+da),p1[1]+17*math.sin(a+da))],fill=col,width=w)
def cloud(L,cx,cy,text,font,pad=34):
    M=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(M); tw=d.textlength(text,font=font); w=tw+pad*2; h=font.size+44
    x0,y0=cx-w/2,cy-h/2; n=max(4,int(w/62)); r=w/n/2*1.08
    blobs=[(x0+w*(i+0.5)/n,y0+6,r) for i in range(n)]+[(x0+w*(i+0.5)/n,y0+h-6,r) for i in range(n)]+[(x0+4,cy,h*0.42),(x0+w-4,cy,h*0.42)]
    for bx,by,br in blobs: d.ellipse([bx-br-3,by-br-3,bx+br+3,by+br+3],fill=LINE)
    for bx,by,br in blobs: d.ellipse([bx-br,by-br,bx+br,by+br],fill=WHITE)
    d.rectangle([x0+6,y0+6,x0+w-6,y0+h-6],fill=WHITE)
    d.text((cx-tw/2,cy-font.size*0.62),text,font=font,fill=INK,stroke_width=1,stroke_fill=INK)
    return Image.alpha_composite(L,M),(x0,y0,x0+w,y0+h)
def checklist(L,x0,y0,head,rows,font,lh=46):
    d=ImageDraw.Draw(L); hf=F(27); x1=x0+84+max([d.textlength(t,font=font) for t in rows]+[d.textlength(head,font=hf)]); y1=y0+70+len(rows)*lh+12
    M=Image.new('RGBA',(W,H),(0,0,0,0)); md=ImageDraw.Draw(M); md.rounded_rectangle([x0,y0,x1,y1],radius=30,fill=CREAM)
    # dashed border
    per=[]; R=30
    def seg(a,b):
        n=int(math.hypot(b[0]-a[0],b[1]-a[1])//22)
        for i in range(n):
            t0=i/n; t1=(i+0.55)/n; md.line([(a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0),(a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1)],fill=LINE,width=3)
    seg((x0+R,y0),(x1-R,y0)); seg((x1,y0+R),(x1,y1-R)); seg((x1-R,y1),(x0+R,y1)); seg((x0,y1-R),(x0,y0+R))
    for (cx,cy,a0) in [(x0+R,y0+R,180),(x1-R,y0+R,270),(x1-R,y1-R,0),(x0+R,y1-R,90)]: md.arc([cx-R,cy-R,cx+R,cy+R],a0+15,a0+75,fill=LINE,width=3)
    md.text((x0+30,y0+20),head,font=hf,fill=INK,stroke_width=1,stroke_fill=INK); hw=md.textlength(head,font=hf)
    fx,fy=x0+30+hw+26,y0+38
    for i in range(5):
        a=2*math.pi*i/5; md.ellipse([fx+9*math.cos(a)-6,fy+9*math.sin(a)-6,fx+9*math.cos(a)+6,fy+9*math.sin(a)+6],outline=LINE,width=2)
    for k,t in enumerate(rows):
        yy=y0+70+k*lh; bx,by=x0+30,yy+6; md.rounded_rectangle([bx,by,bx+24,by+24],radius=5,outline=LINE,width=3)
        md.line([(bx+4,by+12),(bx+10,by+19),(bx+25,by-2)],fill=CORAL,width=4,joint='curve'); md.text((x0+66,yy),t,font=font,fill=INK)
    return Image.alpha_composite(L,M),(x0,y0,x1,y1)
def credit(im,tool,src):
    O=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(O); f=ImageFont.truetype(N,13)
    t='AI 이미지 (%s) · 실제와 다를 수 있어요'%tool+((' · 정보: '+src) if src else '')
    w=d.textlength(t,font=f); d.text(((W-w)/2+1,H-27),t,font=f,fill=(255,255,255,150)); d.text(((W-w)/2,H-28),t,font=f,fill=(60,52,48,190))
    return Image.alpha_composite(im,O)
def table_text(im,names,y=1256,col=(255,252,246,255),sh=(120,84,60,170)):
    d=ImageDraw.Draw(im); f=F(28); gap=46
    tot=sum(d.textlength(n,font=f) for n in names)+gap*(len(names)-1); x=(W-tot)/2
    for k,n in enumerate(names):
        d.text((x+1,y+2),n,font=f,fill=sh); d.text((x,y),n,font=f,fill=col); x+=d.textlength(n,font=f)
        if k<len(names)-1: heart(d,x+gap/2,y+19,8,col=(255,214,206,255),w=3); x+=gap
def card(src,out,tags,title,addr,head,rows,bubble,lab,lab_xy,arr_to,names,tool,srcs,names_y=1256,names_col=None,tip=None,extras=()):
    im=base(src); L=Image.new('RGBA',(W,H),(0,0,0,0)); x=66-12
    cols=[(126,160,120,235),(232,138,120,240),(190,150,200,240)]
    for k,t in enumerate(tags): L,x=pill(L,x+12,56,t,F(25),cols[k%3])
    d=ImageDraw.Draw(L)
    d.text((66,112),title,font=F(74),fill=INK,stroke_width=1,stroke_fill=INK); tw=d.textlength(title,font=F(74)); wavy(d,66,66+tw,218)
    px,py=80,254; d.ellipse([px-9,py-9,px+9,py+9],fill=CORAL); d.polygon([(px-8,py+4),(px+8,py+4),(px,py+20)],fill=CORAL); d.ellipse([px-3,py-3,px+3,py+3],fill=WHITE)
    d.text((102,236),addr,font=F(31),fill=INK)
    star(d,66+tw+52,140,15); sparkle(d,66+tw+112,196,8)
    L,bx=checklist(L,56,300,head,rows,F(27))
    L,cb=cloud(L,838,150,bubble,F(30)); d=ImageDraw.Draw(L); heart(d,cb[2]+6,cb[3]+8,11,col=CORAL,w=3); star(d,cb[0]-30,cb[1]+4,11,ticks=False)
    lx,ly=lab_xy; d.text((lx,ly),lab,font=F(28),fill=INK); lw=d.textlength(lab,font=F(28)); wavy(d,lx,lx+lw,ly+44,w=3,a=3,f=0.8)
    arrow(d,(lx+lw*0.6,ly+60),arr_to,bend=18)
    loop(d,700,300,0.8)
    for (et,(ex,ey),eto) in extras:
        d.text((ex,ey),et,font=F(28),fill=INK); ew=d.textlength(et,font=F(28)); wavy(d,ex,ex+ew,ey+44,w=3,a=3,f=0.8)
        if eto: arrow(d,(ex+ew*0.5,ey+60),eto,bend=14)
        else: star(d,ex-26,ey+18,10,ticks=False)
    im=Image.alpha_composite(im,glow(L,3,col=(255,250,242)))
    if tip:
        M=Image.new('RGBA',(W,H),(0,0,0,0)); md=ImageDraw.Draw(M); f=F(28); w=md.textlength(tip,font=f); x0=(W-w)/2
        md.rounded_rectangle([x0-30,1226,x0+w+30,1290],radius=32,fill=(255,255,255,225)); md.text((x0,1238),tip,font=f,fill=INK); im=Image.alpha_composite(im,M)
    if names: table_text(im,names,y=names_y,**({'col':names_col[0],'sh':names_col[1]} if names_col else {}))
    credit(im,tool,srcs).convert('RGB').save(out,quality=93)
def cover(src,out,region,title,sub,tool,tagcol,items,place=None,place_size=92,place_sw=1,place_col=(196,112,104,255)):
    im=base(src); L=Image.new('RGBA',(W,H),(0,0,0,0))
    f=F(28); d=ImageDraw.Draw(L); rw=d.textlength(region,font=f)+36
    L,x=pill(L,(W-rw)/2,66,region,f,tagcol); d=ImageDraw.Draw(L)
    ft=F(104); tw=d.textlength(title,font=ft); d.text(((W-tw)/2,112),title,font=ft,fill=INK,stroke_width=2,stroke_fill=INK); wavy(d,(W-tw)/2,(W+tw)/2,254,w=5,a=5,f=0.6)
    if sub:
        fs=F(31); sw=d.textlength(sub,font=fs); d.text(((W-sw)/2,278),sub,font=fs,fill=INK)
    star(d,(W-tw)/2-56,140,19); star(d,(W+tw)/2+40,206,12,ticks=False); heart(d,(W+tw)/2+52,134,14,col=CORAL,w=4); sparkle(d,(W-tw)/2-30,236,10)
    # numbered list, wrapped and centred
    fi=F(30); fn=F(22); rows=[[]]; wid=[0]; gap=34
    for k,n in enumerate(items):
        w=40+d.textlength(n,font=fi)
        if wid[-1]+w+(gap if rows[-1] else 0)>W-150: rows.append([]); wid.append(0)
        wid[-1]+=w+(gap if rows[-1] else 0); rows[-1].append((k+1,n,w))
    M=Image.new('RGBA',(W,H),(0,0,0,0)); md=ImageDraw.Draw(M); y=346 if sub else 300
    for r,row in enumerate(rows):
        x=(W-wid[r])/2; md.rounded_rectangle([x-26,y-8,x+wid[r]+26,y+46],radius=27,fill=(255,251,244,205))
        for num,n,w in row:
            md.ellipse([x,y+3,x+32,y+35],fill=CORAL); nw=md.textlength(str(num),font=fn); md.text((x+16-nw/2,y+5),str(num),font=fn,fill=WHITE)
            md.text((x+40,y),n,font=fi,fill=INK); x+=w+gap
        y+=62
    L=Image.alpha_composite(L,M)
    if place:
        # big bold place name near the middle of the cover (2026-12-30, 지영 요청)
        # put it where the picture behind is calmest; where it still overlaps the picture, lay a light white veil under it
        from PIL import ImageStat, ImageFilter
        fp=F(place_size); pd=ImageDraw.Draw(L); pw=pd.textlength(place,font=fp)
        while pw>W-220 and fp.size>60: fp=F(fp.size-4); pw=pd.textlength(place,font=fp)
        bh=int(fp.size*1.34); px=(W-pw)/2+26; x0=int(px-104); x1=int(px+pw+50)
        g=im.convert('L'); ed=g.filter(ImageFilter.FIND_EDGES); best=None; top=int(y+26); bot=int(H*0.58)
        for cy0 in range(top,max(top+1,bot-bh),8):
            box=(x0,cy0,x1,cy0+bh); busy=ImageStat.Stat(ed.crop(box)).mean[0]+ImageStat.Stat(g.crop(box)).stddev[0]*0.5
            score=busy+abs((cy0+bh/2)-H*0.42)*0.012   # prefer calm areas, then the middle
            if best is None or score<best[0]: best=(score,cy0,busy)
        py=best[1]+6; busy=best[2]; alpha=int(max(0,min(135,(busy-4)*7)))   # plain sky: no veil, busy picture: light veil
        if alpha>8:
            P=Image.new('RGBA',(W,H),(0,0,0,0)); qd=ImageDraw.Draw(P)
            qd.rounded_rectangle([x0,py-8,x1,py-8+bh],radius=int(bh/2),fill=(255,255,255,alpha))
            L=Image.alpha_composite(L,P.filter(ImageFilter.GaussianBlur(3))); pd=ImageDraw.Draw(L)
        cx=px-46; cy=py+fp.size*0.60
        pd.ellipse([cx-21,cy-30,cx+21,cy+12],fill=CORAL); pd.polygon([(cx-17,cy+2),(cx+17,cy+2),(cx,cy+34)],fill=CORAL); pd.ellipse([cx-8,cy-17,cx+8,cy-1],fill=WHITE)
        pd.text((px,py),place,font=fp,fill=place_col,stroke_width=place_sw,stroke_fill=place_col)
        cover.last=(py,alpha,round(busy,1))
    im=Image.alpha_composite(im,glow(L,4,col=(255,250,242)))
    t='옆으로 넘겨 보세요'; fn2=F(34); d=ImageDraw.Draw(im); w=d.textlength(t,font=fn2); x0=W-w-150; y0=1220
    M=Image.new('RGBA',(W,H),(0,0,0,0)); md=ImageDraw.Draw(M); md.rounded_rectangle([x0-28,y0-12,x0+w+86,y0+58],radius=35,fill=(255,255,255,225)); md.text((x0,y0),t,font=fn2,fill=INK)
    arrow(md,(x0+w+14,y0+24),(x0+w+62,y0+24),bend=0,col=CORAL,w=4); im=Image.alpha_composite(im,M)
    credit(im,tool,'').convert('RGB').save(out,quality=93)
if __name__=='__main__':
    R='양평 두물머리 근처'
    cover('hanok.png','1_표지_추천 맛집.jpg',R,'추천 맛집','','ChatGPT',(232,138,120,240),['양수리 한옥집','두물머리 연핫도그','양수리 송어횟집','강변집','(다섯째 곳 확인 중)'])
    card('hanok2.png','2_맛집_양수리한옥집.jpg',['한옥 식당','해물찜','아귀찜'],'양수리 한옥집','양서면 양수로138번길 41','알아두기',
         ['넓은 주차장','11:00~20:30, 월요일 쉼','화장실 있음, 포장 가능','들깨칼국수가 함께 나와요'],'남은 양념엔 볶음밥!','들깨칼국수',(800,862),(905,985),
         ['해물찜','아귀찜','들깨칼국수'],'ChatGPT','카카오맵, 한국관광공사 (2026.12)',names_y=1270)
    cover('susu.png','3_표지_추천 카페.jpg',R,'추천 카페','','ChatGPT',(126,160,120,235),['소풍','수수카페','카페 리노','그림정원','강이다'])
    card('sopung6.png','4_카페_소풍.jpg',['정원 카페','불멍','수국'],'카페 소풍','양서면 골용진길 21','알아두기',
         ['무료 주차장 (가게 앞 자갈 마당)','반려견 동반, 아이 놀이방','꽃 정원 산책','입장료 있어요 (가기 전 확인)'],'저녁엔 불멍!','여름엔 수국이 가득가득',(700,430),(1016,585),
         ['자두에이드','솔티크림슈페너','케이크'],'ChatGPT','카카오맵, 네이버지도, 한국관광공사 (2026.12)')
    cover('land2.png','5_표지_가볼 만한 곳.jpg',R,'가볼 만한 곳','','ChatGPT',(190,150,200,240),['두물머리','세미원','물의정원','양수리 전통시장','(다섯째 곳 확인 중)'])
    card('spot.png','6_가볼만한곳_두물머리.jpg',['강 풍경','산책','일출 명소'],'두물머리','양서면 두물머리길 145','알아두기',
         ['입장 무료, 언제나 열려 있어요','무료 주차장 (교각 아래 공영)','가까운 주차장은 유료 (사설)','공중화장실 있음'],'물안개 피는 아침!',
         '황포돛배',(830,770),(960,900),None,'ChatGPT','한국관광공사 외 (2026.12)',tip='근처 연핫도그가 유명해요',
         extras=[('400년 된 느티나무',(610,560),(520,668)),('액자 포토존에서 한 컷',(700,430),None)])
    outs=['1_표지_추천 맛집.jpg','2_맛집_양수리한옥집.jpg','3_표지_추천 카페.jpg','4_카페_소풍.jpg','5_표지_가볼 만한 곳.jpg','6_가볼만한곳_두물머리.jpg']
    p=Image.new('RGB',(3*540,2*675)); [p.paste(Image.open(n).resize((540,675)),((k%3)*540,(k//3)*675)) for k,n in enumerate(outs)]; p.save('prev10.jpg',quality=88)
