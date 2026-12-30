from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd,ceil
import hashlib,runpy,json,sys
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]).resolve();sys.argv=[str(src)]+sys.argv[2:];e=runpy.run_path(str(src))
r,k,o,N,T,J,a,v=[e[s]for s in ('r','k','o','N','T','gg','a','v')]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))%7
neg=lambda x:tuple((-a)%7 for a in x)
A=[v0 for v0 in product(range(7),repeat=6)if dot(v0,v0)==4];x=(2,0,0,0,0,0);assert len(A)==16856
def rel(x,y):return 7 if x==y else(8 if x==neg(y)else dot(x,y))
rx=[rel(x,y)for y in A];rep=[A[rx.index(j)]for j in range(9)];seeds={0:[0,28284,0,-20000,20000,0,-28284,1000000,-1000000],5:[36,36,-50,-7,-7,-50,36,2100,2100],7:[0,0,2,1,-1,-2,0,48,-48],8:[1]*9}
C=[]
for y in rep:
 c=[[0]*9 for j in range(9)]
 for z,l in zip(A,rx):c[l][rel(z,y)]+=1
 C.append(c)
K={}
for i,s in seeds.items():
 q=[sum(row[l]*s[j]*s[l]for j,row in enumerate(c)for l in range(9))for c in C]
 z=gcd(*q);q=[x//z for x in q];par=1 if i in (5,8)else -1
 assert q[7]>0 and q==[par*q[j]for j in (0,6,5,4,3,2,1,8,7)];K[i]=(q,par)
assert set(a)==set(range(9))|{10}
def kernel(t,m,d):
 x=F(t,18);p,z=F(1),x
 if not m:return p
 for j in range(1,m):p,z=z,((2*j+d-2)*x*z-j*p)/(j+d-2)
 return z
def put(i,m,d):
 q,par=K[i];assert (-1)**m==par
 h=lambda t:kernel(t,m,d)
 row=N+2*sum(h(t)*F(q[t%7],q[7])*z for t,z in a.items())
 for t in (3,4,10):
  row+=2*h(t)*F(q[7 if t%7==4 else 8]-q[t%7],q[7])*v['c',t]
 return row
expect={31:(16,-2644,55675),30:(16,-2571,56657),29:(18,-2429,58442),28:(20,-2256,60146),27:(21,-2110,61771)};total=0
for d,res in expect.items():
 for goal,endpoint in zip(('J','hiN','T'),res):
  zz=json.loads((P/f'selected-{d}-{goal}.json').read_text());assert (zz['goal'],zz['allow'])==(goal,'kw')
  y=F(zz['floor']);val=y*o;assert ceil(y)==endpoint
  seen=set()
  for t,key,w in zz['terms']:
   assert (t,key)not in seen;seen.add((t,key));w=F(w);assert w and(t=='e'or(t=='i'and w>0))
   if key.startswith('scheme/'):
    _,ki,di,mi=key.split('/');assert int(di)==d;z=put(int(ki),int(mi),d)
   elif key=='atleast14':z=J-14*o
   else:z=(k if t=='e'else r)[key]
   val+=w*z
  assert len(val)==221 and val=={'J':J,'T':T,'hiN':-N}[goal]
  total+=len(seen);print(d,goal,endpoint,len(seen),flush=True)
assert total==sum([179,176,179,179,172,178,179,171,178,178,171,178,178,171,163]);print('PASS',total,'exact source terms')
