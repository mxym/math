"""Exact-source fixed physical Hoffman axis with all signed 232 bins."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from collections import defaultdict,Counter
from functools import cache
from math import isqrt
from flint import fmpq_mat as Q
import sys,json
p=PUBLIC
sys.path.insert(0,str(p/'user/unpublished-neighbor-sieve/shared-norm-18'))
from higher_moments import rows,projections,SHIFTS,GRAM,dot,times
from original_site_populations import hp,fourier
SRC={};exec((p/'hoff-source.py').read_text().split('def main():')[0],SRC)
SRC['illegal']={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,35),(3,37)}
basic=SRC['basic'];harm=SRC['harmonic']
raw=rows()
ch=[((1,25),(0,16),8),((1,27),(0,18),9),((1,27),(2,26),2),((0,26),(1,21),8)]
for r in raw:
 for a,b,m in ch:r[b]=r.get(b,0)-m*r.get(a,0)
forms=defaultdict(list)
for x,y in product(range(7),repeat=2):forms[(6*(x*x+y*y))%7].append((x,y))
qt=lambda a,t:9*t-11*a*a
def translate(z,j):
 a,t,d,x,y=z; aa=a+2*j;r=(aa+4)//9
 return (aa-9*r,t+22*j*j+2*j*d-22*aa*r+99*r*r,d+22*j-22*r,x,y)
@cache
def can(z):
 seq=[translate(z,j)for j in range(-3,4)]
 if not all(basic(*u[:2])for u in seq):return None
 seq+=[(-a,t,-d,-x%7,-y%7)for a,t,d,x,y in seq]
 return min(seq,key=lambda u:(qt(*u[:2]),u))
P={(s,n):projections(s,n)for s in [None,*SHIFTS]for n in (1,2,3)}
keys=sorted(set().union(*raw,*(v.keys()for v in P.values()),((0,2*h)for h in range(22)),((3,2*h+11)for h in range(22))))
by=defaultdict(list);atoms=set()
for a,t in keys:
 if not basic(a,t):continue
 q=qt(a,t);R=isqrt(q*154)
 for d in range((22*a-R+8)//9,(22*a+R)//9+1):
  if (d-4*a)%7:continue
  if (a,t)==(2,22) and d not in (1,8,22):continue
  if (a,t)==(2,32) and d not in (1,8):continue
  if (a,t)==(2,30) and d not in (1,8,15):continue
  for x,y in forms[q%7]:
   k=can((a,t,d,x,y))
   if k is not None:atoms.add(k);by[a,t].append((d,x,y,k))
A=sorted(atoms);ix={u:i for i,u in enumerate(A)};n=len(A)
def sel(a,t,f=lambda *_:1):
 r=Counter()
 for d,x,y,k in by[a,t]:
  z=f(d,x,y)
  if z:r[ix[k]]+=z
 return r
tot=lambda a,t:sel(a,t)
def add(*sp):
 r=Counter()
 for w,z in sp:
  for a,b in z.items():r[a]+=w*b
 return r
Er=[];Eb=[]
def eq(r,b=0):Er.append(r);Eb.append(b)
for r in raw:eq(add(*[(F(w,1 if qt(*at)%7==0 else 8),tot(*at))for at,w in r.items()]))
eq(tot(0,0),1);eq(tot(2,22),52)
eq(sel(2,22,lambda d,*_:int(d==22)),1)
for x,y in forms[6]:eq(sel(2,32,lambda d,u,v:int((u,v)==(x,y))),1)
print('atoms',n,'slots',sum(map(len,by.values())),flush=True)
for de in (0,4,6,8,10,12,14,16):
 for fr in fourier(42,de):
  z=[]
  for h,sec,m in [(h,'G',fr[h])for h in range(22)if fr[h]]+[(7*h,'C',fr[22+h])for h in range(4)if fr[22+h]]:
   for a,t in [(0,2*h),(3,2*h+11)]:
    if sec=='C' and qt(a,t)%7:continue
    if by.get((a,t)): z.append((m*(1+(a!=0)),sel(a,t,lambda d,*_:hp(de,9*d-22*a,9*154*2*h,44))))
  if z:eq(add(*z))
G=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for t in (1,-1)]
H=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2)]
def phase(w,scale,g):
 x=tuple((w[i]+5*w[i+1])*pow(scale,-1,7)%7 for i in (0,2))
 return tuple(v%7 for v in times(g,x))
@cache
def wc(sh,n,g,h):
 scale=1 if sh is None else 3
 out={}
 for (a,t),ww in P[sh,n].items():
  if not by.get((a,t)):continue
  D=defaultdict(Counter)
  for w in ww:D[phase(w,scale,g)][3*dot(w,h)//scale]+=1
  out[a,t]=D
 return out
def polar(N,sh,g,h,k,y):
 r=Counter();v2=63*154*y*y+9*dot(h,times(GRAM,h))
 for (a,t),D in wc(sh,N,g,h).items():
  for d,u,v,z in by[a,t]:
   ww=D.get((u,v))
   if not ww:continue
   z1=sum(mult*harm(k,(9*d-22*a)*y+w,v2,2*N)for w,mult in ww.items())
   if z1:r[ix[z]]+=(1+(a!=0))*z1
 return r
# Exact sparse incremental rank; pivot late in target columns.
keep=sorted({i for x,y in forms[6]for i in sel(2,32,lambda d,u,v:d==8 and (x,y)==(u,v))})
K=[i for i in range(n)if i not in keep]+keep+[n]
from math import gcd,lcm
def row0(r,b=0):
 D=lcm(*(F(x).denominator for x in r.values()))
 z=[int(F(r.get(i,0))*D)if i!=n else int(b*D) for i in K]
 v=gcd(*z)
 return [t//v for t in z]if v else None
basis=[]
def reduce():
 global basis
 rr=[zz for r,b in zip(Er,Eb)if (zz:=row0(r,b))is not None];Er.clear();Eb.clear()
 for i in range(0,len(rr),120):
  T,k=Q(basis+rr[i:i+120]).rref()
  basis=[[T[j,l]for l in range(n+1)]for j in range(k)]
 return len(basis)
def extract():
 P0=n-len(keep)
 cuts=[]
 for r in basis:
  if any(r[:P0]):continue
  c=[F(str(x))for x in r[P0:]]
  if any(c):cuts.append(c)
 sols=[]
 for x in product((0,1),repeat=len(keep)):
  if all(sum(a*b for a,b in zip(c[:-1],x))==c[-1] for c in cuts):sols.append(x)
 return cuts,sols
print('initial rank',reduce(), 'target',keep,flush=True)
for k in (2,4,6,8,10,14):
 for sh,g,h,y in product([None,*SHIFTS],G,H,(0,1)):
  if not y and h==H[0]:continue
  a,b,c=[polar(I,sh,g,h,k,y)for I in (1,2,3)]
  if k==2:eq(add((1,b),(48,a)));eq(add((1,c),(195804,a)))
  else:
   u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[k]
   eq(add((1,c),(-u,a),(-v,b)))
 rank=reduce();cut,sols=extract()
 print('degree',k,'rank',rank,'target rows',cut,'integer sols',len(sols),flush=True)
 if not sols:break
print('final sols',sols if len(sols)<25 else 'many',flush=True)
