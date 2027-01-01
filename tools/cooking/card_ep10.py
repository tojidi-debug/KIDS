import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F
from stampimg import mark
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
B=ImageEnhance.Color(Image.open('ep10/food2.png').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))).enhance(1.08).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
f=F(96);T='해물라면';d.text((78,120),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,248,w=5,a=5,f=.6)
px=80+tw+34
for t,c in (('1인분', (126, 160, 120, 235)), ('10분', (112, 156, 190, 235)), ('귤은 후식', (232, 138, 120, 240))):L,px=K.pill(L,px,170,t,F(28),c);px+=12
d=ImageDraw.Draw(L);g=F(37)
A=[('라면', '1봉지'), ('홍합', '12개'), ('큰 새우', '5마리')];C=[('대파', '1/2대'), ('식용유 2큰술, 고춧가루', '1/2큰술'), ('물', '550ml')]
for col,x0,x1 in((A,84,440),(C,500,996)):
  for i,(n,q) in enumerate(col):
    yy=296+i*56;d.text((x0,yy),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),yy),q,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,480,xx+11,480),fill=(98,76,64,120),width=2)
for i,t in enumerate(['홍합은 수염을 떼고 문질러 씻어요', '기름에 대파를 볶아 파기름을 내요', '고춧가루와 라면 스프를 넣고 볶아요', '홍합과 새우를 넣고 함께 볶아요', '찬물을 붓고 끓으면 면과 건더기를 넣어요', '봉지 시간보다 1분 짧게 끓여요']):
  yy=514+i*62;d.ellipse((84,yy,128,yy+44),fill=K.CORAL);n=F(27);w=d.textlength(str(i+1),font=n);d.text((106-w/2,yy+5),str(i+1),font=n,fill=K.WHITE);d.text((148,yy),t,font=F(38),fill=K.INK)
d.text((84,888),'깨진 홍합, 끓여도 입을 벌리지 않는 홍합은 드시지 마세요.',font=F(30),fill=(190,84,74,255))
O=Image.alpha_composite(B,L);m=mark(1.0);O.alpha_composite(m,(W-m.width-30,H-m.height-22));d=ImageDraw.Draw(O)
d.text((40,1892),'참고 레시피: 만개의레시피 7038341   AI 이미지 · Gemini',font=F(17),fill=(80,52,34),anchor='lm',stroke_width=3,stroke_fill=(235,214,190))
O.convert('RGB').save('해물라면 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('/tmp/cs/r10.jpg')
