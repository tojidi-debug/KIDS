# 호박죽 그림 묶음: 이야기 순서대로 7장 + 레시피 장
from card_post import make
from stampimg import mark
from PIL import Image
U='/mnt/user-data/uploads/';M='/home/claude/tojidi-debug/kids/media/cook/'
P=(('cc62b26f-image.png',490,1840),('b588757f-image.png',490,1840),('542eb527-image.webp',355,1785),('868edf4f-image.webp',480,1830),('a6d9cab4-image.png',355,1800),('76c4ee44-image.webp',330,1680),('0e67e729-image.webp',480,1830))
S=Image.new('RGB',(1728,1080))
for i,(f,a,b) in enumerate(P,1):
  im=Image.open(U+f).convert('RGB').resize((1080,1920),Image.LANCZOS).crop((0,a,1080,b)).resize((1080,1350),Image.LANCZOS).convert('RGBA')
  s=mark(1.0);im.alpha_composite(s,(30 if i in(3,5) else 1080-s.width-30,1350-s.height-22));im=im.convert('RGB');im.save(M+f'sodam_hobak{i}.jpg',quality=94)
  S.paste(im.resize((432,540)),((i-1)%4*432,(i-1)//4*540))
Image.open(U+'790efc5e-image.png').convert('RGB').save('pumpkin/food.png')
make('pumpkin/food.png',M+'sodam_hobak8.jpg','호박죽',(('4인분',(126,160,120,235)),('볶은 호박씨',(112,156,190,235))),('호박죽','간과 고명'),
 ((('손질한 호박','850g'),('물','1컵'),('찹쌀가루','1.5컵')),(('설탕','2큰술'),('소금','1작은술'),('호박씨','한 줌'))),
 ['호박을 물과 함께 푹 삶아요','부드러워지면 곱게 으깨요','찹쌀가루를 조금씩 넣으며 저어요','설탕과 소금으로 간해요','호박씨는 씻어 말려 껍질을 까요','기름 없이 약한 불에 볶아 올려요'],
 '끓는 죽은 튈 수 있으니 천천히 저어 주세요.','만개의레시피 6877775, 6987069',rh=47,n=3,sh=47,sf=33,cut=(440,730),vx=(590,680))
S.paste(Image.open(M+'sodam_hobak8.jpg').resize((432,540)),(1296,540));S.save('/tmp/cs/hb.jpg')
