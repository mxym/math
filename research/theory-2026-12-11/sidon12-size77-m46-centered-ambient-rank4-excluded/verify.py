
"""Exact small capacity checks for centered size-77 ambient rank four."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations

def sg(x, y):
    return 1 - 2 * ((x & y).bit_count() & 1)

def Q(x, kind):
    v = (x & 1) * ((x >> 1) & 1) + ((x >> 2) & 1) * ((x >> 3) & 1)
    v += (x & 3).bit_count() if kind == 'E' else x >> 4
    return v & 1

def setup(kind):
    n = 16 if kind == 'E' else 32
    A = range(n)
    odd = tuple(u for u in A if Q(u, kind))
    sums = [sum(sg(x, u) * (1 - 2 * Q(u, kind)) for u in A) for x in A]
    assert all(v % (n//4) == 0 for v in sums)
    K = [v//(n//4) for v in sums]
    return A,odd,K

@lru_cache(None)
def subtraction(coins, pair_cap, fiber_cap, M, rooms, radial):
    @lru_cache(None)
    def dfs(i,n,p0,p1,r0,r1,h):
        if i == len(coins):
            return 0
        value,phase,rad = coins[i]
        m = min(n,p1 if phase else p0,r1 if rad else r0,fiber_cap)
        return max(value*z+dfs(i+1,n-z,p0-z*(phase==0),p1-z*(phase==1),
                               r0-z*(rad==0),r1-z*(rad==1),h-z*(z-1)//2)
                   for z in range(m+1) if z*(z-1)//2 <= h)
    a,b = rooms
    return dfs(0,M,a,b,*radial,pair_cap)

def capacity(w,signed,M,rooms,radial=None):
    if signed:
        xs = tuple(sorted((abs(v),int(v>0),int(v>0)^(x>>4) if radial else 0)
                          for x,v in enumerate(w) if v))
        return w[0]-subtraction(xs,3,3,M,rooms,radial or (M,M))
    xs = tuple(sorted((-v,0,0) for v in w if v<0))
    return w[0]-subtraction(xs,7,4,M,(M,0),(M,M))

def minima(w,K):
    return [sorted(w[x] for x in range(1,len(w)) if K[x]==s) for s in (1,-1,0)]

def elliptic():
    A,O,K=setup('E')
    assert len(O)==10 and K[0]==-1 and K.count(1)==10
    count=defaultdict(int);gap={}
    for k in range(7,11):
        for B in combinations(O,k):
            w=[sum(sg(x,u) for u in B) for x in A]
            P,N,Z=minima(w,K)
            assert not Z
            c=[capacity(w,s,11,(8,9)) for s in (0,1)]
            for p in range(len(P)+1):
                for n in range(len(N)+1):
                    if p-n<4*(10-k)-5:
                        continue
                    target=-9*k-sum(P[:p])-sum(N[:n])
                    for s in (0,1):
                        key=(k,s)
                        count[key]+=1
                        d=c[s]-target
                        assert d>0
                        gap[key]=min(d,gap.get(key,d))
    assert dict(count)=={(k,s):n for k,n in ((7,1200),(8,1485),(9,560),(10,66)) for s in (0,1)}
    print('ELLIPTIC',sum(count.values()),'minimum',min(gap.values()),'rows',sorted(gap.items()))

def radical_cubic():
    A,O,K=setup('R')
    assert len(O)==16 and K[0]==0 and K.count(1)==10 and K.count(-1)==6
    count=defaultdict(int);gap={};tight=0
    for d in range(5):
        for missing in combinations(O,d):
            B=tuple(u for u in O if u not in missing)
            k=len(B);rad=16 in B
            w=[sum(sg(x,u) for u in B) for x in A]
            P,N,Z=minima(w,K)
            T=[]
            for wr in ((16,) if rad else (32,36,40)):
                for p in range(len(P)+1):
                    for n in range(len(N)+1):
                        z=p+n-(6+wr//4)
                        if not 0<=z<=len(Z) or p-n<1+2*d+(wr>32):
                            continue
                        T.append(-9*k-sum(P[:p])-sum(N[:n])-sum(Z[:z]))
            if not T:
                continue
            target=max(T)
            for s in (0,1):
                M=16 if rad else 17
                BOUNDS=tuple(([x-b*sg(j,16) for j,x in enumerate(w)],b)
                             for b in (range(-8,9,2) if rad else (0,)))
                low=max(capacity(v,s,M,(11,12))+b for v,b in BOUNDS)
                if low<=target:
                    assert rad and s and d==4
                    tight+=1
                    low=max(low,max(capacity(v,s,M,(11,12),(8,8))+b for v,b in BOUNDS))
                key=(d,rad,s);count[key]+=len(T)
                g=low-target
                assert g>0,(B,s,g)
                gap[key]=min(g,gap.get(key,g))
    expected={(d,r,s):n for d,r,n in ((0,True,24),(1,False,8),(1,True,285),
                (2,False,30),(2,True,1260),(3,True,2730),(4,True,2730)) for s in (0,1)}
    assert dict(count)==expected and tight==180
    print('RADICAL COVERAGE',sorted(count.items()))
    print('RADICAL CUBIC',sum(count.values()),'tight',tight,'minimum',min(gap.values()),'rows',sorted(gap.items()))

def radical_quadratic_residual():
    A,O,K=setup('R')
    masks=((4576,36727,59),(7696,34807,55),(8748,51063,62),
           (17482,42871,61),(34950,38775,60),(57616,34687,51))
    for d0,d1,ell in masks:
        D=[x for x in A if ((d0+(d1<<16))>>x)&1]
        assert sum(K[x] for x in D)==9
        vals={u:sum(sg(u,x) for x in D) for u in O}
        Z=[u for u in O if vals[u]==-6]
        B=[u for u in O if vals[u]==0]
        assert len(Z)==6 and len(B)==10 and 16 in Z
        assert [t for t in range(64) if all(sg(t,u|32)==1 for u in Z)]==[0,ell]
        assert all(sg(ell,u|32)==-1 for u in B)
        assert ell&48==48
        # All ten tags lie in the four-dimensional LINEAR active hyperplane.
        V=[u for u in A if sg(ell&31,u)==1]
        assert len(V)==16 and [u for u in V if Q(u,'R')]==B
        s=0
        for u in B:s^=u
        assert s==0
        chars={tuple(sg(x,u) for u in B) for x in A}
        # On zero extra coordinate: one +10 and all other 15 chars at ±2.
        assert sorted(abs(sum(c)) for c in chars)==[2]*15+[10]
        # On a nonzero extra coordinate the 10 signs have even parity.
        # All coefficients are 2 mod 4, and Parseval gives 160 squared mass.
        assert all((sum(c)-2)%4==0 for c in chars)
    assert 10-2*11-3*12-8>-60
    print('RADICAL QUADRATIC',len(masks),'residuals; final lower',10-2*11-3*12-8,'target',-60)

def polynomial():
    def defect(w,phase):
        s=(-1)**phase
        return w**4-4*w**3-(106+48*s)*w*w+(220+96*s)*w+1041+1104*s
    assert [defect(x,0) for x in (-11,-3,5,13,77)]==[0,0,0,0,32440320]
    assert [defect(x,1) for x in (-15,-7,1,9)]==[49152,0,0,0]
    assert [x*x-2*x-63 for x in (-15,-7,1,9)]==[192,0,-64,0]
    print('POLYNOMIALS',32440320,49152)

if __name__=='__main__':
    polynomial()
    elliptic()
    radical_cubic()
    radical_quadratic_residual()
