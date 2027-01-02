# 한 묶음의 장소 그림이 서로 같은 배경(건물, 식탁)인지 검사. python3 samecheck.py <작업폴더> <묶음> ... → 같으면 끝남 코드 1
import sys,itertools,cv2,numpy as np
LIM=60   # 겹치는 특징점이 이보다 많으면 같은 배경으로 본다
def feat(p):
    im=cv2.imread(p,0)
    if im is None: return None
    im=cv2.resize(im,(540,675)); m=np.zeros_like(im); m[int(675*.42):]=255
    return cv2.SIFT_create(1500).detectAndCompute(im,m)
def score(a,b):
    if a[1] is None or b[1] is None: return 0
    g=[x for x,y in (q for q in cv2.BFMatcher().knnMatch(a[1],b[1],k=2) if len(q)==2) if x.distance<.72*y.distance]
    # 같은 자리에 있는 것만 센다(같은 구도)
    return sum(np.hypot(*(np.array(a[0][x.queryIdx].pt)-np.array(b[0][x.trainIdx].pt)))<25 for x in g)
LAY=.62  # 그림 가운데(건물 자리)의 색과 배치가 이보다 닮으면 같은 장소처럼 보인다
def mid(p):
    im=cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2LAB).astype(np.float32);h=im.shape[0]
    return cv2.resize(im[int(h*.42):int(h*.72)],(36,14),interpolation=cv2.INTER_AREA)
def lay(a,b): return float(np.mean([np.corrcoef(a[...,i].ravel(),b[...,i].ravel())[0,1] for i in range(3)]))
def problems(d,k):
    # 묶음 안에서 같은 배경이거나 배치가 너무 닮은 쌍. 표지(0)는 같은 배경만 본다
    import os
    I=[i for i in (1,2,3,4,5,0) if os.path.exists(f'{d}/img/{k}_{i}.jpg')]
    F={i:feat(f'{d}/img/{k}_{i}.jpg') for i in I}; V={i:mid(f'{d}/img/{k}_{i}.jpg') for i in I}; r=[]
    for i,j in itertools.combinations(I,2):
        s=score(F[i],F[j]); l=lay(V[i],V[j])
        if s>LIM: r.append((i,j,'같은 배경',int(s)))
        elif 0 not in (i,j) and l>LAY: r.append((i,j,'배치가 닮음',round(l,2)))
    return r
def check(d,k):
    F={i:feat(f'{d}/img/{k}_{i}.jpg') for i in (1,2,3,4,5,0)}; F={i:f for i,f in F.items() if f}
    return [(i,j,int(s)) for i,j in itertools.combinations(F,2) if (s:=score(F[i],F[j]))>=0]
if __name__=='__main__':
    bad=0
    for k in sys.argv[2:]:
        r=problems(sys.argv[1],k); bad|=bool(r); print(k,'다시 그리기: '+str(r) if r else '통과')
    sys.exit(bad)
