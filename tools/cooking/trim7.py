import subprocess as sp,numpy as np
from scipy.ndimage import gaussian_filter
E={'A':[0,2.5,5,7.5,10],'B':[0,2.5,5,7.45833,10],'C':[0,2.45833,4.95833,6.95833,10]}
# (컷,앞,뒤) / 별밤 1번 컷은 위쪽 유성이 안 보이게 아래 84%만 확대
P={'B':[(1,.2,.2),(2,.3,.3),(3,.1,.2),(4,.3,.6)],'A':[(1,.2,.1),(2,.4,.5),(3,.2,.1),(4,.1,.1)],'C':[(1,.3,.1),(2,.3,.3),(3,0,.1),(4,0,0)]}
for n,L in P.items():
  p=f'ep7/g{n}.mp4';e=E[n];f='';t=0
  if n=='C':
    R=sp.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;V=np.frombuffer(R,np.uint8).reshape(-1,1280,720,3).copy()
    yy,xx=np.mgrid[0:1280,0:720]
    M=(((xx-350)/170)**2+((yy-930)/70)**2<1).astype('float32')
    for k in range(59,119):
      a=V[k].astype('float32');m=M*np.clip((a[...,0]-a[...,1]-14)/14,0,1)*np.clip((a[...,0]-170)/30,0,1);m=gaussian_filter(m,1.2)[...,None]
      q=a.copy();g=(a[...,0]-a[...,1]);q[...,1]+=g*.62;q[...,2]+=(a[...,0]-a[...,2])*.05-6;V[k]=(a*(1-m)+q*m).clip(0,255).astype('uint8')
    sp.run('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 24 -i - -i ep7/gC.mp4 -map 0:v -map 1:a -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p -c:a copy ep7/gC2.mp4'.split(),input=V.tobytes(),check=True);p='ep7/gC2.mp4'
  for k,(i,a,b) in enumerate(L):
    s,q=e[i-1]+a,e[i]-b;t+=q-s;x=',crop=604:1074:58:206,scale=720:1280:flags=lanczos,setsar=1' if (n,i)==('C',1) else ''
    f+=f'[0:v]trim={s:.4f}:{q-.005:.4f},setpts=PTS-STARTPTS{x}[v{k}];[0:a]atrim={s:.4f}:{q:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03[a{k}];'
  f+=''.join(f'[v{k}][a{k}]' for k in range(len(L)))+f'concat=n={len(L)}:v=1:a=1[v][a]'
  sp.run(['ffmpeg','-v','error','-y','-i',p,'-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-crf','13','-preset','veryfast','-c:a','aac','-b:a','256k',f'ep7/t{n}.mp4'],check=True);print(n,round(t,2))
