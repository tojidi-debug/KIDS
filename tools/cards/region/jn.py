import sys,re,json,base64,glob,os,io
from PIL import Image
# usage: jn.py key [n newest files]; imgs 1..5 then cover 0
key=sys.argv[1]; n=int(sys.argv[2]); order=[1,2,3,4,5,0] if len(sys.argv)<4 else [int(x) for x in sys.argv[3].split(',')]
D='/tmp/claude-tool-results/7d59e760-002e-51ff-b903-de11106fad9b/'
fs=sorted([f for f in glob.glob(D+'*') if f.endswith(('.txt','.json'))],key=os.path.getmtime)[-n:]
s='';last=0
for f in fs:
    J=json.load(open(f))
    for b in J:
        t=b.get('text','')
        m=re.search(r'^\[javascript_tool:javascript_exec\] (\d+)( of (\d+))?$',t.strip())
        if m: k=int(m[1]); assert k==last+1,(f,k,last); last=k; tot=m[3]
        m=re.search(r'BEGIN(.*)END',t,re.S)
        if m: s+=re.sub(r'\s','',m[1])
        elif 'timeout' in t or 'ALL' in t: print(t[:200])
print('chunks',last,tot)
for i,p in zip(order,s.split('|')):
    im=Image.open(io.BytesIO(base64.b64decode(p+'='*(-len(p)%4)))); im.load(); im.save(f'img/{key}_{i}.webp',lossless=True); print(i,im.size)
