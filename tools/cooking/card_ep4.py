import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F,heart
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
P=glob.glob('/tmp/claude-tool-results/16a7aaff*/')[0]
B=Image.new('RGB',(756,1344));B.paste(Image.open(glob.glob(P+'*87df448f.png')[0]).convert('RGB'),(0,0));B.paste(Image.open(glob.glob(P+'*f739242d.png')[0]).convert('RGB'),(0,672))
B.save('ep4/recipe_bg.png');B=B.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2));B=ImageEnhance.Color(B).enhance(1.12).convert('RGBA')
L=Image.new('RGBA',(W,H),(0,0,0,0));x=78
V=Image.new('L',(1,H));[V.putpixel((0,y),int(165*max(0,min(1,(1060-y)/160)))) for y in range(H)];V=V.resize((W,H));B=Image.composite(Image.new('RGBA',(W,H),(253,249,238,255)),B,V)
for t,c in (('3인분',(126,160,120,235)),('시금치',(232,138,120,240)),('비닐하우스',(122,164,190,240))):L,x=K.pill(L,x,70,t,F(28),c);x+=12
d=ImageDraw.Draw(L);f=F(100);T='시금치 된장국';d.text((78,122),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,258,w=5,a=5,f=.6);K.star(d,80+tw+48,172,17)
g=F(35)
A=[('시금치','1단'),('대파','1/4대'),('청양고추','1/2개'),('멸치 다시마 육수','7컵')];C=[('된장','2큰술'),('고추장','0.5큰술'),('고춧가루','0.5큰술'),('다진 마늘','0.5큰술')]
for col,x0,x1 in((A,84,500),(C,580,996)):
  for i,(a,v) in enumerate(col):
    y=308+i*60;d.text((x0,y),a,font=g,fill=K.INK);d.text((x1-d.textlength(v,font=g),y),v,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,566,xx+11,566),fill=(98,76,64,110),width=2)
for i,t in enumerate(['시금치를 다듬어 씻고 물기를 빼요','육수에 된장을 풀어요 (된장 짠맛에 맞춰 조절)','국물이 팔팔 끓으면 시금치를 모두 넣어요','다진 마늘, 고춧가루, 고추장을 넣어요','대파, 청양고추를 넣고 한소끔 끓여요']):
  y=598+i*68;d.ellipse((84,y,126,y+42),fill=K.CORAL);n=F(26);w=d.textlength(str(i+1),font=n);d.text((105-w/2,y+4),str(i+1),font=n,fill=K.WHITE);d.text((148,y),t,font=F(37),fill=K.INK)
O=Image.alpha_composite(B,L);d=ImageDraw.Draw(O);d.text((W/2,1890),'참고 레시피: 만개의레시피 시금치 된장국 끓이는 법 (6909657)   AI 이미지 · Gemini',font=F(15),fill=(90,60,40,190),anchor='mm')
O.convert('RGB').save('시금치된장국 레시피 한 장.png');O.convert('RGB').resize((540,960)).save('clips/r4.jpg')
