import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from mk5 import W,H,GD,N,F,base,glow,heart,squig,star,ring,credit
INK=(98,76,64,255); SOFT=(98,76,64,150); CORAL=(236,134,130,255); CREAM=(255,251,244,205)
def sparkle(d,x,y,r,col=CORAL):
    d.polygon([(x,y-r),(x+r*0.28,y-r*0.28),(x+r,y),(x+r*0.28,y+r*0.28),(x,y+r),(x-r*0.28,y+r*0.28),(x-r,y),(x-r*0.28,y-r*0.28)],fill=col)
def flower(d,x,y,r,col=(255,255,255,255),c=(244,196,96,255)):
    for i in range(5):
        a=2*math.pi*i/5; d.ellipse([x+r*math.cos(a)-r*0.6,y+r*math.sin(a)-r*0.6,x+r*math.cos(a)+r*0.6,y+r*math.sin(a)+r*0.6],fill=col,outline=SOFT)
    d.ellipse([x-r*0.45,y-r*0.45,x+r*0.45,y+r*0.45],fill=c)
def note(L,x0,y0,rows,font,lh):
    d=ImageDraw.Draw(L); x1=x0+74+max(d.textlength(t,font=font) for t in rows); y1=y0+24+len(rows)*lh+6
    M=Image.new('RGBA',(W,H),(0,0,0,0)); md=ImageDraw.Draw(M); md.rounded_rectangle([x0,y0,x1,y1],radius=30,fill=CREAM,outline=(98,76,64,90),width=2)
    for k,t in enumerate(rows):
        heart(md,x0+34,y0+24+k*lh+font.size*0.62,7,col=CORAL,w=3); md.text((x0+56,y0+20+k*lh),t,font=font,fill=INK)
    return Image.alpha_composite(L,M),(x0,y0,x1,y1)
def cloud(L,box,text,font,tail=None):
    M=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(M); x0,y0,x1,y1=box
    d.rounded_rectangle(box,radius=(y1-y0)//2,fill=(255,255,255,225),outline=(98,76,64,110),width=2)
    if tail:
        tx,ty=tail; bx=min(max(tx,x0+46),x1-46); d.polygon([(bx-12,y1-2),(bx+12,y1-2),(tx,ty)],fill=(255,255,255,225)); d.line([(bx-12,y1),(tx,ty),(bx+12,y1)],fill=(98,76,64,110),width=2)
    w=d.textlength(text,font=font); d.text(((x0+x1-w)/2,(y0+y1)/2-font.size*0.62),text,font=font,fill=INK,stroke_width=1,stroke_fill=INK)
    return Image.alpha_composite(L,M)
def label(L,x,y,text,font):
    M=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(M); w=d.textlength(text,font=font)
    d.text((x,y),text,font=font,fill=INK); y2=y+font.size+10
    d.line([(x+(w)*i/30,y2+3*math.sin(i*0.8)) for i in range(31)],fill=CORAL,width=3,joint='curve')
    return Image.alpha_composite(L,M),w
if __name__=='__main__':
    im=base('sopung3.png'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    t='카페 소풍'; d.text((66,60),t,font=F(74),fill=INK,stroke_width=1,stroke_fill=INK); tw=d.textlength(t,font=F(74))
    d.line([(66+tw*i/40,166+4*math.sin(i*0.7)) for i in range(41)],fill=CORAL,width=4,joint='curve')
    d.text((70,184),'양서면 골용진길 21',font=F(31),fill=INK)
    sparkle(d,66+tw+44,82,13); sparkle(d,66+tw+76,120,7)
    L,bx=note(L,56,258,['주차 무료','반려견 동반, 아이 놀이방','꽃 정원 산책, 모닥불','입장료 있어요 (가기 전 확인)'],F(27),44)
    L=cloud(L,(668,84,1016,156),'자두에이드가 인기!',F(30),tail=(930,196))
    d=ImageDraw.Draw(L); flower(d,640,120,11)
    L,w=label(L,690,650,'트리하우스 전망대',F(27)); d=ImageDraw.Draw(L)
    pts=[(690-10-i*3.2,676+ (i*i)*0.16) for i in range(16)]; d.line(pts,fill=CORAL,width=3,joint='curve'); p=pts[-1]; d.line([p,(p[0]+14,p[1]-2)],fill=CORAL,width=3); d.line([p,(p[0]+4,p[1]-14)],fill=CORAL,width=3)
    im=Image.alpha_composite(im,glow(L,3)); credit(im,'카카오맵, Google 지도, 한국관광공사 (2026.12)').convert('RGB').save('시안E_소풍_파스텔 미니어처풍.jpg',quality=93)
