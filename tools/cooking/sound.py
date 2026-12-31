# 소리: 장면표(film.S)에 맞춰 부드러운 효과음과 잔잔한 음악을 만든다. 장면별 행동은 ACT, 음악은 MOOD에서 고른다.
import sys;sys.argv=[sys.argv[0],'plan']
import film,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt,fftconvolve
SR=44100;T=film.TT;M=int(T*SR);r=np.random.default_rng(11);tt=np.arange(M)/SR
def bp(y,lo,hi,o=2):return sosfiltfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),y)
def nz(n,lo,hi):y=bp(r.normal(size=n),lo,hi);return y/np.sqrt((y**2).mean())
O=np.zeros((2,M))
def put(y,a,g,pan=.5):
  k=int(a*SR)
  if k>=M or k<0:return
  m=min(len(y),M-k);O[0,k:k+m]+=y[:m]*g*np.sqrt(1-pan);O[1,k:k+m]+=y[:m]*g*np.sqrt(pan)
def sh(n,a,d):t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)          # 부드러운 시작, 자연스러운 꼬리
def swell(d,p=1.):n=int(d*SR);return np.sin(np.pi*np.linspace(0,1,n))**p
def bed(a,b,y,g,f=.45):                                                            # 이어지는 소리: 앞뒤로 천천히
  n=int((b-a+f)*SR);t=np.arange(n)/SR;put(y(n)*np.clip(t/f,0,1)**1.5*np.clip((n/SR-t)/f,0,1)**1.5,max(0,a-f*.3),g)
def bub(f0,d,up=1.35):n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*f0*(t+(up-1)*t*t/(2*d)))*np.minimum(1,t/.004)*np.exp(-t/(d*.28))
def bubbles(rate,lo,hi,d0,d1):
  def y(n):
    o=np.zeros(n+SR)
    for _ in range(int(rate*n/SR)):
      z=bub(np.exp(r.uniform(np.log(lo),np.log(hi))),r.uniform(d0,d1))*r.uniform(.2,1);k=r.integers(0,n);o[k:k+len(z)]+=z
    return o[:n]
  return y
def waves(n):t=np.arange(n)/SR;return nz(n,150,1100)*(.3+.7*np.sin(np.pi*t/3.6+.3)**2)
def breeze(n):t=np.arange(n)/SR;return nz(n,180,650)*(.6+.4*np.sin(t*1.3))
def water(n):return nz(n,500,3600)*.45+bubbles(55,500,1900,.02,.06)(n)*1.6
def sizzle(n):
  c=np.zeros(n);k=r.integers(0,n,int(150*n/SR));c[k]=r.exponential(1,len(k));z=bp(c,1800,7000);z/=np.sqrt((z**2).mean())+1e-9;return z*.55+nz(n,2200,6500)*.35
def simmer(n):return bubbles(26,170,620,.04,.11)(n)*1.5+nz(n,200,700)*.16
def purr(n):t=np.arange(n)/SR;return nz(n,70,260)*(.5+.5*np.sin(2*np.pi*23*t))*(.55+.45*np.sin(2*np.pi*.45*t))
def cut(a,g=1):                                                                    # 썰기: 스윽 + 도마에 톡
  n=int(.10*SR);put(nz(n,1500,5000)*swell(.10,1.5)[:n],a-.09,.05*g,.45);n=int(.16*SR);t=np.arange(n)/SR;put((np.sin(2*np.pi*185*t)+.5*np.sin(2*np.pi*410*t)+.25*nz(n,300,1500))*sh(n,.003,.028),a,.17*g,.5)
def rustle(a,d,g,lo=900,hi=4200):n=int(d*SR);t=np.arange(n)/SR;put(nz(n,lo,hi)*swell(d,1.3)[:n]*(.6+.4*np.sin(2*np.pi*9*t+r.uniform(0,6))),a,g,r.uniform(.4,.6))
def pull(a):rustle(a-.55,.6,.05,700,3000);n=int(.22*SR);t=np.arange(n)/SR;put(np.sin(2*np.pi*(150*t-140*t*t))*sh(n,.006,.06),a,.22);rustle(a+.05,.35,.045,300,1800)
def step(a):n=int(.24*SR);put(nz(n,350,2400)*swell(.24,1.2)[:n],a,.055,r.uniform(.42,.58))
def clink(a,g=.05,f=1850):n=int(.5*SR);t=np.arange(n)/SR;put((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.32*t)*np.exp(-t*20))*sh(n,.003,.09),a,g,.55)
def tap(a,g=.12,f=240):n=int(.14*SR);t=np.arange(n)/SR;put((np.sin(2*np.pi*f*t)+.3*nz(n,300,1400))*sh(n,.004,.03),a,g)
def trickle(a,d,g):n=int(d*SR);put(bubbles(48,420,1500,.02,.07)(n)*swell(d,.7)[:n]+nz(n,600,2600)*.10*swell(d,.7)[:n],a,g)
# 장면 이름 → (이어지는 소리, 그 순간의 소리). 시각은 장면이 시작된 뒤 초
ACT={
'd29b83db':lambda a,b:bed(a,b+.5,waves,.050,.9),
'fbaa1dd9':lambda a,b:(bed(a,b,breeze,.022),[step(a+.45+.52*i) for i in range(4)]),
'968143f0':lambda a,b:(bed(a,b,breeze,.020),pull(a+1.15),rustle(a+2.1,.5,.028)),
'14b7aab2':lambda a,b:[cut(a+.55+.47*i,.9+.1*(i%2)) for i in range(6)],
'153a8323':lambda a,b:(bed(a,b,water,.040),rustle(a+1.0,.5,.02,500,2200),rustle(a+1.9,.5,.02,500,2200)),
'9cd9257f':lambda a,b:(bed(a,b,sizzle,.036),[tap(a+.6+.62*i,.055,320) for i in range(4)]),
'fb3b54af':lambda a,b:(bed(a,b,simmer,.060),trickle(a+.35,2.3,.050)),
'27c20460':lambda a,b:(bed(a,b,simmer,.016),trickle(a+.55,1.5,.085),clink(a+2.3,.035)),
'6407a577':lambda a,b:(clink(a+.7,.040),clink(a+2.5,.028,2100)),
'63d097b7':lambda a,b:(bed(a,b,purr,.050,.6),),
'recipe':lambda a,b:clink(a+.4,.020,2350)}
for i,s in enumerate(film.S):
  if s[0] in ACT:ACT[s[0]](film.st[i],film.st[i]+s[1])
ir=r.normal(size=int(.5*SR))*np.exp(-np.arange(int(.5*SR))/SR/.10);ir=bp(ir,250,4000);ir/=np.sqrt((ir**2).sum())
F=np.stack([bp(x,60,7000)+.18*fftconvolve(x,ir)[:M] for x in O]);pk=.22;F=np.tanh(F/pk)*pk   # 갑자기 튀는 소리 눌러 주기
# --- 음악: (빠르기, 조, 화음 진행, 악기). 편마다 다르게 고른다
MOOD={'새해아침':(72,65,[(0,4,7,11),(9,12,16,19),(5,9,12,16),(7,11,14,17)],'piano',3),
'바닷바람':(84,67,[(0,4,7,14),(7,11,14,19),(9,12,16,19),(5,9,12,16)],'uke',5),
'눈오는날':(66,62,[(0,4,7,11),(5,9,12,16),(2,5,9,12),(7,11,14,17)],'bell',7),
'여름텃밭':(92,69,[(0,4,7,9),(5,9,12,14),(2,5,9,12),(7,11,14,16)],'uke',9),
'별밤':(60,60,[(9,12,16,19),(5,9,12,16),(0,4,7,14),(7,11,14,17)],'piano',11)}
def note(k,f,d):
  n=int((d+1.2)*SR);t=np.arange(n)/SR
  if k=='piano':y=sum(a*np.sin(2*np.pi*f*h*(1+.0003*h*h)*t)*np.exp(-t*(1.1+.7*h)) for h,a in enumerate((1,.32,.10,.035),1))
  elif k=='bell':y=np.sin(2*np.pi*f*t)*np.exp(-t*2.4)+.16*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*7)
  else:y=sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*(2.6+1.5*h)) for h,a in enumerate((1,.55,.3,.16,.08),1))
  return y*np.minimum(1,t/.012)*np.clip((n/SR-t)/.3,0,1)
def music(m):
  bpm,key,pr,k,seed=MOOD[m];q=np.random.default_rng(seed);b=60/bpm;o=np.zeros((2,M+4*SR));hz=lambda p:440*2**((p-69)/12)
  def ad(y,t,g,p):
    i=int(max(0,t)*SR);e=min(len(y),o.shape[1]-i);o[0,i:i+e]+=y[:e]*g*np.sqrt(1-p);o[1,i:i+e]+=y[:e]*g*np.sqrt(p)
  bar=0;pen=[0,2,4,7,9,12,14,16];cur=3
  while bar*4*b<T-3.2:
    t0=bar*4*b;c=pr[bar%4];ad(note(k,hz(key+c[0]-24),3.6*b),t0,.34,.45)
    n=int(4.4*b*SR);t=np.arange(n)/SR;pad=sum(np.sin(2*np.pi*hz(key+x-12)*t+i)+.3*np.sin(4*np.pi*hz(key+x-12)*t) for i,x in enumerate(c));ad(pad*np.sin(np.pi*np.linspace(0,1,n))**1.2,t0,.035,.5)
    for j,x in enumerate((0,1,2,3,2,1,2)):ad(note(k,hz(key+c[x]-12),b*.9),t0+(j+1)*b/2+q.normal()*.008,.13+.02*(j%2),.32+.06*x)
    for p in [(0,2),(0,1.5,3),(1,2,3),(0,),(0,2,3)][q.integers(5)]:
      cur=int(np.clip(cur+q.choice([-2,-1,1,2]),0,7));n_=pen[cur]
      if p in(0,2):n_=min(c+tuple(x+12 for x in c),key=lambda x:abs(x-n_))
      ad(note('bell' if k!='bell' else 'piano',hz(key+n_),b*1.3),t0+p*b+q.normal()*.01,.17,.6)
    bar+=1
  e=bar*4*b
  for j,x in enumerate((0,4,7,12)):ad(note(k,hz(key+x-12),2),e+.06*j,.22,.4+.06*j)
  o=o[:,:M];ir2=q.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR/.35);ir2=bp(ir2,250,3500);ir2/=np.sqrt((ir2**2).sum())
  o=np.stack([bp(x,55,4800)+.22*fftconvolve(x,ir2)[:M] for x in o]);return o/np.sqrt((o**2).mean())
if __name__=='__main__':
  m=music('새해아침')*.030;le=np.sqrt(fftconvolve((F**2).mean(0),np.hanning(int(.4*SR))/np.hanning(int(.4*SR)).sum(),'same').clip(0))
  duck=1-.28*np.clip(le/.03,0,1);y=(m*duck+F)*np.clip(tt/.6,0,1)*np.clip((T-tt)/1.4,0,1);y=y*.8/np.abs(y).max();sf.write('film.wav',y.T,SR)
  print('전체',round(T,2));w=int(.1*SR)
  for i,s in enumerate(film.S):
    a=int(film.st[i]*SR);b=min(M,a+int(s[1]*SR));e=lambda z:20*np.log10(np.sqrt((z[:,a:b]**2).mean())+1e-9);print(s[0],round(film.st[i],2),'효과음',round(e(F),1),'음악',round(e(m),1),'효과음 최고',round(20*np.log10(np.abs(F[:,a:b]).max()+1e-9),1))
