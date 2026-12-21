"""Exact verification of the finite certificates in README.md, Python >= 3.10.

All geometry after the analytic reductions is checked from scratch with
unbounded integers. No solver, random choices, or precomputed ray lists.
"""
from itertools import accumulate, combinations
from math import gcd, lcm
from certificates import BASE, EXTRA


def check(ok, *details):
    if not ok:
        raise ArithmeticError(details)


def row(q, d):
    check(len(q)**2 <= d and all(type(x) is int and x > 0 for x in q) and q)
    pairs = [x*y for x,y in combinations(q, 2)]
    vals = sorted([x*x for x in q] + pairs + [-x for x in pairs]
                  + [0]*(d-len(q)**2))
    return [0] + list(accumulate(vals))


def mixture(terms, d):
    """A positive integer multiple of a convex combination of normalized rows."""
    rows = [(c, row(q,d)) for c,q in terms]
    check(rows and all(type(c) is int and c > 0 for c,h in rows))
    mult = lcm(*(h[-1] for c,h in rows))
    return [sum(c*(mult//h[-1])*h[i] for c,h in rows) for i in range(d+1)]


def dot(h, ray):
    return sum(h[k]*x for k,x in ray)


def join(a, b, la, lb):
    v = {k:la*x for k,x in a}
    for k,x in b:
        v[k] = v.get(k,0) + lb*x
    g = gcd(*v.values())
    return tuple((k,x//g) for k,x in sorted(v.items()))


def bits(mask):
    while mask:
        unit = mask & -mask
        yield unit.bit_length()-1
        mask -= unit


def incidence(rays, length):
    """Bit i of output j is 1 iff ray i vanishes at coordinate j."""
    nonzero = [bytearray((len(rays)+7)//8) for _ in range(length)]
    for i,(_,support,_) in enumerate(rays):
        k,offset = divmod(i,8)
        for j in bits(support):
            nonzero[j][k] |= 1 << offset
    all_rays = (1 << len(rays))-1
    return [all_rays ^ int.from_bytes(b,'little') for b in nonzero]


def possible(zeros, size, outside, limit):
    """Rays with at most 'limit' positive coordinates in 'outside'."""
    check(limit >= 1)
    tab = [(1 << size)-1]*(limit+1)
    for k in bits(outside):
        z = zeros[k]
        for i in range(limit,0,-1):
            tab[i] = tab[i-1] | (tab[i] & z)
        tab[0] &= z
        if not tab[-1]:
            break
    return tab[-1]


def cut(rays, h, j, d):
    """Add h after j rows in dimension d. The last j coordinates are slacks."""
    length = d+j
    pos,neg,flat = [],[],[]
    for r,W in rays:
        s = dot(h,r)
        group = pos if s>0 else neg if s<0 else flat
        group.append((r,W,abs(s)))
    out = [(r,W) for r,W,s in flat]
    out.extend((r,W | (1 << length)) for r,W,s in pos)
    if len(pos) > len(neg):
        pos,neg = neg,pos  # remaining work is symmetric
    zeros = incidence(neg,length)
    full = (1 << length)-1
    all_zeros = None
    for a,A,s in pos:
        limit = j+2-A.bit_count()
        for k in bits(possible(zeros,len(neg),full^A,limit)):
            b,B,t = neg[k]
            W = A|B
            check(W.bit_count() <= j+2)
            # If either ray has j+1 positive coordinates, rank j is automatic.
            if limit != 1 and B.bit_count() != j+1:
                if all_zeros is None:
                    all_zeros = incidence(neg+pos+flat,length)
                candidates = (1 << len(rays))-1
                for i in bits(full^W):
                    candidates &= all_zeros[i]
                if candidates.bit_count() != 2:
                    continue
            out.append((join(a,b,t,s),W))
    return out


def enumerate_rays(m):
    d = m*m
    rays = [(((i,1),),1 << (i-1)) for i in range(1,d+1)]
    rows = []
    for j,q in enumerate(BASE[m]):
        h = row(q,d)
        rows.append(h)
        rays = cut(rays,h,j,d)
        check(len({W for r,W in rays}) == len(rays), j)
        print("row",j+1,q,"rays",len(rays),flush=True)
    for r,W in rays:
        vals = [dot(h,r) for h in rows]
        check(min(vals) >= 0 and all(w>0 for i,w in r), r)
        support = sum(1 << (i-1) for i,w in r)
        support |= sum(1 << (d+j) for j,v in enumerate(vals) if v)
        check(W == support, r)
    return [r for r,W in rays]


def polar(r, d, R, N, x, T, p, q, rows, last):
    """Check a strict supporting inequality at every interior knot."""
    knots = [(i, i if i<R else R+x if i==R else N+i-d, w) for i,w in r]
    total = sum(w for i,k,w in knots)
    prefix = start = 0
    tests = []
    for i,k,w in knots:
        prefix += (k-start)*total
        total -= w
        start = k
        if i != d:
            tests.append((i,p*k*T-q*prefix))
    check(tests, r)
    scale = (p*N-q)*T
    for z in range(len(rows)):
        h = rows[(last+z) % len(rows)]
        for i,v in tests:
            if h[-1]*v <= scale*h[i]:
                break
        else:
            return (last+z) % len(rows)
    raise ArithmeticError(("uncovered",r,N,x))


def verify(m):
    print("m =",m,flush=True)
    d,R = m*m,m*(m-1)//2
    end = 4*d-10 if m >= 3 else d-1
    first = {2:3,3:9,4:14}.get(m,4*m-1)
    tail = {6:26,7:30,8:42,9:52}.get(m,40)
    base = m*tail
    rays = enumerate_rays(m)
    rows = [mixture(terms,d) for terms in EXTRA[m]]
    peak = ((1,2),(d,1))
    g = gcd(m-1,2)
    central = ((R,2//g),(d,(m-1)//g))
    check(peak in rays and central in rays)
    targets = []
    for N in range(d,end+1):
        p,q = N+8,(N+2)**2
        check(p*(d-1)*N > q*d)
        targets.append((N,p,q))
    for n in range(first,tail):
        N = m*n
        k = ((m-1)*n+1)//2
        p,q = (m-1)**2*N+4*m*k, ((m-1)*N+2*k)**2
        check(p*(N+2)**2 > q*(N+8))
        targets.append((N,p,q))
    check(all(p*N > q for N,p,q in targets))
    early = end-d+1
    tail_count = exceptional = covered = skipped = 0
    for r in rays:
        if r == central:
            continue  # optimize this family analytically
        a = sum(w for i,w in r if i>=R)
        b = sum(w for i,w in r if i>R)
        S = sum(i*w for i,w in r)
        H = sum(min(i,j)*w*v for i,w in r for j,v in r)
        h = a+b
        delta = a-b
        K = h*S-H
        # Lower benchmark for all N >= base. Expand in u=N-base.
        k0 = K+(base-d)*a*b
        z = (d-1)*base+m
        c0 = 4*d*(z+m)*k0-z*z*h*h
        c1 = 4*d*((z+m)*a*b+(d-1)*k0)-2*(d-1)*z*h*h
        c2 = 4*d*(d-1)*a*b-(d-1)**2*h*h
        check(c0>0 and c1>=0 and c2>=0,r,c0,c1,c2)
        tail_count += 1
        if r == peak:
            continue  # its value is A_N exactly
        # Concave quadratic in N, so both endpoints suffice if strict.
        short = (early > 0 and 4*(d+8)*K > (d+2)**2*h*h and
                 4*(end+8)*(K+(end-d)*a*b) > (end+2)**2*h*h)
        skipped += int(short)
        last = 0
        count = 0
        for N,p,q in (targets[early:] if short else targets):
            if 4*p*(K+(N-d)*a*b) > q*h*h:
                continue
            U = S+(N-d)*b
            V = H+(N-d)*b*b
            # gap(x)=A*x^2+B*x+C. A=B=0 if the middle entries coincide.
            A = p*delta*delta
            B = (2*p*U-q*h)*delta
            C = p*U*U-q*V
            limit = N-d if delta else 0
            t = max(0,min(limit,(-B)//(2*A))) if A else 0
            if (A*t+B)*t+C > 0 and (t==limit or (A*(t+1)+B)*(t+1)+C > 0):
                continue
            for x in range(limit+1):
                if (A*x+B)*x+C <= 0:
                    last = polar(r,d,R,N,x,U+delta*x,p,q,rows,last)
                    count += 1
        exceptional += int(count>0)
        covered += count
    print("Tail polynomials",tail_count,"from n =",tail)
    print("Early interval excluded by endpoints for",skipped,"rays")
    print("Polar rows",len(rows),"exceptional rays",exceptional,"lifts",covered)
    print("PASS for m =",m,flush=True)


if __name__ == "__main__":
    for m in range(2,10):
        verify(m)
