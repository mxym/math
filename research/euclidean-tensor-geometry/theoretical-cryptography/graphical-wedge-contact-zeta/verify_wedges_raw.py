#!/usr/bin/env python3
"""Raw wedge congruences versus content and projective equality depths."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache


def rank(n, edges):
    cs = list(range(n))
    ans = 0
    for u, v in edges:
        x, y = cs[u], cs[v]
        if x != y:
            cs = [x if z == y else z for z in cs]
            ans += 1
    return ans


def environment(p, L, mode):
    Q = p**L
    def val(x):
        j = 0
        while j < L and x % p == 0:
            j += 1
            x //= p
        return j
    if mode == "integer":
        def determinant(a,b,c,d):
            return (a*d-b*c)%Q
    else:
        digs=[tuple((a//p**i)%p for i in range(L)) for a in range(Q)]
        def determinant(a,b,c,d):
            aa,bb,cc,dd=digs[a],digs[b],digs[c],digs[d]
            return sum((sum(aa[i]*dd[k-i]-bb[i]*cc[k-i] for i in range(k+1))%p)*p**k
                       for k in range(L))
    return Q,val,determinant


def raw(p,L,mode,r,n,edges):
    Q,val,det=environment(p,L,mode)
    cols=list(product(range(Q),repeat=r))
    pairs=list(combinations(range(r),2))
    tab=[[min(val(det(a[i],a[j],b[i],b[j])) for i,j in pairs) for b in cols]
         for a in cols]
    W=Counter(tuple(tab[cols[u]][cols[v]] for u,v in edges)
              for cols in product(range(len(cols)),repeat=n))
    return W,len(cols)**n


def compare(p,L,mode,r,n,edges):
    tab,tot=raw(p,L,mode,r,n,edges)
    s=sum(p**i for i in range(r)); d=r-1
    ca=[F(p**r-1,p**(r*(i+1))) for i in range(L)]+[F(1,p**(r*L))]
    masks=[rank(n,[e for j,e in enumerate(edges) if (mask>>j)&1])
           for mask in range(1<<len(edges))]
    @lru_cache(None)
    def angular(b):
        j=1; ans=F(1)
        while True:
            u=sum(1<<i for i,t in enumerate(b) if t>=j)
            if not u:
                return ans
            ans/= (s if j==1 else p**d)**masks[u]
            j+=1
    depths=[]
    for a in product(range(L+1),repeat=n):
        w=F(1)
        for i in a:
            w*=ca[i]
        depths.append((w,tuple(a[u]+a[v] for u,v in edges)))
    cnt=0
    for b in product(range(L+1),repeat=len(edges)):
        exact=F(sum(v for x,v in tab.items() if all(t<=z for t,z in zip(b,x))),tot)
        alt=sum(w*angular(tuple(max(0,t-z) for t,z in zip(b,shift)))
                for w,shift in depths)
        assert exact==alt,(p,L,mode,r,n,edges,b,exact,alt)
        cnt+=1
    return tot,len(tab),cnt


def main():
    P=((0,1),(1,2));T=P+((0,2),);C=P+((2,3),(0,3))
    D=T+((2,3),);K4=tuple(combinations(range(4),2))
    panels=[
        (2,3,2,3,T),(2,2,2,4,C),(2,2,2,4,D),
        (2,2,3,3,T),(2,3,3,2,((0,1),)),
        (3,2,2,3,P),(3,2,2,3,T),
        (2,2,2,4,((0,1),(2,3))),(2,1,2,4,K4),(3,1,3,3,T),
        (5,1,2,2,((0,1),)),(2,2,2,2,()),
    ]
    totals=[compare(p,L,mode,r,n,e)
            for p,L,r,n,e in panels for mode in ("integer","polynomial")]
    print("Raw quotient panels / full column tuples / nonzero profiles / threshold checks:",
          len(totals),*map(sum,zip(*totals)))


if __name__ == "__main__":
    main()
