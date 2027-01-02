# 딸기모찌 세로 레시피 장: 글자와 음식 그림은 인스타 그림 7장(mochi_7.jpg)의 것을 쓴다
import sys;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards')
import mk10 as K,numpy as np
from mk5 import F
from PIL import Image,ImageDraw
W,H=1080,1920;K.W,K.H=W,H;S=Image.open('/home/claude/tojidi-debug/kids/media/cook/mochi_7.jpg').convert('RGB');a=np.asarray(S).astype(float)
Y0=657;TOP=H-(1350-Y0);c0=a[10:40].mean((0,1));c1=a[Y0:Y0+4,:200].mean((0,1));u=np.clip(np.linspace(0,1,TOP),0,1)[:,None,None]**1.5
B=np.zeros((H,W,3));B[:TOP]=c0*(1-u)+c1*u;B[TOP:]=a[Y0:]
k=70;w=np.linspace(0,1,k)[:,None,None]   # 위 이음새를 부드럽게
bg=c1[None,None];m=np.abs(a[Y0:Y0+k]-bg).sum(2,keepdims=True)>60;B[TOP:TOP+k]=np.where(m,a[Y0:Y0+k],bg*(1-w)+a[Y0:Y0+k]*w)
r=a[615:Y0,880:];q=np.abs(r-c1).sum(2,keepdims=True)>90;B[TOP-(Y0-615):TOP,880:]=np.where(q,r,B[TOP-(Y0-615):TOP,880:])
B=Image.fromarray(B.clip(0,255).astype('uint8')).convert('RGBA');L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
f=F(104);T='딸기모찌';d.text((78,170),T,font=f,fill=K.INK,stroke_width=2,stroke_fill=K.INK);tw=d.textlength(T,font=f);K.wavy(d,80,80+tw,308,w=5,a=5,f=.6)
px=80+tw+30
for t,c in(('7개',(126,160,120,235)),('전자레인지 2분',(232,138,120,240)),('30분 이내',(112,156,190,235))):L,px=K.pill(L,px,226,t,F(28),c);px+=12
d=ImageDraw.Draw(L);g=F(40)
for x,t in((84,'속 재료'),(560,'떡 반죽')):d.text((x,358),t,font=F(30),fill=(120,110,130,255))
for A,x0,x1 in(([('딸기','7개'),('팥앙금','170g'),('옥수수전분','5큰술')],84,490),([('찹쌀가루','120g'),('설탕','100g'),('소금','1g'),('뜨거운 물','120ml')],560,996)):
  for i,(n,q) in enumerate(A):y=400+i*52;d.text((x0,y),n,font=g,fill=K.INK);d.text((x1-d.textlength(q,font=g),y),q,font=g,fill=(190,84,74,255))
for x in range(84,996,22):d.line((x,624,x+11,624),fill=(98,76,64,120),width=2)
for i,t in enumerate(['딸기를 씻어 꼭지를 따고 물기를 닦아요','팥앙금을 둥글납작하게 펴 딸기를 감싸요','떡 재료를 반죽해 랩을 씌우고 전자레인지에 2분','전분을 뿌린 도마에서 7등분해 넓게 펴요','앙금 딸기를 감싸고 전분에 살짝 굴려요']):
  y=656+i*78;d.ellipse((84,y,132,y+48),fill=K.CORAL);n=F(29);w=d.textlength(str(i+1),font=n);d.text((108-w/2,y+6),str(i+1),font=n,fill=K.WHITE);d.text((152,y),t,font=F(42),fill=K.INK)
d.text((84,1062),'익힌 반죽은 뜨거우니 조심! 떡은 작게 잘라 천천히 드세요.',font=F(34),fill=(190,84,74,255))
Image.alpha_composite(B,L).convert('RGB').save('딸기모찌 레시피 한 장.png')
