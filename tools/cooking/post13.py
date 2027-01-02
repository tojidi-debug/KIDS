from card_post import make
from PIL import Image
M='/home/claude/tojidi-debug/kids/media/cook/'
make('ep13/food.png',M+'sodam_eomuk4.jpg','수제 어묵탕',(('어묵 4인분',(126,160,120,235)),('국물 2인분',(112,156,190,235))),('어묵 반죽','어묵탕 국물'),
 ((('흰살생선','250g'),('오징어, 새우','150g씩'),('달걀, 맛술','1개, 3스푼'),('당근, 양파','1/2개씩'),('깻잎','10장'),('밀가루, 전분','2큰술씩')),
  (('물','6컵'),('무, 대파','2토막씩'),('국간장','2스푼'),('다진 마늘','1/2스푼'),('팽이버섯','1줌'),('다시마, 통후추','약간'))),
 ['생선, 오징어, 새우, 달걀, 맛술을 갈아요','채소, 가루, 설탕 1, 소금 2작은술로 치대요','2시간 차게 두고 식용유 1큰술을 섞어요','길쭉하게 빚어 중약불에 천천히 튀겨요','국물 재료를 끓이다 다시마는 건져요','무가 익으면 마늘, 꼬치 어묵을 넣어요','버섯과 대파를 넣고 한 번 더 끓여요'],
 '기름이 튈 수 있어요. 반죽은 물기 없이 천천히 넣어요.','만개의레시피 7030457, 6841468',rh=45,n=6,sh=47,sf=33,cut=(560,800))
Image.open(M+'sodam_eomuk4.jpg').resize((720,900)).save('/tmp/cs/p13.jpg')
from stampimg import mark
S=Image.new('RGB',(1290,540))
for i,(k,a,b) in enumerate((('fishdough',208,1203),('fishfry',330,1275),('fishmeal',210,1208)),1):
  im=Image.open(f'ref/up/{k}.jpg').crop((0,a,756,b)).resize((1080,1350),Image.LANCZOS).convert('RGBA')
  s=mark(1.0);im.alpha_composite(s,(1080-s.width-30,1350-s.height-22));im.convert('RGB').save(M+f'sodam_eomuk{i}.jpg',quality=94)
  S.paste(im.convert('RGB').resize((430,538)),((i-1)*430,0))
S.save('/tmp/cs/s13.jpg')
