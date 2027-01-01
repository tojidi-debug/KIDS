# 그림 오른쪽 아래에 소담이네 발도장(A)을 작게 찍는다. 바탕 밝기에 따라 크림색/갈색 글씨
import sys,numpy as np
from PIL import Image,ImageFilter
from sign import sign
def put(src,out,mode=None):
  im=Image.open(src).convert('RGBA');W,H=im.size;k=W/1080;mx,my=int(36*k),int(26*k)
  g=sign('A',k,light=False);box=(W-g.width-mx,H-g.height-my,W-mx,H-my);a=np.asarray(im.convert('L').crop(box)).astype(float)
  light=(a.mean()<150) if mode is None else mode=='light';g=sign('A',k,light=light)
  # 무늬가 많은 곳에서도 읽히게 글씨 가장자리에만 얇은 테두리
  al=g.split()[3];s=max(3,int(5*k))|1;e=al.filter(ImageFilter.MaxFilter(s)).filter(ImageFilter.GaussianBlur(1.1*k))
  c=(70,46,34) if light else (255,250,242);h=Image.new('RGBA',g.size,c+(0,));h.putalpha(e.point(lambda v:int(v*(.45 if light else .8))))
  p=Image.new('RGBA',im.size,(0,0,0,0));p.alpha_composite(h,box[:2]);p.alpha_composite(g,box[:2]);Image.alpha_composite(im,p).convert('RGB').save(out);return light,round(a.mean()),round(a.std())
if __name__=='__main__':
  for s in ['연날리기 첫 그림','연 만들기 그림','소담이와 뽀글머리 엄마','떡국 레시피 한 장','수제비 레시피 한 장','군고구마 레시피 한 장','시금치된장국 레시피 한 장']:print(s,put(s+'.png','도장/'+s+'.png'))
