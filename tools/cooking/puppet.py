# 그림 한 장을 부분별로 움직이는 도구(Claude가 직접 만듦). 부분마다 축을 두고 돌리고, 연은 오려서 따로 움직인다.
import cv2,numpy as np
def part(px,py,cx,cy,rx,ry,fn,mode='rot',soft=.45):return dict(p=(px,py),c=(cx,cy),r=(rx,ry),f=fn,m=mode,s=soft)
def weight(X,Y,q):
  d=np.hypot((X-q['c'][0])/q['r'][0],(Y-q['c'][1])/q['r'][1]);u=np.clip((1-d)/q['s'],0,1);return u*u*(3-2*u)
class Puppet:
  def __init__(s,img,parts):
    s.im=img;h,w=img.shape[:2];s.Y,s.X=np.mgrid[0:h,0:w].astype('float32');s.P=[(q,weight(s.X,s.Y,q).astype('float32')) for q in parts]
  def frame(s,t):
    dx=np.zeros_like(s.X);dy=np.zeros_like(s.Y)
    for q,W in s.P:
      v=q['f'](t)
      if q['m']=='rot':
        a=np.deg2rad(v);c,n=np.cos(a),np.sin(a);rx=s.X-q['p'][0];ry=s.Y-q['p'][1];dx+=W*((c*rx+n*ry)-rx);dy+=W*((-n*rx+c*ry)-ry)
      elif q['m']=='wave': # 축에서 멀수록 크게 물결(목도리, 머리카락)
        amp,ph,k=v;d=np.hypot(s.X-q['p'][0],s.Y-q['p'][1]);u=np.clip(d/max(q['r']),0,1.4);dy+=W*amp*u*np.sin(d*k-ph);dx+=W*amp*.5*u*np.cos(d*k-ph)
      else:dx-=W*v[0];dy-=W*v[1]
    return cv2.remap(s.im,s.X+dx.astype('float32'),s.Y+dy.astype('float32'),cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
