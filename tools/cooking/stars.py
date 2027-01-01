# 시안 1에서 별만 줄인다. 하늘만 고르고(지붕, 소나무, 바다 제외) 밝은 점을 지운 뒤 몇 개만 되돌린다
import cv2,numpy as np
i=cv2.imread('장작불 시안 1.png');H,W=i.shape[:2];h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV)
blue=((h[...,0]>100)&(h[...,0]<130)&(h[...,1]>110)).astype(np.uint8)
blue=cv2.morphologyEx(blue,cv2.MORPH_CLOSE,np.ones((15,15)));n,l,st,_=cv2.connectedComponentsWithStats(blue);sky=(l==l[60,W//2]).astype(np.uint8);sky[676:]=0
sky=cv2.erode(sky,np.ones((7,7)))
g=i.max(2).astype(np.float32);bg=cv2.medianBlur(i,31).max(2).astype(np.float32);d=((g-bg>13)&(sky>0)).astype(np.uint8)
n,l,st,c=cv2.connectedComponentsWithStats(d);S=[k for k in range(1,n) if st[k,4]<900];print('점',len(S))
m=cv2.dilate(np.isin(l,S).astype(np.uint8),np.ones((7,7)))
clean=cv2.inpaint(i,m,5,cv2.INPAINT_TELEA)
r=np.random.default_rng(8);gr=(r.normal(0,1.6,(H,W,1))).astype(np.float32);mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]
clean=(clean+gr*mm).clip(0,255).astype(np.uint8)
# 남길 별: 밝고 큰 것부터, 서로 떨어지게
S.sort(key=lambda k:-st[k,4]*g[l==k].max());K=[]
for k in S:
  if len(K)>=26:break
  if all(np.hypot(*(c[k]-c[j]))>118 for j in K):K.append(k)
keep=cv2.GaussianBlur(cv2.dilate(np.isin(l,K).astype(np.uint8),np.ones((9,9))).astype(np.float32),(0,0),1.5)[...,None]
o=(clean*(1-keep)+i*keep).astype(np.uint8);cv2.imwrite('장작불 기준 그림.png',o);cv2.imwrite('sky_clean.png',clean);cv2.imwrite('sky_mask.png',sky*255)
import json;json.dump([[round(float(x),1) for x in c[k]]+[int(st[k,4])] for k in K],open('stars.json','w'));print('남긴 별',len(K))
cv2.imwrite('/tmp/cs/st.jpg',np.hstack([cv2.resize(i,(600,1067)),cv2.resize(o,(600,1067))]))
