#!/usr/bin/env python3
"""Exact finite arithmetic in the near-Welch Seidel reduction, Python 3 only."""
from itertools import product
from math import comb, factorial, isqrt
from fractions import Fraction


def require(test, message):
    if not test:
        raise RuntimeError(message)


def evaluate(coefficients, x):
    result = 0
    for item in coefficients:
        result = result*x + item
    return result


def hermite_psd(f):
    """Hermite matrix of power sums, with all roots counted with multiplicity."""
    k = len(f)-1
    sums = [k]
    for t in range(1, 2*k-1):
        if t <= k:
            sums.append(-sum(f[j]*sums[t-j] for j in range(1, t))-t*f[t])
        else:
            sums.append(-sum(f[j]*sums[t-j] for j in range(1, k+1)))
    H = [[sums[i+j] for j in range(k)] for i in range(k)]
    for i in range(k):
        pivot = H[i][i]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(H[i][j] for j in range(i+1,k)):
                return False
            continue
        for j in range(i+1,k):
            for l in range(j,k):
                H[j][l] = H[l][j] = pivot*H[j][l]-H[i][j]*H[i][l]
    return True


def even_index_congruence(f):
    """Tests 2^j|c_j for even j in the original degree-thirteen h."""
    k = len(f)-1
    h = [0]+[(a//(1<<(j-1)))%2 for j,a in enumerate(f) if j]
    for _ in range(13-k):
        h = [0]+h+[0]
        h = [h[j]^h[j+1] for j in range(len(h)-1)]
    return not any(h[::2])


def residuals(k):
    Q = 4*k-3
    removed = 13-k
    for trace in range(-isqrt(k*Q), isqrt(k*Q)+1):
        if (trace-1-2*k)%4:
            continue
        tail = 7-trace
        if abs(tail)>2*removed or (tail+2*removed)%4:
            continue
        if k == 1:
            if trace*trace == Q and abs(trace)==1:
                f = (1,-trace)
                if even_index_congruence(f):
                    yield f
            continue
        if (trace*trace-Q)%4:
            continue
        a2 = (trace*trace-Q)//2
        if k == 2:
            if abs(a2) != 2:
                continue
            mids = [(a2,)]
        else:
            ranges = []
            for j in range(3,k):
                B = isqrt((comb(k,j)**2*Q**j)//k**j)
                d = 1<<(j-1)
                B = (B//d)*d
                ranges.append(range(-B,B+1,d))
            d = 1<<(k-1)
            mids = ((a2,)+a for a in product(*ranges,(-d,d)))
        for tail_coefficients in mids:
            f = (1,-trace)+tail_coefficients
            if not even_index_congruence(f):
                continue
            if evaluate(f,2)==0 or evaluate(f,-2)==0:
                continue
            if hermite_psd(f):
                yield f


def exp_lower(z, terms):
    return sum(z**j/factorial(j) for j in range(terms+1))


def run():
    for n, size_bound in ((287,13),(286,25),(285,39)):
        s = 288-n
        Q = 48*s+s*s
        admissible = []
        for m in range(1,43):
            exponent = m-(n%2 and m%2)
            if Q**m >= m**m * 2**(2*exponent):
                admissible.append(m)
        require(max(admissible)==size_bound, f"wrong determinant cutoff at {n}")
        print(n,"determinant cutoff",size_bound)

    require(Fraction(49,52)**13 < 1, "degree 13 determinant")
    require(exp_lower(Fraction(7,5),5)>4, "log(4) bound")
    require(exp_lower(Fraction(11,10),6)>3, "log(3) bound")
    require(Fraction(39,70)**7 < Fraction(1,16), "degree 13 peeling bound")
    require(Fraction(49,48)**12 < 4, "degree 12 determinant")
    require(exp_lower(Fraction(3,4),4)>2, "log(2) bound")
    require(Fraction(1,3)**3 < Fraction(1,16), "degree 12 peeling bound")

    survivors = [tuple(residuals(k)) for k in range(1,7)]
    require(survivors==[((1,1),),(),(),(),(),()], "degree 13 residuals")
    print("degree 13 residuals",survivors)
    require((7-(-1)+2*12)//4==8, "degree 13 positive multiplicity")
    require((7-(-1)+2*10)//4==7, "degree 12 positive multiplicity")
    require(abs((-1-48)*(-1)*((-1)**2-4))==147 < 287, "rational projector")
    bound = 17*(48**2+48-4)*16//2**4
    require(bound==39916 < 287**2, "quadratic projector norm")
    print("quadratic norm bound",bound)
    print("PASS")


if __name__ == "__main__":
    run()
