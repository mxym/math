#!/usr/bin/env python3
"""Exact replay for FactorAnalyticProbabilityDimension.md."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode without -O")


def codeword(x,m):
    middle = x | ((x*x)<<m)
    return middle | ((((1<<(3*m))-1) ^ middle)<<(3*m))


def sums_key(x,y):
    # One mask records each digit 2; the other each digit 1.
    return x&y,x^y


def place_sum(key,offset,width):
    both,one = key
    mask = (1<<width)-1
    return (2*((both>>offset)&mask) + ((one>>offset)&mask))


def weight_vector(mask,coordinates):
    return prod(t for i,t in enumerate(coordinates) if mask>>i&1)


def circle(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


def test_real():
    pair_count = jet_count = 0
    rng = Random(27520261129)
    for m in range(1,9):
        n,r = 6*m,3*m
        words = [codeword(x,m) for x in range(1<<m)]
        assert len(set(words)) == len(words)
        assert all(word.bit_count()==r for word in words)
        seen = set()
        for x,y in combinations_with_replacement(range(1<<m),2):
            key = sums_key(words[x],words[y])
            assert key not in seen
            seen.add(key)
            a,b = place_sum(key,0,m),place_sum(key,m,2*m)
            assert a == x+y and b == x*x+y*y and (a*a-b)//2 == x*y
            pair_count += 1

        if m<=4:
            # Exponents are all even, so store the support mask of half the exponent.
            polynomial = {}
            for s in words:
                comp = ((1<<n)-1)^s
                u = comp
                while True:
                    v = s|u
                    polynomial[v] = polynomial.get(v,0) + (-1 if u.bit_count()&1 else 1)
                    if not u:
                        break
                    u = (u-1)&comp
            leading = {v:c for v,c in polynomial.items() if c and v.bit_count()<=r}
            assert leading == dict.fromkeys(words,1)
            for _ in range(8):
                angles = [circle(F(rng.randint(-4,4),rng.randint(3,9))) for _ in range(n)]
                amps = [prod(b if s>>i&1 else a for i,(a,b) in enumerate(angles)) for s in words]
                half = list(zip(amps[::2],amps[1::2]))
                value = sum(c * weight_vector(v,tuple(b*b for a,b in angles))
                            for v,c in polynomial.items() if c)
                assert value == sum(a*a+b*b for a,b in half)
                assert F(0) <= value <= F(1)
                jet_count += 1
    return pair_count,jet_count


def lift(x,sites):
    return sum(((x>>j)&1)<<i for j,i in enumerate(sites))


def flags_of(f,n):
    return tuple(i for i in range(n)
                 if any(f[a]!=f[a^(1<<i)] for a in range(1<<n)))


def bilinear_kernel(f,z,w):
    terms = tuple(a*b for a,b in zip(z,w))
    return sum(y*weight_vector(mask,terms) for mask,y in enumerate(f))


def test_complex_view():
    rules = orthogonal = 0
    rng = Random(45151)
    for n in range(1,4):
        z = [F(rng.randint(-8,8),rng.randint(1,8)) for _ in range(n)]
        w = [F(rng.randint(-8,8),rng.randint(1,8)) for _ in range(n)]
        for bits in range(1<<(1<<n)):
            f = tuple((bits>>s)&1 for s in range(1<<n))
            essential = flags_of(f,n)
            unused = tuple(i for i in range(n) if i not in essential)
            reduced = tuple(f[lift(s,essential)] for s in range(1<<len(essential)))
            zi = tuple(z[i] for i in essential)
            wi = tuple(w[i] for i in essential)
            pg = bilinear_kernel(f,z,w)
            pi = bilinear_kernel(reduced,zi,wi)
            gi = prod(1+a*b for a,b in zip(zi,wi))
            gj = prod(1+z[j]*w[j] for j in unused)
            assert pg == pi*gj
            # A rank-one W on the unused sites gives one explicit compressed
            # kernel for a fixed linear map B. Check its two expressions.
            vj = [rng.randint(-3,3) for _ in range(1<<len(unused))]
            zj,wj = tuple(z[j] for j in unused),tuple(w[j] for j in unused)
            az = sum(c*weight_vector(s,zj) for s,c in enumerate(vj))
            aw = sum(c*weight_vector(s,wj) for s,c in enumerate(vj))
            fz = tuple(az * weight_vector(s,zi) for s in range(len(reduced)))
            fw = tuple(aw * weight_vector(s,wi) for s in range(len(reduced)))
            assert sum(a*b for a,b in zip(fz,fw)) == gi*az*aw
            assert sum(a*b*c for a,b,c in zip(fz,fw,reduced)) == pi*az*aw
            # The slice difference is a nonzero polynomial exactly on essential bits.
            for i in range(n):
                other = tuple(j for j in range(n) if j!=i)
                slice_coeffs = tuple(f[lift(s,other)]-f[lift(s,other)|(1<<i)]
                                     for s in range(1<<len(other)))
                assert (i in essential) == any(slice_coeffs)
            rules += 1

    for k in range(6):
        r = tuple(F(2+i,3+i) for i in range(k))
        rr = tuple(tuple(t if not (mask>>i&1) else -1/t for i,t in enumerate(r))
                   for mask in range(1<<k))
        amplitude = tuple(tuple(weight_vector(j,point) for j in range(1<<k))
                          for point in rr)
        for i in range(1<<k):
            for j in range(1<<k):
                overlap = sum(a*b for a,b in zip(amplitude[i],amplitude[j]))
                assert overlap == prod(1+a*b for a,b in zip(rr[i],rr[j]))
                assert (overlap>0) == (i==j)
                orthogonal += 1
    return rules,orthogonal


if __name__ == "__main__":
    pair,jet = test_real()
    rules,overlaps = test_complex_view()
    print("PASS",pair,"pair sums;",jet,"exact rejection jets/packings;",
          rules,"Boolean kernels;",overlaps,"reciprocal-product overlaps")
