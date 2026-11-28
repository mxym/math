#!/usr/bin/env python3
"""Exact small Fourier cases and checks of an anchored polymer insertion."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

from verify_factor_weighted_quadratic_phase import (
    r, Z, I, plus, neg, mul, sub, norm2, scale, inv, prod, sum_,
    pweights, bmask, ss, evalpoly, logpoly
)

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

ROOTS=[I,(F(0),F(1)),r(-1),(F(0),F(-1))]

def phase(x,a,E):
    k=sum(t for i,t in enumerate(a) if x>>i&1)
    k+=2*sum((x>>i)&(x>>j)&1 for i,j in E)
    return ROOTS[k%4]

def rank(C):
    T={}
    for c in C:
        while c:
            d=c.bit_length()
            if d not in T:T[d]=c;break
            c^=T[d]
    return len(T)

def walsh(A,ED):
    n=len(A)
    V=[((a%2)<<i) for i,a in enumerate(A)]
    for a,b in ED:
        V[a]^=1<<b
        V[b]^=1<<a
    r0=rank(V)
    OUT={}
    ph=[phase(x,A,ED) for x in range(1<<n)]
    for y in range(1<<n):
        u=scale(sum_(scale(c,(-1)**((y&x).bit_count())) for x,c in enumerate(ph)),F(1,1<<n))
        if u!=Z:
            assert norm2(u)==F(1,1<<r0)
            OUT[y]=u
    assert len(OUT)==1<<r0
    return OUT

def comps(M,g):
    A=[]
    while M:
        tree=M&-M
        while True:
            t=tree
            for a,b in g:
                x=(1<<a)|(1<<b)
                if x&M==x and x&tree:tree|=x
            if t==tree: break
        A.append(tree)
        M^=tree
    return A

def quotient(A,B,L):
    assert B[0]==I
    ans=[]
    for j in range(L+1):
        t=A[j] if j<len(A) else Z
        for k in range(1,min(j,len(B)-1)+1):
            t=sub(t,mul(B[k],ans[j-k]))
        ans.append(t)
    return ans

def boundary_case(P,a,E,fields):
    n=len(P); T=(1<<n)-1
    D=max([sum(i in e for e in E)+sum(bool(M>>i&1) for M,g in fields)
           for i in range(n)]+[1])
    # P comes from a fixed tiny delta; verify the stronger sufficient condition.
    good=[(M,g) for M,g in fields if g(0)>=F(1,2)]
    bad=[(M,g) for M,g in fields if g(0)<F(1,2)]
    S0=0
    for _,(M,g) in enumerate(bad):S0|=M
    H=set(E)
    for M,g in good:
        H.update(combinations([i for i in range(n) if M>>i&1],2))
    maxdeg=max([sum(i in e for e in H) for i in range(n)]+[0])
    A=2**D * max(P,default=0)/(1-max(P,default=0))
    assert 2**(maxdeg+2)*max(1,maxdeg)**2*A<=F(1,16)
    badcalc=lambda X:prod(r(g(X)) for _,g in bad)
    W=[]
    for M in range(1<<n):
        U=prod([r(P[i]/(1-P[i])) for i in range(n) if M>>i&1]+
               [phase(M,a,E)]+[r(g(M)/g(0)) for _,g in good])
        W.append(U)
    for M in range(1<<n):
        # W factors over active components.
        assert W[M]==prod(W[C] for C in comps(M,H))
    fac=prod([r(1-p) for p in P]+[r(g(0)) for _,g in good])
    # Compute Z and Z_F directly over all active subsets.
    def series(U0,with_bad=False):
        A=[Z]*(n+1)
        for M in ss(U0):
            w=mul(W[M],badcalc(M&S0)) if with_bad else W[M]
            A[M.bit_count()]=plus(A[M.bit_count()],w)
        return A
    allZ={U:series(U) for U in range(1<<n)}
    here=allZ[T]
    with_bad=series(T,True)
    directquot=quotient(with_bad,here,n)
    # Independently reconstruct (5), with unique collection given by M.
    anch=[Z]*(n+1)
    for M in range(1<<n):
        if any(not (C&S0) for C in comps(M,H)):continue
        U0=S0|M
        for i,j in H:
            if M>>i&1:U0|=1<<j
            if M>>j&1:U0|=1<<i
        d=M.bit_count()
        loc=quotient(allZ[T^U0],here,n-d)
        c=mul(W[M],badcalc(M&S0))
        for k,y in enumerate(loc,d):anch[k]=plus(anch[k],mul(c,y))
    assert directquot==anch
    # Nonzero small subset Z, single deletions and boundary ratio on the disk.
    for z in [r(-2),r(2),(F(0),F(2)),(F(1),F(1))]:
        vs={U:evalpoly(A,z) for U,A in allZ.items()}
        for U,A in vs.items():
            assert norm2(A)>0
            for j in range(n):
                if U>>j&1: assert 4*norm2(A)>=norm2(vs[U^(1<<j)])
        assert norm2(evalpoly(with_bad,z)) <= 16**S0.bit_count()*norm2(vs[T])
    result=mul(fac,sum_(with_bad))
    assert norm2(mul(fac,sum_(here)))<=1
    return result,S0.bit_count(),len(bad)

def check(rng,n,densitytest):
    # Direct independent Bernoulli average, and independent exact Walsh expansion.
    D=3 if densitytest else 2
    R=n-D
    P=[F(1,2+i%3) for i in range(D)]
    P+= [F(rng.randrange(1,5),2**44) for _ in range(R)]
    ad=[rng.randrange(4) for i in range(D)]
    ar=[rng.randrange(4) for j in range(R)]
    edges=[]
    degrees=[0]*n
    candidates=list(combinations(range(n),2))
    rng.shuffle(candidates)
    for a,b in candidates:
        if degrees[a]<3 and degrees[b]<3 and rng.randrange(3)==0:
            edges.append((a,b));degrees[a]+=1;degrees[b]+=1
    E0=[(a,b) for a,b in edges if b<D]
    E1=[(a-D,b-D) for a,b in edges if a>=D]
    both=[(a,b-D) for a,b in edges if a<D<=b]
    B=[bmask(s for t,s in both if t==d) for d in range(D)]
    A=Z; badsum=0; large=0
    for y,c in walsh(ad,E0).items():
        def make(k):
            return lambda x:1-P[k]+P[k]*(-1)**(((x&B[k]).bit_count()+(y>>k&1))%2)
        g=[(B[k],make(k)) for k in range(D)]
        q,s0,bc=boundary_case(P[D:],ar,E1,g)
        badsum+=bc
        large=max(large,s0)
        A=plus(A,mul(c,q))
    ref=sum_(mul(pweights(P,x),phase(x,ad+ar,edges)) for x in range(1<<n))
    assert A==ref
    return badsum,large

def bentry(B,i,j): return (B[i]>>j)&1

def shape(B,I,J):
    return [sum(bentry(B,i,u)<<j for j,u in enumerate(J)) for i in I]

def unit_solve(A,rhs):
    rows=[(r,1<<i) for i,r in enumerate(A)]
    n=len(rows)
    for i in range(n):
        f=next(j for j in range(i,n) if rows[j][0]>>i&1)
        rows[i],rows[f]=rows[f],rows[i]
        w,v=rows[i]
        for j,(x,u) in enumerate(rows):
            if j!=i and x>>i&1:rows[j]=(x^w,u^v)
    assert [r for r,_ in rows]==[1<<j for j in range(n)]
    return sum(((u&rhs).bit_count()%2)<<j for j,(_,u) in enumerate(rows))

def finish_rank(B,robust,owner):
    I=[];J=[];used=set()
    while True:
        found=None
        for i in robust:
            for j in robust:
                if owner[i] in used or owner[j] in used or owner[i]==owner[j]: continue
                if rank(shape(B,I+[i],J+[j]))==len(I)+1:
                    found=(i,j);break
            if found is not None: break
        if found is None:break
        i,j=found;I.append(i);J.append(j);used|={owner[i],owner[j]}
    M=shape(B,I,J);rr=len(I)
    cols={}
    U=[i for i in robust if owner[i] not in used]
    for j in U:
        c=sum(bentry(B,i,j)<<k for k,i in enumerate(I))
        cols[j]=unit_solve(M,c)
    K={}
    for i in U:
        row=sum(bentry(B,i,j)<<k for k,j in enumerate(J))
        for j in U:
            K[i,j]=(row&cols[j]).bit_count()%2
            if owner[i]!=owner[j]: assert K[i,j]==bentry(B,i,j)
    odd={owner[i] for i in U for j in U if K[i,j]!=K[j,i]}
    assert len(odd)<=rr
    U=[i for i in U if owner[i] not in odd]
    assert rank([bmask(k for k,j in enumerate(U) if K[i,j]) for i in U])<=rr
    assert all(K[i,j]==K[j,i] for i in U for j in U)
    return rr,used|odd,U,K,len(odd)

def make_B(a,edges):
    B=[(int(t)&1)<<j for j,t in enumerate(a)]
    for i,j in edges:B[i]^=1<<j; B[j]^=1<<i
    return B

def block_rank_cases():
    # With these pivot choices the Schur complement contains one skew
    # 2-by-2 local block, while a different nontrivial rank-one part survives.
    owner=[0,1,2,3,4,4,5,6]
    E=[(0,1),(2,3),(1,4),(0,5),(3,6),(2,6),(3,7),(2,7),(6,7)]
    rr,S,U,K,odd=finish_rank(make_B([0]*len(owner),E),list(range(len(owner))),owner)
    assert rr==2 and odd==1 and S=={0,1,2,3,4} and U==[6,7] and K[6,7]==1
    return 1

def block_case(rng,k,small=False):
    d=[1+rng.randrange(2) for _ in range(k)]
    if small:k=5;d=[2,2,2,2,2]
    axes=[];rob=[];owner=[];D=[]
    n=sum(d)
    base=0
    for b,p in enumerate(d):
        axes.append(list(range(base,base+p)))
        owner.extend([b]*p)
        a=rng.randrange(1,p+1) if small else rng.randrange(p+1)
        rob.extend(range(base,base+a));D.append(a)
        base+=p
    a=[rng.randrange(4) for i in range(n)]
    edges=[(i,j) for i,j in combinations(range(n),2) if rng.randrange(5)==0]
    if small:
        D=[1]*5;rob=[p[0] for p in axes]
        edges=[(i,j) for i,j in edges if not(i in rob and j in rob and owner[i]!=owner[j])]
        edges.append((rob[0],rob[1]))
        edges.extend([(rob[0],rob[2]),(rob[1],rob[2]),(rob[0],rob[3]),(rob[1],rob[3]),
                      (rob[2],rob[3])])
    weights=[]
    for P,num in zip(axes,D):
        p=len(P)
        if num==0:raw=[F(1)]+[F(1,1<<20)]*((1<<p)-1)
        else:
            raw=[F(1,1<<20)]*(1<<p)
            raw[0]=F(3)
            for i in range(num):raw[1<<i]=F(2+i)
        weights.append([z/sum(raw) for z in raw])
    rem_m=[bmask(p) for p in axes]
    qval=lambda coord:phase(coord,a,edges)
    direct=sum_(scale(qval(bmask(axis for vals,Ax in zip(x,axes)
                                for j,axis in enumerate(Ax) if vals>>j&1)),
                      prod(r(weights[i][j]) for i,j in enumerate(x))[0])
                for x in product(*(range(len(p)) for p in weights)))
    rr,used,U,K,odd=finish_rank(make_B(a,edges),rob,owner)
    left=[i for i in range(k) if i not in used]
    order=[i for i in range(k) if i in used]
    z=Z
    al=[K[i,i] for i in U]
    EL=[(i,j) for i,j in combinations(range(len(U)),2) if K[U[i],U[j]]]
    spectrum=walsh(al,EL)
    assert len(spectrum)<=1<<rr
    uidx={u:j for j,u in enumerate(U)}
    for sym in product(*(range(len(weights[j])) for j in order)):
        value=bmask(axis for h,j in enumerate(order) for c,axis in enumerate(axes[j])
                    if sym[h]>>c&1)
        ew=prod(r(weights[j][s]) for j,s in zip(order,sym))[0]
        for y in product(*(range(1<<(d[j]-D[j])) for j in left)):
            f=value|bmask(axis for h,j in enumerate(left) for r0,axis in enumerate(axes[j][D[j]:])
                          if y[h]>>r0&1)
            base=qval(f)
            for chi,c in spectrum.items():
                part=I
                for h,j in enumerate(left):
                    terms=[]
                    for x in range(1<<D[j]):
                        R=bmask(t for v,t in enumerate(axes[j][:D[j]]) if x>>v&1)
                        x0=bmask(uidx[t] for v,t in enumerate(axes[j][:D[j]]) if x>>v&1)
                        v=mul(qval(f|R),mul(inv(base),inv(phase(x0,al,EL))))
                        v=scale(v,(-1)**((x0&chi).bit_count())*weights[j][(y[h]<<D[j])|x])
                        terms.append(v)
                    part=mul(part,sum_(terms))
                z=plus(z,scale(mul(c,mul(base,part)),ew))
    assert z==direct
    if small:assert rr>=1 and len(U)>=2 and rank([bmask(j for j,v in enumerate(U) if K[u,v]) for u in U])>=1
    return len(U),rr

def main():
    rng=Random(1803)
    S=0; maxs=0
    for j in range(24):
        a,b=check(rng,5+j%4,j%2)
        S+=a;maxs=max(b,maxs)
    assert S>0 and maxs>0
    # An explicit zero reference factor, unlike the merely small cases.
    q,s,b=boundary_case([F(1,1<<25)],[1],[],[(1,lambda x:(x&1))])
    assert (s,b)==(1,1) and q==(F(0),F(1,1<<25))
    noisy=[(1<<k,lambda x,k=k: x>>k&1) for k in range(32)]
    assert all(m.bit_count()==1 for m,g in noisy) and F(3,4)**len(noisy)<F(1,1024)
    block_rank_cases()
    blockstats=[block_case(rng,3+j%3,j==0) for j in range(20)]
    print("PASS",{"exact_full_splits":24,"singular_or_small_fields_seen":S,
                  "max_anchored_scope":maxs,"zero_reference_checked":True,
                  "block_integrations":len(blockstats),"nonempty_low_rank_completions":
                       sum(n>0 for n,d in blockstats),"skew_deletion_fixture":True})

if __name__=="__main__":
    main()
