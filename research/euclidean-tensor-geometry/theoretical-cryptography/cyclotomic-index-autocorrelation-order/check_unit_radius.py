#!/usr/bin/env python3
"""Exact finite checks of the additive radius and local-to-global lifts."""
from collections import deque
from itertools import product
from math import gcd, lcm, prod
from random import Random

def units(m):
    return {a for a in range(m) if gcd(a,m)==1}
def normgroups(m):
    U=units(m); first=frozenset({1%m,-1%m})
    found={first}; queue=deque([first])
    while queue:
        A=queue.popleft()
        yield A
        for x in U-A:
            g=1; out=set(A)
            while True:
                g=g*x%m
                if g in A: break
                out.update(g*y%m for y in A)
            B=frozenset(out)
            if B not in found:
                found.add(B); queue.append(B)
def widths(m,A):
    D=[None]*m; D[0]=0; q=deque([0])
    while q:
        x=q.popleft()
        for a in A:
            y=(x+a)%m
            if D[y] is None:
                D[y]=D[x]+1; q.append(y)
    assert all(x is not None for x in D)
    return D
def val(n,p):
    v=0
    while n%p==0: v+=1; n//=p
    return v
def factors(m):
    ans=[]
    for p in range(2,m+1):
        if m==1: break
        if p*p>m: ans.append((m,1)); break
        if m%p: continue
        a=val(m,p); ans.append((p,a)); m//=p**a
    return ans
def crt(vals,mods):
    if not mods: return 0
    M=prod(mods)
    return sum(a*(M//m)*pow(M//m,-1,m) for a,m in zip(vals,mods))%M

def representatives(m, moves):
    """Each output record is an allowed word, with full-modulus labels."""
    paths={0:()}; queue=deque([0])
    while queue:
        x=queue.popleft()
        for a,label in moves.items():
            y=(x+a)%m
            if y not in paths:
                paths[y]=paths[x]+(label,); queue.append(y)
        if len(paths)==m: break
    assert len(paths)==m
    return paths

class Local:
    def __init__(self,p,a,J):
        self.p,self.q=p,p**a
        self.C={pow(z,J,self.q) for z in units(self.q)}
        h=1+val(J,p)+(p==2)
        self.base=p**min(h,a)
        self.bad=J%(p-1)==0
        assert {1+k*self.base for k in range(self.q//self.base)}<=self.C
        if self.bad: return
        reduced={v%self.base:v for v in self.C}
        assert len({v%p for v in reduced})>1
        assert len(reduced)*J>=len(units(self.base))
        moves={(u-v)%self.base:(a,b) for (u,a),(v,b) in product(reduced.items(),repeat=2)}
        self.paths=representatives(self.base,moves)
        assert max(map(len,self.paths.values()))<=6*J

    def choose(self,t):
        if self.bad:
            assert t%self.base==0
            return ((1+t,1),) if t else ()
        w=self.paths[t%self.base]
        off=(t-sum(u-v for u,v in w))%self.q
        assert off%self.base==0
        return w+(((1+off,1),) if off else ())

def witnesses(f,J,member,projection_lifts,points):
    loc=[Local(p,a,J) for p,a in f]
    mods=[C.q for C in loc]; N=prod(mods)
    b=prod(C.base for C in loc if C.bad)
    degenerate=[C for C in loc if C.bad]
    lifts=projection_lifts(b)
    assert all(member(a) and a%b==j for j,a in lifts.items())
    assert len(lifts)*J>=len(units(b))
    paths=representatives(b,lifts)
    assert max(map(len,paths.values()))*len(lifts)<3*b
    ratio_num=prod(C.p for C in degenerate)
    ratio_den=prod(C.p-1 for C in degenerate)
    offset_budget=(3*J*ratio_num+ratio_den-1)//ratio_den
    draws=pair_count=offset_count=0
    for x in points:
        t0=paths[x%b]; b0=sum(t0)
        local=[C.choose((x-b0)%C.q) for C in loc]
        count=max(map(len,local),default=0)
        assert len(t0)+2*count<=offset_budget+12*J+2
        equal=[row+((1,1),)*(count-len(row)) for row in local]
        pairs=[(crt([R[i][0] for R in equal],mods),
                crt([R[i][1] for R in equal],mods)) for i in range(count)]
        assert all(a in C.C and t in C.C for C,R in zip(loc,equal) for a,t in R)
        assert all(member(a) and member(-t%N) for a,t in pairs)
        assert (b0+sum(a-t for a,t in pairs))%N==x%N
        draws+=1; pair_count+=count; offset_count+=len(t0)
    return draws,pair_count,offset_count

gs=wd=lift=pr=off=0
for m in range(2,106):
    size=len(units(m))
    for H in normgroups(m):
        J=size//len(H)
        assert size==J*len(H)
        w=max(widths(m,H))
        assert w*len(H)<3*m
        d,h,o=witnesses(factors(m),J,H.__contains__,
                        lambda b:{x%b:x for x in H},range(m))
        gs+=1; wd+=m; lift+=d; pr+=h; off+=o

def corr(a):
    return ( [1,2,4].index(pow(a,2,7)) + [1,3,9].index(pow(a,4,13)) )%3==0

r=Random(6763)
cases=[
 ([(2,11),(3,6),(7,3),(13,2),(43,1)],2,21,
  lambda a: (a%3==1)==(pow(a,3,7)==1)),
 ([(2,6),(3,5),(5,2),(11,2),(37,1)],3,9,
  lambda a: a%9 in (1,8)),
 ([(2,12),(3,4),(7,2),(31,2),(47,1)],8,32,
  lambda a: a%32 in (1,31)),
 ([(2,4),(3,2),(7,3),(13,2),(19,1),(41,1)],3,91,corr),
 ([(2,12),(3,5),(7,3),(13,4),(19,1),(41,1)],12,16*91,
  lambda a: a%16 in (1,15) and corr(a))]
big=long=shift=0
for f,J,C,test in cases:
    N=prod(p**a for p,a in f)
    def lift_projection(b):
        probe=lcm(b,C)
        assert N%probe==0
        u=units(probe)
        assert sum(test(a) for a in u)*J==len(u)
        representatives={}
        for a in sorted(u):
            if not test(a) or a%b in representatives: continue
            # Keep every prime already represented by probe; set other components to 1.
            v=crt([a]+[1 for p,k in f if probe%p],
                  [probe]+[p**k for p,k in f if probe%p])
            assert gcd(v,N)==1
            representatives[v%b]=v
        if J==12:
            # Both bad primes are individually unrestricted in their cubic layer,
            # while the joint projection genuinely correlates those layers.
            pair={(a%7,a%13) for a in representatives}
            assert len(pair)*3==6*12
            assert len({a for a,b in pair})==6 and len({b for a,b in pair})==12
        return representatives
    d,h,o=witnesses(f,J,lambda a:gcd(a,N)==1 and test(a),lift_projection,
                    [r.randrange(N) for _ in range(150)])
    big+=d; long+=h; shift+=o
print("symmetric unit subgroups / BFS residue cells / exact CRT lifts / local pair steps / quotient terms:",gs,wd,lift,pr,off)
print("large composite lifts / local pair steps / quotient terms:",big,long,shift)
