#!/usr/bin/env python3
"""Exact small-algebra audits of the local quotient calculations."""
from itertools import product
from math import gcd
from random import Random

def solve(a, b, p):
    """A one-solution row reduction over the prime field."""
    a = [list(x) + [y] for x, y in zip(a, b)]
    n = len(a[0])-1
    at, piv = 0, []
    for j in range(n):
        k = next((i for i in range(at, len(a)) if a[i][j] % p), None)
        if k is None:
            continue
        a[at], a[k] = a[k], a[at]
        a[at] = [(x*pow(a[at][j], -1, p)) % p for x in a[at]]
        for i in range(len(a)):
            if i != at:
                q = a[i][j]
                a[i] = [(x-q*y) % p for x, y in zip(a[i], a[at])]
        piv.append(j)
        at += 1
    if any(row[-1] % p for row in a[at:]):
        return None
    x = [0]*n
    for i, j in enumerate(piv):
        x[j] = a[i][-1]
    return x

def trans(a):
    return list(zip(*a))

def mm(a, b, p):
    return [[sum(x*y for x, y in zip(row, col)) % p for col in trans(b)] for row in a]

def field_mul(a, b, p, d):
    if len(a) == 1:
        return [(a[0]*b[0]) % p]
    x, y = a
    u, v = b
    if p == 2:  # t^2+t+1
        return [(x*u+y*v) % p, (x*v+y*u+y*v) % p]
    return [(x*u+d*y*v) % p, (x*v+y*u) % p]

def center_trials():
    rng = Random(67228)
    count, parts = 0, 0
    # The rank routine sees a mixed multiplication basis only.
    for p in (2, 3, 5, 7, 11):
        d = next(x for x in range(1,p) if pow(x,(p-1)//2,p) == p-1) if p>2 else 1
        for trial in range(30):
            lengths = [1+int(rng.randrange(2) == 0) for _ in range(4)]
            cuts = [0]
            for x in lengths:
                cuts.append(cuts[-1]+x)
            dim = cuts[-1]
            I = [[int(i==j) for j in range(dim)] for i in range(dim)]
            change = [row[:] for row in I]
            for _ in range(15):
                i,j = rng.sample(range(dim), 2)
                c = rng.randrange(1,p)
                change[i] = [(x+c*y)%p for x,y in zip(change[i],change[j])]
            def vec(a):
                return [row[0] for row in a]
            inverse = list(trans([solve(change,b,p) for b in I]))
            assert mm(change,inverse,p) == I
            def get(x):
                return vec(mm(change,[[i] for i in x],p))
            def hide(x):
                return vec(mm(inverse,[[i] for i in x],p))
            zero = [0]*dim
            one = hide([int(i in cuts[:-1]) for i in range(dim)])
            def mul(x,y):
                xx,yy = get(x),get(y)
                return hide(sum((field_mul(xx[i:j],yy[i:j],p,d) for i,j in zip(cuts,cuts[1:])),[]))
            def sub(x,y):
                return [(a-b)%p for a,b in zip(x,y)]
            def support(x):
                sx=mul(x,x)
                y=solve(trans([mul(sx,b) for b in I]), x,p)
                assert y is not None
                e=mul(x,y)
                assert mul(x,e)==x and mul(e,e)==e
                return e,y
            def block_rank(mat,e,rk=0):
                if e == zero:
                    return []
                hit=next(((i,j,mul(e,a)) for i,row in enumerate(mat) for j,a in enumerate(row) if mul(e,a)!=zero),None)
                if hit is None:
                    return [(e,rk)]
                i,j,x=hit
                s,y=support(x)
                m=[[mul(s,sub(a,mul(mul(mat[ii][j], y),mat[i][jj])))
                    for jj,a in enumerate(row) if j!=jj]
                    for ii,row in enumerate(mat) if i!=ii]
                return block_rank(m,s,rk+1)+block_rank(mat,sub(e,s),rk)
            # Arbitrary relation matrices, plus separate diagonal rank fixtures.
            mat=[[[rng.randrange(p) for _ in range(dim)] for _ in range(4)] for _ in range(4)]
            if trial%3==0:
                vals=[rng.randrange(5) for _ in lengths]
                mat=[[hide(sum(([int(i==j and i<v)]+[0]*(t-1) for v,t in zip(vals,lengths)),[]))
                       for j in range(4)] for i in range(4)]
            got=block_rank(mat,one)
            evidence=[None]*4
            for e,rk in got:
                for u,i in enumerate(cuts[:-1]):
                    if get(e)[i]:
                        assert evidence[u] is None
                        evidence[u]=rk
            # Independent direct multilinear minors in the underlying fields.
            from itertools import combinations, permutations
            expect=[]
            for lo,hi in zip(cuts,cuts[1:]):
                t=hi-lo
                submat=[[get(x)[lo:hi] for x in row] for row in mat]
                def minor(rows, cols):
                    acc=[0]*t
                    for seq in permutations(range(len(rows))):
                        sign=(-1)**sum(seq[i]>seq[j] for j in range(len(seq)) for i in range(j))
                        v=[1]+[0]*(t-1)
                        for a,i in enumerate(rows):
                            v=field_mul(v,submat[i][cols[seq[a]]],p,d)
                        acc=[(a+sign*b)%p for a,b in zip(acc,v)]
                    return any(acc)
                expect.append(next((k for k in range(4,0,-1) if any(minor(i,j)
                              for i in combinations(range(4),k) for j in combinations(range(4),k))),0))
            assert evidence==expect
            count += len(expect)
            parts += len(got)
    print(f"center ranks in mixed bases: {count} hidden field components, {parts} computed partition cells")

def principal(u,p,k):
    q=p**k
    if p==2:
        return u%q
    return u*pow(pow(u,p**(k-1),q),-1,q)%q

def coordinates(u,p,k):
    q=p**k
    if p==2 and k==1:
        return (0,0)
    sign=int(p==2 and u%4==3)
    if sign:
        u=-u%q
    g=5 if p==2 else 1+p
    lo=2 if p==2 else 1
    ex=0
    for j in range(k-lo):
        assert (u-1)%(p**(j+lo))==0
        a=(u-1)//p**(j+lo)%p
        ex += a*p**j
        u=u*pow(g,-a*p**j,q)%q
    assert u==1
    return sign,ex

def subgroup(gens,m):
    if not gens:
        return {()}
    co={tuple(1 for _ in gens[0])}
    for g in gens:
        powers=[tuple(1 for _ in g)]
        while True:
            v=tuple(x*y%m for x,y in zip(powers[-1],g))
            if v==powers[0]:
                break
            powers.append(v)
        co={tuple(x*y%m for x,y in zip(a,b)) for a in co for b in powers}
    return co

def pair_order_1(p,k,j):
    # Units in a coupled two-coordinate order, with a true nonzero radical.
    q=p**k
    units=[x for x in range(1,q) if x%p]
    pair_pr={tuple(principal(x,p,k) for x in (a,b)) for a in units for b in units
             if (a-b)%p**j==0}
    gens=[(1,(1+p**j)%q)]
    for l in range(1,k):
        gens.extend([((1+p**l)%q,)*2,(1,(1+p**(j+l))%q)])
    S=subgroup(gens,q)
    assert pair_pr==S
    return len(S)

def companion_norm(p,k,poly):
    q=p**k
    d=len(poly)
    def mul(a,b):
        v=[0]*(2*d-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                v[i+j]+=x*y
        for i in range(2*d-2,d-1,-1):
            for j,x in enumerate(poly):
                v[i-d+j]-=v[i]*x
        return tuple(x%q for x in v[:d])
    from itertools import permutations
    E=[tuple(int(i==j) for i in range(d)) for j in range(d)]
    def norm(a):
        cols=[mul(a,b) for b in E]
        return sum((-1)**sum(pi[i]>pi[j] for j in range(d) for i in range(j))
                   * __import__('math').prod(cols[j][pi[j]] for j in range(d))
                   for pi in permutations(range(d))) % q
    N={norm(a) for a in product(range(q),repeat=d)}
    N={a for a in N if a%p}
    # Examples passed with polynomial reducing to t^d, so D=(t), all residue powers d.
    assert {x%p for x in N}=={pow(x,d,p) for x in range(1,p)}
    gens=[(norm(tuple(a+b for a,b in zip(E[0],v))),) for v in E[1:]]
    for l in range(1,k):
        gens += [(norm(tuple(a+p**l*b for a,b in zip(E[0],v))),) for v in E]
    assert subgroup(gens,q)=={(principal(x,p,k),) for x in N}
    return len(N)

def principal_trials():
    units=0
    for p in (2,3,5,7):
        for k in range(1,5):
            if p**k>500:
                continue
            for x in range(1,p**k):
                if x%p:
                    u=principal(x,p,k)
                    s,e=coordinates(u,p,k)
                    assert (-1)**s*pow(5 if p==2 else 1+p,e,p**k)%p**k==u
                    units+=1
    linked=sum(pair_order_1(p,k,j) for p,k in ((2,5),(3,4),(5,3),(7,2)) for j in range(1,k+1))
    norms=sum(companion_norm(p,k,poly) for p,k,poly in
              [(2,4,[2,0]),(2,2,[2,0,0,0]),(3,2,[3,0,0]),(5,2,[5,0]),(3,3,[0,0])])
    print(f"principal group: {units} unit coordinates, {linked} coupled image sizes, {norms} norm image sizes")

def transvection_trials():
    rng=Random(454376)
    from itertools import permutations
    count=0
    for p,k in [(2,3),(2,7),(3,4),(11,3)]:
        q=p**k
        for n in (2,3,4):
            Id=[[int(i==j) for j in range(n)] for i in range(n)]
            def sub(a,b):
                return [[(x-y)%q for x,y in zip(u,v)] for u,v in zip(a,b)]
            def noisy(a):
                return [[(x+p*rng.randrange(q//p))%q for x in row] for row in a]
            def unit(i,j):
                return [[int((a,b)==(i,j)) for b in range(n)] for a in range(n)]
            def idem(a):
                for _ in range(k.bit_length()+1):
                    a2=mm(a,a,q)
                    a3=mm(a2,a,q)
                    a=sub([[3*x for x in row] for row in a2], [[2*x for x in row] for row in a3])
                assert mm(a,a,q)==a
                return a
            def dt(a):
                return sum((-1)**sum(s[i]>s[j] for j in range(n) for i in range(j))
                    * __import__('math').prod(a[j][s[j]] for j in range(n))
                    for s in permutations(range(n)))%q
            for _ in range(100):
                U,V=Id,Id
                for _ in range(6):
                    i,j=rng.sample(range(n),2)
                    c=rng.randrange(q)
                    e,v=[row[:] for row in Id],[row[:] for row in Id]
                    e[i][j]=c
                    v[i][j]=-c
                    U,V=mm(U,e,q),mm(v,V,q)
                assert mm(U,V,q)==Id
                x=mm(mm(U,unit(0,0),q),V,q)
                y=mm(mm(U,unit(1,1),q),V,q)
                z=mm(mm(U,unit(0,1),q),V,q)
                e=idem(noisy(x))
                anti=sub(Id,e)
                f=idem(mm(mm(anti,noisy(y),q),anti,q))
                assert not any(map(any,mm(e,f,q)+mm(f,e,q)))
                ef=mm(mm(e,noisy(z),q),f,q)
                assert all((x-y)%p==0 for a,b in zip(ef,z) for x,y in zip(a,b))
                lift=[[(x+y)%q for x,y in zip(a,b)] for a,b in zip(Id,ef)]
                assert dt(lift)==1
                count+=1
    print(f"orthogonal-idempotent transvection lifts: {count} exact determinants (including F2 rank-two quotients)")

if __name__=="__main__":
    center_trials()
    principal_trials()
    transvection_trials()
