import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1350
import os as _os
G=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'Gaegu-Bold.ttf'); N='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'; NB='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
INK=(74,56,44,255)
def base(p):
    im=Image.open(p).convert('RGB'); s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; return im.crop((x,y,x+W,y+H)).convert('RGBA')
def glow(layer,r=6,col=(255,252,244)):
    a=layer.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,v*3))
    g=Image.new('RGBA',layer.size,col+(0,)); g.putalpha(a); return Image.alpha_composite(g,layer)
def heart(d,x,y,s,col=INK,w=5):
    pts=[]
    for i in range(60):
        t=2*math.pi*i/59; px=16*math.sin(t)**3; py=-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)); pts.append((x+px*s/16,y+py*s/16))
    d.line(pts,fill=col,width=w,joint='curve')
def spark(d,x,y,s,col=INK,w=4):
    for a,b in [((x,y-s),(x,y+s)),((x-s,y),(x+s,y)),((x-s*.55,y-s*.55),(x+s*.55,y+s*.55)),((x-s*.55,y+s*.55),(x+s*.55,y-s*.55))]: d.line([a,b],fill=col,width=w)
def arrow(d,p0,p1,bend=40,col=INK,w=5):
    pts=[]
    for i in range(21):
        t=i/20; x=p0[0]+(p1[0]-p0[0])*t; y=p0[1]+(p1[1]-p0[1])*t+bend*math.sin(math.pi*t); pts.append((x,y))
    d.line(pts,fill=col,width=w,joint='curve'); a=math.atan2(pts[-1][1]-pts[-3][1],pts[-1][0]-pts[-3][0])
    for da in (2.6,-2.6): d.line([p1,(p1[0]+22*math.cos(a+da),p1[1]+22*math.sin(a+da))],fill=col,width=w)
def squig(d,x0,x1,y,col=INK,w=5):
    d.line([(x0+(x1-x0)*i/40,y+6*math.sin(i*0.9)) for i in range(41)],fill=col,width=w,joint='curve')
def note(im):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(N,22); t='AI 이미지 · Figma로 제작 · 실제와 다를 수 있어요 | 정보: Google 지도 (2026.12)'
    w=d.textlength(t,font=f); d.rounded_rectangle([(W-w)/2-16,H-52,(W+w)/2+16,H-14],radius=18,fill=(255,255,255,170)); d.text(((W-w)/2,H-48),t,font=f,fill=(70,60,55,255)); return im
# 1) cover
im=base('land.png'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
f1=ImageFont.truetype(G,64); f2=ImageFont.truetype(G,132); f3=ImageFont.truetype(G,58)
t='양평 두물머리'; d.text(((W-d.textlength(t,font=f1))/2,120),t,font=f1,fill=INK)
t='맛집 TOP 5'; w=d.textlength(t,font=f2); d.text(((W-w)/2,190),t,font=f2,fill=INK); squig(d,(W-w)/2,(W+w)/2,350)
t='① 강 따라 걷다가 들르기 좋은 곳'; d.text(((W-d.textlength(t,font=f3))/2,390),t,font=f3,fill=INK)
heart(d,930,170,26); spark(d,150,180,22); spark(d,210,300,14)
t='옆으로 넘겨 보세요 →'; f4=ImageFont.truetype(G,50); d.text((W-d.textlength(t,font=f4)-70,1210),t,font=f4,fill=(255,255,255,255))
im=Image.alpha_composite(im,glow(L)); note(im).convert('RGB').save('시안0_표지.jpg',quality=93)
# 2) style A: handwriting doodles
im=base('hot.png'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
fa=ImageFont.truetype(G,96); fb=ImageFont.truetype(G,52); fc=ImageFont.truetype(G,46)
d.text((70,80),'1',font=ImageFont.truetype(G,150),fill=INK); d.text((170,110),'두물머리 연핫도그',font=fa,fill=INK); squig(d,170,880,225)
d.text((80,270),'양서면 두물머리길 103-8',font=fb,fill=INK); heart(d,640,300,18)
d.text((640,520),'순한맛 · 매운맛',font=fb,fill=INK); d.text((690,580),'골라 먹기!',font=fb,fill=INK); arrow(d,(760,650),(650,760),bend=20)
d.text((60,560),'강이랑 산 보면서',font=fc,fill=INK); d.text((110,612),'한 입~',font=fc,fill=INK); spark(d,260,640,16)
# dashed box
x0,y0,x1,y1=600,930,1030,1230; M=Image.new('RGBA',(W,H),(0,0,0,0)); md=ImageDraw.Draw(M); md.rounded_rectangle([x0,y0,x1,y1],radius=30,fill=(255,252,244,205)); L=Image.alpha_composite(M,L); d=ImageDraw.Draw(L)
for i in range(0,430,28): d.line([(x0+i,y0),(min(x0+i+14,x1),y0)],fill=INK,width=4); d.line([(x0+i,y1),(min(x0+i+14,x1),y1)],fill=INK,width=4)
for i in range(0,300,28): d.line([(x0,y0+i),(x0,min(y0+i+14,y1))],fill=INK,width=4); d.line([(x1,y0+i),(x1,min(y0+i+14,y1))],fill=INK,width=4)
fd=ImageFont.truetype(G,44)
for k,t in enumerate(['가격대  1만원 이하','평일 10:00~17:30','주말  9:00~17:30','주말엔 줄이 길어요']): d.text((x0+34,y0+30+k*62),t,font=fd,fill=INK)
im=Image.alpha_composite(im,glow(L,5)); note(im).convert('RGB').save('시안A_손글씨 낙서.jpg',quality=93)
# 3) style B: clean card
im=base('hot.png'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
d.rounded_rectangle([50,60,330,128],radius=34,fill=(255,255,255,235)); d.text((84,74),'두물머리 맛집 01',font=ImageFont.truetype(NB,30),fill=(60,90,80,255))
py=930; d.rounded_rectangle([40,py,W-40,H-70],radius=36,fill=(255,253,248,238))
d.text((84,py+34),'두물머리 연핫도그',font=ImageFont.truetype(NB,60),fill=(45,40,38,255))
d.text((84,py+118),'경기 양평군 양서면 두물머리길 103-8',font=ImageFont.truetype(N,32),fill=(110,100,95,255))
rows=[('대표 메뉴','순한맛 핫도그 · 매운맛 핫도그'),('분위기','강과 산이 보이는 야외 자리'),('가격대','1만원 이하   |   평일 10:00~17:30 · 주말 9:00~17:30')]
for k,(a,b) in enumerate(rows):
    y=py+182+k*50; d.text((84,y),a,font=ImageFont.truetype(NB,30),fill=(60,120,100,255)); d.text((230,y),b,font=ImageFont.truetype(N,30),fill=(55,50,48,255))
im=Image.alpha_composite(im,L); d=ImageDraw.Draw(im); f=ImageFont.truetype(N,22); t='AI 이미지 · Figma로 제작 · 실제와 다를 수 있어요 | 정보: Google 지도 (2026.12)'; w=d.textlength(t,font=f); d.text(((W-w)/2,H-52),t,font=f,fill=(255,255,255,255))
im.convert('RGB').save('시안B_깔끔한 카드.jpg',quality=93)
# preview
ims=[Image.open(n).resize((432,540)) for n in ['시안0_표지.jpg','시안A_손글씨 낙서.jpg','시안B_깔끔한 카드.jpg']]
p=Image.new('RGB',(1296,540)); [p.paste(i,(k*432,0)) for k,i in enumerate(ims)]; p.save('prev.jpg',quality=85)
