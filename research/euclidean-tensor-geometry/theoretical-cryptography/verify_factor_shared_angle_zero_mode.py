#!/usr/bin/env python3
"""Exact finite replay for FactorSharedAngleZeroMode.md."""
from fractions import Fraction as F
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, without -O")


def add(a,b):
    out = dict(a)
    for k,v in b.items():
        out[k] = out.get(k,0) + v
        if not out[k]:
            del out[k]
    return out


def scale(a,c):
    return {k:v*c for k,v in a.items() if v*c}


def mul(a,b):
    out = {}
    for i,v in a.items():
        for j,w in b.items():
            out[i+j] = out.get(i+j,0) + v*w
    return {k:v for k,v in out.items() if v}


def power(a,n):
    out = {0:1}
    for _ in range(n):
        out = mul(out,a)
    return out


def abs2(a):
    return mul(a,{-k:v for k,v in a.items()})


def val_at_minus_one(a):
    return sum((-v if k&1 else v) for k,v in a.items())


def selector(m, total):
    for j in range(m):
        yield 'h',total+j
    for j in range(m):
        for _ in range(1<<j):
            # The other two sites of D_theta are pinned to one.
            yield 'phase',1<<(total+j)
    yield 'z',total
    for j in range(m):
        yield 'h',total+j


def and_chain(flags, target):
    prev = flags[0]
    for i,f in enumerate(flags[1:]):
        j = target+i
        yield 'h',j
        yield 'phase',(1<<prev)|(1<<f)|(1<<j)
        yield 'h',j
        prev = j


def symbolic(gates, output, initial=0, output_value=1):
    # Every path has the same number of Hadamards; the common real scale at
    # amplitude level is 2^(-num_h/2). Store integer polynomial numerators.
    state = {initial:{0:1}}
    nh = 0
    nt = 0
    for gate,j in gates:
        if gate == 'phase':
            nt += 1
            state = {x:({k+1:v for k,v in amp.items()} if (x&j)==j else amp)
                     for x,amp in state.items()}
        elif gate == 'x':
            state = {x ^ (1<<j):amp for x,amp in state.items()}
        elif gate == 'z':
            state = {x:scale(amp,-1) if x >> j & 1 else amp
                     for x,amp in state.items()}
        else:
            assert gate == 'h'
            nh += 1
            new = {}
            for x,amp in state.items():
                y = x & ~(1<<j)
                new[y] = add(new.get(y,{}),amp)
                z = y | (1<<j)
                new[z] = add(new.get(z,{}),scale(amp,-1 if x>>j&1 else 1))
            state = {x:amp for x,amp in new.items() if amp}
    prob = {}
    for x,a in state.items():
        if x >> output & 1 == output_value:
            prob = add(prob,abs2(a))
    prob = scale(prob,F(1,1<<nh))
    assert all(-nt<=k<=nt for k in prob)
    return prob


def accept_selector(m):
    # For this replay only, use an exact controlled natural output condition
    # separately from the theorem's phase-dependent AND.
    gates = list(selector(m,0))
    state = {0:{0:1}}
    nh = 0
    for gate,j in gates:
        if gate=='phase':
            state = {x:({k+1:v for k,v in p.items()} if x&j else p) for x,p in state.items()}
        elif gate=='z':
            state = {x:scale(p,-1) if x >> j & 1 else p for x,p in state.items()}
        else:
            assert gate == 'h'
            nh += 1
            new = {}
            for x,p in state.items():
                low = x & ~(1<<j)
                high = x | (1<<j)
                new[low] = add(new.get(low,{}),p)
                new[high] = add(new.get(high,{}),scale(p,-1 if x>>j&1 else 1))
            state = {x:p for x,p in new.items() if p}
    return scale(abs2(state.get(0,{})),F(1,1<<nh))


def normalized_triangle(m):
    return {k:F((m-abs(k))*(-1 if k&1 else 1),m*m)
            for k in range(1-m,m)}


def mean_disc(a,k):
    # The primitive power-of-two root satisfies x^(k/2)=-1. Reduce in the
    # corresponding cyclotomic quotient using integer/rational arithmetic.
    assert k>=2 and not k&(k-1)
    coeffs = {}
    for j in range(k):
        for s,v in a.items():
            i = (j*s)%k
            coeffs = add(coeffs,{i if i<k//2 else i-k//2:
                                  (v if i<k//2 else -v)*F(1,k)})
    return coeffs


def circle_delta(a,b):
    x = (a-b)%1
    return min(x,1-x)


def main():
    # All eight characters in the local projector expansion, including signs.
    for x in range(8):
        phase_power = sum((-1)**(s.bit_count()+(s&x).bit_count()) for s in range(1,8))
        assert phase_power + 1 == 8*(x==7)

    for m in range(1,7):
        M = 1<<m
        r = normalized_triangle(M)
        assert accept_selector(m) == r
        assert val_at_minus_one(r) == 1
        squared = mul(r,r)
        assert squared[0] == F(2*M*M+1,3*M**3)
        assert F(2,3*M) <= squared[0]
        assert mean_disc(squared,4*M) == {0:squared[0]}

    s = {0:F(1,2),1:F(-1,4),-1:F(-1,4)}
    flag_count = 0
    for n in range(2,8):
        gates = list(and_chain(tuple(range(n)),n))
        for x in range(1<<n):
            a = symbolic(gates,2*n-2,x)
            assert a == (power(s,n-1) if x == (1<<n)-1 else {})
            flag_count += 1

    rng = Random(27420261129)
    full_count = 0
    for m,nrep in ((1,32),(2,20),(3,4)):
        for _ in range(nrep):
            base = [('h',0),('h',1)]
            for _ in range(rng.randrange(3,10)):
                g = rng.choice(['h','x','phase'])
                base += [(g,7 if g == 'phase' else rng.randrange(3))]
            base += [('h',1)]
            start = rng.randrange(8)
            p = symbolic(base,1,start)
            gates = base+list(selector(m,3))+list(selector(m,3+m))
            flags = [1]+list(range(3,3+2*m))
            gates += [('x',j) for j in flags[1:]]
            gates += list(and_chain(flags,3+2*m))
            a = symbolic(gates,2+4*m,start)
            expected = mul(mul(p,power(s,2*m)),power(normalized_triangle(1<<m),2))
            assert a == expected
            assert val_at_minus_one(a) == val_at_minus_one(p)
            K = 2
            while K<=max(map(abs,a),default=0):
                K *= 2
            assert mean_disc(a,K) == ({0:a[0]} if a.get(0,0) else {})
            if m == 1:
                # Frequencies of the Pauli expansion are rescaled by eight.
                angle8 = {8*j:c for j,c in a.items()}
                assert mean_disc(angle8,8*K) == ({0:a[0]} if a.get(0,0) else {})
            full_count += 1

    # Numerical constants are checked with integer/rational arithmetic; pi
    # in the proof can be bounded between 3 and 22/7.
    assert F(3,2)*F(22,7) < 5
    for t in range(8192):
        m = 13+(t+1).bit_length()
        M = 1<<m
        g = t+2*(M-1)+2*m
        q0 = 2048*(t+1)
        q = 1024*q0
        assert 2*(t+2) > M//8192 >= t+2
        assert F(5*(2*t+2*m),M) < F(1,64)
        assert g >= M and g < 4*M
        assert 2*F(22,7)*(F(1,2*q0)+F(1,q)) < F(4,q0)
        assert F(2*q0,q)+F(1,128)+F(10*t,q0) < F(1,32)

    # Modest exactly rational spot checks for the phase-power covering step.
    phase_count = 0
    for q0,q in ((3,24),(5,40),(7,112)):
        short = [(F(a,d),F(1,d*q)) for d in range(1,q0)
                 for a in range(d) if gcd(a,d)==1]
        for j in range(365):
            alpha = F(j,365)
            if any(circle_delta(alpha,a)<=w for a,w in short):
                continue
            assert min(circle_delta(k*alpha,F(1,2)) for k in range(1,q+1)) \
                   <= F(1,2*q0)+F(1,q)
            phase_count += 1

    print("PASS",flag_count,"AND flag strings;",full_count,
          "full symbolic unitary instances;",phase_count,"rational phase covers")


if __name__ == '__main__':
    main()
