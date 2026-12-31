import sys
from PIL import Image
# usage: python3 save1.py <screenshot path> <name>   (rotates the sideways capture upright and saves img/<name>.png)
p,n=sys.argv[1],sys.argv[2]
im=Image.open(p).convert('RGB').rotate(-90,expand=True); im.save(f'/home/claude/work/sg/img/{n}.png'); print(n,im.size)
