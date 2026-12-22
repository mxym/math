"""Character-compressed rank48 two physical Hoffman axes in the M52 branch."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from collections import defaultdict,Counter
from functools import cache
from math import isqrt,gcd
from flint import fmpq_mat as Q
import sys,json
p=PUBLIC
sys.path.insert(0,str(p/'user/unpublished-neighbor-sieve/shared-norm-18'))
from higher_moments import projections,SHIFTS,GRAM,dot,times
SRC={};exec((p/'hoff-source.py').read_text().split('def main():')[0],SRC)
SRC['illegal']={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,35),(3,37)}
basic=SRC['basic'];harm=SRC['harmonic'];s=int(sys.argv[1]);g=9*s-44
def mul(x,y):return ((x[0]*y[0]-x[1]*y[1])%7,(x[0]*y[1]+x[1]*y[0])%7)
norm=lambda v:(v[0]**2+v[1]**2)%7
C=defaultdict(list)
for v in product(range(7),repeat=2): C[norm(v)].append(v)
CHI={(0,0):0}
for k in range(1,7):
 v=min(C[k])
 for i in range(8):
  assert v not in CHI;CHI[v]=(-1)**i;v=mul(v,(2,2))
assert len(CHI)==49
def translate(z,x,y):
 a,t,d,e=z;aa=a+2*(x+y);l=(aa+4)//9
 return (aa-9*l,t+22*(x*x+y*y)+2*s*x*y+2*(x*d+y*e)-22*aa*l+99*l*l,d+22*x+s*y-22*l,e+s*x+22*y-22*l)
qt=lambda a,t:9*t-11*a*a
@cache
def can(z):
 r=[translate(z,x,y)for x,y in product(range(-3,4),repeat=2)]
 if not all(basic(*v[:2])for v in r):return None
 r += [(-a,t,-d,-e)for a,t,d,e in r]
 r += [(a,t,e,d)for a,t,d,e in r]
 return min(r,key=lambda v:(qt(*v[:2]),v))
def phase(w,scale,reflect):
 x=(w[0]+5*w[1])*pow(scale,-1,7)%7;y=(w[2]+5*w[3])*pow(scale,-1,7)%7
 return x,(-y)%7 if reflect else y
P={(sh,N):projections(sh,N)for sh in [None,*SHIFTS]for N in (1,2,3)}
keys=sorted(set.union(*(set(D)for D in P.values())))
by=defaultdict(list);atoms=set()
for a,t in keys:
 if not basic(a,t)or not qt(a,t)%7:continue
 D=[d for d in range(-isqrt(22*t),isqrt(22*t)+1)if (d-4*a)%7==0]
 if (a,t)==(2,32):D=[d for d in D if d in (1,8)]
 if (a,t)==(2,30):D=[d for d in D if d in (1,8,15)]
 for d,e in product(D,repeat=2):
  x,y=9*d-22*a,9*e-22*a
  if 154*(x*x+y*y)-2*g*x*y>(154*154-g*g)*qt(a,t):continue
  k=can((a,t,d,e))
  if k is not None:atoms.add(k);by[a,t].append((d,e,k))
O=sorted(atoms);ix={v:i for i,v in enumerate(O)}
def sel(a,t,f):
 w=Counter()
 for d,e,z in by[a,t]:
  c=f(d,e)
  if c:w[ix[z]]+=c
 return w
Er=[sel(2,32,lambda d,e:1)]
def sub(z,x,f=1):
 z=z.copy()
 for k,w in x.items():z[k]+=f*w
 return z
@cache
def wc(sh,N,reflect,h):
 sc=1 if sh is None else 3;out={}
 for (a,t),W in P[sh,N].items():
  if not by.get((a,t)):continue
  D=Counter()
  for w in W:
   p=phase(w,sc,reflect)
   D[3*dot(w,h)//sc]+=CHI[p]
  out[a,t]=[(z,m)for z,m in D.items()if m]
 return out
def polar(N,sh,reflect,h,k,x,y):
 r=Counter();v2=63*(154*(x*x+y*y)+2*g*x*y)+9*dot(h,times(GRAM,h))
 for (a,t),D in wc(sh,N,reflect,h).items():
  for d,e,z in by[a,t]:
   z1=sum(mult*harm(k,(9*d-22*a)*x+(9*e-22*a)*y+w,v2,2*N)for w,mult in D)
   if z1:r[ix[z]]+=(1+(a!=0))*z1
 return r
H=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2)]
V=[(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(3,1)]
print('s',s,'character orbits',len(O),'slots',sum(map(len,by.values())),flush=True)
targets=[sel(2,32,lambda d,e:(d,e)==(8,8)),sel(2,32,lambda d,e:d==8)]
basis=[]
for k in (2,4,6,8,10,14):
 for sh,f,h,(x,y) in product([None,*SHIFTS],range(2),H,V):
  a,b,c=[polar(N,sh,f,h,k,x,y)for N in (1,2,3)]
  if k==2:Er.extend([sub(b,a,48),sub(c,a,195804)])
  else:
   u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[k]
   Er.append(sub(sub(c,a,-u),b,-v))
 R=[]
 for z in Er:
  d=gcd(*z.values())
  if d:R.append([w//d for w in [z[i]for i in range(len(O))]])
 Er=[]
 for a in range(0,len(R),150):
  U,r=Q(basis+R[a:a+150]).rref();basis=[[U[i,j]for j in range(len(O))]for i in range(r)]
 Piv=[next(j for j,v in enumerate(w)if v)for w in basis]
 ans=[]
 for target in targets:
  v=[F(target[i])for i in range(len(O))]
  for p,w in zip(Piv,basis):
   if v[p]:
    c=v[p];v=[x-c*F(str(y))for x,y in zip(v,w)]
  ans.append([(O[i],str(c))for i,c in enumerate(v)if c])
 print('degree',k,'rank',len(basis),'target remainders',list(map(len,ans)),flush=True)
 if k==14:
  for z in ans:print(z,flush=True)
 if not ans[0]:break
