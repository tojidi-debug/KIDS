# 만둣국 A 4번째 장면에 덕담 작은 손글씨 자막
import subprocess as sp
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('fonts/Gaegu-Bold.ttf',40)
def t(s,x,y,o):
  im=Image.new('RGBA',(720,1280),(0,0,0,0));ImageDraw.Draw(im).text((x,y),s,font=f,fill=(255,255,255,255),stroke_width=4,stroke_fill=(92,62,46,235),anchor='mm');im.save(o)
t('엄마, 새해 복 많이 받으세요',360,905-560,'d1.png');t('우리 소담이도 건강하고 행복하렴',360,965-560,'d2.png')
sp.run(['ffmpeg','-v','error','-y','-i','new/v1.mp4','-i','d1.png','-i','d2.png','-filter_complex',"[0][1]overlay=enable='gte(t,7.55)'[a];[a][2]overlay=enable='gte(t,8.5)',format=yuv420p",'-c:v','libx264','-crf','13','-preset','veryfast','-c:a','copy','new/v1d.mp4'],check=True)
