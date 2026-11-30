"""Exact matrix-rank and signed-phase regression of the Pfaffian footprint bound."""
if not __debug__:
    raise RuntimeError("Run without -O")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

from verify_factor_quartic_principal_rank import (
    rank, ix, polar, value, quartic, coeffs, lin, bent
)

def tails(ps,as_):
    k=max(max(ps),max(as_))
    lo=0;hi=0
    for j in range(k+1):
        lo+=ps.get(j,0);hi+=as_.get(j,0)
        assert lo<=hi
    assert lo==hi

def histogram(n,ny,blocks,A,P):
    out=Counter()
    ref=Counter()
    for y in range(1<<ny):
        S=sum((y&g==g)<<i for i,g in enumerate(blocks))
        ref[rank(A[i]&S for i in ix(S))//2]+=1
        rows=[0]*n
        for (i,j),p in P.items():
            if value(p,y):
                rows[i]|=1<<j;rows[j]|=1<<i
        out[rank(rows)//2]+=1
    tails(out,ref)
    return out,ref

def exhaustive_three():
    n=3;count=0
    E=list(combinations(range(n),2))
    for alpha in range(8):
        A=[0]*n
        for h,(i,j) in enumerate(E):
            if alpha>>h&1:A[i]|=1<<j;A[j]|=1<<i
        for K in product(range(16),repeat=3):
            P={}
            for h,(i,j) in enumerate(E):
                C={1<<a for a in ix(K[h]>>1)}
                if K[h]&1:C.add(0)
                if alpha>>h&1:C.add((1<<i)|(1<<j))
                P[i,j]=C
            histogram(n,n,[1<<j for j in range(n)],A,P)
            count+=1
    assert count==32768
    print("PASS all 32768 three-site alternating polynomial matrices with unrestricted affine noise")

def random_weights():
    rng=Random(379)
    for t in range(72):
        n=2+t%4
        lens=[1+rng.randrange(3) for j in range(n)]
        if t%3==0:lens=[1]*n
        size=sum(lens)
        if size>10:
            lens=[1 if j%2==0 else 2 for j in range(n)]
            size=sum(lens)
        w=[F(1,r) for r in lens for j in range(r)]
        assert len(w)==size
        W=[g for g in range(1<<size) if sum(w[a] for a in ix(g))<2]
        start=0;blocks=[]
        for r in lens:
            blocks.append(((1<<r)-1)<<start)
            start+=r
        A=[0]*n
        for i,j in combinations(range(n),2):
            if rng.randrange(2):
                A[i]|=1<<j;A[j]|=1<<i
        P={}
        for i,j in combinations(range(n),2):
            p={rng.choice(W) for _ in range(7)}
            if A[i]>>j&1:p.add(blocks[i]|blocks[j])
            P[i,j]=p
        actual,base=histogram(n,size,blocks,A,P)
        if t%9==0:
            Q={(i,j):({blocks[i]|blocks[j]} if A[i]>>j&1 else set())
               for i,j in combinations(range(n),2)}
            U,V=histogram(n,size,blocks,A,Q)
            assert U==V==base
    print("PASS 72 weighted disjoint block cases, including unequal arities and equality")

def dense_phases():
    rng=Random(710)
    for t in range(84):
        n=2+t%5
        d=t%2;N=2*n+d;Y=range(n);Z=range(n,2*n)
        q={m for m in [0]+[1<<j for j in Y]+[(1<<i)|(1<<j) for i,j in combinations(Y,2)]
              if rng.randrange(3)==0}
        # Arbitrary dense affine shift in both y and z, plus spectator.
        U=[{(1<<j)|(1<<(n+j))}|{1<<r for r in range(N) if rng.randrange(2)}|
             ({0} if rng.randrange(2) else set()) for j in Y]
        # Every cubic except those entirely inside z is allowed. In particular
        # R may have z_i z_j y_k for k unrelated to i,j.
        rmax=2+(t%2)
        R={m for r in range(rmax+1) for ss in combinations(range(N),r)
              for m in [sum(1<<j for j in ss)]
              if sum(j in Z for j in ss)<=2 and rng.randrange(4)==0}
        V=1<<N
        direct=F(sum(1-2*(value(q,sum(value(u,xt)<<i for i,u in enumerate(U)))^
                           value(R,xt)) for xt in range(V)),V)
        if rmax==2:
            via=quartic(q,U,R)
        else:
            via=F(0)
            for k,c in coeffs(q,n):
                P=set(R)
                for j in ix(k):P^=U[j]
                via+=c*F(sum(1-2*value(P,x) for x in range(V)),V)
        assert via==direct
        A=polar(q,n);k=rank(A)//2
        assert abs(via)<=F(7,8)**k
        # Independently reconstruct each fixed-(y,w) conditional z-polar
        # by 2nd truth derivatives, then compare all rank tails. Limit to
        # small fixtures, where comparison does not need output approximation.
        if t<23:
            for w in range(1<<d):
                observed=Counter();ref=Counter()
                def f(y,z):
                    x=y|(z<<n)|(w<<(2*n))
                    return value(q,sum(value(u,x)<<i for i,u in enumerate(U)))^value(R,x)
                for y in range(1<<n):
                    C=[0]*n;p=f(y,0)
                    for i,j in combinations(Y,2):
                        a,b=1<<i,1<<j
                        if p^f(y,a)^f(y,b)^f(y,a|b):C[i]|=1<<j;C[j]|=1<<i
                    observed[rank(C)//2]+=1
                    ref[rank(A[i]&y for i in ix(y))//2]+=1
                tails(observed,ref)
    print("PASS 84 dense signed phases (quadratic and global cubic lower terms); explicit polar tail replay")

def gap():
    r=Random(379)
    for s in (1,3,5,7,15):
        n=2*s
        q={(1<<i)|(1<<j) for i in range(s) for j in range(s,n)}
        U=[{(1<<i)|(1<<(n+i))}|{1<<j for j in range(2*n)
               if ((j%n)<s)!=(i<s)} for i in range(n)]
        real=quartic(q,U,set())
        assert real==F((1<<n)-1,1<<(n+1))>F(1,3)
        if s<=3:
            assert bent(q,n,r)==2*n-2
    print("PASS five dense dual-shift physical gap cases; two coherent raw-scale replays")

if __name__=="__main__":
    exhaustive_three()
    random_weights()
    dense_phases()
    gap()
