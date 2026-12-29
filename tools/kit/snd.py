import numpy as np,soundfile as sf,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;H=os.path.dirname(os.path.abspath(__file__))
def bp(y,lo=None,hi=None,o=2):
    if lo:y=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),y)
    if hi:y=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),y)
    return y
G={'stamp': 1.7, 'spark': 0.6, 'frog': 0.8, 'bird': 0.55, 'wind': 0.8, 'type': 0.8, 'splash': 1.1, 'sip': 0.7, 'elev': 0.6}
fx=lambda n:sf.read(f'{H}/fx/{n}.ogg')[0]
nt=lambda m:440*2**((m-69)/12)
rng=np.random.default_rng(5)
def tone(kind,f,d,v):
    n=int((d+.9)*SR);t=np.arange(n)/SR
    if kind=='marimba':y=np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22)+.05*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*50)
    elif kind=='bell':y=np.sin(2*np.pi*f*t)*np.exp(-t*3.2)+.3*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8)+.12*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*14)
    elif kind=='piano':
        y=0
        for i,a in enumerate((1,.42,.16,.07,.03),1):y=y+a*np.sin(2*np.pi*f*i*(1+.0004*i*i)*t+i)*np.exp(-t*(1.4+.55*i)*(f/300)**.4)
    elif kind=='uke':
        P=int(SR/f);b=bp(rng.uniform(-1,1,P),None,3000);y=np.zeros(n);y[:P]=b
        for i in range(P,n,P):
            m=min(P,n-i);q=y[i-P:i];y[i:i+m]=(.5*(q+np.roll(q,1))*.992)[:m]
        y=y*2
    else:y=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*np.exp(-t*9)  # pizz
    return y*np.minimum(1,t/.004)*np.clip((n/SR-t)/.2,0,1)*v
MU={1:('uke','marimba',67),2:('uke','bell',69),3:('piano','bell',64),4:('pizz','marimba',65),5:('piano','piano',62),6:('pizz','marimba',64),7:('piano','bell',60),8:('uke','marimba',70)}
def music(n,N,beat):
    ac,ld_,key=MU[n];r=np.random.default_rng(n*7+1);o=np.zeros((2,N+3*SR))
    def add(y,t,p):
        i=int(t*SR)
        if i<0 or i>=o.shape[1]:return
        m=min(len(y),o.shape[1]-i);o[0,i:i+m]+=y[:m]*np.sqrt(1-p);o[1,i:i+m]+=y[:m]*np.sqrt(p)
    sc=[0,2,4,5,7,9,11];deg=lambda d:key+12*(d//7)+sc[d%7]
    pr=[0,5,3,4,0,2,3,4,3,4,0,5,3,4,0,0];bar=3*beat;bars=int(N/SR/bar)+1;cur=4;end=N/SR-1.6
    for b in range(bars):
        t=b*bar
        if t>end-.2:break
        c=pr[b%16]if t+bar<end else 4
        add(tone(ac if ac!='piano' else 'piano',nt(deg(c)-24),bar*.8,.5),t,.45)
        for q in(1,2):
            for j in(0,2,4):add(tone(ac,nt(deg(c+j)-12),beat*.5,.17),t+q*beat+j*.006,.35+.08*j)
        for p in [(0,1,2),(0,1.5,2),(0,.5,1,2),(0,2)][r.integers(4)]:
            ch=[c+7*z+j for z in(0,1) for j in(0,2,4)];tgt=min(ch,key=lambda x:abs(x-cur-r.integers(-2,3))) if p in(0,) else cur+r.choice([-1,1,2,-2,1]);cur=int(np.clip(tgt,2,12));add(tone(ld_,nt(deg(cur)),beat*.8,.36 if p==0 else .28),t+p*beat+r.normal()*.005,.6)
    for j,d in enumerate((0,2,4,7)):add(tone(ld_,nt(deg(d)),1.4,.3),end+.02*j,.4+.08*j)
    add(tone(ac,nt(key-24),1.4,.5),end,.45)
    o=o[:,:N];o=np.stack([bp(x,70,5200) for x in o]);ir=rng.normal(size=int(.6*SR))*np.exp(-np.arange(int(.6*SR))/SR/.13);ir=bp(ir,250,4500);ir/=np.sqrt((ir**2).sum());o=o+.16*np.stack([fftconvolve(x,ir)[:N] for x in o]);return o/np.sqrt((o**2).mean())
