import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1350
import os as _os
GD=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'GowunDodum-Regular.ttf'); N='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
INK=(74,56,44,255); PINK=(232,120,130,255); CREAM=(255,252,244,225)
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'mk.py')).read().split('def note')[0].split('INK=(74,56,44,255)')[1])
def F(s): return ImageFont.truetype(GD,s)
def star(d,x,y,r,col=PINK,w=3):
    pts=[(x+(r if i%2==0 else r*0.45)*math.sin(math.pi*i/5),y-(r if i%2==0 else r*0.45)*math.cos(math.pi*i/5)) for i in range(11)]
    d.line(pts,fill=col,width=w,joint='curve')
def ring(d,box,col=PINK,w=3):
    x0,y0,x1,y1=box; cx,cy=(x0+x1)/2,(y0+y1)/2; a,b=(x1-x0)/2,(y1-y0)/2
    pts=[(cx+a*(1+0.03*math.sin(3*t))*math.cos(t+0.15),cy+b*(1+0.05*math.cos(2*t))*math.sin(t+0.15)) for t in [i*2*math.pi*1.06/60 for i in range(61)]]
    d.line(pts,fill=col,width=w,joint='curve')
def bubble(L,box,tail,text,font,sw=0):
    M=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(M); x0,y0,x1,y1=box
    d.rounded_rectangle(box,radius=(y1-y0)//2,fill=CREAM,outline=INK,width=3)
    tx,ty=tail; bx=min(max(tx,x0+50),x1-50); d.polygon([(bx-16,y1-2),(bx+16,y1-2),(tx,ty)],fill=CREAM); d.line([(bx-16,y1),(tx,ty),(bx+16,y1)],fill=INK,width=3)
    w=d.textlength(text,font=font); d.text(((x0+x1-w)/2,(y0+y1)/2-font.size*0.62),text,font=font,fill=INK,stroke_width=sw,stroke_fill=INK)
    return Image.alpha_composite(L,M)
def tag(L,x,y,text,font):
    M=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(M); w=d.textlength(text,font=font)
    d.rounded_rectangle([x,y,x+w+36,y+font.size+22],radius=(font.size+22)//2,fill=CREAM,outline=INK,width=2); d.text((x+18,y+8),text,font=font,fill=INK)
    return Image.alpha_composite(L,M)
def dashbox(L,x0,y0,rows,font,lh):
    d=ImageDraw.Draw(L); x1=x0+52+max(d.textlength(t,font=font) for t in rows); y1=y0+22+len(rows)*lh+8
    M=Image.new('RGBA',(W,H),(0,0,0,0)); md=ImageDraw.Draw(M); md.rounded_rectangle([x0,y0,x1,y1],radius=24,fill=CREAM); L=Image.alpha_composite(L,M); d=ImageDraw.Draw(L)
    for i in range(0,int(x1-x0),24): d.line([(x0+i,y0),(min(x0+i+12,x1),y0)],fill=INK,width=3); d.line([(x0+i,y1),(min(x0+i+12,x1),y1)],fill=INK,width=3)
    for i in range(0,int(y1-y0),24): d.line([(x0,y0+i),(x0,min(y0+i+12,y1))],fill=INK,width=3); d.line([(x1,y0+i),(x1,min(y0+i+12,y1))],fill=INK,width=3)
    for k,t in enumerate(rows): d.text((x0+26,y0+18+k*lh),t,font=font,fill=INK)
    return L,(x0,y0,x1,y1)
def credit(im,src):
    O=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(O); f=ImageFont.truetype(N,13)
    t='AI 이미지 (ChatGPT) · 실제와 다를 수 있어요 · 정보: '+src
    w=d.textlength(t,font=f); d.text(((W-w)/2+1,H-27),t,font=f,fill=(255,255,255,150)); d.text(((W-w)/2,H-28),t,font=f,fill=(60,52,48,190))
    return Image.alpha_composite(im,O)
if __name__=='__main__':
    im=base('sopung2.png'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((66,58),'카페 소풍',font=F(74),fill=INK,stroke_width=1,stroke_fill=INK); tw=d.textlength('카페 소풍',font=F(74)); squig(d,66,66+tw,160,w=4)
    d.text((70,178),'양서면 골용진길 21',font=F(32),fill=INK); heart(d,70+d.textlength('양서면 골용진길 21',font=F(32))+34,198,13,col=PINK,w=3)
    star(d,66+tw+46,84,16); star(d,66+tw+84,128,9)
    L,bx=dashbox(L,56,246,['입장료 9,000원, 음료 1잔 포함','주차 무료, 꽃 정원과 잔디밭','반려견 동반, 아이 놀이방','팁) 영업일은 가기 전 확인'],F(27),43)
    L=bubble(L,(640,70,1020,150),(905,196),'자두에이드가 인기!',F(32),sw=1)
    d=ImageDraw.Draw(L); t='직접 담근 과일청 음료'; w=d.textlength(t,font=F(27)); d.text((1020-w,214),t,font=F(27),fill=INK); ring(d,(1020-w-18,206,1020+16,256))
    L=tag(L,520,470,'트리하우스 전망대',F(25)); L=tag(L,800,1010,'주차 무료',F(25))
    im=Image.alpha_composite(im,glow(L,3)); credit(im,'카카오맵, Google 지도, 한국관광공사 (2026.12)').convert('RGB').save('시안E_소풍_파스텔 미니어처풍.jpg',quality=93)
