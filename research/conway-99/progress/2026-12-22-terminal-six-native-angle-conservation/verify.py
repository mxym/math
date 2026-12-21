"""Exact auxiliary harmonic identity and its norm-2/norm-5 incidence transform. No external inputs or packages required."""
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

A=[k for k in ks if k[:2]!=(0,18)]
def gp(g,w):return anti(tuple(dot(r,w)%7 for r in g))
e=(1,3);p=(3,6)
def vec(k):
 a,n,v=k
 if (a,n) in {(0,16),(1,25),(2,26)}:
  w=anti(tuple(x*(5 if (a,n)==(2,26) else 1)%7 for x in v));return (-4 if (a,n)==(2,26) else -2)*(int(w==e)-int(w==p))
 if (a,n) in {(3,37),(0,20)}:
  j=(3*dot(e,v)*(4 if (a,n)==(0,20) else 1))%7;return (3 if (a,n)==(0,20) else 1)*(int(j in (3,4))-int(j in (1,6)))
 return 0
from fractions import Fraction as F
def trans(rr,g):return [rr[k[:2]+(gp(g,k[2]),)]for k in A]
plus=[g for g in group if gp(g,e)==e]
minus=[g for g in group if gp(g,e)==p]
def sym(rr):return [sum(x)-sum(y)for x,y in zip(zip(*(trans(rr,g)for g in plus)),zip(*(trans(rr,g)for g in minus)))]

weights=[(6,Fraction(3,16)),(17,-Fraction(1,72)),(27,-Fraction(1,144)),(39,-Fraction(1,72))]
check=[sum(k*a for (i,k),a in zip(weights,c))for c in zip(*(sym(hs[i])for i,w in weights))]
assert check==[vec(k)for k in A]
assert len(A)==55 and len(hs)==640 and len(plus)==len(minus)==4
print('PASS harmonic: four signed stabilizer averages of the 640 integral equations; all 55 slots, no inequality.')

# Exact native incidence algebra. Q=x1^2+...+x6^2 is minus over F7 (-1 nonsquare).
# Every length-2 or length-5 projective direction has exactly two representatives of its chosen length.
def canon(x):return min(x,tuple(-a%7 for a in x))
X,Y=[],[]
for v in product(range(7),repeat=6):
 if v!=canon(v):continue
 n=dot(v,v)%7
 if n==2:X.append(v)
 if n==5:Y.append(v)
assert len(X)==len(Y)==8428
def label(u,v):return min(dot(u,v)%7,(-dot(u,v))%7)
def rowK(u,V):return [49*int(u==v)+int(label(u,v)==2)-2*int(label(u,v)==0)for v in V]
def rowA(u,V):return [int(label(u,v)==3)-int(label(u,v)==1)for v in V]
def reps(u,V):
 d={}
 for v in V:d.setdefault((u==v,label(u,v)),v)
 return d
for side,other in [(X,Y),(Y,X)]:
 u=side[0];ku=rowK(u,side);au=rowA(u,other)
 wr=reps(u,side)
 assert set(wr)=={(True,2),(False,0),(False,1),(False,2),(False,3)}
 for v in wr.values():
  kval=49*int(u==v)+int(label(u,v)==2)-2*int(label(u,v)==0)
  assert dot(ku,rowK(v,side))==196*kval
  assert dot(au,rowA(v,other))==98*kval
 cr=reps(u,other)
 assert set(cr)=={(False,j)for j in range(4)}
 for v in cr.values():
  aval=int(label(u,v)==3)-int(label(u,v)==1)
  assert dot(ku,rowA(v,side))==196*aval==dot(au,rowK(v,other))
assert len(X)*50==2150*196
print('PASS native: 8428+8428 projective directions, five ordered same-class and four cross-class pair orbits each way; rank 2150.')
