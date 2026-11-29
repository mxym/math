#!/usr/bin/env python3
"""Circle factor cut arithmetic versus exact interval words on robust panels."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from functools import reduce
from random import Random

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def scale(a,x): return tuple(F(a)*y for y in x)
def sub(x,y): return add(x,scale(-1,y))
def mod(x): return x-x//1
def quo(x,b=1): return (x[0]%abs(b),mod(x[1]))
def level(v,g):
    return [scale(F(1,v),add(g,(0,h))) for h in range(abs(v))]
def roster(V,G,b=1):
    return {quo(z,b) for v,g in zip(V,G) for z in level(v,g)}
def pull(V,G,B,beta):
    return {quo(z) for v,g in zip(V,G) for z in level(B*v,sub(g,scale(v,beta)))}
def finite_beta(S,T,B):
    tag=lambda z: quo(scale(B,z),B)
    bins={tag(z) for z in S}
    good={x for x in bins if sum(tag(z)==x for z in S)==abs(B)}
    x=sorted(T)[0]
    return {quo(sub(x,y),B) for y in good
            if all(quo(sub(z,sub(x,y)),B) in good for z in T)}
def eval(a,x): return a*x[0]+x[1]
def sym_cuts(V,G,begin,end,drive,beta):
    return [z for v,g in zip(V,G) for j in range(begin,end+2)
            for z in level(v*drive,sub(sub(g,scale(v,beta)),(j*v*drive,0)))]
def check_word_panel(V,G,W,H,B,beta,R,a,delta):
    vals=sym_cuts(V,G,-R,R,1,(0,0))+sym_cuts(W,H,0,0,B,beta)
    seen={}
    for v in vals:
        n=mod(eval(a,v)); s=(v[0],mod(v[1]))
        if n in seen: assert seen[n]==s
        seen[n]=s
    C=sorted(seen)
    gaps=[y-x for x,y in zip(C,C[1:]+[C[0]+1])]
    assert min(gaps)>delta*2*max(abs(v[0]) for v in vals)
    im={}
    def bit(x,v,g,t,rot):
        z=v*x-eval(a,g)+t*v*rot
        return int(mod(z)>=1-mod(v*rot))
    for x,y in zip(C,C[1:]+[C[0]+1]):
        x=(x+y)/2
        u=tuple(bit(x,v,g,t,a) for t in range(-R,R+1) for v,g in zip(V,G))
        w=tuple(bit(B*x+eval(a,beta),v,h,0,B*a) for v,h in zip(W,H))
        im.setdefault(u,set()).add(w)
    return all(len(l)==1 for l in im.values()),len(C),len(im)
def main():
    D=10**9; a=F(isqrt(2*D*D)-D,4*D); error=F(1,4*D)
    z=(0,0); panels=[
      ([1],[z],[1],[(1,0)],1,z,True,False),
      ([2,3],[z,z],[1],[(0,F(1,3))],1,z,True,False),
      ([1],[z],[1],[(0,F(1,3))],1,z,False,False),
      ([2,1],[z,z],[1],[z],2,z,True,True),
      ([1],[z],[1],[z],2,z,False,False),
      ([3,1],[z,z],[1],[z],3,(0,F(1,2)),False,False),
      ([2,1],[z,z],[-1],[z],-2,z,True,True),
      ([1,1],[z,(F(1,2),F(1,4))],[1,1],[z,(F(1,2),F(1,4))],1,(F(1,2),F(1,4)),False,False),
      ([1,1],[z,(F(1,2),0)],[1,1],[z,(F(1,2),0)],1,(F(1,2),0),True,None),
    ]
    rng=Random(47)
    for j in range(21):
        B=rng.choice([-3,-2,-1,1,2,3])
        W=[rng.choice([-3,-2,-1,1,2,3]),1]
        H=[(F(rng.randrange(-4,5),2),F(rng.randrange(0,12),12)) for v in W]
        beta=(F(rng.randrange(-2,3),2),F(rng.randrange(0,6),6))
        if j%2:
            V=[v*B for v in W]+[1]
            G=[add(sub(g,scale(v,beta)),(v*B*rng.randrange(-3,4),0)) for v,g in zip(W,H)]+[z]
        else:
            V=[1]; G=[z]
        panels.append((V,G,W,H,B,beta,None,None))
    total=chambers=words=allowed=early=0
    for V,G,W,H,B,beta,ans,r0 in panels:
        assert reduce(gcd,V,0)==reduce(gcd,W,0)==1
        S=roster(V,G); T=roster(W,H,B)
        pred=pull(W,H,B,beta)<=S
        assert pred==(quo(beta,B) in finite_beta(S,T,B))
        if ans is not None: assert ans==pred
        allowed+=pred
        for R in (0,1,2,4,8,16,32):
            f,p,c=check_word_panel(V,G,W,H,B,beta,R,a,error)
            if R==0 and r0 is not None: assert f==r0
            if R==0: early+=f
            if R==32: assert f==pred
            if f: assert pred
            total+=1; chambers+=p; words+=c
    print(f"cover panels/allowed/zero-radius maps/finite windows/intervals/words={len(panels)}/{allowed}/{early}/{total}/{chambers}/{words}")
    # Arithmetic multiplication fibres, with arbitrary unions of complete
    # and incomplete rational two-grid classes in the orbit quotient.
    tests=miss=0
    for B in range(1,8):
        U=[(F(a,5),F(b,6)) for a,b in product(range(5),range(6))]
        for _ in range(48):
            S=set()
            for a,b in rng.sample(U,12):
                for j in range(B if rng.randrange(2) else B-1):
                    S.add(quo((a,(b+j)/B)))
            T=set(tuple(F(x) for x in (B*a,b)) for a,b in rng.sample(U,rng.randrange(1,5)))
            E=finite_beta(S,T,B)
            for a,b in U:
                delta=(B*a,b)
                Q={quo(((x-delta[0])/B,(y-delta[1]+j)/B))
                   for x,y in T for j in range(B)}
                x=quo(delta,B) in E
                assert x==(Q<=S)
                tests+=1; miss+=not x
    print(f"residue translations tested/rejected={tests}/{miss}")
if __name__=="__main__": main()
