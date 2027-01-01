# python3 cover.py 원본영상 초 작은글 큰글 out.jpg y
import sys,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
v,t,a,b,o,y=sys.argv[1:7];y=int(y)
sp.run(['ffmpeg','-v','error','-y','-ss',t,'-i',v,'-frames:v','1','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.45','/tmp/cv.png'],check=True)
im=Image.open('/tmp/cv.png').convert('RGB');d=ImageDraw.Draw(im);k=dict(fill=(255,255,255),stroke_fill=(84,56,42),anchor='mm')
d.text((540,y),a,font=ImageFont.truetype('fonts/PoorStory-Regular.ttf',76),stroke_width=7,**k);d.text((540,y+140),b,font=ImageFont.truetype('fonts/PoorStory-Regular.ttf',150),stroke_width=10,**k)
d.text((36,44),'AI 영상 · Gemini',font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24),fill=(255,255,255),stroke_width=2,stroke_fill=(90,90,90));im.save(o,quality=92)
