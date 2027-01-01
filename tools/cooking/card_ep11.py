import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F
from stampimg import mark
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
B=ImageEnhance.Color(Image.open('ep11/food.png').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))).enhance(1.08).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
f=F(96);T='굴국밥과 굴전';d.text((78,120),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,248,w=5,a=5,f=.6)
px=80+tw+34
for t,c in (('국밥 1인분', (126, 160, 120, 235)), ('굴전 2인분', (112, 156, 190, 235))):L,px=K.pill(L,px,170,t,F(28),c);px+=12
d=ImageDraw.Draw(L);g=F(37)
A=[('국밥 · 굴', '100g'), ('육수', '500ml'), ('미역', '1/4큰술'), ('두부 4조각, 달걀', '1개'), ('대파 1큰술, 부추', '한 줌')];C=[('굴전 · 굴', '150g'), ('달걀', '2개'), ('부침가루', '5큰술'), ('다진 대파', '1큰술'), ('다진 당근', '2큰술')]
for col,x0,x1 in((A,84,500),(C,580,996)):
  for i,(n,q) in enumerate(col):
    yy=296+i*52;d.text((x0,yy),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),yy),q,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,572,xx+11,572),fill=(98,76,64,120),width=2)
for i,t in enumerate(['굴은 소금물에 살살 씻어 물기를 빼요', '뚝배기에 대파, 두부, 미역, 육수를 끓여요', '끓으면 굴, 다시 끓으면 달걀을 넣어요', '부추와 참기름을 넣고 밥을 말아요', '굴에 부침가루를 묻히고 달걀물을 입혀요', '약불에서 앞뒤로 속까지 노릇하게 부쳐요']):
  yy=600+i*66;d.ellipse((84,yy,128,yy+44),fill=K.CORAL);n=F(27);w=d.textlength(str(i+1),font=n);d.text((106-w/2,yy+5),str(i+1),font=n,fill=K.WHITE);d.text((148,yy),t,font=F(38),fill=K.INK)
d.text((84,1004),'굴은 속까지 완전히 익혀 드세요. 국물 간은 국간장과 소금으로.',font=F(30),fill=(190,84,74,255))
O=Image.alpha_composite(B,L);m=mark(1.0);O.alpha_composite(m,(W-m.width-30,H-m.height-22));d=ImageDraw.Draw(O)
d.text((40,1892),'참고 레시피: 만개의레시피 6840569, 7015082   AI 이미지 · Gemini',font=F(17),fill=(80,52,34),anchor='lm',stroke_width=3,stroke_fill=(235,214,190))
O.convert('RGB').save('굴국밥과 굴전 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('/tmp/cs/r11.jpg')
