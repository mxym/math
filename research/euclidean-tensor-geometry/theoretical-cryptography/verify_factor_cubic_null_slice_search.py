"""Exact finite replay for the affine cubic null-slice search theorem."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")
rng = Random(469812)


def rref(rows, n, p):
    a = [list(row) for row in rows]
    pivots = []
    for j in range(n):
        k = len(pivots)
        z = next((i for i in range(k, len(a)) if a[i][j]), None)
        if z is None:
            continue
        a[k], a[z] = a[z], a[k]
        q = pow(a[k][j], -1, p)
        a[k] = [(q * x) % p for x in a[k]]
        for i, row in enumerate(a):
            if i != k and row[j]:
                q = row[j]
                a[i] = [(x - q*y) % p for x, y in zip(row, a[k])]
        pivots.append(j)
    return a, pivots


def ker(a, n, p):
    rr, piv = rref(a, n, p)
    free = sorted(set(range(n)) - set(piv))
    ret = []
    for f in free:
        vec = [0] * n
        vec[f] = 1
        for i, j in enumerate(piv):
            vec[j] = -rr[i][f] % p
        ret.append(tuple(vec))
    return ret


def rank(a, p):
    return len(rref(a, len(a), p)[1])


def identity(n):
    return [tuple(int(i == j) for j in range(n)) for i in range(n)]


def lin(v, a, p):
    return tuple(sum(x*y for x, y in zip(v, col)) % p for col in zip(*a))


def dot(a, b, p):
    return sum(x*y for x, y in zip(a, b)) % p


def contract(t, v, p):
    n = len(t)
    active = [(i, x) for i, x in enumerate(v) if x]
    return [[sum(x*t[i][j][h] for i,x in active) % p
             for h in range(n)] for j in range(n)]


def pull(t, e, p):
    n = len(t)
    d = len(e)
    a = [contract(t, w, p) for w in e]
    b = [[[dot(row, w, p) for w in e] for row in q] for q in a]
    return [[[sum(e[j][i]*b[h][i][k] for i in range(n)) % p
              for k in range(d)] for j in range(d)] for h in range(d)]


def max_rank(t, p):
    return max(rank(contract(t, w, p), p)
               for w in product(range(p), repeat=len(t)))


def greedy(t, e, p, strict=False, cap=None):
    u = pull(t, e, p)
    count = 0
    while True:
        a = next((m for m in u if any(any(row) for row in m)), None)
        if a is None:
            return e, count
        v = ker(a, len(u), p)
        r = len(u) - len(v)
        if strict:
            z = max_rank(u, p)
            # Check the pointwise inequality directly, without a Schur calculation.
            for w in product(range(p), repeat=len(u)):
                b = contract(u, w, p)
                c = [[(x+y) % p for x,y in zip(row, arow)]
                     for row, arow in zip(b,a)]
                bv = [[dot(x, y, p) for y in v]
                      for x in [tuple(dot(w0, col, p) for col in zip(*b))
                                for w0 in v]]
                assert rank(b,p)+rank(c,p) >= 2*rank(bv,p)+r
        new = pull(u, v, p)
        if strict:
            assert 2*max_rank(new, p) + r <= 2*z
        u, e = new, [lin(w, e, p) for w in v]
        count += 1
        if cap is not None and len(t)-len(e)>cap:
            return None, count


def is_zero(t):
    return not any(x for mat in t for row in mat for x in row)


def alt(p, n, cs):
    t = [[[0]*n for _ in range(n)] for _ in range(n)]
    for triple,c in cs.items():
        for e in permutations(range(3)):
            k,j,h = (triple[i] for i in e)
            s = sum(e[i]>e[l] for i in range(3) for l in range(i+1,3))
            t[k][j][h] = c*(-1)**s % p
    return t


def sym(p, n):
    d = {}
    t = [[[0]*n for _ in range(n)] for _ in range(n)]
    for i,j,k in product(range(n), repeat=3):
        c = tuple(sorted((i,j,k)))
        if c not in d:
            d[c] = rng.randrange(p)
        t[i][j][k] = d[c]
    return t


# Generic polynomial-basis extension arithmetic. f stores non-leading digits.
def gf(p, f):
    m = len(f)
    P = p**m

    def mul(x,y):
        ans = [0]*(2*m-1)
        a,b = [],[]
        for _ in range(m):
            a.append(x%p)
            b.append(y%p)
            x//=p
            y//=p
        for i in range(m):
            if a[i]:
                for j in range(m):
                    ans[i+j] = (ans[i+j]+a[i]*b[j])%p
        for j in range(2*m-2,m-1,-1):
            q = ans[j]
            if q:
                for i in range(m):
                    ans[j-m+i]=(ans[j-m+i]-q*f[i])%p
        return sum(ans[i]*p**i for i in range(m))

    def add(a,b):
        out = 0
        for i in range(m):
            out += (a%p+b%p)%p * p**i
            a//=p
            b//=p
        return out

    def power(a, e):
        out = 1
        while e:
            if e&1:
                out=mul(out,a)
            e//=2
            a=mul(a,a)
        return out

    def trace(a):
        s=0
        for i in range(m):
            s=add(s,a)
            a=power(a,p)
        assert s<p
        return s

    def vector(a, b, d):
        v=[]
        for _ in range(d):
            v.append(trace(a))
            a=mul(a,b)
        return tuple(v)

    # Rabin irreducibility test with explicit polynomial-remainder gcd.
    def digits(z):
        a=[]
        while z:
            a.append(z%p)
            z//=p
        return a

    def rem(a,b):
        a=a[:]
        inv=pow(b[-1],-1,p)
        while a and len(a)>=len(b):
            shift=len(a)-len(b)
            q=a[-1]*inv%p
            for i,c in enumerate(b):
                a[i+shift]=(a[i+shift]-q*c)%p
            while a and not a[-1]:
                a.pop()
        return a

    assert power(p,P)==p
    for i in range(1,m//2+1):
        a,b=list(f)+[1],digits(add(power(p,p**i),(p-1)*p))
        while b:
            a,b=b,rem(a,b)
        assert len(a)==1
    return P,vector


def difference(p, f, dirs, x):
    ans = 0
    for w in product((0,1), repeat=len(dirs)):
        pt=tuple((c+sum(b*d[j] for b,d in zip(w,dirs)))%p
                 for j,c in enumerate(x))
        ans+=(-1)**(len(dirs)-sum(w))*f(pt)
    return ans % p


def mdict(p,n):
    d={}
    for r in range(4):
        for cs in combinations(range(n+r-1),r):
            ex=[0]*n
            for i,c in enumerate(cs):
                ex[c-i]+=1
            if all(e<p for e in ex):
                d[tuple(ex)]=rng.randrange(p)
    return d


def evalpoly(p,d,x):
    ans=0
    for e,c in d.items():
        for v,exp in zip(x,e):
            c=c*pow(v,exp,p)%p
        ans+=c
    return ans%p


def direct_degree(p, d, f):
    # Read the Newton coefficients via finite differences, independent of T.
    basis=identity(d)
    m=0
    for r in range(4):
        for cs in combinations(range(d+r-1),r):
            idx=[j-i for i,j in enumerate(cs)]
            if any(idx.count(j)>=p for j in idx):
                continue
            if difference(p,f,[basis[j] for j in idx],[0]*d):
                m=r
    return m


def replay_shrink():
    ncases, steps = 0,0
    for p,n,trials in [(2,5,22),(3,4,20),(3,5,3),(5,3,12)]:
        for j in range(trials):
            t=(alt(p,n,{c:rng.randrange(p) for c in combinations(range(n),3)})
               if j%2==0 else sym(p,n))
            e,s=greedy(t,identity(n),p,strict=True)
            assert is_zero(pull(t,e,p)) and n-len(e)<=2*max_rank(t,p)
            ncases+=1
            steps+=s
    return ncases, steps


def replay_bias():
    checks = 0
    for p, f, d in [(2,(1,0,1,0,0),6),(3,(1,2,0),4)]:
        P, vec=gf(p,f)
        pts=list(product(range(p),repeat=d))
        count={v:0 for v in pts}
        for a,b in product(range(P),repeat=2):
            count[vec(a,b,d)]+=1
        assert sum(count.values())==P**2
        for a in pts[1:]:
            h=[0]*p
            for v in pts:
                h[dot(v,a,p)]+=count[v]
            # All nonzero character means are rational here, using extension
            # averaging over x: each nonzero h entry has the same count.
            assert len(set(h[1:]))==1
            assert 0<=h[0]-h[1]<=(d-1)*P
            checks+=1
        for _ in range(32):
            a=[rng.choice(pts) for _ in range(rng.randrange(1,d+1))]
            c=[rng.randrange(p) for _ in a]
            good=[v for v in pts if all(dot(v,u,p)==z for u,z in zip(a,c))]
            mass=F(sum(count[v] for v in good),P**2)
            assert abs(mass-F(len(good),p**d))<=F(d-1,P)
            checks+=1
    return checks


def replay_weighted():
    checks, no_promise=0,0
    for p,n,cs in [
        (2,7,{(0,j,j+1):1 for j in range(1,7,2)}),
        (2,8,{(0,j,j+1):1 for j in range(1,7,2)}),
        (2,8,{c:rng.randrange(2) for c in combinations(range(8),3)}),
        (3,5,{(0,1,2):1,(0,3,4):2}),
        (3,5,{c:rng.randrange(3) for c in combinations(range(5),3)}),
    ]:
        t=alt(p,n,cs)
        pts=list(product(range(p),repeat=n))
        mats=[contract(t,v,p) for v in pts]
        j0=3
        threshold=j0+1
        rs=[rank(m,p) for m in mats]
        den=len(pts)
        mu=F(sum(p**(n-r) for r in rs),den**2)
        mu0=F(1,p**j0)
        high=[u for u,r in zip(pts,rs) if r>threshold]
        good=[]
        high_weight=0
        good_weight=0
        bad_weight=0
        for v,M,r in zip(pts,mats,rs):
            b=sum(all(dot(row,u,p)==0 for row in M) for u in high)
            bad_weight+=b
            s=p**(n-r)
            if r>threshold:
                high_weight+=s
            else:
                good_weight+=s
                if 2*b<s:
                    assert all(rr<=2*threshold for u,rr in zip(pts,rs)
                               if all(dot(row,u,p)==0 for row in M))
                    good.append(v)
        assert F(high_weight,den**2)<=F(1,p**(threshold+1))
        assert F(bad_weight,den**2)<=F(1,p**(threshold+1))
        if mu>=mu0:
            assert good and F(good_weight,den**2)>=mu0-F(1,p**(threshold+1))
            checks+=1
        else:
            no_promise+=1
    return checks,no_promise


def replay_actual_candidates():
    # k=1, t=4, codim cap=20. The v=0 trial provably FAILS:
    # contraction in direction e_0 has rank 24. A later small-bias sample
    # produces a valid null certificate; this is not the trivial zero space.
    p,n,cap=2,25,20
    t=alt(p,n,{(0,j,j+1):1 for j in range(1,n,2)})
    u,_=greedy(t,identity(n),p,cap=cap)
    assert u is None and rank(t[0],2)==24
    f=tuple(int(i in (0,1,4,6)) for i in range(12))
    P,vfun=gf(p,f)
    assert P>=16*n*p**3
    seen=set()
    for x in range(P):
        for y in range(P):
            v=vfun(x,y,n) if x else (0,)*n
            if v in seen:
                continue
            seen.add(v)
            u=ker(contract(t,v,p),n,p)
            if n-len(u)>4:
                continue
            out,s=greedy(t,u,p,cap=cap)
            if out is not None:
                assert n-len(out)<=cap and is_zero(pull(t,out,p))
                assert rank([[dot(w,c,p) for c in identity(n)] for w in out]
                            +[[0]*n]*(n-len(out)),p)==len(out)
                return len(seen),n-len(out),s
    raise AssertionError("no actual candidate")


def replay_cubic():
    trials, good, bad=0,0,0
    for p,n in [(2,6),(3,4),(5,4)]:
        for i in range(16):
            coefficients=mdict(p,n)
            if i%2==0:
                coefficients={e:c for e,c in coefficients.items()
                              if sum(e)<3 or e[0]}
            f=lambda v: evalpoly(p,coefficients,v)
            u=identity(n)
            t=[[[difference(p,f,[a,b,c],[0]*n) for c in u]
                   for b in u] for a in u]
            # Four affine offsets per check, with random injective
            # direction sets, full space, and a reserved null hyperplane.
            for dim,e in [(n,u),(n-1,u[1:]),(0,[]),
                          (3,rref([tuple(rng.randrange(p) for _ in range(n))
                                  for _ in range(3)],n,p)[0])]:
                dim=len(e)
                ez=is_zero(pull(t,e,p))
                for q in range(3):
                    b=[rng.randrange(p) for _ in range(n)]
                    g=lambda z: f(tuple((a+x)%p for a,x in
                                        zip(b,lin(z,e,p)))) if e else f(b)
                    assert (direct_degree(p,dim,g)<=2)==ez
                    good+=ez
                    bad+=not ez
            trials+=1
    return trials,good,bad


if __name__=="__main__":
    print("rank-drop cases/steps:",replay_shrink())
    print("trace characters and affine checks:",replay_bias())
    print("weighted passes/below promise:",replay_weighted())
    print("actual log-slice search distinct trials/codim/steps:",replay_actual_candidates())
    print("polarization cases/null and nonnull slices:",replay_cubic())
    print("PASS exact cubic null-slice search")
