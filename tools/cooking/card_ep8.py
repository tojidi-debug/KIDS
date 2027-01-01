import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F
from stampimg import mark
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
P=glob.glob('/tmp/claude-tool-results/16a7aaff*/')
if P and glob.glob(P[0]+'*32a0d1ed.png'):
  i=Image.new('RGB',(756,1344))
  for s,y in(('c22668b3',0),('32a0d1ed',672)):i.paste(Image.open(glob.glob(P[0]+'*'+s+'.png')[0]).convert('RGB'),(0,y))
  i.save('ep8/food.png')
B=ImageEnhance.Color(Image.open('ep8/food.png').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))).enhance(1.08).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
f=F(96);T='빙어튀김';d.text((78,120),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,248,w=5,a=5,f=.6)
px=80+tw+34
for t,c in (('4인분',(126,160,120,235)),('얼음낚시',(112,156,190,235)),('겨울 별미',(232,138,120,240))):L,px=K.pill(L,px,170,t,F(28),c);px+=12
d=ImageDraw.Draw(L);g=F(37)
A=[('빙어','20마리'),('청주(소주)','3큰술'),('감자전분','2큰술')];C=[('튀김가루','1/2컵'),('찬물','1/2컵'),('식용유','2컵')]
for col,x0,x1 in((A,84,500),(C,580,996)):
  for i,(n,q) in enumerate(col):
    yy=296+i*56;d.text((x0,yy),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),yy),q,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,480,xx+11,480),fill=(98,76,64,120),width=2)
for i,t in enumerate(['빙어를 씻어 청주 푼 물에 20분쯤 담가요','키친타월로 물기를 꼼꼼히 닦아요','봉지에 전분과 빙어를 넣고 살살 흔들어요','튀김가루와 찬물을 가볍게 섞어 옷을 입혀요','170도 기름에 나누어 넣고 노릇하게 튀겨요']):
  yy=514+i*72;d.ellipse((84,yy,128,yy+44),fill=K.CORAL);n=F(27);w=d.textlength(str(i+1),font=n);d.text((106-w/2,yy+5),str(i+1),font=n,fill=K.WHITE);d.text((148,yy),t,font=F(38),fill=K.INK)
d.text((84,884),'민물고기는 속까지 완전히 익혀 드세요. 기름이 튈 수 있으니 조심!',font=F(30),fill=(190,84,74,255))
O=Image.alpha_composite(B,L);m=mark(1.0);O.alpha_composite(m,(W-m.width-30,H-m.height-22));d=ImageDraw.Draw(O)
d.text((40,1892),'참고 레시피: 만개의레시피 7043880, 6864468   AI 이미지 · Gemini',font=F(17),fill=(80,52,34),anchor='lm',stroke_width=3,stroke_fill=(235,214,190))
O.convert('RGB').save('빙어튀김 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('/tmp/cs/r8.jpg')
