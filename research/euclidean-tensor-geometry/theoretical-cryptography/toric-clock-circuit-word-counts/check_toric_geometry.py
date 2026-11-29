#!/usr/bin/env python3
"""Exact Fraction clipping against the independent clock formula (small dimension)."""
from bisect import bisect_right
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, product
from math import gcd, isqrt, lcm

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def det(a):
    if len(a)==1: return a[0][0]
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def solve(eq,n):
    a=[list(map(F,e)) for e in eq]
    piv=[]; p=0
    for j in range(n):
        w=next((i for i in range(p,len(a)) if a[i][j]),None)
        if w is None: continue
        a[p],a[w]=a[w],a[p]
        v=a[p][j]; a[p]=[x/v for x in a[p]]
        for i in range(len(a)):
            if i==p or a[i][j]==0: continue
            v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[p])]
        piv.append(j); p+=1
    if any(e[-1] and not any(e[:-1]) for e in a): return None,None
    out=[F(0)]*n
    for i,j in enumerate(piv): out[j]=a[i][-1]
    return out,len(piv)
def circuit_catalogue(V):
    d=len(V[0]); out=[]
    for t in range(2,min(d+1,len(V))+1):
        for C in combinations(range(len(V)),t):
            x,r=solve([[V[i][a] for i in C[:-1]]+[-V[C[-1]][a]] for a in range(d)],t-1)
            if x is None or r!=t-1 or not all(x): continue
            x=x+[F(1)]
            den=lcm(*(n.denominator for n in x))
            out.append((C,tuple(int(den*n) for n in x)))
    return out
def formula(V,phase,I,brute=False):
    k,d=len(V),len(V[0]); circuits=circuit_catalogue(V)
    total=0; generic=0; checks=0
    for mask in range(1<<k):
        S=[i for i in range(k) if mask>>i&1]
        if len(S)<d: continue
        D=[abs(det([V[i] for i in C])) for C in combinations(S,d)]
        tau=reduce(gcd,D,0)
        if tau==0: continue
        if len(S)==d:
            generic+=tau*prod(len(I[i]) for i in S)
        comps=[{i} for i in S]; eq=[]
        active=[(C,w) for C,w in circuits if set(C)<=set(S)]
        forbidden=False
        for C,w in active:
            y=F(sum(wi*phase[i][0] for i,wi in zip(C,w)))
            if y.denominator!=1: forbidden=True
            old=[g for g in comps if set(C)&g]
            comps=[g for g in comps if g not in old]+[set.union(*old)]
            for a in range(d):
                r=[0]*len(S)
                for i,x in zip(C,w): r[S.index(i)]=x*V[i][a]
                eq.append(r+[sum(x*phase[i][1][a] for i,x in zip(C,w))])
        for g in comps:
            eq.append([int(i==min(g)) for i in S]+[0])
        x,r=solve(eq,len(S))
        count=0
        if not forbidden and x is not None and all(c.denominator==1 for c in x):
            assert r==len(S)
            count=prod(max(0,min(I[i][-1]-int(x[S.index(i)]) for i in g)
                          -max(I[i][0]-int(x[S.index(i)]) for i in g)+1) for g in comps)
        if brute:
            got=0
            if not forbidden:
                for J in product(*(I[i] for i in S)):
                    ok=True
                    for C,w in active:
                        if any(sum(t*(J[S.index(i)]*V[i][a]-phase[i][1][a]) for i,t in zip(C,w))
                               for a in range(d)): ok=False; break
                    got+=ok
            assert count==got
            checks+=1
        total+=(-1)**(len(S)-d)*tau*count
    return total,generic,checks
def prod(a):
    z=1
    for x in a: z*=x
    return z
def clip(P,v,t,side):
    Q=[]
    for a,b in zip(P,P[1:]+P[:1]):
        h=side*(dot(v,a)-t); k=side*(dot(v,b)-t)
        if h>=0: Q.append(a)
        if h*k<0: Q.append(tuple((h*y-k*x)/(h-k) for x,y in zip(a,b)))
    return Q
def mod(x): return x-x//1

def geometry(V,H,alpha,phase,I):
    d=len(alpha)
    gamma=[mod(c+dot(alpha,h)) for c,h in phase]
    theta=[mod(dot(v,alpha)) for v in V]
    cuts=[sorted({mod(g-j*t) for j in J}) for g,t,J in zip(gamma,theta,I)]
    assert [len(c) for c in cuts]==[len(J) for J in I]
    lines=set()
    for v,C in zip(V,cuts):
        low=sum(min(0,x) for x in v); high=sum(max(0,x) for x in v)
        lines.update((v,c+m) for c in C for m in range(low-1,high+1) if low<c+m<high)
    if d==1:
        pts=sorted({F(0),F(1)} | {t/v[0] for v,t in lines})
        samples=[((a+b)/2,) for a,b in zip(pts,pts[1:])]
    else:
        polys=[[(F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(0),F(1))]]
        for v,t in sorted(lines):
            new=[]
            for P in polys:
                h=[dot(v,x)-t for x in P]
                if min(h)<0<max(h):
                    new.extend((clip(P,v,t,1),clip(P,v,t,-1)))
                else:
                    new.append(P)
            polys=new
        samples=[tuple(sum(x[a] for x in p)/len(p) for a in range(d)) for p in polys]
    assert all(dot(h,[v[a] for v in V])==0 for a in range(d) for h in H)
    labelled={}; arc_labels={}; widths=[max(b-a for a,b in zip(C,C[1:]+[C[0]+1])) for C in cuts]
    for x in samples:
        arcs=[]; shifts=[]; words=[]
        for v,C,g,t,J in zip(V,cuts,gamma,theta,I):
            u=dot(v,x); b=mod(u)
            assert b not in C
            i=bisect_right(C,b)-1
            if i<0: i=len(C)-1; b+=1
            w=tuple(int(mod(u-g+j*t)>=1-t) for j in list(J)[:-1])
            arcs.append(i); shifts.append(int(b-u)); words.append(w)
        a=tuple(arcs); w=tuple(words)
        assert a not in arc_labels or arc_labels[a]==w
        arc_labels[a]=w
        labelled.setdefault(w,set()).add(tuple(dot(h,shifts) for h in H))
    assert len(arc_labels)==len(labelled)
    return len(samples),sum(map(len,labelled.values())),len(labelled),widths,sorted(map(len,labelled.values()))

def main():
    Q=10**9; root2=F(isqrt(2*Q*Q),Q)-1; root3=F(isqrt(3*Q*Q),Q)-1
    panels=[
     ([(2,),(3,)],[(3,-2)],(root2/4,),[(0,(0,))]*2,[(0,1),(0,1)],8,4),
     ([(1,0),(0,1),(1,1)],[(1,1,-1)],(root2,root3),[(0,(0,0))]*3,[(0,8)]*3,234,234),
     ([(1,0),(0,1),(1,1)],[(1,1,-1)],(root2,root3),[(0,(0,0)),(0,(0,0)),(0,(1,0))],[(0,8)]*3,235,235),
     ([(1,0),(0,1),(1,1)],[(1,1,-1)],(root2,root3),[(0,(0,0)),(0,(0,0)),(F(1,2),(0,0))],[(0,8)]*3,243,243),
     ([(2,0),(0,3),(1,1)],[(3,2,-6)],(root2,root3),[(0,(0,0))]*3,[(-2,9),(1,10),(-1,11)],None,None),
     ([(1,0),(0,1),(1,1),(2,-1)],[(1,1,-1,0),(2,-1,0,-1)],(root2,root3),[(0,(0,0)),(0,(0,0)),(0,(1,0)),(F(1,3),(0,0))],[(0,12),(-2,9),(2,12),(0,10)],None,None),
     ([(1,0),(-1,0),(0,1)],[(1,1,0)],(root2,root3),[(0,(0,0)),(0,(2,0)),(0,(0,0))],[(0,6),(-1,6),(0,5)],None,None),
     ([(2,),(3,)],[(3,-2)],(root2/4,),[(0,(0,))]*2,[(0,45),(-3,47)],None,None),
    ]
    seam=layers=words=checks=narrow=0
    for V,H,a,g,R,N,W in panels:
        I=[range(o,o+n+1) for o,n in R]
        expected,gen,c=formula(V,g,I,True)
        s,m,p,width,profile=geometry(V,H,a,g,I)
        assert expected==m and m<=gen and p<=m,(expected,gen,s,m,p)
        if N is not None: assert (m,p)==(N,W),(m,p,N,W)
        if all(dot(tuple(map(abs,h)),width)<=1 for h in H):
            narrow+=1; assert m==p
        if N==8: assert profile==[1,1,2,4]
        seam+=s; layers+=m; words+=p; checks+=c
    print(f"geometric panels/seamed pieces/torus chambers/words/narrow={len(panels)}/{seam}/{layers}/{words}/{narrow}")
    print(f"clock full-rank incidence cross-checks={checks}; short pullback components=1,1,2,4")
if __name__=="__main__": main()
