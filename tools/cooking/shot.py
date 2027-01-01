# 사용: shot.py 윗부분조각 아랫부분조각 저장할그림.jpg (Gemini 화면에서 나눠 찍은 두 조각을 756x1344로 잇기)
import sys,glob
from PIL import Image
P='/tmp/claude-tool-results/16a7aaff-04e5-580a-a54b-82b8574f2027/'
o=Image.new('RGB',(756,1344))
for s,y in((sys.argv[1],0),(sys.argv[2],672)):o.paste(Image.open(glob.glob(P+'*'+s+'.png')[0]).convert('RGB').crop((0,0,756,672)),(0,y))
o.save(sys.argv[3],quality=95)
