"""Exact finite checks for the exclusion of 46 even binary (21,10) words.

Standard Python 3.10+, no packages and no optimization solver. Keep assertions on.
The proof of why these are sufficient is in README.md.
"""
if not __debug__:
    raise RuntimeError("Do not disable assertions")
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from math import comb


def pairs_min(n,t):
    """Minimum sum of binom(c_i,2) for n slots containing t incidences."""
    a,b=divmod(t,n)
    return n*comb(a,2)+a*b


def check_caps():
    for k,p_max in enumerate([15,10,6,3,0]):
        p=p_max+1
        need=2*comb(p,2)
        # One variable per disjoint 5-group, each hit by each 7-set at most once.
        best=min(sum(pairs_min(5,u) for u in U)+pairs_min(21-5*k,7*p-sum(U))
                 for U in product(range(p+1),repeat=k))
        assert best>need
        print("k",k,"p",p,"required",best,"available",need)
    assert pairs_min(18,7*7)>2*comb(7,2)
    assert pairs_min(18,6*7)==2*comb(6,2)==30


def critical(p):
    # First two distance-16 agreement sets lie in R; next p points have residual labels F_i.
    A,B=31,31<<5
    F=[(1<<i)|(1<<(5+i))|((63^(3<<(2*i)))<<10) for i in range(p)]
    def opts(n,j):
        for I in combinations(range(16),n):
            z=sum(1<<i for i in I)
            if all((z&t).bit_count()==2 for t in (A,B)) and all((z&t).bit_count()==2+(i==j) for i,t in enumerate(F)):
                yield z
    Cs=list(opts(5,-1))
    H=[(j,z) for j in range(5) for z in opts(6,j)]
    succ=[sum(1<<i for i,(b,y) in enumerate(H) if i>k and (x&y).bit_count()==2-(a==b)) for k,(a,x) in enumerate(H)]
    vis=[0]*(9-p)
    def search(pool,left):
        vis[8-p-left]+=1
        if left==0:raise AssertionError("compatible labels found")
        while pool.bit_count()>=left:
            b=pool&-pool
            pool-=b
            search(pool&succ[b.bit_length()-1],left-1)
    for c in Cs:
        search(sum(1<<i for i,(j,z) in enumerate(H) if (z&c).bit_count()==1),8-p)
    print("critical edge",p, "C",len(Cs),"H",len(H),"nodes",vis)

def types():
    # a=(p,k,h,g): counts of positive defects 2,3,4,5.  q counts defect 1.
    for k,cap in enumerate([15,10,6,3,0]):
        for p in range(cap+1):
            yield p,k,0,0
    for p in range(7):
        yield p,0,1,0
    yield 0,0,0,1


def compatible(d,a,b):
    p,k,h,g=a
    r,l,hh,gg=b
    if d==4:
        return p+r<=10
    if d!=3:
        return True
    if max(k,l)==4 and min(k,l)>=2:
        return False
    if k+l==5 and p+r>=8:
        return False
    if k+l==6 and p+r>=5:
        return False
    return True


def numer(a):
    # 4T - A ignoring q, which can only reduce the result.
    p,k,h,g=a
    return 2*p+9*k+20*h+35*g


def check_bootstrap():
    assert max(map(numer,types()))==36
    assert 4*46*9+759-2101==2*157
    assert 157<13**2 and 40-(33-13)//2<=31  # defect-5 pair bound
    for a in types():
        if not any(a[1:]):
            assert numer(a)<=31
    for d in (3,4):
        for a,b in combinations_with_replacement(types(),2):
            i,j=a[d-2],b[d-2]
            if i*j and compatible(d,a,b):
                assert (numer(a)-31)*j+(numer(b)-31)*i<=0
    assert 46*31+759-2101==2*42
    assert 29**2<=21*42<31**2
    print("bootstrap alpha <= 42, odd |r| <= 29")


def key(d,a,r):
    p,k=a[:2] if d in (3,4) else (-1,-1)
    return (d,p,k,r)


def check_dual():
    Z={}
    for line in Path(__file__).with_name("weights.txt").read_text().splitlines():
        d,p,k,r,z=map(int,line.split())
        t=(d,p,k,r)
        assert t not in Z
        Z[t]=z
    seen=set()
    profiles=0
    worst=-10**9
    for a in types():
        p,k,h,g=a
        for q in range(46-sum(a)):
            counts=(q,p,k,h,g)
            A=sum(d*n for d,n in enumerate(counts,1))
            T=sum(comb(d,2)*n for d,n in enumerate(counts,1))
            r=2*A-33
            if r*r>21*42:
                continue
            F=-480+8*A+32*T
            cost=72*r*r+1142*r
            for d,n in enumerate(counts,1):
                if n:
                    t=key(d,a,r)
                    cost+=n*Z[t]
                    seen.add(t)
            val=153*F-cost
            assert val<=2625
            worst=max(worst,val)
            profiles+=1
    assert seen==set(Z)
    checks=0
    for d in range(1,6):
        for u,v in combinations_with_replacement(sorted(t for t in Z if t[0]==d),2):
            a=(*u[1:3],0,0)
            b=(*v[1:3],0,0)
            if compatible(d,a,b):
                assert Z[u]+Z[v]<=8*d*u[3]*v[3]
                checks+=1
    print("profiles",profiles,"weights",len(Z),"compatible pairs",checks,"maximum",worst)
    assert 46*2625<153*800
    print("contradiction:",46*2625,"<",153*800)
    print("PROVED: A_2(21,10) <= 45")


if __name__=="__main__":
    check_caps()
    for p in (2,3):
        critical(p)
    check_bootstrap()
    check_dual()
