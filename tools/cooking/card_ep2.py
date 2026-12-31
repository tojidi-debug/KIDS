import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F,heart
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
P=glob.glob('/tmp/claude-tool-results/16a7aaff*/')[0]
B=Image.new('RGB',(756,1344));B.paste(Image.open(glob.glob(P+'*7b993a02.png')[0]).convert('RGB'),(0,0));B.paste(Image.open(glob.glob(P+'*dcf3dc17.png')[0]).convert('RGB'),(0,672))
B.save('ep2/recipe_bg.png');B=B.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2));B=ImageEnhance.Color(B).enhance(1.12).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));x=78
for t,c in (('1인분',(126,160,120,235)),('바지락',(232,138,120,240)),('겨울 바다',(122,164,190,240))):L,x=K.pill(L,x,70,t,F(28),c);x+=12
d=ImageDraw.Draw(L);f=F(100);T='바지락 수제비';d.text((78,122),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,258,w=5,a=5,f=.6);K.star(d,80+tw+48,172,17)
g=F(33)
A=[('밀가루','1.5컵'),('찬물 (반죽)','1/2컵'),('바지락','150g'),('양파','1/4개'),('당근','약간'),('대파','1/4대')];C=[('물 (육수)','5컵'),('다시멸치','1줌'),('마른다시마','1쪽'),('통마늘','5알'),('국간장','1숟갈'),('소금','약간')]
for col,x0,x1 in((A,84,500),(C,580,996)):
  for i,(a,v) in enumerate(col):
    y=302+i*49;d.text((x0,y),a,font=g,fill=K.INK);d.text((x1-d.textlength(v,font=g),y),v,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,610,xx+11,610),fill=(98,76,64,110),width=2)
for i,t in enumerate(['바지락은 소금물에 반나절 해감해요','밀가루에 찬물을 조금씩 넣어 반죽해 냉장 숙성','육수를 끓여 건더기를 건져요','바지락이 입을 벌리면 건지고 육수를 걸러요','양파, 당근을 넣고 반죽을 얇게 떼어 넣어요','반죽이 익으면 바지락, 대파를 넣고 간해 한소끔']):
  y=630+i*57;d.ellipse((84,y,122,y+38),fill=K.CORAL);n=F(24);w=d.textlength(str(i+1),font=n);d.text((103-w/2,y+3),str(i+1),font=n,fill=K.WHITE);d.text((142,y-1),t,font=F(34),fill=K.INK)
O=Image.alpha_composite(B,L);d=ImageDraw.Draw(O);d.text((W/2,1890),'참고 레시피: 만개의레시피 별미 바지락수제비 (1인분)   AI 이미지 · Gemini',font=F(15),fill=(90,60,40,190),anchor='mm')
O.convert('RGB').save('수제비 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('clips/r2.jpg')
