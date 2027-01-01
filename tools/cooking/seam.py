import cv2,numpy as np
# 이어지는 곳에서 가장 비슷한 두 장을 찾는다. 다 합쳐 24장(1초)만 잘라 정확히 29초
F={}
for i in(7,8,9):
  v=cv2.VideoCapture(f'g{i}.mp4');L=[]
  while 1:
    ok,f=v.read()
    if not ok:break
    L.append(cv2.resize(f,(180,320),interpolation=cv2.INTER_AREA).astype(np.float32))
  F[i]=L;print(i,len(L))
M=34;S=[]
for a,b in((7,8),(8,9),(9,7)):
  C=np.full((M,M),1e9)
  for e in range(M):
    for s in range(M):
      d=np.abs(F[a][len(F[a])-1-e]-F[b][s]);C[e,s]=d[225:300,0:100].mean()*.25+d[110:250,60:180].mean()*1+(d[188:238,125:170].mean()*1.5 if (a,b)!=(8,9) else d[110:160,80:120].mean())
  best={}
  for e in range(M):
    for s in range(M):
      t=e+s
      if t not in best or C[e,s]<best[t][0]:best[t]=(C[e,s],e,s)
  S.append(best);print(a,b,'그대로',C[0,0].round(2),'최선',min(best.values()))
r=min((S[0][x][0]+S[1][y][0]+S[2][Z-x-y][0]+(Z-24)*.02,x,y,Z) for Z in(24,48) for x in range(Z+1) for y in range(Z+1-x))
x,y,Z=r[1:];c=[S[0][x],S[1][y],S[2][Z-x-y]];print(r,c)
st={8:c[0][2],9:c[1][2],7:c[2][2]};en={7:c[0][1],8:c[1][1],9:c[2][1]}
print(' '.join(f'g{i}.mp4:{st[i]/24:.5f}:{(240-en[i])/24:.5f}' for i in(7,8,9)))
# 이음 사이의 밝기 차
for a,b in((7,8),(8,9),(9,7)):print(a,b,(F[a][239-en[a]][120:]-F[b][st[b]][120:]).mean((0,1)).round(2))
