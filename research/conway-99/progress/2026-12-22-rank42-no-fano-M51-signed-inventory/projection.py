#!/usr/bin/env python3
"""Independent regeneration of the trace-free signed rows used in the certificate, then exact finite checking."""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import combinations,product
from functools import cache
from math import isqrt,gcd,lcm
from pathlib import Path
import json
GRAM=((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4));DUAL7=((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2));SH=(None,(-2,0,0,0),(-2,1,0,0),(-1,1,-1,1));REL={2:((48,1,0),(195804,0,1)),4:((-151740,-192,1),),6:((99180,552,1),),8:((-50220,-432,1),),10:((22140,312,1),),14:((2700,72,1),)}
DIRECTIONS=((0,0,0,0),(1,2,3,1),(1,-1,1,-2),(0,0,1,0),(1,0,0,1),(3,1,-1,0),(1,0,0,0),(0,1,0,0),(1,0,1,0),(1,1,-1,-1))
AX=((1,0),(6,0),(0,1),(0,6));DI=((2,2),(5,5),(2,5),(5,2));RES=AX+DI
ABSENT={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,35),(3,37)}
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def times(M,x):return tuple(dot(v,x)for v in M)
def good(a,t):return t>=11*a and (t-a)%2==0 and not(a==0 and 0<t<14)and not(a==1 and t<=19)and(a,t)!=(2,24)and(a,t)not in ABSENT
def mul(x,y):return ((x[0]*y[0]-x[1]*y[1])%7,(x[0]*y[1]+x[1]*y[0])%7)
chi={(0,0):0}
for n in range(1,7):
 r=min(z for z in product(range(7),repeat=2)if dot(z,z)%7==n)
 for p in range(8):
  assert r not in chi;chi[r]=(-1)**p;r=mul(r,(2,2))
assert len(chi)==49 and all(chi[v]==1 for v in AX)and all(chi[v]==-1 for v in DI)
@cache
def projections(s,n):
 sh=SH[s];scale=1 if sh is None else 3;bounds=[isqrt(scale*scale*2*n*GRAM[i][i]) for i in range(4)];offsets=[((0,)*4,1)] if sh is None else [(tuple(j*x for x in times(GRAM,sh)),3)for j in(-1,0,1)];rows=defaultdict(list)
 for off,step in offsets:
  for w in product(*(range(-b+(b+x)%step,b+1,step)for b,x in zip(bounds,off))):
   h=dot(w,times(DUAL7,w));
   if h>14*n*scale*scale:continue
   for a in ((0,3)if sh is None else ((-dot(sh,w)+4)%9-4,)):
    t,rem=divmod(126*n-(9//(scale*scale))*h+11*a*a,9)
    if a>=0 and rem==0 and good(a,t)and (9*t-11*a*a)%7:rows[a,t].append(w)
 return rows
@cache
def coeffs(k):
 c=[Fraction(1)]
 for j in range(k//2):c.append(-c[-1]*Fraction((k-2*j)*(k-2*j-1),2*(j+1)*(48+2*k-2*j-4)))
 d=lcm(*(w.denominator for w in c));return tuple(int(v*d)for v in c)
@cache
def hessian(k,x,v,r):return sum(c*(k-2*j)*(k-2*j-1)*x**(k-2*j-2)*(v*r)**j for j,c in enumerate(coeffs(k))if k>=2*j+2)
@cache
def hist(s,ref,h,n):
 sc=1 if not s else 3;inv=pow(sc,-1,7);out={}
 for at,ws in projections(s,n).items():
  c=Counter()
  for w in ws:
   phase=(inv*(w[0]+5*w[1])%7,inv*(w[2]+5*w[3])*(-1 if ref else 1)%7);c[3*dot(w,h)//sc]+=chi[phase]
  out[at]=[(x,t)for x,t in c.items()if t]
 return out
@cache
def keys():return tuple(sorted(set().union(*(projections(s,n)for s in range(4)for n in (1,2,3)))))
def row(s,ref,hi,k,j):
 h=DIRECTIONS[hi];v=9*dot(h,times(GRAM,h));rows=[[sum(y*hessian(k,x,v,2*n)for x,y in hist(s,ref,h,n).get(at,[]))*(1+int(at[0]!=0))for at in keys()]for n in (1,2,3)];z=[dot(REL[k][j],vv)for vv in zip(*rows)];g=gcd(*z);return [x//g for x in z] if g else z

def lower(c,r):
 if c==0 and r==(0,0):return 0
 return next(t for t in range(44 if c else 22,100,2) if (9*t-11*c*c-6*dot(r,r))%7==0 and not(c==0 and t==24))

def ham():
 triple=(0,2,6);result=[]
 for i in sorted(set(range(8))-set(triple)):
  A=[RES[j]for j in (*triple,i)];bound=[]
  for v in ((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)):
   r=tuple(4*sum(v[k]*A[k][j] for k in range(4))%7 for j in (0,1));bound.append(lower(sum(v),r))
  assert sum(bound)>128;result.append((i,bound))
 return result

def verify():
 cert=json.loads(Path(__file__).with_name('combination.json').read_text());K=keys();assert len(K)==38;vec=[Fraction(0)]*len(K)
 for tag,m in cert:
  r=row(*tag);f=Fraction(m);vec=[a+f*z for a,z in zip(vec,r)]
 assert all(v==(1 if k==(2,32)else 2 if k==(4,44)else 0)for k,v in zip(K,vec));print('VERIFIED trace-free tensor row:',len(K),'shells,',len(cert),'regenerated terms');print('VERIFIED four-completions:',ham())
if __name__=='__main__':verify()
