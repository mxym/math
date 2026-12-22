from itertools import product
from math import comb
from pathlib import Path
def roles(k):return [(u,t,v)for u,t,v in product(range(k),repeat=3)if 6*u+7*t+8*v<=8*(k-26)and(2*u+4*t+v-k+1)%5==0]
for k in (30,32):
 pos=[];r0=[]
 for u,t,v in roles(k):
  d=4*u+3*t+2*v-2*(k-26)
  if d==0:r0.append((u,t,v))
  if d>0 and 2*comb(u+t,2)+6*comb(t,2)>=6*(8*d//5):pos.append((u,t,v))
 assert pos==([]if k==30 else[(0,5,1),(1,6,0)])
 if k==32:
  assert set(r for r in roles(k)if r[1]>=4 and (4*r[0]+3*r[1]+2*r[2]<=12 or r in pos))=={(0,4,0),(0,5,1),(1,6,0)}
  assert not any(r[0]>=7 for r in roles(k)if 4*r[0]+3*r[1]+2*r[2]<=12 or r in pos)
 for p,q in product(r0,repeat=2):
  if p[0]and q[0]:assert 2*(k-sum(p)-sum(q))>32+4*min(sum(p[:2])-1,sum(q[:2])-1)
 assert all(t>=2 or v>=2 for u,t,v in r0 if u==0)
for k,N in [(28,26),(29,28)]:
 # one negative, k-1 positives, general weighted modular solution at its anchor.
 h=[k-1-t-v-g for t,v,g in product(range(k),repeat=3)if 4*t+8*v+6*g<=8*(k-26)and(t+2*v+4*g-2*(k-1))%5==0]
 assert min(h)==(23 if k==28 else 22)
hp=[(u,t,v)for u,t,v in product(range(10),repeat=3)if 6*u+7*t+8*v<=24 and (2*u+4*t+v-27-16)%5==0];assert hp==roles(29)
for file in ('line.py','five.py','stars.py'):
 p=Path(__file__).with_name(file);exec(compile(p.read_text(),str(p),'exec'),{'__file__':str(p)})
print('Stock32 impossible; stock30 has only multiples of five on every ray.')
