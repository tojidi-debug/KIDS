import sys,os
sys.path.insert(0,'/home/claude/kids/tools/cards'); os.chdir('/home/claude/cc')
from PIL import Image
import mk10
from mk10 import card,cover
from data import P
_F=mk10.F; COL={'f':(232,138,120,240),'c':(126,160,120,235),'g':(190,150,200,240)}
D=((700,420),(800,740)); A=(700,420); POS={}; GEM={n:'Gemini' for n in 'cc_f1_5 cc_f1_0 cc_g1_0 cc_g1_1 cc_g1_2 cc_g1_3 cc_g1_4 cc_g1_5 cc_f2_4 cc_f2_5 cc_f2_0 cc_g2_4 cc_g2_5 cc_g2_0'.split()}
if os.path.exists('pos.py'): exec(open('pos.py').read())
def make(k):
    reg,title,L=P[k]; sr='카카오맵, 구글지도 외 (2026.12)' if k[3]!='g' else '카카오맵, 한국관광공사 (2026.12)'
    for i,(n,tags,addr,rows,bub,lab,tip) in enumerate(L,1):
        s=f'img/{k}_{i}.webp'
        if not os.path.exists(s): continue
        mk10.F=(lambda z:_F((50 if len(n)>=10 else 54 if len(n)>=9 else 60) if z==74 else z)) if len(n)>=8 else _F
        a,b=POS.get((k,i),D); card(s,f'out/{k}_{i}.jpg',tags,n,addr,'알아두기',rows,bub,lab,a,b,None,GEM.get(f'{k}_{i}','ChatGPT'),sr,tip=tip)
    mk10.F=_F; s=f'img/{k}_0.webp'
    if os.path.exists(s): cover(s,f'out/{k}_0.jpg',reg,title,'',GEM.get(f'{k}_0','ChatGPT'),COL[k[3]],[x[0] for x in L],place='강원 춘천')
    p=Image.new('RGB',(3*620,2*775),'white')
    for j in range(6):
        x=f'out/{k}_{j}.jpg'
        if os.path.exists(x): p.paste(Image.open(x).resize((620,775)),(j%3*620,j//3*775))
    p.save(f'sheet_{k}.jpg',quality=88)
for k in sys.argv[1:]: make(k)
