#!/usr/bin/env python3
"""Exact weighted phase, support tail, and zero-free-ratio checks."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

def r(a): return F(a),F(0)
Z=r(0)
I=r(1)
def plus(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm2(a): return a[0]*a[0]+a[1]*a[1]
def inv(a):
    z=norm2(a)
    return a[0]/z,-a[1]/z
def sub(a,b): return plus(a,neg(b))
def scale(a,x): return a[0]*x,a[1]*x
def prod(a):
    out=I
    for x in a:out=mul(out,x)
    return out
def sum_(a):
    out=Z
    for x in a:out=plus(out,x)
    return out
def pweights(p,x): return prod(r(a if x>>j&1 else 1-a) for j,a in enumerate(p))
def bmask(L):return sum(1<<i for i in L)
def ss(m):
    x=m
    while True:
        yield x
        if not x:return
        x=(x-1)&m
def trunc_ss(n,k):
    for j in range(min(n,k)+1):
        for s in combinations(range(n),j):yield bmask(s)

def direct(P,B,E):
    n=len(P)
    return sum_(prod([pweights(P,x)]+[t for i,t in enumerate(B) if x>>i&1]+
                     [t for (i,j),t in E.items() if x>>i&1 and x>>j&1])
                for x in range(1<<n))

def prepare(P,B,E):
    F0=[plus(r(1-p),scale(b,p)) for p,b in zip(P,B)]
    if Z in F0:return F0,None
    U=[scale(mul(b,inv(f)),p) for p,b,f in zip(P,B,F0)]
    return F0,U

def poly(P,B,E,L=None,W=None):
    F0,U=prepare(P,B,E)
    if U is None: raise ValueError("use isolated zero handling")
    n=len(P)
    W=(1<<n)-1 if W is None else W
    L=n if L is None else min(L,n)
    out=[Z]*(L+1)
    M=[(bmask(ij),t) for ij,t in E.items() if bmask(ij)&W==bmask(ij)]
    V=[i for i in range(n) if W>>i&1]
    for S in (bmask(a) for j in range(min(L,len(V))+1) for a in combinations(V,j)):
        k=S.bit_count()
        c=sum_(scale(prod(t for em,t in M if em&B==em),(-1)**(k-B.bit_count()))
               for B in ss(S))
        d=prod(u for j,u in enumerate(U) if S>>j&1)
        out[k]=plus(out[k],mul(c,d))
    return out

def evalpoly(A,t):
    out=Z
    for a in reversed(A):out=plus(mul(out,t),a)
    return out

def logpoly(A,L):
    D=[Z]*(L+1)
    assert A[0]==I
    for j in range(1,L+1):
        flow=scale(A[j],j)
        for i in range(1,j):flow=sub(flow,scale(mul(D[i],A[j-i]),i))
        D[j]=scale(flow,F(1,j))
    return D

def coeffs_bruteforce_edges(P,B,E):
    _,U=prepare(P,B,E)
    edge=[(bmask(ij),sub(z,I)) for ij,z in E.items()]
    T=[Z]*(len(P)+1)
    for S in range(1<<len(edge)):
        M=0; R=I
        for j,(ij,f) in enumerate(edge):
            if S>>j&1:M|=ij;R=mul(R,f)
        w=prod(u for j,u in enumerate(U) if M>>j&1)
        k=M.bit_count()
        T[k]=plus(T[k],mul(R,w))
    return T

def connected(S,E):
    T=1<<(S.bit_length()-1)
    while True:
        U=T
        for a,b in E:
            N=bmask((a,b))
            if (N&S)==N and T&N: U|=N
        if U==T:return U==S
        T=U

def local_audit(P,B,E):
    n=len(P); A=poly(P,B,E)
    assert A==coeffs_bruteforce_edges(P,B,E)
    F0,U=prepare(P,B,E)
    assert mul(prod(F0),sum_(A))==direct(P,B,E)
    R={W:poly(P,B,E,W=W) for W in range(1<<n)}
    L=min(4,n)
    logs={W:logpoly(C,L) for W,C in R.items()}
    out=[Z]*(L+1)
    for S in range(1,1<<n):
        s=S.bit_count()
        if s>L:continue
        c=[sum_(scale(logs[W][j],(-1)**(s-W.bit_count())) for W in ss(S))
           for j in range(L+1)]
        assert all(t==Z for t in c[:s])
        if connected(S,list(E)):
            out=[plus(a,b) for a,b in zip(out,c)]
        else:
            assert all(t==Z for t in c)
    assert out==logs[(1<<n)-1]
    for z in [r(1),r(-2),(F(0),F(2)),(F(1),F(-1))]:
        C={W:evalpoly(v,z) for W,v in R.items()}
        for W,a in C.items():
            assert norm2(a)>0
            for i in range(n):
                if W>>i&1:
                    assert 4*norm2(a)>=norm2(C[W^(1<<i)])

def additive(P,B,E,eps):
    n=len(P)
    t=F(1,256)
    mu=sum(P[i]*P[j] for i,j in E)
    weighted=[F(0)]*n
    for i,j in E:
        weighted[i]+=P[j];weighted[j]+=P[i]
    hubs=[i for i,m in enumerate(weighted) if m>t]
    left=[j for j in range(n) if j not in hubs]
    new_idx={v:i for i,v in enumerate(left)}
    ell=0
    while F(1,1<<ell)>eps/8:ell+=1
    ceil=lambda a:-((-a.numerator)//a.denominator)
    K=ceil(4*mu/t)+ell;L=ceil(1024*mu)+ell
    EL={(new_idx[i],new_idx[j]):a for (i,j),a in E.items() if i in left and j in left}
    P0=[P[i] for i in left]
    active_edges={a for ij in EL for a in ij}
    exact=Z; prob=F(0); nonfull=0; strict_tail=0
    for c in trunc_ss(len(hubs),K):
        S={hubs[j] for j in range(len(hubs)) if c>>j&1}
        B0=[B[i] for i in left]
        a=pweights([P[i] for i in hubs],c)
        prob+=a[0]
        for i in S:a=mul(a,B[i])
        for (i,j),r0 in E.items():
            if i in S and j in S:a=mul(a,r0)
            elif i in S and j in left:B0[new_idx[j]]=mul(B0[new_idx[j]],r0)
            elif j in S and i in left:B0[new_idx[i]]=mul(B0[new_idx[i]],r0)
        f,U=prepare(P0,B0,EL)
        if U is None:
            assert all(z!=Z or i not in active_edges for i,z in enumerate(f))
            continue
        W=bmask(active_edges)
        A=poly(P0,B0,EL,L,W)
        T=sum_(A)
        strict_tail+=W.bit_count()>L
        exact=plus(exact,mul(a,mul(prod(f),T)))
    assert 1-prob<=F(1,1<<ell)
    assert norm2(sub(exact,direct(P,B,E)))<=eps**2
    return len(hubs)>K,strict_tail,mu

def block_audit(rng):
    """Direct finite table vs signed support expansion on nonreference symbols."""
    count=0
    ph=[I,r(-1),(F(0),F(1)),(F(1,3),F(2,3))]
    for j in range(10):
        n=2+j%3
        ds=[2+rng.randrange(3) for _ in range(n)]
        P=[[F(0)]+[F(1,2048*(i+1))]*(d-1) for i,d in enumerate(ds)]
        for i in range(n):P[i][0]=1-sum(P[i])
        B=[[I]+[rng.choice(ph) for u in range(1,d)] for d in ds]
        E={}
        for a,b in combinations(range(n),2):
            if rng.randrange(3)==0:continue
            E[a,b]=[[rng.choice(ph) if k and l else I for l in range(ds[b])]
                     for k in range(ds[a])]
        encoded=[range(d) for d in ds]
        truth=sum_(prod([scale(B[i][u],P[i][u]) for i,u in enumerate(x)]
                        +[T[x[a]][x[b]] for (a,b),T in E.items()])
                   for x in product(*encoded))
        F0=[sum_(scale(w,p) for w,p in zip(C,D)) for C,D in zip(B,P)]
        result=Z
        for S in range(1<<n):
            U=[i for i in range(n) if S>>i&1]
            for x in product(*(range(1,ds[i]) for i in U)):
                y=dict(zip(U,x))
                C=sum_(scale(prod(T[y[a]][y[b]] for (a,b),T in E.items()
                                    if W>>a&1 and W>>b&1),(-1)**(len(U)-W.bit_count()))
                       for W in ss(S))
                value=prod(scale(B[i][y[i]],P[i][y[i]]) if i in y else F0[i]
                           for i in range(n))
                result=plus(result,mul(C,value))
        assert result==truth
        count+=1
    return count

def main():
    rng=Random(918337)
    PH=[I,(-F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-1,3),F(1,3))]
    local=0
    for n in range(2,7):
        for rep in range(4):
            P=[F(rng.randrange(1,4),2**14) for i in range(n)]
            B=[rng.choice(PH) for i in range(n)]
            E={e:rng.choice(PH[1:]) for e in combinations(range(n),2)
               if rng.randrange(3)==0}
            local_audit(P,B,E);local+=1
    fixes=[
        ([F(1,2)]+[F(1,2**18)]*10, [(-F(1),F(0))]+[I]*10,
         {(0,i):(-F(1),F(0)) for i in range(1,11)}),
        ([F(1,1024)]*10, [PH[2+i%3] for i in range(10)],
         {(i,(i+1)%10):(-F(1),F(0)) for i in range(10)}),
        ([F(1,2),F(1,10000),F(1,10000)], [(-F(1),F(0)),I,I],
         {(1,2):PH[-1]})
    ]
    for rep in range(40):
        n=4+rep%4
        P=[rng.choice((F(1,2),F(1,200),F(1,100000),F(0))) for _ in range(n)]
        B=[rng.choice(PH) for i in range(n)]
        E={e:rng.choice(PH[1:]) for e in combinations(range(n),2)
           if rng.randrange(4)==0}
        fixes.append((P,B,E))
    h=l=0
    for P,B,E in fixes:
        a,b,_=additive(P,B,E,F(1,3))
        h+=a;l+=b
    assert h>0 and l>0
    print("PASS",{"local_exact_contracts":local,"weighted_additive":len(fixes),
                   "nonempty_hub_tails":h,"truncated_support_branches":l,
                   "bounded_alphabets":block_audit(rng)})

if __name__=="__main__":
    main()
