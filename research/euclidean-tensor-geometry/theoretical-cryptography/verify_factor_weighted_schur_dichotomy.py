#!/usr/bin/env python3
"""Exact finite checks for the weighted typed Schur dichotomy."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

ZERO=(F(0),F(0))
ROOT=((1,0),(0,1),(-1,0),(0,-1))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def scale(a,p):return a[0]*p,a[1]*p
def norm(a):return a[0]**2+a[1]**2
def imul(a,q):return (a,(-a[1],a[0]),(-a[0],-a[1]),(a[1],-a[0]))[q%4]
def par(x):return x.bit_count()&1
def dot(a,b):return par(a&b)
def normdiff(a,b):return norm((a[0]-b[0],a[1]-b[1]))

def elimination(rows,target=None):
    piv={}
    for j,r in enumerate(rows):
        d=1<<j
        while r and (k:=r.bit_length()-1) in piv:
            a,b=piv[k]; r^=a; d^=b
        if r:piv[r.bit_length()-1]=(r,d)
    if target is None:return len(piv)
    d=0
    while target:
        a=piv.get(target.bit_length()-1)
        if a is None:return None
        target^=a[0]; d^=a[1]
    return d

def packing(P,E):
    cap=dict(P); X={}
    for u,v in E:
        x=min(P[u]*P[v],cap[u],cap[v]); X[u,v]=x
        cap[u]-=x; cap[v]-=x
    H={u for u in P if not cap[u]}
    k=sum(X.values())
    assert sum(P[u] for u in H)<=2*k
    assert all(x<=P[u]*P[v] and x>=0 for (u,v),x in X.items())
    assert all(sum(x for e,x in X.items() if u in e)==P[u]-cap[u] for u in P)
    assert all(x==P[u]*P[v] for (u,v),x in X.items() if u not in H and v not in H)
    return X,H,k

def packing_checks(rng):
    span=0; count=0
    for j in range(38):
        n=8 if j%3 else 10
        P=[F(rng.randrange(1,5),8) for _ in range(n)]
        if j%3==0:P=[F(1,2)]*n
        E=[(a,b) for b in range(n) for a in range(b) if rng.randrange(3)]
        X,_H,k=packing(dict(enumerate(P)),E)
        for T in (1,2,4):
            Q=[p/T for p in P]; z1=z2=0; pos=0
            for m in range(1<<n):
                w=prod(p if m>>i&1 else 1-p for i,p in enumerate(Q))
                z=sum(c/(P[u]*P[v]) for (u,v),c in X.items() if m>>u&1 and m>>v&1)
                z1+=w*z; z2+=w*z*z
                if z:pos+=w
            l=k/T**2
            assert z1==l and z2<=l*l+3*l and pos>=l/(l+3)
            span+=(l>1); count+=1
    assert span>0
    return count,span

def masks(A,x):return sum(dot(r,x)<<i for i,r in enumerate(A))

class Fixture:
    def __init__(self,rng,n,small=False,three=False):
        self.n=n
        self.W=[]
        for i in range(n):
            opts=rng.sample((1,2,3),2 if three else 1+i%2)
            k=3000 if small else rng.randrange(4,10)
            p=[rng.randrange(1,4) for _ in opts]
            self.W.append({0:F(k,k+sum(p)),**{x:F(q,k+sum(p)) for x,q in zip(opts,p)}})
        self.L=[rng.randrange(4) for _ in range(2*n)]
        self.c=rng.randrange(4)
        self.E={(i,j) for i in range(2*n) for j in range(i+1,2*n) if rng.randrange(2)}
        m=(2*n if small else min(5,2*n))
        self.A=[rng.randrange(1<<(2*n)) for _ in range(m)]
        if small:self.A=[1<<j for j in range(2*n)]
    def local(self,i,x):
        return sum(self.L[2*i+j] for j in range(2) if x>>j&1)+2*((2*i,2*i+1) in self.E and x==3)
    def side(self,i,x,j,y):
        if i>j:return self.side(j,y,i,x)
        if i==j:return 0
        return sum((2*i+a,2*j+b) in self.E for a in range(2) for b in range(2)
                   if x>>a&1 and y>>b&1)&1
    def B(self,u,v):return self.side(*u,*v)
    def types(self):
        return {(i,x):p for i,W in enumerate(self.W) for x,p in W.items() if x}
    def q(self,w):
        return self.c+sum(self.local(i,x) for i,x in enumerate(w))+2*sum(
            self.side(i,x,j,y) for j,y in enumerate(w) for i,x in enumerate(w[:j]))
    def word(self,w):return sum(x<<(2*i) for i,x in enumerate(w))
    def true(self):
        out=defaultdict(lambda:ZERO)
        for w in product(*[tuple(W) for W in self.W]):
            p=prod(W[x] for W,x in zip(self.W,w))
            b=masks(self.A,self.word(w))
            out[b]=add(out[b],scale(ROOT[self.q(w)%4],p))
        return out

def minor(f,I,J):
    return [sum(f.B(u,v)<<j for j,v in enumerate(J)) for u in I]
def schur(f,I,J):
    s=len(I); A=minor(f,I,J)
    assert elimination(A)==s
    used={i for i,x in I+J}
    P={u:p for u,p in f.types().items() if u[0] not in used}
    U={u:elimination(A,minor(f,[u],J)[0]) for u in P}
    V={v:sum(f.B(u,v)<<j for j,u in enumerate(I)) for v in P}
    E=[]; R=[]; asymmetric=0
    for u,v in combinations(sorted(P),2):
        if u[0]==v[0]:continue
        a=f.B(u,v)^dot(U[u],V[v]); b=f.B(v,u)^dot(U[v],V[u])
        assert bool(a)==(elimination(minor(f,I+[u],J+[v]))==s+1)
        assert bool(b)==(elimination(minor(f,I+[v],J+[u]))==s+1)
        asymmetric+=(a!=b)
        if a or b:E.append((u,v))
        if a:R.append((u,v))
    return P,U,V,E,R,asymmetric

def schur_dp(f,U,V,W,local,A,provision=None):
    out={(0,0):ROOT[f.c]}
    dropped=0; s=max((v.bit_length() for v in U.values()),default=0)
    delta=None if provision is None else provision/((1<<s)*(f.n+1))
    for i,R in enumerate(W):
        nex=defaultdict(lambda:ZERO)
        for (st,y),a in out.items():
            for x,p in R.items():
                uv=(i,x)
                dest=(st^U.get(uv,0),y^masks(A,x<<(2*i)))
                b=imul(a,local[i][x]+2*dot(st,V.get(uv,0)))
                nex[dest]=add(nex[dest],scale(b,p))
        out={k:v for k,v in nex.items() if delta is None or norm(v)>=delta**2}
        dropped+=len(nex)-len(out)
        if delta:assert delta*len(out)<=1
    ret=defaultdict(lambda:ZERO)
    for (_,y),x in out.items():ret[y]=add(ret[y],x)
    return ret,dropped

def powerset(S):
    S=list(S)
    for k in range(len(S)+1):yield from combinations(S,k)
def coef(S,E):
    return sum((-1)**(len(S)-len(T)+sum(u in T and v in T for u,v in E))
               for T in powerset(S))
def coef_by_edges(S,E):
    relevant=[(u,v) for u,v in E if u in S and v in S]
    return sum((-2)**len(T) for T in powerset(relevant) if {u for e in T for u in e}==set(S))

def remove_fixed(f,W,Ed,local):
    # One-point blocks can be absorbed without affecting U/V transport.
    fixed={i:next(iter(R)) for i,R in enumerate(W) if len(R)==1}
    E=[]
    for (i,x),(j,y) in Ed:
        if x not in W[i] or y not in W[j]:continue
        if i in fixed:
            assert fixed[i]==x
            local[j][y]+=2
        elif j in fixed:
            assert fixed[j]==y
            local[i][x]+=2
        else:E.append(((i,x),(j,y)))
    return E

def integrate(f,I,J,trim):
    P,U,V,E,R,asym=schur(f,I,J)
    _X,H,k=packing(P,E)
    K=max(map(len,f.W)); alpha0=F(1,256*K)
    hsum=defaultdict(F)
    for u,v in E:
        if u not in H and v not in H:hsum[u]+=P[v]; hsum[v]+=P[u]
    D=H|{u for u,p in hsum.items() if p>alpha0}
    assert sum(P[u] for u in D)<=(2+512*K)*k
    pivots={i for i,x in I+J}
    # Every original interaction incident with a pivot is kept as a
    # direct correction; pivot blocks are fixed before expanding.
    allP=f.types()
    Ep=R+[(u,v) for u,v in combinations(sorted(allP),2)
          if (u[0] in pivots or v[0] in pivots) and f.B(u,v)]
    states=defaultdict(lambda:ZERO)
    exact=defaultdict(lambda:ZERO)
    branched=0; dropped=0; expansions=0; truncated=0
    choices=[tuple({x for x in W if i in pivots or (i,x) in D})+
             (() if i in pivots else (None,)) for i,W in enumerate(f.W)]
    for ans in product(*choices):
        W=[]; p=F(1)
        for i,x in enumerate(ans):
            if x is None:
                vals={y:q for y,q in f.W[i].items() if (i,y) not in D}
                w=sum(vals.values()); p*=w
                W.append({y:q/w for y,q in vals.items()})
            else:
                p*=f.W[i][x]; W.append({x:F(1)})
        branched+=p
        local=[{x:f.local(i,x) for x in Wi} for i,Wi in enumerate(W)]
        ER=remove_fixed(f,W,Ep,local)
        RE=sorted({u for e in ER for u in e})
        mu=sum(W[u[0]][u[1]]*W[v[0]][v[1]] for u,v in ER)
        assert mu<=K*K*k
        assert all(sum(W[v[0]][v[1]] for v in RE if (u,v) in ER or (v,u) in ER)<=F(1,256) for u in RE)
        absw=F(0); weighted=F(0); tail=F(0)
        for S in powerset(RE):
            g=coef(S,ER)
            if len(ER)<=9:assert g==coef_by_edges(S,ER)
            if not g or len({i for i,x in S})<len(S):continue
            prob=prod(W[i][x] for i,x in S); absw+=abs(g)*prob
            weighted+=(1<<len(S))*abs(g)*prob
            if len(S)>2:tail+=abs(g)*prob; truncated+=1
            WW=[Q.copy() for Q in W]
            for i,x in S:WW[i]={x:F(1)}
            cur,_=schur_dp(f,U,V,WW,local,f.A)
            for a,x in cur.items():exact[a]=add(exact[a],scale(x,p*prob*g))
            if trim is not None:
                cur,a=schur_dp(f,U,V,WW,local,f.A,trim); dropped+=a
            for a,x in cur.items():states[a]=add(states[a],scale(x,p*prob*g))
            expansions+=1
        assert absw<=weighted<=2**(150*mu).__ceil__()
        assert 8*tail<=weighted
    assert branched==1
    e=f.true()
    for a in e.keys()|states.keys()|exact.keys():
        assert e.get(a,ZERO)==exact.get(a,ZERO)
        if trim is not None:assert normdiff(e.get(a,ZERO),states.get(a,ZERO))<=(2*trim)**2
    return asym,dropped,expansions,truncated

def xorconv(A,B):
    out=defaultdict(F)
    for x,p in A.items():
        for y,q in B.items():out[x^y]+=p*q
    return dict(out)
def convolutions(A,n):
    C={0:F(1)}
    for _ in range(n):C=xorconv(C,A)
    return C
def charcross(f,X,Y):
    def B(x,y):
        return sum(f.side(i,x>>(2*i)&3,j,y>>(2*j)&3)
                   for i in range(f.n) for j in range(f.n) if i!=j)&1
    return sum(p*q*(-1)**B(x,y) for x,p in X.items() for y,q in Y.items())
def box_checks(rng):
    total=0
    K=3
    for j in range(36):
        f=Fixture(rng,4,three=True)
        for W in f.W:
            # Independent reconstruction of the one-copy fair-line modes
            # and their product through the 2K copies.
            U={0:F(1)}
            for x,p in W.items():
                if not x:continue
                raw={a:(q-p if a in (0,x) else q) for a,q in W.items()}
                raw[0]+=p; raw[x]+=p
                assert raw==W
                A=xorconv(U,{0:p,x:p})
                R=xorconv(U,{a:(q-p if a in (0,x) else q) for a,q in W.items()})
                U={a:A.get(a,0)+R.get(a,0) for a in A.keys()|R.keys()}
            U=xorconv(U,convolutions(W,2*K-len(W)+1))
            assert U==convolutions(W,2*K)
        v=sum_vec(scale(ROOT[f.q(w)%4],prod(W[x] for W,x in zip(f.W,w)))
                  for w in product(*[tuple(W) for W in f.W]))
        for mask in (1,3,5,6):
            Q=[]
            for side in (0,1):
                Q0={0:F(1)}
                for i,W in enumerate(f.W):
                    if (mask>>i&1)==side:
                        Q0=xorconv(Q0,{x<<(2*i):p for x,p in W.items()})
                Q.append(Q0)
            Q1=[convolutions(W,2) for W in Q]
            QK=[convolutions(W,2*K) for W in Q]
            e=charcross(f,*Q1); mid=charcross(f,Q1[0],QK[1]); fin=charcross(f,*QK)
            assert norm(v)**2<=e and mid>=e**K and fin>=mid**K
            total+=1
    return total

def sum_vec(vs):
    a=ZERO
    for v in vs:a=add(a,v)
    return a

def cuts_checks(rng):
    count=0
    for r in range(1,6):
        for j in range(12):
            while elimination(A:=[rng.randrange(1<<r) for _ in range(r)])!=r:pass
            a=sum(F(1,1<<elimination([A[k]&J for k in range(r) if I>>k&1]))
                  for I,J in product(range(1<<r),repeat=2))/4**r
            assert a<=F(7,8)**r
            count+=1
    return count

def checks():
    rng=Random(931305)
    P,H=packing_checks(rng)
    E=box_checks(rng); C=cuts_checks(rng)
    asym=0; drops=0; tables=0; exp=0; tails=0; ranks2=0
    for i in range(24):
        f=Fixture(rng,6 if i%6==1 else (5 if i%3 else 4),small=(i%2==0))
        types=sorted(f.types())
        piv=[(u,v) for u,v in combinations(types,2) if u[0]!=v[0] and f.B(u,v)]
        I,J=([],[]) if not piv or i%4==0 else ([piv[0][0]],[piv[0][1]])
        if i%6==1 and I:
            used={I[0][0],J[0][0]}
            S=[(u,v) for u,v in piv if u[0] not in used and v[0] not in used and
               elimination(minor(f,I+[u],J+[v]))==2]
            if S:I.append(S[0][0]);J.append(S[0][1]);ranks2+=1
        A,B,FN,t=integrate(f,I,J,F(1,16))
        asym+=A; drops+=B; exp+=FN; tails+=t; tables+=1
    assert min(asym,drops,tails,ranks2)>0 and exp>tables
    print("PASS:",P,"packing moments;",H,"high packing;",
          E,"smoothed box bounds;",C,"cuts;",
          tables,"exact+trimmed fiber tables;",exp,"support calls;",
          asym,"asymmetric Schur entries;",drops,"dropped states;",
          tails,"nonzero support tail terms;",ranks2,"rank-two pivots")

if __name__=="__main__":
    checks()
