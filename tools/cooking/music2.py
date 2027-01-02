# 배경음악 새 버전(1/1): 휴대폰 스피커에서도 들리게 높은 음역의 기타 + 오르골. 가락은 미리 지은 것(무작위 아님).
import numpy as np
from scipy.signal import butter,sosfiltfilt,lfilter,fftconvolve
SR=44100;hz=lambda p:440*2**((p-69)/12);hp=lambda x,f:sosfiltfilt(butter(4,f,'high',fs=SR,output='sos'),x)
def guitar(f,d,r,b=.5):                     # 줄을 퉁기는 소리(Karplus-Strong)
  P=int(round(SR/f-.5));n=int(d*SR);e=np.zeros(n);x=r.uniform(-1,1,P);x=lfilter([b,1-b],[1],x);e[:P]=x-x.mean()
  a=np.zeros(P+2);a[0]=1;a[P]=-.5*.9965;a[P+1]=-.5*.9965;y=lfilter([1],a,e);t=np.arange(n)/SR;return y/np.abs(y).max()*np.clip((d-t)/.25,0,1)
def box(f,d):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.30*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*6)+.10*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*11))*np.minimum(1,t/.003)*np.clip((d-t)/.2,0,1)
# (빠르기, 으뜸음, 화음 4마디 x 2, 가락: (마디, 박, 음)). 음은 으뜸음 기준 반음
I,V,vi,IV,ii,iii=(0,4,7),(-5,-1,2),(-3,0,4),(-7,-3,0),(2,5,9),(4,7,11)
S={'겨울아침':(84,67,[I,iii,IV,V,vi,IV,ii,V],[(0,0,7),(0,1.5,4),(0,2,7),(1,0,11),(1,2,7),(2,0,9),(2,1,7),(2,2,5),(3,0,7),(3,2,2),(4,0,4),(4,1.5,7),(4,2,12),(5,0,9),(5,2,7),(6,0,5),(6,1,4),(6,2,2),(7,0,4),(7,1,2),(7,2,-1)]),
'햇살부엌':(96,65,[I,vi,IV,V,I,vi,ii,V],[(0,0,4),(0,1,7),(0,2,9),(0,3,7),(1,0,12),(1,2,9),(2,0,9),(2,1,7),(2,2,5),(3,0,7),(4,0,4),(4,1,7),(4,2,9),(4,3,7),(5,0,16),(5,2,12),(6,0,9),(6,1,5),(6,2,7),(7,0,7),(7,2,2)]),
'별저녁':(70,62,[vi,IV,I,V,vi,IV,ii,V],[(0,0,12),(0,2,9),(1,0,9),(1,1.5,7),(1,2,5),(2,0,7),(2,2,4),(3,0,2),(3,2,7),(4,0,12),(4,2,16),(5,0,12),(5,2,9),(6,0,9),(6,1,5),(6,2,9),(7,0,7),(7,2,2)])}
# 장소 추천 영상용(1/2): 사랑스럽고 잔잔하게. 화음에 7음을 넣고 여린 받침 소리를 깐다
I7,vi7,IV7,ii7,V7=(0,4,11),(-3,0,7),(-7,-3,4),(2,5,12),(-5,-1,5)
S.update({'숲길산책':(80,67,[I7,vi7,IV7,V,I7,iii,IV7,V],[(0,0,7),(0,1,9),(0,2,12),(1,0,11),(1,1.5,9),(1,2,7),(2,0,9),(2,2,5),(3,0,7),(3,2,11),(4,0,12),(4,1,11),(4,2,7),(5,0,11),(5,2,7),(6,0,9),(6,1,7),(6,2,5),(7,0,7),(7,2,2)]),
'카페오후':(74,65,[IV7,iii,ii7,I7,IV7,iii,ii7,V7],[(0,0,9),(0,1.5,12),(0,2.5,9),(1,0,7),(1,2,11),(2,0,9),(2,1,5),(2,2,7),(3,0,4),(4,0,9),(4,1,12),(4,2,16),(5,0,14),(5,1.5,11),(5,2.5,7),(6,0,9),(6,1,7),(6,2,5),(7,0,7),(7,2,11)]),
'따뜻한식탁':(88,62,[I,IV7,I,V,vi7,IV7,ii,V],[(0,0,4),(0,1,7),(0,2,12),(1,0,9),(1,2,12),(2,0,7),(2,1,4),(2,2,7),(3,0,2),(3,2,7),(4,0,12),(4,1,11),(4,2,9),(5,0,9),(5,2,5),(6,0,5),(6,1,9),(6,2,12),(7,0,11),(7,2,7)])})
PAD=('숲길산책','카페오후','따뜻한식탁')
def pad(f,d):t=np.arange(int(d*SR))/SR;return sum(np.sin(2*np.pi*f*k*t+.6*np.sin(2*np.pi*.17*t))/k**2 for k in(1,2,3))*np.clip(t/1.1,0,1)*np.clip((d-t)/1.1,0,1)
def music(name,T,soft=False):                          # 500Hz 위 크기를 1로 맞춘 스테레오
  bpm,key,ch,mel=S[name];b=60/bpm;r=np.random.default_rng(5);M=int(T*SR);o=np.zeros((2,M+6*SR))
  def ad(y,t,g,p):
    i=int(max(0,t)*SR);n=min(len(y),o.shape[1]-i)
    if n>0:o[0,i:i+n]+=y[:n]*g*np.sqrt(1-p);o[1,i:i+n]+=y[:n]*g*np.sqrt(p)
  bar=0;end=T-3.2
  while bar*4*b<end:
    t0=bar*4*b;c=ch[bar%8];ad(guitar(hz(key+c[0]-12),4*b,r,.6),t0,.34,.45)
    if name in PAD:
      for k,x in enumerate(c):ad(pad(hz(key+x),4*b+1.1),t0-.2,.05,.3+.2*k)
    for j,(x,u) in enumerate(((0,0),(1,0),(2,0),(0,12),(2,0),(1,0),(2,0))):
      t=t0+(j+1)*b/2+r.normal()*.006
      if t<end and not(soft and j%2==0):ad(guitar(hz(key+c[x]+u),2.2*b,r),t,.16 if soft else .22+.03*(j%2),.35+.05*x)
    for m,q,n in mel:
      if m==bar%8 and t0+q*b<end:ad(box(hz(key+12+n),2.4),t0+q*b+r.normal()*.006,.30,.58)
    bar+=1
  for j,x in enumerate((0,4,7,12)):ad(guitar(hz(key+x),3,r),end+.07*j,.24,.4+.06*j)
  ad(box(hz(key+24),3),end+.3,.25,.6);o=o[:,:M]
  ir=r.normal(size=int(1.2*SR))*np.exp(-np.arange(int(1.2*SR))/SR/.3);ir=hp(ir,400);ir/=np.sqrt((ir**2).sum());o=np.stack([x+.20*fftconvolve(x,ir)[:M] for x in o])
  o=np.stack([hp(x,110) for x in o])
  if soft:o=np.stack([sosfiltfilt(butter(2,2600,fs=SR,output='sos'),x) for x in o])*np.clip(np.arange(M)/SR/1.5,0,1)*np.clip((T-np.arange(M)/SR)/2.5,0,1)   # 작고 부드럽게
  return o/np.sqrt((hp(o.mean(0),500)**2).mean())
if __name__=='__main__':
  import soundfile as sf,subprocess as sp
  out=[]
  for n in S:y=music(n,22.);y*=np.clip((22-np.arange(y.shape[1])/SR)/1,0,1);print(n,'최고/500Hz위',round(np.abs(y).max(),1));out+=[y,np.zeros((2,SR))]
  y=np.concatenate(out,1);y*=.6/np.abs(y).max();sf.write('/tmp/m2.wav',y.T,SR);sp.run(['ffmpeg','-v','error','-y','-i','/tmp/m2.wav','-af','loudnorm=I=-18:TP=-2','-ar','44100','-c:a','aac','-b:a','192k','배경음악 3가지.m4a'],check=True)
  h=hp(y.mean(0),500);print('전체 중 500Hz 위 비중',round(20*np.log10(h.std()/y.mean(0).std()),1),'dB')
