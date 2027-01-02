import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F
from stampimg import mark
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
B=ImageEnhance.Color(Image.open('ep12/food.png').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))).enhance(1.08).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
f=F(96);T='김치전과 뭇국';d.text((78,120),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,248,w=5,a=5,f=.6)
px=80+tw+34
for t,c in (('뭇국 4인분', (126, 160, 120, 235)), ('김치전 2인분', (112, 156, 190, 235))):L,px=K.pill(L,px,170,t,F(28),c);px+=12
d=ImageDraw.Draw(L);g=F(37)
A=[('뭇국 · 소고기','1컵'),('무','2컵'),('물','5컵'),('대파','1대'),('국간장','2큰술')];C=[('김치전 · 신김치','1줌'),('부침가루','5큰술'),('물','1/2종이컵'),('설탕','1작은술'),('고춧가루','1큰술')]
for col,x0,x1 in((A,84,500),(C,580,996)):
  for i,(n,q) in enumerate(col):
    yy=296+i*52;d.text((x0,yy),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),yy),q,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,572,xx+11,572),fill=(98,76,64,120),width=2)
for i,t in enumerate(['소고기는 찬물에 10분 담가 핏물을 빼요','참기름 1큰술에 고기, 무 차례로 볶아요','물을 붓고 거품을 걷으며 간해요','중불에서 20분, 대파와 후추를 넣어요','김치에 설탕, 부침가루, 물을 섞어요','작게 떠서 앞뒤로 노릇하게 부쳐요']):
  yy=600+i*66;d.ellipse((84,yy,128,yy+44),fill=K.CORAL);n=F(27);w=d.textlength(str(i+1),font=n);d.text((106-w/2,yy+5),str(i+1),font=n,fill=K.WHITE);d.text((148,yy),t,font=F(38),fill=K.INK)
d.text((84,1004),'뭇국 양념: 다진 마늘, 설탕 1/2큰술씩, 소금 1작은술을 더해요.',font=F(30),fill=(190,84,74,255))
O=Image.alpha_composite(B,L);m=mark(1.0);O.alpha_composite(m,(W-m.width-30,H-m.height-22));d=ImageDraw.Draw(O)
d.text((40,1892),'참고 레시피: 만개의레시피 6897772, 6856248   AI 이미지 · Gemini',font=F(17),fill=(80,52,34),anchor='lm',stroke_width=3,stroke_fill=(235,214,190))
O.convert('RGB').save('김치전과 뭇국 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('/tmp/cs/r12.jpg')
