import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F
from stampimg import mark
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
B=ImageEnhance.Color(Image.open('ep9/food.png').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))).enhance(1.08).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
f=F(88);T='새알심 단팥죽';d.text((78,120),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,248,w=5,a=5,f=.6)
px=80+tw+34
for t,c in (('6인분',(126,160,120,235)),('눈 오는 날',(112,156,190,235))):L,px=K.pill(L,px,170,t,F(28),c);px+=12
d=ImageDraw.Draw(L);g=F(37)
A=[('통팥','800g'),('물','3L 이상'),('소금, 설탕','입맛대로')];C=[('찹쌀가루','200ml'),('소금','1/4작은술'),('끓는 물','70ml')]
d.text((84,284),'팥죽 6인분',font=F(27),fill=(112,120,150,255));d.text((580,284),'새알심 (1인분 기준)',font=F(27),fill=(112,120,150,255))
for col,x0,x1 in((A,84,500),(C,580,996)):
  for i,(n,q) in enumerate(col):
    yy=328+i*52;d.text((x0,yy),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),yy),q,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,494,xx+11,494),fill=(98,76,64,120),width=2)
for i,t in enumerate(['팥을 씻어 반나절 이상 불려요','5~10분 데친 뒤 물에 헹궈요','압력솥에 물 2L와 함께 1시간쯤 익혀요','같은 양의 물을 넣고 곱게 갈아요','찹쌀 반죽을 100원 동전만 하게 빚어요','끓는 물에 삶아 떠오르면 건져요','팥을 끓여 새알심을 넣고 간해요']):
  yy=520+i*59;d.ellipse((84,yy,126,yy+42),fill=K.CORAL);n=F(27);w=d.textlength(str(i+1),font=n);d.text((105-w/2,yy+4),str(i+1),font=n,fill=K.WHITE);d.text((148,yy),t,font=F(36),fill=K.INK)
d.text((84,940),'새알심은 작게 빚어 천천히 꼭꼭 씹어 드세요. 끓는 물 반죽은 젓가락으로 먼저!',font=F(27),fill=(190,84,74,255))
O=Image.alpha_composite(B,L);m=mark(1.0);O.alpha_composite(m,(W-m.width-30,H-m.height-22));d=ImageDraw.Draw(O)
d.text((40,1892),'참고 레시피: 만개의레시피 7013488   AI 이미지 · Gemini',font=F(17),fill=(80,52,34),anchor='lm',stroke_width=3,stroke_fill=(235,214,190))
O.convert('RGB').save('단팥죽 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('/tmp/cs/r9.jpg')
