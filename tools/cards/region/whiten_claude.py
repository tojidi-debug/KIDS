# Claude 시안: 종이색을 하얗게, 눈과 벽은 맑게, 선은 또렷하게
import sys; sys.path.insert(0,'/home/claude/ms')
import numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter as gf
for i in range(6):
    a=np.asarray(Image.open(f'/home/claude/ms/img/sd_g1_{i}.jpg').convert('RGB')).astype(np.float32)
    s=np.median(a[:300].reshape(-1,3),0); b=np.clip(a/s,0,1)
    l=b.mean(2,keepdims=True)
    b=np.clip((b-.03)/.97,0,1)**1.06                      # 살짝 깊게
    g=b.mean(2,keepdims=True); b=np.clip(g+(b-g)*1.22,0,1) # 색 살리기
    y=b.mean(2); d=(y-gf(y,1.2))*.9+(y-gf(y,14))*.22; b=np.clip(b+d[...,None],0,1)   # 선과 입체감
    lo=b.min(2,keepdims=True); t=np.clip((lo-.885)/.075,0,1); t=t*t*(3-2*t); b=b*(1-t)+t
    Image.fromarray((b*255).astype(np.uint8)).save(f'cl/img/sd_g1_{i}.jpg',quality=95)
