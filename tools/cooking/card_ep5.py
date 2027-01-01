import sys,glob;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K,numpy as np
from mk5 import F
from sign import sign
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance,ImageFont
W,H=1080,1920;K.W,K.H=W,H;KIND=sys.argv[1] if len(sys.argv)>1 else 'A'
P=glob.glob('/tmp/claude-tool-results/16a7aaff*/')[0]
B=Image.new('RGB',(756,1344));B.paste(Image.open(glob.glob(P+'*529a6dfb.png')[0]).convert('RGB'),(0,0));B.paste(Image.open(glob.glob(P+'*97ce3f4a.png')[0]).convert('RGB'),(0,672))
B.save('ep5/recipe_bg.png');B=B.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2));B=ImageEnhance.Color(B).enhance(1.15)
# 글자 자리만 연하게, 해와 빛은 밝게 살린다
y,x=np.mgrid[0:H,0:W].astype('float32');a=np.asarray(B).astype('float32')
v=.50*np.clip((1075-y)/110,0,1)+.24*np.clip((y-730)/90,0,1)*np.clip((1050-y)/70,0,1)+.22*np.exp(-((y-590)/95)**2)*np.clip((np.abs(x-540)-230)/120,0,1)
r=np.hypot(x-540,y-690);v=np.clip(v,0,.8)*(1-.75*np.exp(-(r/130)**2))
a=a*(1-v[...,None])+np.array([255,248,232])*v[...,None]
th=np.arctan2(y-690,x-540);ray=(.5+.5*np.cos(th*14))**3*np.exp(-(r/420)**2)*np.clip((r-75)/60,0,1)*(y<700)
a+=np.array([36,2,-34])*np.exp(-(r/330)**2)[...,None]+np.array([40,28,8])*ray[...,None]+np.array([110,100,90])*np.exp(-(r/85)**4)[...,None]
B=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA');L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
hf=ImageFont.truetype('fonts/DancingScript%5Bwght%5D.ttf',76);hf.set_variation_by_axes([700]);T='Happy New Year, 2027!';w=d.textlength(T,font=hf)
d.text((W/2,92),T,font=hf,fill=(214,104,92,255),anchor='mm');K.star(d,W/2-w/2-46,86,15);K.star(d,W/2+w/2+46,86,15)
f=F(92);T='손만두 만둣국';d.text((78,150),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,274,w=5,a=5,f=.6)
px=80+tw+34
for t,c in (('5인분',(126,160,120,235)),('새해 아침',(232,138,120,240))):L,px=K.pill(L,px,196,t,F(28),c);px+=12
d=ImageDraw.Draw(L);g=F(34)
A=[('돼지고기 간 것','200g'),('신김치','1/2포기'),('두부','1모'),('숙주','1봉지'),('다진 파','2큰술'),('다진 마늘','1큰술')]
C=[('만두피','넉넉히'),('멸치 다시마 육수','적당량'),('달걀(지단)','2개'),('대파','1/2개'),('국간장','1큰술'),('참기름·소금·후추','약간')]
for h,col,x0,x1 in(('만두소',A,84,500),('만둣국',C,580,996)):
  d.text((x0,302),h,font=F(30),fill=K.CORAL,stroke_width=1,stroke_fill=K.CORAL)
  for i,(n,q) in enumerate(col):
    yy=346+i*48;d.text((x0,yy),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),yy),q,font=g,fill=(190,84,74,255))
for xx in [*range(84,420,22),*range(656,996,22)]:d.line((xx,650,xx+11,650),fill=(98,76,64,120),width=2)
for i,t in enumerate(['숙주는 데쳐 다지고, 두부와 김치는 물기를 꼭 짜요','고기와 파, 마늘, 참기름을 넣고 섞어 만두소를 만들어요','만두피에 한 큰술씩 넣고, 가장자리에 물을 발라 빚어요','육수가 끓으면 만두를 넣고 끓여요','대파와 국간장을 넣고, 지단과 김을 올려요']):
  yy=676+i*66;d.ellipse((84,yy,126,yy+42),fill=K.CORAL);n=F(26);w=d.textlength(str(i+1),font=n);d.text((105-w/2,yy+4),str(i+1),font=n,fill=K.WHITE);d.text((146,yy),t,font=F(36),fill=K.INK,stroke_width=4,stroke_fill=(255,249,236,215))
O=Image.alpha_composite(B,L)
if KIND!='N':
  S=sign(KIND,1.0 if KIND!='B' else .92,light=True);G=Image.new('RGBA',(W,H),(0,0,0,0));G.alpha_composite(S,(W-S.width-36,H-S.height-(26 if KIND!='B' else 20)));O=Image.alpha_composite(O,G)
d=ImageDraw.Draw(O)
d.text((40,1892),'참고 레시피: 만개의레시피 4447988, 7068197   AI 이미지 · Gemini',font=F(15),fill=(80,52,34,210),anchor='lm')
O.convert('RGB').save(f'만둣국 레시피 한 장 {KIND}.png');O.convert('RGB').resize((540,960)).save(f'clips/r5{KIND}.jpg')
