# 단팥죽 Claude 방식 소리: 자세가 바뀌는 순간에 맞춘다
import sys;sys.argv=['x','plan']
src=open('/home/claude/recipe/sound.py').read().split('# 장면 이름')[0].replace('import film,','import ')
def make(n,T,fn):
  ns={};exec(src.replace('T=film.TT','T=%f'%T),ns);fn(ns);ns['sf'].write(f'cl/{n}.wav',ns['O'].T*2.2,ns['SR'])
def A(n):
  n['bed'](0,7,n['breeze'],.030)
  for t in(.9,1.45,2.5,3.1,4.05,4.55):n['rustle'](t-.08,.26,.030,700,3000)
  n['rustle'](4.85,.7,.034,500,2400);n['bed'](5.2,7,n['purr'],.045,.5)
def B(n):
  n['bed'](0,7,n['simmer'],.050)
  for k in range(4):n['rustle'](.1+k*.7,.5,.014,500,2000)
  for t in(2.55,3.35,4.95):n['tap'](t,.07,260)
def C(n):
  n['bed'](0,4.0,n['simmer'],.014);n['clink'](.25,.03);n['clink'](1.0,.022,2100);n['clink'](3.2,.022,2100);n['tap'](4.38,.05,420);n['bed'](6.5,9.6,n['purr'],.055,.5)
make('A',7.0,A);make('B',7.0,B);make('C',9.6,C)
