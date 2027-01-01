# 음악 + 겨울바람, 연 종이 펄럭임, 강아지 발소리(작게). python3 snd6.py 영상 out 분위기
import sys,subprocess as sp,numpy as np,soundfile as sf
V,OUT,MD=sys.argv[1:4];T=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V]));SR=44100;M=int(T*SR)
src=open('sound.py').read();a=sys.argv;sys.argv=['x','plan'];h=src.split('# 장면 이름')[0].replace('import film,','import ').replace('T=film.TT','T=%f'%T);ns={};exec(h,ns);exec(src[src.index('# --- 음악'):].split("if __name__")[0],ns);bp=ns['bp']
m=ns['music'](MD);q=np.random.default_rng(2);t=np.arange(M)/SR;n=q.normal(size=M);S=np.sin
wind=bp(n,180,900);wind/=wind.std();wind*=.55+.45*S(2*np.pi*.17*t)*S(2*np.pi*.11*t+1)
fl=bp(q.normal(size=M),1200,5200);fl/=fl.std();fl*=np.clip(S(2*np.pi*1.15*2*t),0,1)**3*(.5+.5*S(2*np.pi*.23*t))
paw=np.zeros(M);k=bp(q.normal(size=9000),300,2200);k/=k.std();e=np.exp(-np.arange(9000)/1500)*np.minimum(np.arange(9000)/300,1)
for x in np.arange(.35,T-.4,.8):i=int(x*SR);paw[i:i+9000]+=(k*e)[:len(paw[i:i+9000])]
y=m*.030+np.stack([wind*.0075+fl*.0045+paw*.006]*2);y*=np.clip(t/.4,0,1)*np.clip((T-t)/1.2,0,1);sf.write('s6.wav',(y*.8/np.abs(y).max()).T,SR)
sp.run(['ffmpeg','-v','error','-y','-i',V,'-i','s6.wav','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=9','-ar','44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
