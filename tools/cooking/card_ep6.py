import sys;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F
from stampimg import mark
from PIL import Image,ImageDraw,ImageFilter,ImageFont
W,H=1080,1920;K.W,K.H=W,H
S=Image.open('솥뚜껑 호떡.png').convert('RGB')
# 화덕과 호떡, 백이와 똘이가 보이는 아래쪽을 크게 쓰고 위는 종이색으로 잇는다
k=1080/S.width*1.0;I=S.resize((1080,int(S.height*k)),Image.LANCZOS);I=I.filter(ImageFilter.UnsharpMask(2,50,2))
from PIL import ImageOps
DY=136;B=Image.new('RGB',(W,H));B.paste(ImageOps.flip(I.crop((0,0,1080,DY))).resize((1080,DY)),(0,0));B.paste(I,(0,DY))
V=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(V)
d.rounded_rectangle((36,40,1044,884),40,fill=(255,250,240,238),outline=(214,178,150,255),width=3);B=Image.alpha_composite(B.convert('RGBA'),V)
L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
f=F(74);T='솥뚜껑 호떡';d.text((84,62),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,86,86+tw,160,w=5,a=5,f=.6)
px=84+tw+34
for t,c in (('10개',(126,160,120,235)),('겨울 간식',(232,138,120,240))):L,px=K.pill(L,px,92,t,F(28),c);px+=12
d=ImageDraw.Draw(L);g=F(33)
A=[('중력 밀가루','200g (2컵)'),('찹쌀가루','120g (1컵)'),('이스트','1작은술'),('소금','1작은술'),('미지근한 물','1컵'),('우유','1/3~1/2컵')]
C=[('흑설탕','5큰술'),('다진 땅콩','2큰술'),('해바라기씨','2큰술'),('계피가루','1작은술'),('식용유','넉넉히')]
for h,col,x0,x1 in(('반죽',A,88,520),('소',C,588,992)):
  d.text((x0,182),h,font=F(30),fill=K.CORAL,stroke_width=1,stroke_fill=K.CORAL)
  for i,(n,q) in enumerate(col):
    yy=220+i*43;d.text((x0,yy),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),yy),q,font=g,fill=(190,84,74,255))
for xx in range(88,992,22):d.line((xx,492,xx+11,492),fill=(98,76,64,120),width=2)
for i,t in enumerate(['가루를 체에 치고, 이스트 푼 물과 우유로 질척하게 반죽해요','따뜻한 곳에 덮어 2시간쯤, 두 배로 부풀 때까지 두어요','흑설탕과 땅콩, 해바라기씨, 계피를 섞어 소를 만들어요','손에 기름을 바르고 반죽에 소를 넣어 꼭 여며요','기름 두른 솥뚜껑에 올려 눌러 가며 앞뒤로 노릇하게!']):
  yy=512+i*59;d.ellipse((88,yy,128,yy+40),fill=K.CORAL);n=F(25);w=d.textlength(str(i+1),font=n);d.text((108-w/2,yy+4),str(i+1),font=n,fill=K.WHITE);d.text((146,yy+1),t,font=F(33),fill=K.INK)
d.text((88,820),'안의 설탕이 아주 뜨거워요. 후후 불어 식혀 드세요.',font=F(28),fill=(190,84,74,255))
O=Image.alpha_composite(B,L);m=mark(1.0);O.alpha_composite(m,(W-m.width-30,H-m.height-66));d=ImageDraw.Draw(O)
d.text((40,1892),'참고 레시피: 만개의레시피 369271   AI 이미지 · Gemini',font=F(17),fill=(80,52,34),anchor='lm',stroke_width=3,stroke_fill=(255,250,240))
O.convert('RGB').save('호떡 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('/tmp/cs/r6.jpg')
