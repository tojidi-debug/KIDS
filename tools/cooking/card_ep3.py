import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F,heart
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
P=glob.glob('/tmp/claude-tool-results/16a7aaff*/')[0]
B=Image.new('RGB',(756,1344));B.paste(Image.open(glob.glob(P+'*d36409ac.png')[0]).convert('RGB'),(0,0));B.paste(Image.open(glob.glob(P+'*cded9d79.png')[0]).convert('RGB'),(0,672))
B.save('ep3/recipe_bg.png');B=B.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2));B=ImageEnhance.Color(B).enhance(1.12).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));x=78
for t,c in (('원하는 만큼',(126,160,120,235)),('겨울 간식',(232,138,120,240)),('눈 오는 날',(122,144,196,240))):L,x=K.pill(L,x,70,t,F(28),c);x+=12
d=ImageDraw.Draw(L);f=F(100);T='눈집 옆 군고구마';d.text((78,122),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,258,w=5,a=5,f=.6);K.star(d,80+tw+48,172,17)
g=F(36)
for i,(a,v) in enumerate([('고구마','원하는 만큼'),('굽는 도구','에어프라이어'),('먼저','80도 60분'),('이어서','200도 15~20분')]):
  y=312+i*62;d.text((84,y),a,font=g,fill=K.INK);d.text((996-d.textlength(v,font=g),y),v,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,580,xx+11,580),fill=(98,76,64,110),width=2)
for i,t in enumerate(['고구마를 깨끗이 씻어 물기를 닦아요','겹치지 않게 넣고 80도에서 60분 구워요','200도로 올려 15~20분 더 구워요','이때 5분마다 열어 골고루 뒤집어요','속까지 말랑하면 동치미와 함께 먹어요']):
  y=612+i*66;d.ellipse((84,y,126,y+42),fill=K.CORAL);n=F(26);w=d.textlength(str(i+1),font=n);d.text((105-w/2,y+4),str(i+1),font=n,fill=K.WHITE);d.text((148,y),t,font=F(37),fill=K.INK)
O=Image.alpha_composite(B,L);d=ImageDraw.Draw(O);d.text((W/2,1890),'참고 레시피: 만개의레시피 에어프라이어 군고구마 (6925011)   AI 이미지 · Gemini',font=F(15),fill=(90,60,40,190),anchor='mm')
O.convert('RGB').save('군고구마 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('clips/r3.jpg')
