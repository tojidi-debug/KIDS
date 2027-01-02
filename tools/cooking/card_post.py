# 인스타 그림 묶음용 레시피 장(1080x1350, 옆 여백 없음). 빈 하늘만 눌러 줄이고 음식은 그대로 둔다
import sys;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import numpy as np,cv2,mk10 as K
from mk5 import F
from stampimg import mark
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
def make(food,out,title,pills,heads,cols,steps,warn,src,cut=(470,900),tool='Gemini',dx=190,rh=49,n=3,sh=51,sf=35,vx=None):
  y1=222+n*rh+9;y2=y1+18
  W,H=1080,1350;K.W,K.H=W,H
  B=ImageEnhance.Color(Image.open(food).convert('RGB').resize((W,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))).enhance(1.08)
  y=np.arange(H,dtype=np.float32);a,b=cut;m=np.where(y<a,y*b/a,b+(y-a));m=cv2.GaussianBlur(m.reshape(-1,1),(1,81),0).ravel()
  B=Image.fromarray(cv2.remap(np.array(B),np.tile(np.arange(W,dtype=np.float32),(H,1)),np.tile(m[:,None],(1,W)).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)).convert('RGBA')
  a=np.interp(np.arange(H),[330,470,790,860],[0,205,205,0]);V=np.zeros((H,W,4),np.uint8);V[...,:3]=(252,244,228);V[...,3]=a[:,None]*(np.interp(np.arange(W),vx,[1,0])[None] if vx else 1);B=Image.alpha_composite(B,Image.fromarray(V))
  L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L);R=(190,84,74,255)
  f=F(80);d.text((70,46),title,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(title,font=f);K.wavy(d,72,72+tw,154,w=5,a=5,f=.6);px=72+tw+30
  for t,c in pills:L,px=K.pill(L,px,86,t,F(27),c);px+=12
  d=ImageDraw.Draw(L);g=F(36)
  for (x0,x1),h,c in zip(((74,500),(580,1006)),heads,cols):
    d.text((x0,184),h,font=F(26),fill=(112,120,150,255))
    for i,(n,q) in enumerate(c):yy=222+i*rh;d.text((x0,yy),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),yy),q,font=g,fill=R)
  for xx in range(74,1006,22):d.line((xx,y1,xx+11,y1),fill=(98,76,64,120),width=2)
  for i,t in enumerate(steps):
    yy=y2+i*sh;d.ellipse((74,yy,114,yy+40),fill=K.CORAL);n=F(25);w=d.textlength(str(i+1),font=n);d.text((94-w/2,yy+4),str(i+1),font=n,fill=K.WHITE);d.text((134,yy),t,font=F(sf),fill=K.INK)
  d.text((74,y2+6+len(steps)*sh),warn,font=F(26),fill=R)
  O=Image.alpha_composite(B,L);s=mark(1.0);O.alpha_composite(s,(W-s.width-dx,H-s.height-22));ImageDraw.Draw(O).text((36,1322),f'참고 레시피: {src}   AI 이미지 · {tool}',font=F(17),fill=(80,52,34),anchor='lm',stroke_width=3,stroke_fill=(235,214,190));O.convert('RGB').save(out,quality=94)
if __name__=='__main__':
  make('ep9/food.png','/home/claude/tojidi-debug/kids/media/cook/sodam_danpat4b.jpg','새알심 단팥죽',(('6인분',(126,160,120,235)),('눈 오는 날',(112,156,190,235))),('팥죽 6인분','새알심 (1인분 기준)'),
   ((('통팥','800g'),('물','3L 이상'),('소금, 설탕','입맛대로')),(('찹쌀가루','200ml'),('소금','1/4작은술'),('끓는 물','70ml'))),
   ['팥을 씻어 반나절 이상 불려요','5~10분 데친 뒤 물에 헹궈요','압력솥에 물 2L와 함께 1시간쯤 익혀요','같은 양의 물을 넣고 곱게 갈아요','찹쌀 반죽을 100원 동전만 하게 빚어요','끓는 물에 삶아 떠오르면 건져요','팥을 끓여 새알심을 넣고 간해요'],
   '새알심은 작게 빚어 천천히 꼭꼭 씹어 드세요. 끓는 물 반죽은 젓가락으로 먼저!','만개의레시피 7013488')
