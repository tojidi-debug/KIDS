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
  O[c]+=noise(lambda f:np.exp(-((np.log2(np.maximum(f,1)/130))/1.1)**2))*fl*.011
  O[c]+=noise(lambda f:np.exp(-((np.log2(np.maximum(f,1)/900))/1.3)**2))*fl*.0045
sos=lambda a,b:butter(2,[a,b],'band',fs=SR,output='sos')
def crack(big):
  n=int(r.uniform(.012,.03)*SR) if not big else int(r.uniform(.05,.12)*SR);t=np.arange(n)/SR
  lo,hi=(r.uniform(900,1800),r.uniform(4500,8500)) if not big else (r.uniform(300,600),r.uniform(2600,4200))
  y=sosfilt(sos(lo,hi),r.normal(size=n))*np.exp(-t/(n/SR/5));y*=np.minimum(1,t/.0004);y/=np.abs(y).max()+1e-9
  if big:y+=.55*np.sin(2*np.pi*r.uniform(150,260)*t)*np.exp(-t/.018)
  return y
# 타닥타닥: 몇 번씩 몰려서 나고, 사이는 조용하다
t=0
while t<T:
  n=r.integers(2,10);s=t;p=r.uniform(.35,.65)
  for _ in range(n):add(crack(False),s,min(.16,r.lognormal(-3.3,.65)),np.clip(p+r.normal(0,.08),.1,.9));s+=r.exponential(.085)
  if r.random()<.30:add(crack(True),s+r.uniform(0,.3),r.uniform(.06,.15),p)
  t=s+r.gamma(1.6,.42)
for _ in range(int(T*5)):add(crack(False),r.uniform(0,T),r.lognormal(-4.9,.5),r.uniform(.25,.75))   # 아주 작은 잔불
# 바람: 어쩌다 한 번
w=[noise(lambda f:np.exp(-((np.log2(np.maximum(f,1)/320))/.9)**2)) for _ in(0,1)];k=0
t=18
while t<T-12:
  d=r.uniform(7,11);i=int(t*SR);n=int(d*SR);e=np.sin(np.pi*np.linspace(0,1,n))**2*.011
  for c in(0,1):O[c,i:i+n]+=w[c][i:i+n]*e
  t+=d+r.uniform(28,50)
# 귀뚜라미: 아주 작게, 가끔
t=9
while t<T-6:
  f=r.uniform(4100,4400);p=r.choice([.2,.8]);g=r.uniform(.0035,.006)
  for j in range(r.integers(3,7)):
    for q in range(3):
      n=int(.022*SR);x=np.arange(n)/SR;add(np.sin(2*np.pi*f*x)*np.sin(np.pi*np.linspace(0,1,n))**2,t+j*.62+q*.034,g,p)
  t+=r.uniform(16,34)
rms=np.sqrt((O**2).mean());O*=10**(-27/20)/rms;pk=.42;O=np.where(np.abs(O)>pk*.6,np.sign(O)*(pk*.6+pk*.4*np.tanh((np.abs(O)-pk*.6)/(pk*.4))),O)
sf.write(sys.argv[2],O.T.astype(np.float32),SR,subtype='PCM_16');print(T,'초 최고',round(20*np.log10(np.abs(O).max()),1),'dB, 이음매 차이',np.abs(O[:,0]-O[:,-1]).max().round(4))
