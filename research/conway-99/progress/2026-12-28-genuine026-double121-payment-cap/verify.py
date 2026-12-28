"""Finite exact two-shore incidence bound; no solver or graph realizability assumptions."""
from collections import Counter
from math import comb
INF=10**8
def minimum_pairs(n,k):
    if k<0 or (n==0 and k):return INF
    if k==0:return 0
    a,r=divmod(k,n);return (n-r)*comb(a,2)+r*comb(a+1,2)
def brute(a):
    if not a:return {(0,0,0)}
    out=set()
    for h in range(2,2*a+1):
        for k in range(2,2*a+1):
            if min(comb(h,2),comb(k,2))<a:continue
            for m in range(h*k+1):
                def single(h,k):
                    v=4*h+2*a-m
                    if not 0<=v<=4*(13-k):return -INF
                    return h*(h-1)-a-minimum_pairs(h,2*a)-minimum_pairs(k,m)-minimum_pairs(13-k,v)
                P=single(h,k);N=single(k,h);C=2*h*k-3*m
                up,un=10*h-4*a,10*k-4*a
                if min(P,N,C,up,un)<0:continue
                if P<minimum_pairs(73,up) or N<minimum_pairs(73,un) or P+N+C<minimum_pairs(73,up+un):continue
                out.add((m,h,k))
    return out
expected=[0,2,10,18,28]
for a in range(5):
    vals=brute(a);m=max(v[0]for v in vals)
    print('internal edges per shore',a,'open integer triples',len(vals),'maximum',m,'sizes at maximum',sorted((h,k)for v,h,k in vals if v==m))
    assert m==expected[a]
# Separate direct calculation for the three largest putative levels in the only borderline 8-by-8 case.
assert all(2*(52-minimum_pairs(8,m)-minimum_pairs(5,40-m))+128-3*m<minimum_pairs(73,128)for m in range(29,41))
print('PASS. Upper bounds only; surviving integer triples are not asserted to occur.')
