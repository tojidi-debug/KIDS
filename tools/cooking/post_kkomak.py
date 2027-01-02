# 꼬막비빔밥 그림 묶음: 이야기 순서대로 5장 + 레시피 장
from card_post import make
from stampimg import mark
from PIL import Image
U='/mnt/user-data/uploads/';M='/home/claude/tojidi-debug/kids/media/cook/'
P=(('18b0bbf7-image.webp',490),('cf4011bd-image.webp',520),('4b5c9397-image.png',450),('c80a14b9-image.webp',330),('7c48550a-image.webp',520))
S=Image.new('RGB',(1620,1350))
for i,(f,y) in enumerate(P,1):
  im=Image.open(U+f).convert('RGB');print(im.size);im=im.resize((1080,1920),Image.LANCZOS).crop((0,y,1080,y+1350)).convert('RGBA')
  s=mark(1.0);im.alpha_composite(s,(1080-s.width-30,1350-s.height-22));im=im.convert('RGB');im.save(M+f'sodam_kkomak{i}.jpg',quality=94)
  S.paste(im.resize((540,675)),((i-1)%3*540,(i-1)//3*675))
Image.open(U+'b97bcb59-image.png').convert('RGB').save('ep_kkomak/food.png')
make('ep_kkomak/food.png',M+'sodam_kkomak6.jpg','꼬막비빔밥',(('1인분',(126,160,120,235)),('30분 이내',(112,156,190,235))),('재료','양념장'),
 ((('꼬막','300g'),('밥','1공기'),('깻잎','2장'),('상추','2장')),
  (('고추장, 고춧가루','1/2스푼씩'),('간장, 깨소금','1스푼씩'),('다진 대파','1스푼'),('참기름, 설탕','1/2스푼, 약간'),('다진 마늘','1/4스푼'))),
 ['소금물에 담가 어둡게 덮고 20분 이상 해감해요','한쪽으로 저으면서 삶아요','조금 식혀 숟가락으로 껍데기를 까요','양념장을 모두 넣고 살살 버무려요','밥에 꼬막과 채 썬 깻잎, 상추를 올려요'],
 '꼬막은 속까지 충분히 익혀 드세요.','만개의레시피 6978478',rh=43,n=5,sh=45,sf=33,cut=(440,730),vx=(600,740))
S.paste(Image.open(M+'sodam_kkomak6.jpg').resize((540,675)),(1080,675));S.save('/tmp/cs/kk.jpg')
