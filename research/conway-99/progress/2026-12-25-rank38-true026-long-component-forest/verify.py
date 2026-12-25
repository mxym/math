from itertools import combinations, product
from math import comb
from collections import Counter

def ok(m,q):
    if q<0 or q%2 or q%7 != 5*m*m%7: return False
    j=min(m%7,(-m)%7)
    return (q==0 or q>=28) if not j else q>={1:26,2:20,3:38}[j]

def allowed(m,w):
    return ok(m,2*m*(14-m)-14*w)

def edge(a,b): return (min(a,b),max(a,b))

def trees(n):
    for adj in product(*(range(i) for i in range(1,n))):
        yield frozenset((j,i) for i,j in enumerate(adj,1))

def degrees(graph,n):
    d=[0]*n
    for a,b in graph:d[a]+=1;d[b]+=1
    return d

def subcheck(G,n):
    masks=[(1<<a)|(1<<b) for a,b in G]
    for S in range(1,1<<n):
        if not allowed(S.bit_count(),sum(S&e==e for e in masks)):return False
    return True

def beta(n,b):
    q,r=divmod(n,b)
    return b*comb(q,2)+r*q

def main():
    assert {m: max(w for w in range(25) if allowed(m,w)) for m in (3,4,5,6,8)}=={3:2,4:3,5:5,6:5,8:5}
    assert [w for w in range(25) if allowed(7,w)]==[0,1,2,3,4,5,7]
    assert not any(allowed(15,w) for w in range(110))
    radii=[r for r in range(1,53) if 2*r>=28 and (2*r)%14==0 and ok(2,104-2*r)]
    assert radii==[14,21,28,35,42]
    for a,b,cap in [(42,42,14),(35,42,21),(35,35,28)]:
        assert max(r for r in radii if ok(3,234-2*(a+b+r)))==cap
    assert 16*26-2*(4*42+2*14)==24
    assert not ok(4,24)
    assert all(not allowed(m,w) for m,w in [(4,4),(6,6),(8,7),(10,10),(12,10)])
    good=Counter()
    for n in range(2,8):
        U=set(combinations(range(n),2))
        seen=set(trees(n))
        seen.update(G|{f} for G in list(seen) for f in U-G)
        for G in seen:
            if not subcheck(G,n):continue
            d=degrees(G,n)
            if len(G)==n:
                assert n in (5,7) and d==[2]*n
                good[n,'cycle']+=1
            else:
                assert n<=6 and len(G)==n-1
                good[n,'tree']+=1
                if n==6:
                    assert 2*n*(14-n)-14*len(G)==26
                    rr=[26+(sum(26 if j==i else -9 if edge(i,j) in G else -2 for j in range(n))) for i in range(n)]
                    assert rr==[42-7*t for t in d]
                    if min(rr)>=28: assert sorted(rr)==[28]*4+[35]*2
    assert good[5,'cycle'] and good[7,'cycle'] and good[6,'tree']
    assert 4*5==20 and 26-2*9-2*2==4 and 5*(-2)==-10
    assert 26-16==10 and 2*(-2)==-4 and allowed(7,7) and not allowed(8,7)
    for a,b,c in product(radii,repeat=3):
        if min(a,b)>=28: assert a+b>c
    for n in range(2,7):
        assert 5*(n-1)<=4*n+(n==6)
    assert beta(11363,8428)==2935 and beta(11363-800,8428)-1200==935
    print('PASS. Accepted topologically labelled tree/cycle covers:', sorted(good.items()))
    print('Six-tree inverse; unique pair sums; coupled 020 receipts; 2935/935 checked.')
if __name__=='__main__':main()

