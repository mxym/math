#!/usr/bin/env python3
"""Exact small replays of the moving-product strong-core compiler."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def mat(A, B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)]
            for row in A]


def tr(A):
    return [list(c) for c in zip(*A)]


def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def kron(A, B):
    return [[A[i][j]*B[s][t] for j,t in product(range(len(A)),range(len(B)))]
            for i,s in product(range(len(A)),range(len(B)))]


def rot(q):
    a,b = (1-q*q)/(1+q*q), 2*q/(1+q*q)
    return [[a,-b],[b,a]]


Z = [[F(1),F(0)],[F(0),F(-1)]]
X = [[F(0),F(1)],[F(1),F(0)]]


def on(U,n,j):
    # Site zero is the low bit.
    V = eye(1)
    for t in reversed(range(n)):
        V = kron(V,U if t == j else eye(2))
    return V


def prodmat(factors):
    V=eye(1)
    for U in reversed(factors):
        V=kron(V,U)
    return V


def swap(n,j,k):
    return [[F(i == (a ^ ((((a>>j)^(a>>k))&1)*((1<<j)^(1<<k)))))
             for a in range(1<<n)] for i in range(1<<n)]


def ctrl(U,n,j,c):
    V=on(U,n,j)
    V=[[v if ((a>>c)&1) else F(a==b) for b,v in enumerate(row)]
       for a,row in enumerate(V)]
    assert mat(tr(V),V)==eye(1<<n)
    return V


def fold_test():
    n=3
    rs=[rot(F(i,9)) for i in range(1,4)]
    I=eye(1<<n)
    P=prodmat([X,Z,X])
    for j,k in [(0,1),(0,2),(1,2)]:
        S=swap(n,j,k)
        W=[ctrl(rot(F(1,2000)),n,k,j),on(rot(F(1,1900)),n,j),I]
        A=[mat(on(rs[j],n,j),S),on(rs[k],n,k),S]
        U,R,V=I,I,I
        for a,w in zip(A,W):
            U=mat(mat(a,w),U)
            V=mat(mat(mat(tr(R),w),R),V)
            R=mat(a,R)
        assert mat(R,V)==U
        Tilt=mat(mat(tr(R),P),R)
        # Check the transformed product directly by the reverse references.
        actual_factors=[X,Z,X]
        actual_factors[j],actual_factors[k]=actual_factors[k],actual_factors[j]
        actual_factors[k]=mat(mat(tr(rs[k]),actual_factors[k]),rs[k])
        actual_factors[j]=mat(mat(tr(rs[j]),actual_factors[j]),rs[j])
        actual_factors[j],actual_factors[k]=actual_factors[k],actual_factors[j]
        assert Tilt==prodmat(actual_factors)
        assert mat(mat(tr(V),Tilt),V)[0][0] == mat(mat(tr(U),P),U)[0][0]
    print("3 exact moving product/SWAP rewrites and rotated product parity readouts")


def subsets(seq):
    return (x for k in range(len(seq)+1) for x in combinations(seq,k))


def graph(sups, core):
    ws=[s for s in sups if not s<=core]
    ws=ws+ws
    return ws,[{j for j,v in enumerate(ws) if j!=i and s&v}
               for i,s in enumerate(ws)]


def find_core(sups, required, r, degree, core=None):
    if core is None:
        core=set(required)
    if len(core)>r:
        return None
    ws,g=graph(sups,core)
    for i,ngh in enumerate(g):
        if len(ngh)>degree:
            for j in [i]+sorted(ngh)[:degree+1]:
                v=find_core(sups,required,r,degree,core|ws[j])
                if v is not None:
                    return v
            return None
    return core


def check_core():
    rng=Random(871)
    wires=tuple(range(7))
    for _ in range(160):
        sups=[set(rng.sample(wires,rng.choice((1,1,2,2,3))))
              for z in range(rng.randint(1,10))]
        r=rng.randrange(7)
        degree=rng.randrange(1,7)
        required=rng.choice([set(),sups[0],sups[-1]])
        want=False
        for C in subsets(wires):
            C=set(C)
            if len(C)<=r and required<=C:
                ws,g=graph(sups,C)
                if max(map(len,g),default=0)<=degree:
                    want=True
                    break
        found=find_core(sups,required,r,degree)
        assert (found is not None)==want
        if want:
            assert required<=found and len(found)<=r
            assert max(map(len,graph(sups,found)[1]),default=0)<=degree
    print("160 exact certificate-search comparisons against all small cores")


def matrix_sub(A,B):
    return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]


def comps(s,g):
    remaining=set(s)
    while remaining:
        active={remaining.pop()}
        while True:
            new={j for i in active for j in g[i]} & remaining
            if not new:
                break
            active |=new
            remaining -=new
        yield active


def tilted_test():
    n=3
    E=eye(1<<n)
    w=[ctrl(rot(F(1,50000)),n,1,0),on(rot(F(1,60000)),n,2),
       ctrl(rot(F(1,54000)),n,1,0)]
    s=on(rot(F(2,3)),n,0)
    # Strong core is site zero. Weak pair on site two never shares it.
    sups=[{0,1},{2},{0,1},{0,1},{2},{0,1}]
    G=[{j for j,a in enumerate(sups) if i!=j and a&b}
       for i,b in enumerate(sups)]
    ops=[w[0],s,w[1],w[2]]
    forward=ops+[E]+[tr(x) for x in ops[::-1]]
    weakid=[0,-1,1,2,-2,3,4,-1,5]
    strong={0}
    for angles in ((F(3,4),F(1,30),F(1,12)),
                   (F(1,37),F(2,5),F(1,21)),
                   (F(9,13),F(1,19),F(1,29)),
                   (F(1,23),F(1,20),F(1,22))):
        factors=[mat(mat(tr(rot(t)),Z),rot(t)) for t in angles]
        bad={i for i,p in enumerate(factors) if abs(p[0][0])<F(1,2)}
        marks={i for i,b in enumerate(sups) if b & (bad|strong)}
        qp=[eye(2) if j in bad else a for j,a in enumerate(factors)]
        g0=prodmat(qp)[0][0]
        assert abs(g0)>=F(1,2)**n
        def weight(active,numerator):
            current=E
            for idx,gate in zip(weakid,forward):
                if idx==-1:
                    if not numerator:
                        continue
                elif idx==-2:
                    gate=prodmat(factors if numerator else qp)
                elif idx in active:
                    gate=matrix_sub(gate,E)
                else:
                    continue
                current=mat(gate,current)
            return current[0][0]/g0

        univ=tuple(range(len(sups)))
        allsets=list(subsets(univ))
        wn={B:weight(B,True) for B in allsets}
        wd={B:weight(B,False) for B in allsets}
        t=F(2)
        pol=lambda a,B: sum(a[A]*t**len(A) for A in subsets(B))
        den={B:pol(wd,B) for B in allsets}
        full=pol(wn,univ)
        decomp=F(0)
        for B in allsets:
            if all(c&marks for c in comps(B,G)):
                closed=set(B)|marks|{j for i in B for j in G[i]}
                remainder=tuple(j for j in univ if j not in closed)
                decomp+=wn[B]*t**len(B)*den[remainder]
        assert decomp==full
        rho=F(1,4*(1+max(map(len,G))))
        for B in allsets:
            assert den[B]!=0
            for i in B:
                assert abs(den[B]/den[tuple(j for j in B if j!=i)]-1)<=rho
        assert abs(full/den[univ])<=2**(len(marks)+len(strong))
        u=E
        for v in ops:
            u=mat(v,u)
        p=prodmat(factors)
        assert sum(wn.values())*g0==mat(mat(tr(u),p),u)[0][0]
    print("4 exact tilted readouts, signed physical normalization, and marked component split")


if __name__=="__main__":
    fold_test()
    check_core()
    tilted_test()
