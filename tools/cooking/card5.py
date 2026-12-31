import sys;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K
from mk5 import F,glow,heart
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1080,1920;K.W,K.H=W,H
U=lambda a:Image.open(f'up/{a}_esrgan-thick.png').convert('RGB')
def grade(q,c=1.07):return ImageEnhance.Contrast(ImageEnhance.Color(q).enhance(c)).enhance(1.03)
bowl=grade(U('a28f8a05'),1.08).resize((1080,1080),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
import cv2,numpy as np
g0=cv2.cvtColor(np.array(bowl),cv2.COLOR_RGB2BGR);sm=cv2.resize(g0,(540,540));mk=np.full((540,540),cv2.GC_BGD,np.uint8)
cv2.ellipse(mk,(265,235),(258,178),0,0,360,cv2.GC_PR_FGD,-1);cv2.rectangle(mk,(70,240),(450,500),cv2.GC_PR_FGD,-1);cv2.ellipse(mk,(265,235),(215,140),0,0,360,cv2.GC_FGD,-1);cv2.ellipse(mk,(265,330),(150,120),0,0,360,cv2.GC_FGD,-1)
cv2.grabCut(sm,mk,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
al=((mk==1)|(mk==3)).astype(np.uint8)*255;al=cv2.morphologyEx(al,cv2.MORPH_OPEN,np.ones((9,9)));al=cv2.morphologyEx(al,cv2.MORPH_CLOSE,np.ones((15,15)))
cs,_=cv2.findContours(al,0,2);c=cv2.convexHull(max(cs,key=cv2.contourArea));al=np.zeros_like(al);cv2.drawContours(al,[c],-1,255,-1)
al=((cv2.GaussianBlur(al,(0,0),9)>132)*255).astype(np.uint8)
al=cv2.GaussianBlur(cv2.resize(al,(1080,1080),interpolation=cv2.INTER_CUBIC),(0,0),2.2);al=np.clip((al.astype(float)-110)*2.2,0,255).astype(np.uint8)
sky=U('2eb7e801').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.GaussianBlur(26));up=215
B=Image.new('RGB',(W,H));B.paste(sky,(0,-up));B.paste(sky.crop((0,1700,W,1920)).resize((W,up+4)),(0,H-up-4))
B=ImageEnhance.Color(B).enhance(1.12);B=Image.blend(B,Image.new('RGB',(W,H),(255,252,247)),.12)
hz=292;ar=np.array(B).astype(float);yy,xx_=np.mgrid[0:H,0:W];cx,cy=500,238
r=np.hypot(xx_-cx,yy-cy);gl=np.exp(-(r/170)**2)*.75*(yy<hz+6);ar=ar*(1-gl[...,None])+np.array([255,232,176])*gl[...,None]
h2=np.exp(-(r/62)**2)*.85*(yy<hz);ar=ar*(1-h2[...,None])+np.array([255,214,140])*h2[...,None]
disc=np.clip((36-r)/5+.5,0,1)*(yy<hz);co=np.clip(r/36,0,1)[...,None];ar=ar*(1-disc[...,None])+(np.array([255,250,228])*(1-co)+np.array([255,206,122])*co)*disc[...,None]
hl=np.clip(1-abs(yy-hz)/1.6,0,1)*.45;ar=ar*(1-hl[...,None])+np.array([150,190,214])*hl[...,None]
rng=np.random.default_rng(3);pt=np.zeros((H,W),np.float32)
for i in range(120):
  t=rng.random()**1.3;y=int(hz+8+t*420);w_=10+t*46;x_=cx+rng.normal(0,10+t*42);cv2.ellipse(pt,(int(x_),y),(int(w_),int(1+t*2.2)),0,0,360,float(.8*(1-t)+.12),-1,cv2.LINE_AA)
pt=cv2.GaussianBlur(pt,(0,0),1.3)[...,None]*.8;ar=ar*(1-pt)+np.array([255,226,160])*pt
B=Image.fromarray(np.clip(ar+rng.normal(0,1.1,ar.shape),0,255).astype(np.uint8)).convert('RGBA')
sc=.93;bw=bowl.resize((int(1080*sc),)*2,Image.LANCZOS);am=Image.fromarray(al).resize(bw.size,Image.LANCZOS);bx=(W-bw.width)//2+12;by=925
sh=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(sh).ellipse((250,1770,850,1850),fill=(150,100,80,120));B=Image.alpha_composite(B,sh.filter(ImageFilter.GaussianBlur(22)))
B.paste(bw,(bx,by),am)
L=Image.new('RGBA',(W,H),(0,0,0,0));x=78
for t,c in (('2인분',(126,160,120,235)),('소고기 떡국',(232,138,120,240)),('새해',(190,150,200,240))):L,x=K.pill(L,x,70,t,F(28),c);x+=12
d=ImageDraw.Draw(L);f=F(104);d.text((78,122),'떡국',font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength('떡국',font=f);K.wavy(d,80,80+tw,262,w=5,a=5,f=.6)
K.star(d,80+tw+50,172,17);K.sparkle(d,80+tw+100,238,9)
L,cb=K.cloud(L,800,180,'새해 아침 한 그릇!',F(31));d=ImageDraw.Draw(L);heart(d,cb[2]+4,cb[3]+6,12,col=K.CORAL,w=3)
g=F(33)
A=[('가래떡 (썬 것)','2공기'),('국거리 소고기','200g'),('달걀','2개'),('대파','1/2대'),('물','800ml'),('소금, 후추','약간')];C=[('국간장','1큰술'),('다진 마늘','1큰술'),('액젓','1/2큰술'),('참기름','1큰술'),('식용유','1큰술')]
for col,x0,x1 in((A,84,500),(C,580,996)):
  for i,(a,v) in enumerate(col):
    y=302+i*49;d.text((x0,y),a,font=g,fill=K.INK);d.text((x1-d.textlength(v,font=g),y),v,font=g,fill=(190,84,74,255))
for xx in range(84,996,22):d.line((xx,610,xx+11,610),fill=(98,76,64,110),width=2)
for i,t in enumerate(['가래떡을 어슷 썰어 물에 헹궈요','참기름, 식용유에 소고기를 볶아요','물 200ml, 국간장을 넣고 끓여요','물 600ml를 더 붓고 팔팔 끓여요','떡, 마늘, 액젓을 넣고 떡이 떠오를 때까지','푼 달걀, 대파, 후추를 넣고 소금으로 간해요']):
  y=630+i*57;d.ellipse((84,y,122,y+38),fill=K.CORAL);n=F(24);w=d.textlength(str(i+1),font=n);d.text((103-w/2,y+3),str(i+1),font=n,fill=K.WHITE);d.text((142,y-1),t,font=F(34),fill=K.INK)
O=Image.alpha_composite(B,L);d=ImageDraw.Draw(O);d.text((W/2,1890),'참고 레시피: 만개의레시피 소고기 떡국 (2인분)   AI 이미지 · Figma',font=F(15),fill=(90,60,40,190),anchor='mm')
S=O.convert('RGB');S.save('떡국 레시피 한 장.png')

def put(V,k,q,x,y,w,t,h=None):
  h=h or int(w*1.25);q=q.resize((w,h),Image.LANCZOS);mm=Image.new('L',(w,h),0);ImageDraw.Draw(mm).rounded_rectangle((0,0,w-1,h-1),22,fill=255);V.paste(q,(x,y+46),mm);k.text((x+4,y),t,font=F(27),fill='#624c40')
V=Image.new('RGB',(1530,1430),'#fbf7ef');k=ImageDraw.Draw(V);w=470
for i,(a,t) in enumerate((('d29b83db','1  백이와 바다 일출'),('187be8fa','2  집 텃밭에서 대파 뽑기'),('14b7aab2','3  가래떡 어슷 썰기'))):put(V,k,grade(U(a)),30+i*495,22,w,t)
put(V,k,grade(U('fb3b54af')),30,690,w,'4  달걀 풀어 보글보글');put(V,k,grade(U('cb99be49')),525,690,w,'5  고양이 가족과 떡국');put(V,k,S,1020,690,372,'6  레시피 한 장',661)
k.text((34,1395),'시안용 모음. 올릴 때는 한 장에 그림 하나.   AI 이미지 · Figma',font=F(18),fill='#a08f7e');V.save('떡국 편 장면 시안.jpg',quality=94)
