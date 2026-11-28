"""Exact actual-circuit replay for the Gaussian path normal-form obstruction."""
from functools import lru_cache
from itertools import combinations
from verify_factor_path_gowers_acceptance import (
    ep, interp, pairfun, paths, root, solve, zsum,
)
if not __debug__:
    raise RuntimeError("Run without -O.")


def build(m):
    g=[]
    for j in range(m):
        a,b,c,t,s,u,v=[7*j+i for i in range(7)]
        def toff(target, x, y):
            g.extend((('h',target),('ccz',target,x,y),('h',target)))
        for x in (a,b,c):
            g.append(('h',x))
        toff(t,a,b)
        toff(s,t,c)
        g.append(('t',s))
        toff(s,t,c)
        toff(t,a,b)
        toff(u,b,c)
        toff(v,a,u)
        g.append(('i',v))
        toff(v,a,u)
        toff(u,b,c)
        for x in (a,b,c):
            g.append(('h',x))
    for j in range(m):
        g.append(('cx',7*m,7*j))
    return g


def inds(w):
    while w:
        x=w&-w
        yield x.bit_length()-1
        w^=x


def tensor_rows(n,P):
    rows={}
    def add(ids):
        for a in set(ids):
            tail=list(ids)
            tail.remove(a)
            k=tuple(tail)
            rows[k]=rows.get(k,0)^(1<<a)
    for w,v in P.items():
        ids=list(inds(w))
        r=len(ids)
        if r==1 and v&1:
            add(ids*3)
        elif r==2 and v&2:
            i,j=ids
            add([i,i,j])
            add([i,j,j])
        elif r==3 and v&4:
            add(ids)
    return [mask for mask in rows.values() if mask]


def substitute(n,P,o,bs):
    rows=[0]*n
    for j,a in enumerate(bs):
        for i in inds(a):
            rows[i]|=1<<j
    lifts=[]
    for i,row in enumerate(rows):
        v=(o>>i)&1
        h={0:v} if v else {}
        for r in (1,2,3):
            for cc in combinations(inds(row),r):
                y=sum(1<<j for j in cc)
                h[y]=((-1)**v*(-2)**(r-1))%8
        lifts.append(h)

    def multiply(a,b):
        c={}
        for u,x in a.items():
            for v,y in b.items():
                c[u|v]=(c.get(u|v,0)+x*y)%8
        return {w:r for w,r in c.items() if r}

    Q={}
    for w,e in P.items():
        a={0:e}
        for i in inds(w):
            a=multiply(a,lifts[i])
        for u,s in a.items():
            Q[u]=(Q.get(u,0)+s)%8
    Q={u:s for u,s in Q.items() if s}
    assert all(u.bit_count()<=3 and
               (not(s%2) if u.bit_count()==2 else
                not(s%4) if u.bit_count()==3 else True)
               for u,s in Q.items())
    return Q


def reduce_character(n,P):
    passes=0
    while n:
        o,R=solve(n,[(a,0) for a in tensor_rows(n,P)])
        assert o==0
        if not R:
            break
        r=R[0]
        pivot=r.bit_length()-1
        B=[r]+[1<<j for j in range(n) if j!=pivot]
        assert len(B)==n
        P=substitute(n,P,0,B)
        coef={w>>1:a for w,a in P.items() if w&1}
        assert all(w.bit_count()<=1 and a==4 for w,a in coef.items())
        lc=0
        for w in coef:
            lc|=w
        proof=solve(n-1,[(lc,int(0 in coef))])
        assert proof is not None
        P={w>>1:a for w,a in P.items() if not(w&1)}
        P=substitute(n-1,P,*proof)
        n=len(proof[1])
        passes+=1
    return n,P,passes


def actual(m):
    n=7*m+1
    h,wires,f=paths(n,0,build(m))
    d,phi=pairfun(h,wires,f,[(1<<(7*m),0)])
    phase=interp(d,lru_cache(None)(phi),8,3)
    phase={w:e for w,e in phase.items() if e}
    assert d==37*m-1 and h==22*m
    size,P,passes=reduce_character(d,phase)
    assert size==17*m+1
    assert len(solve(size,[(a,0) for a in tensor_rows(size,P)])[1])==0
    if m==1:
        zs=zsum(root(ep(P,x,8)) for x in range(1<<size))
        assert tuple(t<<passes for t in zs)==(1<<h,0,0,0)
    return d,size,passes


def symbolic(m):
    # Reconstruct the analytically claimed cube shadows separately.
    at=1
    w=0
    P={}
    singles=0
    for i in range(m):
        a,b,c,pp,pb,t,tb,q,qb,r,u,L,lb=range(at,at+13)
        s,sb,v,vb=range(at+13,at+17)
        at+=17
        for ids in [(a,b,pp),(w,b,pb),(t,c,q),(tb,c,qb),
                    (b,c,r),(a,u,L),(w,u,lb)]:
            P[sum(1<<j for j in ids)]=4
        for j,z in [(s,1),(sb,7),(v,7),(vb,1)]:
            P[1<<j]=z
            singles+=1
    assert at==17*m+1 and singles==4*m
    assert len(solve(at,[(a,0) for a in tensor_rows(at,P)])[1])==0
    return at


if __name__=="__main__":
    print("actual circuit pair reduction (raw, normal, Gaussian rounds):",
          [actual(m) for m in (1,2)])
    print("symbolic support ranks for m=1..8:",
          [symbolic(m) for m in range(1,9)])
    print("PASS Gaussian pathway identity boundary")
