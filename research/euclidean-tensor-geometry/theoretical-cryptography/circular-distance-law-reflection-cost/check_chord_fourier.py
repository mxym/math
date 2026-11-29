"""Independent exact checks of chord quotients and balanced Fourier tests."""
from collections import Counter
from itertools import product
from math import prod
from random import Random


def cycprod(a,b,p):
    c=[0]*p
    for i,ai in enumerate(a):
        for j,bj in enumerate(b):
            c[(i+j)%p]+=ai*bj
    return c


def residue_word(f,p):
    return tuple(x-f[-1] for x in f[:-1])


def direct_chord_panels():
    rng=Random(20261129)
    panels=tuples=orbits=tests=0
    for p in (5,7,11):
        for k in (2,3,4):
            weight=tuple(rng.randrange(1,8) for _ in range(p))
            representatives={}
            group_average_by_distance={}
            dlaw,averaged_law=Counter(),Counter()
            records=[]
            for x in product(range(p),repeat=k):
                diff=tuple(min((x[i]-x[j])%p,(x[j]-x[i])%p)
                           for i in range(k) for j in range(i))
                v=tuple((n-x[0])%p for n in x)
                pair=min(v,tuple((-n)%p for n in v))
                assert representatives.setdefault(diff,pair)==pair
                val=sum(prod(weight[(g+sign*y)%p] for y in x)
                       for g in range(p) for sign in (-1,1))
                assert group_average_by_distance.setdefault(diff,val)==val
                dlaw[diff]+=prod(weight[y] for y in x)
                averaged_law[diff]+=val
                records.append((x,val))
            assert len(set(representatives.values()))==len(representatives)
            assert averaged_law==Counter({d:2*p*c for d,c in dlaw.items()})
            frequencies=[(n,)*k for n in range(p)]
            for _ in range(12):
                b=tuple(rng.randrange(p) for _ in range(k-1))
                frequencies.extend((b+((-sum(b))%p,),b+(rng.randrange(p),)))
            for f in frequencies:
                left=[0]*p
                for x,val in records:
                    left[sum(t*u for t,u in zip(f,x))%p]+=val
                if sum(f)%p:
                    right=[0]*p
                else:
                    c=[1]+[0]*(p-1)
                    for u in f:
                        d=[0]*p
                        for x,w in enumerate(weight):
                            d[(u*x)%p]+=w
                        c=cycprod(c,d,p)
                    right=[p*(c[j]+c[-j%p]) for j in range(p)]
                assert residue_word(left,p)==residue_word(right,p)
                tests+=1
            panels+=1
            tuples+=len(records)
            orbits+=len(representatives)
    return panels,tuples,orbits,tests


def representatives(v):
    return min(v,tuple(-a for a in v))


def balanced_signatures(weights,k):
    """Actual zero-sum frequency words via their nonnegative histograms."""
    modes=(0,)+weights+tuple(-a for a in weights)
    m=len(weights)
    q=len(modes)
    ans=set()
    def rec(i,remain,total,count):
        if i==q:
            if not remain and not total:
                v=tuple(count[1+j]-count[1+m+j] for j in range(m))
                ans.add(representatives(v))
            return
        if i+1==q:
            choices=(remain,)
        else:
            choices=range(remain+1)
        for j in choices:
            rec(i+1,remain-j,total+j*modes[i],count+(j,))
    rec(0,k,0,())
    return ans


def consecutive_tests():
    pairs=0
    alpha_pairs=0
    for M in range(3,19):
        p,q=2*M+1,5*M+1
        fl=[(j*p)//q for j in range(1,M+1)]
        assert all((j*p)%q for j in range(1,M+1))
        ce=[t+1 for t in fl]
        x=[(a+b)%4 for a,b in zip(fl,ce)]
        y=[(-a+b)%4 for a,b in zip(fl,ce)]
        def phase(n,z):
            return sum(a*b for a,b in zip(n,z))%4
        for a in range(1,M):
            for b in range(a,M-a+1):
                u=a+b
                v=[0]*M
                v[a-1]+=1
                v[b-1]+=1
                v[u-1]-=1
                c,d=phase(v,x),phase(v,y)
                assert c==d or (c+d)%4==0
                alpha_pairs+=1
        vs=[]
        for j in range(2,M+1):
            v=[0]*M
            v[0]+=1
            v[j-2]+=1
            v[j-1]-=1
            vs.append(v)
        eq=[phase(v,x)==phase(v,y) for v in vs]
        inv=[(phase(v,x)+phase(v,y))%4==0 for v in vs]
        assert not all(eq) and not all(inv)
        for a,b in product(vs,repeat=2):
            assert sum(abs(i-j) for i,j in zip(a,b))<=4
            pairs+=1
        v=tuple(a-b for a,b in zip(vs[0],vs[1]))
        c,d=phase(v,x),phase(v,y)
        assert c!=d and (c+d)%4!=0
    return alpha_pairs,pairs


def star_words():
    stats=[0,0]
    for ds in ((2,3),(3,4),(4,5),(2,3,5),(2,5,7)):
        P=prod(ds)
        w=(P,)+tuple(P//i for i in ds)
        for k in range(2,sum(sorted(ds)[-2:])+1):
            seen=balanced_signatures(w,k)
            predicted=set()
            for t in product(*(range(-(k//a),k//a+1) for a in ds)):
                if abs(sum(t))+sum(abs(e)*a for e,a in zip(t,ds))<=k:
                    predicted.add(representatives((sum(t),)+tuple(-e*a for e,a in zip(t,ds))))
            assert predicted==seen
            stats[0]+=1
            stats[1]+=len(seen)
    return tuple(stats)

if __name__=="__main__":
    print("Prime-grid chord panels / tuples / distance orbits / Fourier tests:",
          *direct_chord_panels())
    print("Consecutive-support cubic identities / quartic costs:",*consecutive_tests())
    print("Independent balanced-star word panels / relation signatures:",*star_words())
