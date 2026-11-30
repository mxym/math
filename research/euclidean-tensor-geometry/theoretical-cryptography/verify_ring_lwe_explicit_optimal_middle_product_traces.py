"""Finite checks of trace-Gram and path-gap identities on synthetic conductors.

Requires Python 3; the sine eigensystem check uses mpmath. This is not an
implementation of a reduction or an unknown-input procedure.
"""
from functools import lru_cache
from itertools import product
from math import gcd
import mpmath as mp

mp.mp.dps = 60


@lru_cache(None)
def mobius(x):
    k, sg = 2, 1
    while k*k <= x:
        if x % k == 0:
            x //= k
            sg = -sg
            if x % k == 0:
                return 0
        k += 1
    return -sg if x > 1 else sg


@lru_cache(None)
def divisors(x):
    return [(d,d*mobius(x//d)) for d in range(1,x+1) if x%d == 0]


def trace(C,t):
    # Ramanujan sum by inclusion-exclusion over the full root system.
    return sum(b for d,b in divisors(C) if t%d == 0)


def gaps(p, d, u):
    e = pow(d,-1,p)
    a = sorted((j*e)%p for j in range(u))
    return [y-x for x,y in zip(a,a[1:]+[p+a[0]])]


def check_gaps():
    counts = corners = 0
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        for u in range(1,p):
            g = (p+u-1)//u
            assert all(max(gaps(p,d,u)) >= g for d in range(1,p))
            a = sorted(j*pow(u,-1,p)%p for j in range(u))
            assert a == [(j*p+u-1)//u for j in range(u)]
            assert max(gaps(p,u,u)) == g
            counts += p-1
            corners += 1
    return corners, counts


def check_shells():
    counts = []
    for p in (3,5,7):
        primal = dual = 0
        for y in product(range(-2,3),repeat=p-1):
            if not any(y):
                continue
            y = (0,)+y
            mval = p*sum(a*a for a in y)-sum(y)**2
            root = max(y)-min(y)==1 and min(y.count(min(y)),y.count(max(y)))==1
            assert (mval == p-1 if root else mval > p)
            dual += 1
            z = y[1:]+(-sum(y[1:]),)
            vv = sum(a*a for a in z)
            assert vv >= 2 and vv % 2 == 0
            assert (vv == 2) == (sorted(z)==[-1]+[0]*(p-2)+[1])
            primal += 1
        counts.append((p,dual,primal))
    return counts


def bareiss(a):
    if not a:
        return 1
    m = len(a)
    a = [r[:] for r in a]
    sig,prev = 1,1
    for k in range(m-1):
        p = next((r for r in range(k,m) if a[r][k]),None)
        if p is None:
            return 0
        if p!=k:
            sig = -sig
            a[p],a[k] = a[k],a[p]
        z = a[k][k]
        for i in range(k+1,m):
            for j in range(k+1,m):
                num=a[i][j]*z-a[i][k]*a[k][j]
                assert num%prev==0
                a[i][j]=num//prev
            a[i][k]=0
        prev=z
    return sig*a[-1][-1]


def check_grams():
    traces=entries=detcheck=0
    for p,b,a in product((3,5,7),(1,2),(0,1,2,3)):
        C = 2**a*p**b
        m = 2**max(a-1,0)*p**(b-1)
        N,n = p*m,(p-1)*m
        eps = -1 if a else 1
        for j in range(-2*C,2*C+1):
            v = ((eps**(j//m))*(N*int((j//m)%p==0)-m)) if j%m==0 else 0
            # eps^negative is +/-1.0 only; integer equality is exact here.
            assert trace(C,j)==v
            traces+=1
        for d in range(1,p):
            for j in range(-n+1,n):
                num = 2*trace(C,j)-eps**d*(trace(C,j+d*m)+trace(C,j-d*m))
                t = j//m
                ideal = N*(eps**t)*(2*int(t%p==0)-int((t-d)%p==0)-int((t+d)%p==0))
                if j%m:
                    ideal = 0
                assert num == ideal
                entries+=1
        if n <= 48:
            for u in sorted({1,p//2,p-1}):
                blocks = []
                for i in range(n):
                    row=[]
                    for j in range(n):
                        z=trace(C,i+j)-(eps**u)*trace(C,i+j+u*m)
                        assert z%N==0
                        row.append(z//N)
                    blocks.append(row)
                assert abs(bareiss(blocks))==1
                detcheck+=1
    return traces,entries,detcheck


def check_sine():
    checks=0
    for w in (1,2,4,7,13,25,61):
        for k in range(1,w+1):
            diag=2-2*mp.cos(mp.pi*k/(w+1))
            a=[mp.mpf(0)]+[mp.sin(mp.pi*k*i/(w+1))
                            for i in range(1,w+1)]+[mp.mpf(0)]
            for j in range(1,w+1):
                assert abs(2*a[j]-a[j-1]-a[j+1]-diag*a[j])<mp.mpf('1e-56')
                checks+=1
    return checks


if __name__ == '__main__':
    print('PASS exact circular gap minima:',check_gaps())
    print('PASS base shell checks:',check_shells())
    print('PASS independent traces / scaled Grams / integral determinants:',check_grams())
    print('PASS path sine eigenvector entries:',check_sine())
