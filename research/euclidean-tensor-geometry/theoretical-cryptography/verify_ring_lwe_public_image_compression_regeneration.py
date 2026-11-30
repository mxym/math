"""Exact toy replay of public-image fibers; no observations or Gaussian code."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def mul(a,b,q):
    n=len(a)
    y=[0]*n
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            y[(i+j)%n]+=(-1 if i+j>=n else 1)*v*w
    return tuple(v%q for v in y)


def linear(A,s,q):
    n=len(A[0])
    k=len(s)
    l=len(A)//k
    out=[]
    for i in range(l):
        xs=[mul(A[i*k+j],s[j],q) for j in range(k)]
        out.append(tuple(sum(x[t] for x in xs)%q for t in range(n)))
    return sum(out,())


def compose(A,U,k,q):
    n=len(A[0])
    result=[]
    for j in range(k):
        x=linear(A,[U[i*k+j] for i in range(k)],q)
        result.append(tuple(x[i:i+n] for i in range(0,len(x),n)))
    return tuple(result[j][i] for i in range(len(result[0])) for j in range(k))


def residue_sizes(q,n):
    p=2
    sizes=[]
    while q>1:
        if q%p:
            p+=1
            continue
        while q%p==0:
            q//=p
        if p==2:
            sizes.append(2)
        else:
            y,f=p%(2*n),1
            while y!=1:
                y=(y*p)%(2*n)
                f+=1
            sizes += [p**f]*(n//f)
    return sizes


def fixtures():
    fibers=orbits=graphs=joint=0
    for q,n,l,k in ((2,1,3,2),(2,2,2,2),(4,1,2,2),(6,1,2,2),
                    (3,2,2,1),(5,2,2,1),(6,2,2,1),(9,2,2,1),(5,1,3,1)):
        R=list(product(range(q),repeat=n))
        S=list(product(R,repeat=k))
        group=[]
        for U in product(R,repeat=k*k):
            if len({linear(U,s,q) for s in S})==len(S):
                group.append(U)
        assert F(len(group),len(R)**(k*k)) == prod(
            1-F(1,Q**j) for Q in residue_sizes(q,n) for j in range(1,k+1))
        Uset=set(group)
        buckets=defaultdict(set)
        shape_n=l*n
        noise=[(0,)*shape_n, tuple((i+1)%q for i in range(shape_n)),
               tuple((i%2)%q for i in range(shape_n))]
        for A in product(R,repeat=l*k):
            C=frozenset(linear(A,s,q) for s in S)
            buckets[C].add(A)
        chart=0
        graph_records=set()
        for C,As in buckets.items():
            G=min(As)
            got=Counter(compose(G,U,k,q) for U in group)
            assert set(got)==As
            assert len(set(got.values()))==1
            assert set(A[:k*k] in Uset for A in As) == {G[:k*k] in Uset}
            if G[:k*k] in Uset:
                assert len(As)==len(group)
                B=()
                Gmod=G[:k*k]
                # Normalize graph by finding the inverse on the tiny fixture.
                if l>k:
                    Z=tuple(tuple(int(i==j and t==0) for t in range(n))
                            for i in range(k) for j in range(k))
                    T=next(U for U in group if compose(Gmod,U,k,q)==Z)
                    B=compose(G,T,k,q)[k*k:]
                    ID=compose(G,T,k,q)
                    assert frozenset(linear(ID,x,q) for x in S)==C
                assert B not in graph_records
                graph_records.add(B)
                chart+=1
            baseline=Counter(tuple((x+e)%q for x,e in zip(c,v)) for c in C for v in noise)
            for A in As:
                marginal=Counter(tuple((x+e)%q for x,e in zip(a,v))
                                 for a in [linear(A,z,q) for z in S] for v in noise)
                assert marginal==Counter({z:m*(len(S)//len(C)) for z,m in baseline.items()})
                joint+=1
            orbits+=len(got)
        assert chart==len(R)**((l-k)*k)
        graphs+=chart
        fibers+=len(buckets)
    return fibers,orbits,graphs,joint


def scope_fixture():
    a=((1,),(1,))
    b=((2,),(2,))
    S=[((i,),) for i in range(3)]
    assert {linear(a,s,3) for s in S} == {linear(b,s,3) for s in S}
    assert linear(a,((1,),),3) != linear(b,((1,),),3)


if __name__=='__main__':
    scope_fixture()
    print('PASS image classes / presentations / systematic graphs / untouched correlated-noise cases:',
          fixtures())
