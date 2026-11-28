"""Independent block-graph drift and endpoint observation checks."""
from collections import defaultdict
from fractions import Fraction as Q


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def neg(a):
    return tuple(-x for x in a)


def mul(a,x):
    return tuple(sum(c*z for c,z in zip(r,x)) for r in a)


def ident(d):
    return tuple(tuple(int(j==k) for k in range(d)) for j in range(d))


def mm(a,b):
    return tuple(tuple(sum(r[k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b))) for r in a)


def mp(a,n):
    b=ident(len(a))
    for _ in range(n):
        b=mm(b,a)
    return b


def geometric(a,n,x):
    ans=(0,)*len(x)
    for _ in range(n):
        ans=plus(ans,x)
        x=mul(a,x)
    return ans


def reach(T, E, start, k):
    now={(start,(0,)*len(T))}
    powers=ident(len(T))
    for _ in range(k):
        by=defaultdict(list)
        for a,b,q in E:
            by[a].append((b,mul(powers,q)))
        now={(j,plus(p,y)) for i,p in now for j,y in by[i]}
        powers=mm(powers,T)
    return now


def blocks(T,E,V,M):
    return [(u,v,z) for u in V for v,z in sorted(reach(T,E,u,M))]


T=((1,1,0),(0,1,1),(0,0,1))
drift=(3,2,5)
p={0:(0,0,0),1:(6,-2,3),2:(-4,5,3)}
edge_k=[(0,1,1),(1,2,0),(2,0,-3),(0,0,0),(0,0,1),
        (1,0,0),(2,1,2)]
E=[(u,v,plus(plus(drift,p[u]),plus(neg(mul(T,p[v])),(k,0,0))))
   for u,v,k in edge_k]
checks=0
for M in (1,2,3):
    S=mp(T,M)
    block=blocks(T,E,range(3),M)
    bar=tuple(row[1:] for row in S[1:])
    bq=[(u,v,z[1:]) for u,v,z in block]
    # F_n([1,M;0,1]) = [n,M*n*(n-1)/2;0,n].
    drifts=set()
    for n in range(1,8):
        returns={z for v,z in reach(bar,bq,0,n) if v==0}
        assert len(returns)==1
        a,b=returns.pop()
        d1=Q(b,n)
        d0=(a-Q(M*n*(n-1),2)*d1)/n
        drifts.add((d0,d1))
    assert drifts=={geometric(T,M,drift)[1:]}
    d=drifts.pop()
    sub=[(u,v,plus(z,neg(d))) for u,v,z in bq]
    pot={}
    for u in range(3):
        for length in range(5):
            hits=sorted(z for v,z in reach(bar,sub,u,length) if v==0)
            if hits:
                assert len(hits)==1
                pot[u]=hits[0]
                break
        assert u in pot
    assert pot=={u:p[u][1:] for u in range(3)}
    new=[]
    D=(0,)+d
    for u,v,z in block:
        shifted=plus(plus(z,neg(D)),plus(neg((0,)+pot[u]),mul(S,(0,)+pot[v])))
        assert shifted[1:]==(0,0)
        new.append((u,v,shifted))
    for n in range(1,9):
        old=reach(T,E,0,M*n)
        f=geometric(S,n,D)
        rec={(v,plus(z,plus(f,neg(mul(mp(S,n),(0,)+pot[v])))))
             for v,z in reach(S,new,0,n)}
        assert rec==old
        checks+=1

# Transients can distinguish paths even when their projected value agrees.
# Both edges are loops and have only the nilpotent coordinate different.
nil=((0,0),(0,1))
for n in range(1,10):
    assert len(reach(nil,[(0,0,(0,1)),(0,0,(1,1))],0,n))==2
# A one-way SCC switch may contribute growth absent from all based loops.
j2=((1,1),(0,1))
E=[(0,0,(0,0)),(1,1,(0,0)),(0,1,(0,1))]
for n in range(1,25):
    hit=reach(j2,E,0,n)
    assert {z for v,z in hit if v==0}=={(0,0)}
    assert {z for v,z in hit if v==1}=={(j,1) for j in range(n)}
print(f"twisted drift: 21 normalized-return identities and {checks} exact endpoint panels")
print("nilpotent transients: 9 lengths; one-way switch barrier: 24 lengths")
