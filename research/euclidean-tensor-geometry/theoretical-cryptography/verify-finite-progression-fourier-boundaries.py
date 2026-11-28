"""Exact finite checks for two Fourier tractability boundaries."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm, isqrt, prod
from random import Random


def tiny_group(ns):
    pts = tuple(product(*(range(n) for n in ns)))
    zero = pts[0]

    def add(x,y):
        return tuple((a+b)%n for a,b,n in zip(x,y,ns))

    def scale(a,x):
        return tuple(a*b%n for b,n in zip(x,ns))

    def order(x):
        return lcm(*(n//gcd(n,a) for n,a in zip(ns,x)))

    @lru_cache(None)
    def subgroup(x):
        return tuple(sorted(scale(j,x) for j in range(order(x))))

    def sig(A,seq):
        w = {}
        f = Counter()
        for c,L in seq:
            if c == zero:
                continue
            h = subgroup(c)
            assert gcd(L,len(h)) == 1
            w[h] = w.get(h,1)*L
            f[c] -= 1
            f[scale(L,c)] += 1
        v = []
        B = A
        for a in pts[1:]:
            b = scale(-1,a)
            if a > b:
                continue
            if a != b:
                B = add(B,scale(f[a],a))
            x = f[a] + f[b]
            if x:
                v.append((a,x))
        return tuple(sorted((h,z) for h,z in w.items() if z != 1)),tuple(v),B

    def law(A,seq):
        x = {A:1}
        for c,L in seq:
            y = Counter()
            for j in range(L):
                s = scale(j,c)
                for a,w in x.items():
                    y[add(a,s)] += w
            x = y
        div = gcd(*x.values())
        return tuple(x.get(p,0)//div for p in pts)

    return pts,zero,add,scale,order,sig,law


def full_signature_checks():
    rng = Random(8687)
    checks = reflections = radix = collisions = 0
    for ns in ((2,),(6,),(12,),(18,),(2,2),(4,2),(4,4),(6,2),(6,4),(3,3),(12,2),(2,2,2)):
        pts,z,add,scale,order,sig,law = tiny_group(ns)
        table = [(c,L) for c in pts for L in range(1,6) if gcd(order(c),L)==1]
        ls = list(product(table,repeat=2))
        ls += [tuple(rng.choice(table) for _ in range(rng.randrange(5))) for _ in range(100)]
        sl,lr = {},{}
        for j,seq in enumerate(ls):
            A = z if j%3 else rng.choice(pts)
            def check(A,seq):
                ss = sig(A,seq)
                p = law(A,seq)
                assert sl.setdefault(ss,p) == p
                assert lr.setdefault(p,ss) == ss
                return ss
            prev = len(sl)
            ss = check(A,seq)
            checks += 1
            collisions += prev == len(sl)
            if seq and j%29 == 0:
                c,L = seq[0]
                aa = add(A,scale(L-1,c))
                assert check(aa,((scale(-1,c),L),)+seq[1:]) == ss
                reflections += 1
            if j%47 == 0:
                c = rng.choice(pts)
                d = order(c)
                a,b = next((a,b) for a,b in product(range(2,20),repeat=2) if gcd(a*b,d) == 1)
                assert check(A,seq+((c,a*b),)) == check(A,seq+((c,a),(scale(a,c),b)))
                radix += 1
    return checks, collisions, reflections, radix


def divisors(q):
    return tuple(i for i in range(1,q+1) if q%i == 0)


def mod_poly(a,b,quotient=False):
    a = list(a)
    q = [0]*max(0,(len(a)-len(b)+1))
    assert b[-1] == 1
    for j in range(len(a)-len(b),-1,-1):
        t = a[len(b)+j-1]
        q[j] = t
        for i,x in enumerate(b):
            a[i+j] -= t*x
    assert not any(a[len(b)-1:])
    if quotient:
        assert not any(a)
        return tuple(q)
    return a[:len(b)-1]


@lru_cache(None)
def cyclo(d):
    a = (-1,)+(0,)*(d-1)+(1,)
    for e in divisors(d)[:-1]:
        a = mod_poly(a,cyclo(e),True)
    return a


def rules(n,seq):
    return tuple((gcd(n,c),gcd(n,c*L)) for c,L in seq)


def closure(cap,rs):
    used = set()
    while True:
        for k,(c,d) in enumerate(rs):
            if d%cap == 0 and c%cap:
                assert k not in used
                used.add(k)
                new = gcd(cap,c)
                assert cap%new == 0 and new < cap
                cap = new
                break
        else:
            return cap


def rank_count(n,rs,cap=None):
    if cap is None:
        cap = n
    dic = {n:1}
    for lo,hi in rs:
        new = Counter(dic)
        for x,v in dic.items():
            new[gcd(x,hi)] -= v
            new[gcd(x,lo)] += v
        dic = {x:v for x,v in new.items() if v}
    return sum(v*gcd(x,cap) for x,v in dic.items())


def survives(d,rs):
    return all(hi%d != 0 or lo%d == 0 for lo,hi in rs)


def zero_checks():
    rng = Random(38319)
    checked=0
    for n in range(2,75):
        ds=divisors(n)
        basis, groups = [],[]
        for j in range(45):
            seq=[(rng.randrange(-2*n,2*n),rng.randrange(1,2*n)) for _ in range(rng.randrange(8))]
            rs=rules(n,seq)
            law=[1]+[0]*(n-1)
            for a,L in seq:
                nxt=[0]*n
                for b,w in enumerate(law):
                    for i in range(L):
                        nxt[(b+a*i)%n] += w
                law=nxt
            live={d for d in ds if any(mod_poly(law,cyclo(d)))}
            assert live == {d for d in ds if survives(d,rs)}
            for c in ds:
                got=closure(c,rs)
                yes={d for d in live if c%d == 0}
                assert got in yes and all(got%d == 0 for d in yes)
                assert rank_count(n,rs,c) == sum(gcd(x,n)==n//d for d in yes for x in range(n))
            p=closure(n,rs)
            assert all(law[j]==law[(j+p)%n] for j in range(n))
            assert all(any(law[j]!=law[(j+h)%n] for j in range(n)) for h in range(1,p))
            g=all(lo%gcd(p,hi)==0 for lo,hi in rs)
            assert g == (live == set(divisors(p)))
            if g:
                assert all(gcd(p//gcd(p,a),L)==1 for a,L in seq)
            if basis:
                k=rng.randrange(len(basis))
                assert (live <= groups[k]) == all(lo%closure(hi,rs)==0 for lo,hi in basis[k])
                assert (groups[k] <= live) == all(lo%closure(hi,basis[k])==0 for lo,hi in rs)
            basis.append(rs)
            groups.append(live)
            checked += 1
    return checked


def prime(q):
    return q>=2 and all(q%a for a in range(2,isqrt(q)+1))


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def counting_checks():
    rng=Random(1846)
    total=0
    for v in range(1,8):
        graph_edges=list(combinations(range(v),2))
        for ell in (3,5,7,13):
            r=next(p for p in range(v+3,100) if p!=ell and prime(p))
            rs=[i for i in range(1,r) if i!=2][:v]
            ps=[]
            for i in rs:
                p=crt(2,ell,i,r)
                while not prime(p):
                    p+=ell*r
                assert p!=2 and p%ell==2 and p%r==i
                ps.append(p)
            n=2*prod(ps)
            assert len(set(ps))==v
            for it in range(25):
                es=[e for e in graph_edges if rng.randrange(2)]
                vc=0
                live=mass=0
                seq=[(n//(2*ps[i]*ps[j]),2) for i,j in es]
                rr=rules(n,seq)
                for sel in product((0,1),repeat=v):
                    x=prod(p for p,b in zip(ps,sel) if b)
                    w=prod(p-1 for p,b in zip(ps,sel) if b)
                    good=all(sel[i] or sel[j] for i,j in es)
                    assert survives(x,rr)
                    assert survives(2*x,rr)==good
                    vc+=good
                    live+=1+good
                    mass+=w*(1+good)
                assert live==(1<<v)+vc and rank_count(n,rr)==mass
                assert (mass-n//2)%ell == vc%ell
                total+=1
    return total


def large_nested():
    n=2**512*3**120*5**80*7**40
    seq=[(n>>i,2) for i in range(1,513)]
    rr=rules(n,seq)
    p=n>>512
    assert closure(n,rr)==p==rank_count(n,rr)
    return n.bit_length(),len(rr)


if __name__=="__main__":
    print("PASS full signature/distribution dictionaries, collisions, reflections and radix identities:",
          *full_signature_checks())
    print("PASS exact cyclotomic zero, period, capped ranks and containment cases:",zero_checks())
    print("PASS graph-count residue gadgets:",counting_checks())
    print("PASS large nested caps bits/rules:",*large_nested())
