# 노트북이 저절로 열리는 부분(141번째 프레임부터)을 닫힌 노트북 화면으로 덮는다
import cv2,numpy as np,os
os.makedirs('fx',exist_ok=True)
REF=cv2.imread('fa/139.png').astype(np.float32)
m=np.zeros((1280,720),np.float32)
cv2.fillPoly(m,[np.int32([(345,918),(395,880),(425,800),(470,770),(719,770),(719,1000),(470,1000),(420,985),(372,945)])],1.)
m2=m.copy()
cv2.fillPoly(m2,[np.int32([(345,918),(375,760),(700,745),(719,1000),(372,945)])],1.)
m=cv2.GaussianBlur(m,(0,0),5)[...,None]; m2=cv2.GaussianBlur(m2,(0,0),5)[...,None]
for i in range(1,241):
    f=cv2.imread(f'fa/{i:03d}.png')
    k=m2 if 141<=i<=149 else m
    if i>=141: f=(f*(1-k)+REF*k).astype(np.uint8)
    cv2.imwrite(f'fx/{i:03d}.png',f)
