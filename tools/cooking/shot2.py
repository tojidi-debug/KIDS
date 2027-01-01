# 사용: shot2.py 윗조각 아랫조각 저장.png (ChatGPT 그림 941x1672를 둘로 찍은 925x823 조각 잇기)
import sys,glob
from PIL import Image
P='/tmp/claude-tool-results/16a7aaff-04e5-580a-a54b-82b8574f2027/';o=Image.new('RGB',(925,1643))
for s,y in((sys.argv[1],0),(sys.argv[2],822)):o.paste(Image.open(glob.glob(P+'*'+s+'.png')[0]).convert('RGB').crop((0,0,925,822 if y==0 else 821)),(0,y))
o=o.resize((1080,1920),Image.LANCZOS);o.save(sys.argv[3])
