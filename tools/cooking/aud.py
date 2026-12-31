import sys;sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/kit')
import numpy as np,soundfile as sf,math,subprocess
from snd import SR,G,fx,music
from scipy.signal import butter,sosfiltfilt
D=[3.8,2.7,3.3,3.4,2.8,3.5,4.6,2.9,5.2];st=[];x=0
for d in D:st.append(x);x+=d-.17
T=x+.17;M=int(T*SR);r=np.random.default_rng(2);t=np.arange(M)/SR
def band(lo,hi):return sosfiltfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),r.normal(size=M))
def env(a,b,f=.35):return np.clip((t-a)/f,0,1)*np.clip((b-t)/f,0,1)
def nz(y):return y/np.abs(y).max()
f=np.zeros(M)
f+=nz(band(180,1500))*env(0,st[1]+.5,.7)*(.35+.65*np.sin(np.pi*t/3.2+.4)**2)*.17   # waves
f+=nz(band(200,700))*env(st[1],st[3],.8)*.05
siz=nz(band(3200,9000))*(.6+.4*nz(band(4,14)));f+=siz*env(st[4],st[5]+.1)*.05
f+=nz(band(250,900))*np.clip(nz(band(5,11)),0,1)*env(st[5],st[6]+.2)*.5   # simmer
def add(a,n,g):
  z=fx(n);k=int(a*SR);m=min(len(z),M-k);f[k:k+m]+=z[:m]*.12*g*G.get(n,1)
for i in range(4):add(st[1]+.35+i*.5,'crunch',.5)
add(st[2]+.6,'grass',1.1);add(st[2]+1.5,'crunch',.7);add(st[2]+1.9,'cloth',.6)
for i in range(6):add(st[3]+.5+i*.45,'wood',.75)
for i in range(4):add(st[4]+.4+i*.55,'soft',.5)
add(st[5]+.35,'pour',.9)
for q in (.9,1.5,2.0,2.7):add(st[5]+q,'plop',.35)
add(st[6]+.6,'plate',.5);add(st[6]+2.0,'spark',.35);add(st[7]+1.0,'sip',.6);add(st[8]+.35,'spark',.5)
f*=3.2;m=music(2,M,.5);m=m/np.abs(m).max()*.34
y=(np.atleast_2d(m)+f)*np.clip((T-t)/1.0,0,1)*np.clip(t/.25,0,1);y=y/max(1,np.abs(y).max()/.95)
sf.write('film.wav',y.T,SR);print(T,np.sqrt((f**2).mean()),np.sqrt((m**2).mean()))
