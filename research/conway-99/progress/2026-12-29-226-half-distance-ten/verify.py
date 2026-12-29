from itertools import combinations, product
from math import comb
from collections import Counter

def pc(x): return x.bit_count()
def masks(n,k): return [sum(1<<i for i in t) for t in combinations(range(n),k)]
for s in range(7,25):
    for e in range(12):
        db=23*s+4*comb(s,2)-14*e
        kb=99+db+18*s-22*s-42*s
        assert kb==99+2*s*s-25*s-14*e
        assert (-22+(7-3*s)+3*s)==-15
        assert 26+kb-30==95+2*s*s-25*s-14*e
assert 95+200-250-14<33 and 95+242-275-14==48
assert 45+23+2*(7*(-3)+6)<44
assert 45+23-2*(7*2+6)==28 and 28+23-2*(7*2+4)<21 and 28+23+2*(7*(-2)+4)<33

# Canonical triple of four-neighborhoods up to naming the ten ground vertices
# by their 3-bit membership types. d(v) gives precisely the B_p tips meeting v.
all4=masks(10,4); trio=set()
u=15
for v,w in combinations(all4,2):
    if u==v or u==w or max(pc(u&v),pc(u&w),pc(v&w))>1: continue
    trio.add(tuple(sorted(((u>>i)&1)|(((v>>i)&1)<<1)|(((w>>i)&1)<<2) for i in range(10))))
caps=Counter()
for col in trio:
    for T in combinations(range(10),3):
        b=[col[j] for j in T]
        if any(pc(z)>1 for z in b) or any(a&b for a,b in combinations(b,2)):continue
        M=b[0]|b[1]|b[2];a=pc(M)
        assert a in (2,3)
        # The other positive misses p and cannot meet a matched B_p tip.
        xs=[j for j in range(10) if j not in T and not (col[j]&M)]
        assert len(xs)<=4-a
        if a==2: assert all(col[j]==(7^M) for j in xs)
        caps[a,len(xs)]+=1

nr=ns=hi=0
for t in range(11):
    n=(9-t,40+3*t,30-3*t,t)
    if min(n)<0:continue
    assert (sum(n),sum(i*q for i,q in enumerate(n)),sum(comb(i,2)*q for i,q in enumerate(n)))==(79,100,30)
    if t>=5: assert comb(n[0],3)<t;continue
    for k in range(4):
        if not n[k]:continue
        for i,j in product(range(8),repeat=2):
            r=[(7-k+z,8+k-2*z,z,0) for z in (i,j)]
            if any(min(v)<0 or any(q>d-(a==k) for a,(q,d) in enumerate(zip(v,n))) for v in r):continue
            for z,v in zip((i,j),r):
                nr+=1
                assert sum(v)==15 and sum(a*q for a,q in enumerate(v))==8+k
                W=Counter({1:2,0:18})
                for a,d in enumerate(n):
                    W[1-a]+=d-v[a]-(k==a);W[-a]+=v[a];W[2-a]+=(k==a)
                assert sum(W.values())==99 and sum(a*d for a,d in W.items())==-33
                assert sum(a*a*d for a,d in W.items())==45
            holes=[n[0]-v[0] for v in r]
            for eps,axy,bxy,ax in product(range(2),range(2),range(2),range(t+1-(k==3))):
                if not eps and axy!=bxy:continue
                upper=4-n[0]+sum(holes)+eps
                assert upper==2*k-1-t-i-j+eps
                lower=4+axy+bxy-ax-i-j
                sp=6+2*k-t+ax-axy-bxy+eps
                assert upper-lower==sp-11
                ns+=1
                if k<=1:assert sp<11
                if k==2 and sp>=11:assert eps==1 and axy==bxy==0 and sp==11
                if k==3 and not eps and sp>=11:
                    assert sp==11 and ax==t-1 and axy==bxy==0
                    if upper>=0:
                        hi+=1
                        assert (t-1)+i+j+upper==4
                if k==3 and eps: assert sp<=12
    assert 10*n[0]+9*n[1]+64*n[2]+4*n[3]==2370-171*t
    assert 9*n[1]+64*n[2]+4*n[3]==2280-161*t
assert hi and any(k[0]==2 for k in caps) and any(k[0]==3 for k in caps)
print('PASS',len(trio),'triples',dict(sorted(caps.items())),nr,'row instantiations',ns,'overlap cases',hi,'high-root four-common demands')
