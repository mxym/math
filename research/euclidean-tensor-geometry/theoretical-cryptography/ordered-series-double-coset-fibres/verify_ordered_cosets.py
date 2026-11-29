#!/usr/bin/env python3
"""Double coset convolution by independent finite word and quotient models."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import random

def wordmul(x,y):
    r=list(x)
    for a in y:
        if r and r[-1]==a.swapcase():r.pop()
        else:r.append(a)
    return "".join(r)

def free_mul(x,y):return wordmul(x[0],y[0]),wordmul(x[1],y[1])
def exp_mul(x,y):return tuple(a+b for a,b in zip(x,y))

def clean(D,p):
    return {x:(a%p if p else a) for x,a in D.items() if (a%p if p else a)}

def Add(a,b,s,p):
    r=defaultdict(int,a)
    for x,c in b.items():r[x]+=s*c
    return clean(r,p)

def Mul(a,b,mul,p):
    r=defaultdict(int)
    for x,c in a.items():
        for y,d in b.items():r[mul(x,y)]+=c*d
    return clean(r,p)

def Pow(a,n,mul,one,p):
    r={one:1}
    for _ in range(n):r=Mul(r,a,mul,p)
    return r

def wt(x,m):
    return x*m if m>=0 else x.upper()*(-m)

def torus(i,j):
    return wt("a",i),wt("c",j)

def norm(v,glue):
    i,j,k,l=v
    return (i+j,0) if glue[0] else (i,j), (k+l,0) if glue[1] else (k,l)

def Qcoord(v,glue):
    pair=norm(v,glue)
    return pair[0]+pair[1]

def torsor(v,mid):
    i,j,k,l=v
    return (wordmul(wordmul(wt("a",i),mid[0]),wt("a",j)),
            wordmul(wordmul(wt("c",k),mid[1]),wt("c",l)))

def iterate(H,F,coeff,which,p):
    out={}
    one=("", "")
    for e,c in H.items():
        y=coeff
        for i in range(2):
            f0={torus(*w):v for w,v in F[i].items()}
            y=Mul(Pow(f0,e[2*i],free_mul,one,p),y,free_mul,p)
            y=Mul(y,Pow(f0,e[2*i+1],free_mul,one,p),free_mul,p)
        out=Add(out,y,c,p)
    return out

def scalar_eval(H,F,glue,p):
    parts=[]
    for f in F:
        parts.extend(({Qcoord((i,0,j,0),glue):v for (i,j),v in f.items()},
                      {Qcoord((0,i,0,j),glue):v for (i,j),v in f.items()}))
    out={}
    for e,c in H.items():
        z={(0,0,0,0):1}
        for a,k in zip(parts,e):
            z=Mul(z,Pow(a,k,exp_mul,(0,0,0,0),p),exp_mul,p)
        out=Add(out,z,c,p)
    return out

rng=random.Random(1049)
F=({(1,0):1,(1,1):2,(-1,2):1},{(0,2):1,(-1,1):-1})
comparisons=zeros=distinct_cosets=0
for p in (0,2,3,5):
  for mid in product(("", "b", "bAb"),("", "d", "dCd")):
    glue=(not mid[0],not mid[1])
    qs={Qcoord(v,glue) for v in product(range(-1,2),repeat=4)}
    assert len({torsor(q,mid) for q in qs})==len(qs)
    distinct_cosets+=1
    X=clean({v:rng.randrange(1,7) for v in rng.sample(sorted(qs),min(7,len(qs)))},p)
    if not X:X={(0,0,0,0):1}
    directX={torsor(v,mid):c for v,c in X.items()}
    operators=[{(1,0,0,0):1,(0,1,0,0):-1},
               {(0,0,1,0):1,(0,0,0,1):-1}]
    for _ in range(8):
      H=defaultdict(int)
      for j in range(5):H[tuple(rng.randrange(3) for _ in range(4))]+=rng.randrange(-4,5)
      operators.append(clean(H,p))
    for H in operators:
      Z=scalar_eval(H,F,glue,p)
      got=Mul(X,Z,exp_mul,p)
      raw=iterate(H,F,directX,mid,p)
      assert raw=={torsor(q,mid):c for q,c in got.items()}
      assert bool(raw)==bool(Z)
      comparisons+=1
      zeros+=not Z

def BS_mul(x,y):
    a,i=x;b,j=y
    return a+Fraction(2)**i*b,i+j
nonlinear=0
for m in (-3,-2,-1,1,2,3,4):
    s,t=((2**m,1) if m>=0 else (1,2**(-m)))
    a,b=(Fraction(1),0),(Fraction(0),m)
    xs={(Fraction(0),m):1,(Fraction(7,16),m):2}
    L=Pow({a:1},s,BS_mul,(Fraction(0),0),0)
    R=Pow({a:1},t,BS_mul,(Fraction(0),0),0)
    assert not Add(Mul(L,xs,BS_mul,0),Mul(xs,R,BS_mul,0),-1,0)
    assert BS_mul(a,b)!=BS_mul(b,a)
    nonlinear+=1
print("direct-product free-group coset panels / convolution identities / zero fibres:",distinct_cosets,comparisons,zeros)
print("nonlinear ordered Baumslag–Solitar annihilators:",nonlinear)
