# 장작불 멍 소리: 음악 없음. 타닥타닥 + 낮은 불소리 + 어쩌다 바람 + 아주 작은 귀뚜라미. 끝과 처음이 이어지는 고리.
# python3 firesound.py 초 out.wav   (모든 소리를 원형으로 더해서 이음매가 없다)
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000;T=int(sys.argv[1]);N=T*SR;r=np.random.default_rng(27);O=np.zeros((2,N))
def add(y,t,g,pan):
  k=(int(t*SR)+np.arange(len(y)))%N;np.add.at(O[0],k,y*g*np.sqrt(1-pan));np.add.at(O[1],k,y*g*np.sqrt(pan))
def noise(shape):                      # 원하는 주파수 모양의 잡음. FFT로 만들어 저절로 고리가 된다
  f=np.fft.rfftfreq(N,1/SR);z=r.normal(size=len(f))+1j*r.normal(size=len(f));y=np.fft.irfft(z*shape(f),N);return y/y.std()
def slow(lo,hi,n):                      # 천천히 변하는 크기(정수 주기라 고리)
  t=np.arange(N)/N;y=sum(r.uniform(.3,1)*np.sin(2*np.pi*k*t+r.uniform(0,6.3)) for k in r.integers(1,max(2,n),14));y=(y-y.min())/(y.max()-y.min());return lo+(hi-lo)*y
# 불이 타는 낮은 소리
fl=slow(.55,1,T//3)
for c in(0,1):
  O[c]+=noise(lambda f:np.exp(-((np.log2(np.maximum(f,1)/95))/.55)**2))*fl*.0035
  O[c]+=noise(lambda f:np.exp(-((np.log2(np.maximum(f,1)/300))/.7)**2))*fl*.00075
sos=lambda a,b:butter(2,[a,b],'band',fs=SR,output='sos')
# (3판, 지영 1/1: 중간중간 튀는 소리 없앰) 크기 상한, 부드러운 시작, 굵은 '툭' 없음
# 타는 것 4가지: (이름, 낮은 쪽, 높은 쪽, 길이초, 크기, 몰려 나는 수, 사이 간격초, 쉬는 시간초, 몸통 울림Hz, 울림 세기)
KIND={'소나무':((1500,2600),(6000,9500),(.010,.022),.032,(4,10),.070,.50,(420,700),.05),   # 송진: 맑고 잦은 타닥
'참나무':((350,800),(2400,4200),(.022,.045),.032,(3,6),.130,.60,(260,380),.10),            # 굵고 느린 툭, 탁
'잔가지':((1000,1900),(4200,7000),(.008,.016),.028,(4,11),.058,.50,(600,900),.03),          # 가볍고 빠른 따닥따닥
'마른잎':((1800,3000),(5500,8000),(.006,.012),.016,(8,18),.040,.55,(900,1200),0)}         # 바스락 사르르
def crack(k):
  lo,hi,ln,_,_,_,_,bd,bg=KIND[k];n=int(r.uniform(*ln)*SR);t=np.arange(n)/SR
  y=sosfilt(sos(r.uniform(*lo),r.uniform(*hi)),r.normal(size=n))*np.exp(-t/(n/SR/r.uniform(3.5,6)))*np.minimum(1,t/.0015);y/=np.abs(y).max()+1e-9
  return y+bg*np.sin(2*np.pi*r.uniform(*bd)*t)*np.exp(-t/.016)
# 무엇이 주로 타는지 20~45초마다 천천히 바뀐다. 전체 크기는 위아래 2dB 안에서만 흔들린다
W={k:slow(.15,1,T//28)**1.5 for k in KIND};W['마른잎']=W['마른잎']**2*.6
V=10**(slow(-1,1,T//20)/20);names=list(KIND);LOG=[]
t=0
while t<T:
  i=min(N-1,int(t*SR));w=np.array([W[k][i] for k in names]);k=names[r.choice(4,p=w/w.sum())];_,_,_,g,cn,gap,rest,_,_=KIND[k]
  s=t;p=r.uniform(.35,.65);m=r.integers(*cn);LOG.append((t,k))
  for j in range(m):
    env=.65+.35*np.sin(np.pi*(j+.5)/m)                                  # 몰려 날 때 살짝 커졌다 작아짐
    add(crack(k),s,g*np.clip(r.lognormal(0,.22),.7,1.3)*env*V[i],np.clip(p+r.normal(0,.07),.15,.85));s+=gap*r.gamma(1.8,.55)
  t=s+rest*.5*r.gamma(3,.33)
for _ in range(int(T*14)):add(crack(names[r.integers(0,3)]),r.uniform(0,T),r.lognormal(-4.6,.45),r.uniform(.25,.75))   # 아주 작은 잔불
# 귀뚜라미: 조용하지만 또렷하게, 가끔. 시각을 cricket.json에 적어 백이 귀 쫑긋과 맞춘다
import json;CR=json.load(open('cricket.json'))
for far,(t,e0) in enumerate(c for c in CR if c[1]<T):
  f=r.uniform(3900,4300);p=r.uniform(.66,.80);g=r.uniform(.019,.022);m=round((e0-t)/.58)
  for j in range(m):
    e=.7+.3*np.sin(np.pi*(j+.5)/m)
    for q in range(4):
      n=int(.026*SR);x=np.arange(n)/SR;add((np.sin(2*np.pi*f*x)+.18*np.sin(4*np.pi*f*x))*np.sin(np.pi*np.linspace(0,1,n))**1.5,t+j*.58+q*.036,g*e,p)
print('귀뚜라미',len(CR),'번',CR[:5])
from collections import Counter;print(Counter(k for _,k in LOG))
from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=maximum_filter1d(np.abs(O).max(0),int(.012*SR),mode='wrap');cap=.050
G=uniform_filter1d(np.minimum(1,cap/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');O*=G;print('누른 곳',round(float((G<.99).mean()*100),2),'%')
O*=5.2;pk=.36;O=np.where(np.abs(O)>pk*.6,np.sign(O)*(pk*.6+pk*.4*np.tanh((np.abs(O)-pk*.6)/(pk*.4))),O)
sf.write(sys.argv[2],O.T.astype(np.float32),SR,subtype='PCM_16');print(T,'초 최고',round(20*np.log10(np.abs(O).max()),1),'dB, 이음매 차이',np.abs(O[:,0]-O[:,-1]).max().round(4))
