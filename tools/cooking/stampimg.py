# 소담이네 도장은 언제나 한 가지(지영, 1/1): 분홍 발자국 + 크림색 글씨 + 얇은 갈색 테두리. 바탕에 따라 바꾸지 않는다.
import sys
from PIL import Image,ImageFilter
from sign import sign
def mark(k=1.0):
  s=sign('A',k,light=True);p=int(8*k);c=Image.new('RGBA',(s.width+2*p,s.height+2*p),(0,0,0,0));c.alpha_composite(s,(p,p));al=c.split()[3]
  e=al.filter(ImageFilter.MaxFilter(max(3,int(4.6*k))|1)).filter(ImageFilter.GaussianBlur(.7*k));h=Image.new('RGBA',c.size,(104,70,54,0));h.putalpha(e.point(lambda v:int(v*.85)));h.alpha_composite(c);return h
def put(src,out,mode=None,dx=0):  # dx: AI 표시와 겹치면 왼쪽으로 옮길 만큼(1080 기준)
  im=Image.open(src).convert('RGBA');W,H=im.size;k=W/1080;g=mark(k);im.alpha_composite(g,(W-g.width-int((30+dx)*k),H-g.height-int(22*k)));im.convert('RGB').save(out);return out
if __name__=='__main__':
  for s in sys.argv[1:]:print(put(s+'.png','도장/'+s+'.png'))
