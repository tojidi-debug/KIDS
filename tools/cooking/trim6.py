# 컷을 찾아 [컷번호,앞에서 버릴 초,뒤에서 버릴 초]대로 남긴다
import subprocess as sp,re
def cuts(p):
  o=sp.run(['ffmpeg','-i',p,'-vf',"select='gt(scene,0.2)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
  return [float(x) for x in re.findall(r'pts_time:([\d.]+)',o)]
P={'A':[(1,.6,0),(3,0,0),(4,0,.4)],'B':[(1,.3,.1),(2,.3,.3),(3,.2,.2),(4,0,0)],'C':[(1,0,0),(2,0,0),(3,.1,.1),(4,0,0)]}
for n,L in P.items():
  p=f'ep6/g{n}.mp4';c=cuts(p);print(n,c);z=[x for x in c if x<.6];e=[z[-1] if z else 0]+[x for x in c if x>.6]+[10.0];print(e);f='';t=0
  for k,(i,a,b) in enumerate(L):
    s,q=e[i-1]+a,e[i]-b;t+=q-s
    f+=f'[0:v]trim={s:.4f}:{q-.005:.4f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={s:.4f}:{q:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03[a{k}];'
  f+=''.join(f'[v{k}][a{k}]' for k in range(len(L)))+f'concat=n={len(L)}:v=1:a=1[v][a]'
  sp.run(['ffmpeg','-v','error','-y','-i',p,'-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-crf','13','-preset','veryfast','-c:a','aac','-b:a','256k',f'ep6/t{n}.mp4'],check=True);print(n,round(t,2))
