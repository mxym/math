#!/usr/bin/env python3
"""Finite, generated consistency checks for principal-density-forward-convolution.
No inputs; enumerates only tiny synthetic forward distributions.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

getcontext().prec = 60
rng = Random(239166)


def add(x, y, q):
    return tuple((a+b) % q for a, b in zip(x, y))


def scale(x, a, q):
    return tuple(a*b % q for b in x)


def dot(x, y, q):
    return sum(a*b for a, b in zip(x, y)) % q


def vecs(q, d):
    return list(product(range(q), repeat=d))


def span(cols, q, d):
    s = {(0,)*d}
    for col in cols:
        s = {add(x, scale(col, j, q), q) for x in s for j in range(q)}
    return s


def rank(cols, q, d):
    """Prime-field Gaussian elimination."""
    piv = {}
    for col in cols:
        x = list(col)
        for j in range(d):
            if not x[j]:
                continue
            if j in piv:
                x = [(a-x[j]*b) % q for a,b in zip(x,piv[j])]
            else:
                a = pow(x[j], -1, q)
                piv[j] = [(a*b) % q for b in x]
                break
    return len(piv)


def mix(H, rho):
    zero = next(x for x in H if not any(x))
    return {x: (1-rho)/len(H)+(rho if x == zero else 0) for x in H}


def conv(tables, q, d):
    out = {(0,)*d: F(1)}
    for table in tables:
        scratch = {}
        for x, a in out.items():
            for y, b in table.items():
                z = add(x,y,q)
                scratch[z] = scratch.get(z, F(0))+a*b
        out = scratch
    return out


def lifts(H, t, d, q):
    for l in range(t):
        if l == t-1:
            yield [(scale(h,-1,q))*(t-1) for h in H]
        else:
            yield [(0,)*(l*d)+h+(0,)*((t-2-l)*d) for h in H]


def rank_average(gens, rho, q, d):
    total = F(0)
    for mask in product((0,1),repeat=len(gens)):
        act = [x for i,H in enumerate(gens) if mask[i] for x in H]
        mass = prod(1-a if active else a for a, active in zip(rho,mask))
        total += mass*q**(d-rank(act,q,d))
    return total


def envelope_checks():
    n = 0
    for q,d in ((2,2),(2,3),(3,2)):
        world = vecs(q,d)
        for _ in range(12):
            m = 2+rng.randrange(2)
            gens = [rng.sample(world,rng.randrange(1,3)) for j in range(m)]
            rho = [F(rng.randrange(1,5),5) for j in range(m)]
            depol = [mix(span(H,q,d),r) for H,r in zip(gens,rho)]
            L = conv(depol,q,d)
            zero = (0,)*d
            height = L[zero]*q**d
            assert height == max(L.values())*q**d == rank_average(gens,rho,q,d)
            n += 1
            for t in (2,3,4)[:2+(m==2)]:
                G = [K for H in gens for K in lifts(H,t,d,q)]
                E = sum((p*q**d)**t for p in L.values())/q**d
                assert rank_average(G,[a for a in rho for _ in range(t)],q,d*(t-1)) == E
                if t == 2:
                    assert rank_average(gens,[a*a for a in rho],q,d) == E
                n += 1
            # An arbitrary point-translation mixture stays within the same Fourier budgets.
            other = []
            for table in depol:
                H = list(table)
                a = rng.choice(H)
                other.append({x: (2*table[x]+table[add(x,a,q)])/3 for x in H})
            Q = conv(other,q,d)
            assert max(Q.values())*q**d <= height
            for t in (2,3,4):
                assert sum(p**t for p in Q.values()) <= sum(p**t for p in L.values())
                n += 1
    return n


def subs(E):
    for m in range(len(E)+1):
        yield from combinations(E,m)


def flag(v, ws, q, d):
    prev = ()
    blocks = []
    while len(prev) < len(v):
        remaining = [i for i in range(len(v)) if i not in prev]
        r0 = rank([v[i] for i in prev],q,d)
        scores = {}
        for S in subs(remaining):
            if S:
                jump = rank([v[i] for i in prev+S],q,d)-r0
                assert jump > 0
                scores[S] = sum(ws[i] for i in S)/jump
        lam = max(scores.values())
        chosen = tuple(i for i in remaining if any(i in S and val==lam for S,val in scores.items()))
        assert scores[chosen] == lam
        jump = rank([v[i] for i in prev+chosen],q,d)-r0
        blocks.append((chosen,jump,lam))
        prev += chosen
    assert all(a[2]>b[2] for a,b in zip(blocks,blocks[1:]))
    return blocks


def moments(t,q,u):
    if t == 0:
        return 1+(q-1)*u
    return ((1+(q-1)*u)**t+(q-1)*(1-u)**t)/q


def dec(x):
    return D(x.numerator)/D(x.denominator)


def profile_checks():
    n, g = 0, 0
    for q,d in ((2,2),(2,3),(3,2)):
        base = [tuple(int(j==i) for j in range(d)) for i in range(d)]
        for i in range(38):
            world = vecs(q,d)[1:] if i%2 else base
            v = base+[rng.choice(world) for m in range(rng.randrange(1,5))]
            weights = [F(rng.randrange(1,7)) for _ in v]
            blocks = flag(v,weights,q,d)
            c = {i:weights[i]/lam for S,_,lam in blocks for i in S}
            assert sum(c.values()) == d
            for S in subs(list(range(len(v)))):
                assert sum(c[i] for i in S) <= rank([v[i] for i in S],q,d)
                g += 1
            bases = [B for B in combinations(range(len(v)),d)
                     if rank([v[i] for i in B],q,d)==d]
            nonparallel = len({min(scale(x,a,q) for a in range(1,q)) for x in v})>d
            L = conv([mix(span([x],q,d),F(1,2**int(w))) for x,w in zip(v,weights)],q,d)
            for t in (0,2,3,4,5):
                bound = prod(moments(t,q,D(2)**(-dec(lam)))**jump for _,jump,lam in blocks)
                B = [rng.choice(bases) for _ in range(5)]
                c2 = {i:F(sum(i in b for b in B),len(B)) for i in range(len(v))}
                other = prod(moments(t,q,D(2)**(-dec(weights[i]/x)))**dec(x) for i,x in c2.items() if x)
                assert other+ D("1e-50") >= bound
                E = q**d*max(L.values()) if t==0 else sum((p*q**d)**t for p in L.values())/q**d
                assert dec(E) <= bound+D("1e-50")
                assert (abs(dec(E)-bound)>D("1e-40")) == nonparallel
                n += 1
    return n,g


def compression_checks():
    def bit(j):
        return tuple(int(i==j) for i in range(3))
    e,f,h = [bit(j) for j in range(3)]
    tables = [mix(span([v],2,3),F(1,2)) for v in [e]*7+[f]*6+[h,add(h,e,2)]]
    L = conv(tables,2,3)
    pr = {a:sum(p for x,p in L.items() if x[2]==a) for a in range(2)}
    eps = (1+F(1,2**7))*(1+F(1,2**6))-1
    for x in vecs(2,3):
        assert abs(L[x]-pr[x[2]]/4) <= eps*pr[x[2]]/4
    z = (0,0,0)
    p0,p1 = F(1,4),F(3,4)
    def correlated(line):
        return {z:p0*F(3,4), line:p0*F(1,4),
                h:p1*F(1,4), add(h,line,2):p1*F(3,4)}
    # Neither support lies within H=span(e,f); conditional bias flips at quotient 1.
    L = conv([correlated(e)]*7+[correlated(f)]*6,2,3)
    pr = {a:sum(p for x,p in L.items() if x[2]==a) for a in range(2)}
    for x in vecs(2,3):
        assert abs(L[x]-pr[x[2]]/4) <= eps*pr[x[2]]/4
    return 16


def radix_checks():
    n = 0
    for v in (3,4):
        e = list(combinations(range(v),2))
        for E in subs(e):
            if not E:
                continue
            inc = [tuple(int(x in z) for x in range(v)) for z in E]
            independent = []
            for x in inc:
                if rank(independent+[x],2,v)>len(independent):
                    independent.append(x)
            d,m = len(independent),len(inc)
            K = max(m+d+1,d*d+(d-1).bit_length()+2)
            B = 2**K
            noisy = [mix(span([x],2,v),F(1,2)) for x in inc]
            noisy += [mix(span([x],2,v),F(1,B)) for x in independent]
            out = conv(noisy,2,v)
            assert len(out)==2**d
            assert all(abs(p*2**d-1)<=F(1,2**(d*d)) for p in out.values())
            A = out[(0,)*v]*2**(m+d)*B**d
            assert A.denominator==1
            A = int(A)
            val = 0
            for _ in range(d+1):
                A,r = divmod(A,B)
                val += r
            expected = sum(2**(d-rank([inc[i] for i in S],2,v)) for S in subs(list(range(m))))
            assert A==0 and val==expected
            n += 1
    return n


if __name__ == "__main__":
    print("PASS heterogeneous height, moment and perturbation rows:",envelope_checks())
    p,g = profile_checks()
    print("PASS principal bounds/rigidity and base inequalities:",p,g)
    print("PASS prefix/conditional relative comparison rows:",compression_checks())
    print("PASS graph single-call radix fixtures:",radix_checks())
