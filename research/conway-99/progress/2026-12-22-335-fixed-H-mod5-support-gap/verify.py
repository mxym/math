"""Exact rank-38 terminal-six fixed-extension shell-335 mod-5 identity. No third-party dependencies."""
from itertools import product, combinations_with_replacement
from collections import Counter
from fractions import Fraction

B = ((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4))
D = ((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2)) # 7 B^{-1}
shifts = (None,(-2,0,0,0),(-2,1,0,0),(-1,1,-1,1))
pairs = list(combinations_with_replacement(range(4),2))
zero = (0,0,(0,0))

def dot(x,y): return sum(u*v for u,v in zip(x,y))
def times(b,x): return tuple(dot(row,x) for row in b)
def anti(x): return min(tuple(x),tuple((-z)%7 for z in x))

def pts(sh):
    den = 1 if sh is None else 3
    if sh is None: cos = [((0,0,0,0),1)]
    else: cos = [(tuple(j*x%3 for x in times(B,sh)),3) for j in (-1,0,1)]
    for offs,step in cos:
        # conservative bounds from (h,e_i)^2 <= 4 B_ii
        m = 4*den
        for g in product(*[range(-m+(m+o)%step,m+1,step) for o in offs]):
            h = dot(g,times(D,g))
            q = 28*den**2-h
            if q < 0: continue
            for a in ((0,3) if sh is None else (((-dot(sh,g)+4)%9-4),)):
                if a < 0: continue
                n,r = divmod(9*q+11*a*a*den**2,9*den**2)
                if r or n<11*a or (n-11*a)%2 or (a==0 and 0<n<14) or (a==1 and n<=19) or (a,n)==(2,24): continue
                # Implied FULL shell vanishings, not a general unit/full identification.
                if (a,n) in ((0,20),(0,24),(0,26),(1,21),(2,26),(2,28),(2,30),(3,37)) and (a,n) not in keep: continue
                c=tuple((g[i]+5*g[i+1])*pow(den,-1,7)%7 for i in (0,2))
                yield a,n,g,c,(2 if a else 1)

def row(o,sh,ij,points):
    i,j=ij; res=Counter(); den=1 if sh is None else 3
    def harm(g):return 2*g[i]*g[j]-B[i][j]*g[0]**2
    for a,n,g,c,m in points:
        v=anti(tuple(dot(r,c)%7 for r in o))
        if (a,n)==(1,25):
            if (a,n) in keep:res[a,n,v]+=m*harm(g)
            a,n,m=0,16,8*m
        res[a,n,v]+=m*harm(g)
    for k in (0,2):
        if sh is None or dot(B[k],sh)%3==0:
            res[zero]+=2*48*harm([den*x for x in B[k]])
    return res



import sys,json,gzip,hashlib
from pathlib import Path
from math import prod
keep={(0,20),(1,25),(2,26),(3,37)}
pt={s:list(pts(s))for s in shifts};group=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for t in(-1,1)]
hs=[row(g,s,j,pt[s])for g in group for s in shifts for j in pairs];ks=sorted(set.union(*(set(z)for z in hs)));by={}
for k in ks:by.setdefault(k[:2],[]).append(k)
for g in by[1,27]:
 for rr in hs:rr[0,18,g[2]]+=9*rr[g]
ks16=by[0,16];a=ks16[0][2];b=next(k[2]for k in ks16 if sum(i*j for i,j in zip(a,k[2]))%7==0)
qq=by[1,25];es={k[2] for k in qq}
A=[k for k in ks if k!=zero and k[:2]!=(0,18) and (k[:2]!=(1,25)or k[2]in es)]
z=zero
def fold(row):
 return {k if k!=zero else 'const':v for k,v in row.items() if v and (k==zero or k in A)}
E=[fold(h)for h in hs];I=[fold({zero:4,(0,14,(0,0)):-1}),fold({(1,23,(0,0)):1,zero:-99})]

from math import gcd
from functools import reduce
from fractions import Fraction as F
from math import lcm
assert len(E)==640
cols=['const']+A
def physical_scale(k):
 return 1 if k=='const' or k[0]==0 or k[2]==(0,0) else 2
def primitive(r):
 raw=[F(r.get(k,0),physical_scale(k))for k in cols]
 d=lcm(*(x.denominator for x in raw))
 v=[int(x*d) for x in raw];g=reduce(gcd,v,0) or 1
 return [x//g for x in v]
weights=[(6,4),(7,4),(14,2),(16,1),(17,4),(19,4),(254,3),(256,1),(257,1),(259,1)]
s=[0]*len(cols)
for i,w in weights:
 r=primitive(E[i]);s=[n+w*c for n,c in zip(s,r)]
res={k:v%5 for k,v in zip(cols,s)if v%5}
expect={(3,35,(0,1)):4,(3,35,(1,0)):4,(3,35,(2,2)):1,(3,35,(2,5)):1}
assert res==expect
print('640 auxiliary harmonic rows; 10 weighted primitive integer rows; remaining physical coefficients exactly',res)
# Finite polar quotient line counts for forms of dimensions 3,4,5.
# For a nondegenerate ternary quadratic space there are 8 isotropic points.
# For split/non-split 4D and parabolic 5D the entries count singular 2-planes.
def points(n,form):
 for j in range(n):
  for tail in product(range(7),repeat=n-j-1):
   v=(0,)*j+(1,)+tail
   if form(v)%7==0:yield v
def lines(n,form):
 pts=list(points(n,form));pairs=sum(form([x+y for x,y in zip(a,b)])%7==0 for i,a in enumerate(pts) for b in pts[:i])
 return len(pts),pairs//28
s3=lambda x:x[0]*x[1]+x[2]**2
s4=lambda x:x[0]*x[1]+x[2]*x[3]
n4=lambda x:x[0]*x[1]+x[2]**2+x[3]**2
s5=lambda x:x[0]*x[1]+x[2]*x[3]+x[4]**2
assert [lines(n,f)for n,f in [(3,s3),(4,s4),(4,n4),(5,s5)]]==[(8,0),(64,16),(50,0),(400,400)]
assert 24*16<400
assert 99381*5%7==3
assert [n for n in range(26) if n%5==0 and n%7==99381*5%7]==[10]
print('PG polar incidence: 400 eligible H per anisotropic original ray, intersection 0/8/16 for distinct rays; inactive nonmultiples have size zero or >=26.')
print('B=99381 and stock below 26: only 10. Illustrative three-stock ledgers excluded, not B=99381.')
