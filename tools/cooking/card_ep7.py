import sys;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F
from stampimg import mark
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
B=Image.open('ep7/food.png').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2));B=ImageEnhance.Color(B).enhance(1.08).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
hf=ImageFont.truetype('fonts/DancingScript%5Bwght%5D.ttf',72);hf.set_variation_by_axes([700]);T='Happy New Year, 2027!';w=d.textlength(T,font=hf)
d.text((W/2,140),T,font=hf,fill=(214,104,92,255),anchor='mm');K.star(d,W/2-w/2-46,134,15);K.star(d,W/2+w/2+46,134,15)
f=F(88);T='화덕 가래떡구이';d.text((78,200),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,318,w=5,a=5,f=.6)
px=80+tw+30
for t,c in (('군고구마',(126,160,120,235)),('겨울 간식',(232,138,120,240))):L,px=K.pill(L,px,240,t,F(28),c);px+=10
d=ImageDraw.Draw(L)
for i,t in enumerate(['굳은 가래떡은 끓는 물에 잠깐 데쳐 말랑하게 해요','약한 불에서 굴려 가며 겉이 노릇해질 때까지 구워요','조청을 살짝 찍어 따뜻할 때 먹어요','고구마는 은박지에 싸서, 불꽃이 잦아든 숯 옆에 묻어요','가끔 굴려 주고, 꼬치가 쑥 들어가면 다 익은 거예요']):
  yy=360+i*72;d.ellipse((84,yy,128,yy+44),fill=K.CORAL);n=F(27);w=d.textlength(str(i+1),font=n);d.text((106-w/2,yy+5),str(i+1),font=n,fill=K.WHITE);d.text((148,yy),t,font=F(38),fill=K.INK)
d.text((84,724),'떡은 작게 잘라, 식혀서 천천히 드세요.',font=F(30),fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,786,xx+11,786),fill=(98,76,64,120),width=2)
for i,t in enumerate(['2027년, 모두에게 행운이 가득하길','올해도 건강하고 행복하세요','바라는 일이 하나씩 이루어지길']):d.text((540,834+i*62),t,font=F(44),fill=(176,92,60,255),anchor='mm')
O=Image.alpha_composite(B,L);m=mark(1.0);O.alpha_composite(m,(W-m.width-30,H-m.height-22));d=ImageDraw.Draw(O)
d.text((40,1892),'참고 레시피: 만개의레시피 6481461   AI 이미지 · Gemini',font=F(17),fill=(80,52,34),anchor='lm',stroke_width=3,stroke_fill=(235,214,190))
O.convert('RGB').save('가래떡 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('/tmp/cs/r7.jpg')
