# python3 -I join.py <이름> <base64를 담은 저장 파일...>  → 이름 (예: a.ivf, b.jpg)
import json,re,base64,sys
s=''
for f in sys.argv[2:]:
    for o in json.load(open(f)):
        for m in re.findall(r'BEGIN([A-Za-z0-9+/=]+?)(?:END)?\s*(?:\n|$)',o.get('text','')): s+=m[:-3] if m.endswith('END') and len(m)%4 else m
open(sys.argv[1],'wb').write(base64.b64decode(s+'='*(-len(s)%4)));print(len(s))
