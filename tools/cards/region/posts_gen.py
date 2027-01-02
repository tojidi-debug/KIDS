import sys,os,importlib
R='/home/claude/tojidi-debug/kids/tools/cards'; sys.path.insert(0,R)
from PIL import Image
import mk10
from mk10 import card,cover
_F=mk10.F; COL={'f':(232,138,120,240),'c':(126,160,120,235),'g':(190,150,200,240)}
D=((700,420),(800,740)); A=(700,420); POS={}
GPT=set('cj_f2_4 cj_f2_5 cj_f2_0 cj_c2_3 cj_c2_4 cj_c2_5 cj_c2_0 cj_g2_4 cj_g2_5 cj_g2_0'.split())
TL=lambda n:'Gemini' if n.startswith(('mg_g2','mg_f','sd_','is_','pc_','gw_')) else 'ChatGPT' if (n in GPT or n.startswith(('sc_','gs_','mg_'))) else 'Gemini'
def run(dirn,place,keys):
    os.chdir(dirn); sys.path.insert(0,dirn)
    P=importlib.import_module('data').P
    if os.path.exists('pos.py'): exec(open('pos.py').read(),{'POS':POS,'A':A})
    sys.path.insert(0,R+'/region'); import samecheck
    for k in keys:
        r=samecheck.problems(dirn,k)
        if r and not os.environ.get('SAME_OK'): print(k,'멈춤: 장소 그림이 서로 같아 보임. 다시 그릴 것',r); continue
        reg,title,L=P[k]; sr='카카오맵 외 (2026.12)' if k[3]!='g' else ('카카오맵, 서울시 자료 (2026.12)' if k.startswith('cj_') else '카카오맵, 한국관광공사 외 (2026.12)')
        if k.startswith(('mg_','sd_','is_','pc_','gw_')): sr='카카오맵 외 (2027.01)'
        for i,(n,tags,addr,rows,bub,lab,tip) in enumerate(L,1):
            s=f'img/{k}_{i}.jpg'
            if not os.path.exists(s): continue
            mk10.F=(lambda z,n=n:_F((50 if len(n)>=10 else 54 if len(n)>=9 else 60) if z==74 else z)) if len(n)>=8 else _F
            a,b=POS.get((k,i),D); card(s,f'out/{k}_{i}.jpg',tags,n,addr,'알아두기',rows,bub,lab,a,b,None,TL(f'{k}_{i}'),sr,tip=tip)
        mk10.F=_F; s=f'img/{k}_0.jpg'
        if os.path.exists(s): cover(s,f'out/{k}_0.jpg',reg,title,'',TL(f'{k}_0'),COL[k[3]],[x[0] for x in L],place=place); print(k,'cover',getattr(cover,'last',None))
        p=Image.new('RGB',(3*540,2*675),'white')
        for j in range(6):
            x=f'out/{k}_{j}.jpg'
            if os.path.exists(x): p.paste(Image.open(x).resize((540,675)),(j%3*540,j//3*675))
        p.save(f'sheet_{k}.jpg',quality=85)
if __name__=='__main__': run(sys.argv[1],sys.argv[2],sys.argv[3:])
