from collections import defaultdict,Counter
from itertools import product,combinations_with_replacement
from math import comb,isqrt,lcm,gcd
from fractions import Fraction
from fractions import Fraction as F
from functools import cache,reduce
import sympy as sm
cut=50
GRAM = ((2, 1, 0, 0), (1, 4, 0, 0), (0, 0, 2, 1), (0, 0, 1, 4))
DUAL7 = ((4, -1, 0, 0), (-1, 2, 0, 0), (0, 0, 4, -1), (0, 0, -1, 2))
SHIFTS = ((-2, 0, 0, 0), (-2, 1, 0, 0), (-1, 1, -1, 1))
PAIRS = list(combinations_with_replacement(range(4), 2))
FAMILIES = (
    ((0, 24), (1, 25), (2, 28)),
    ((0, 20), (1, 21), (1, 27), (2, 30)),
    ((0, 16), (0, 18), (0, 26), (3, 37)),
)
# Coefficients of a zero linear combination of the folded shell populations.
TOTAL_ROW = {
    (0, 0): -131246, (0, 14): -2873, (0, 16): -1284, (0, 18): 2056,
    (0, 20): 2056, (0, 24): 1250, (0, 26): 584, (1, 21): 2056,
    (1, 23): -2366, (1, 25): 2056, (1, 27): 532, (2, 26): -1064,
    (2, 28): -22, (2, 30): 976, (3, 33): -1456, (3, 35): -1978,
    (3, 37): 144, (4, 44): -1874, (4, 46): -135,
}


def dot(x, y):
    return sum(i*j for i, j in zip(x, y))


def times(matrix, x):
    return tuple(dot(row, x) for row in matrix)


def possible(a, t):
    return (t >= 11*a and (t-11*a) % 2 == 0
            and not (a == 0 and 0 < t < 14)
            and not (a == 1 and t <= 19)
            and (a, t) != (2, 24))



def projections(shift, shell):
    """Return all integral projection numerators at fixed squared norm 2*shell."""
    scale = 1 if shift is None else 3
    bounds = [isqrt(scale**2 * 2 * shell * GRAM[i][i]) for i in range(4)]
    offsets = [((0,)*4, 1)] if shift is None else [
        (tuple(j*x for x in times(GRAM, shift)), 3) for j in (-1, 0, 1)]
    table = defaultdict(list)
    for offset, step in offsets:
        entries = [range(-b + (b+r) % step, b+1, step) for b, r in zip(bounds, offset)]
        for w in product(*entries):
            h = dot(w, times(DUAL7, w))
            if h > 14*shell*scale**2:
                continue
            charges = (0, 3) if shift is None else ((-dot(shift,w)+4) % 9 - 4,)
            for a in charges:
                scaled_norm = (9 // scale**2) * h
                t, rem = divmod(126*shell - scaled_norm + 11*a*a, 9)
                if a >= 0 and rem == 0 and possible(a,t):
                    table[a,t].append(w)
    return table



def chi(n):
    return (0, 1, 1, -1, 1, -1, -1)[n % 7]


@cache
def bernoulli(k):
    if k == 0:
        return Fraction(1)
    return -sum(comb(k + 1, i) * bernoulli(i) for i in range(k)) / (k + 1)


@cache
def series(k, character_on_divisor):
    constant = 0
    if character_on_divisor:
        generalized = sum(chi(a) * comb(k, j) * bernoulli(j) *
                          Fraction(a, 7)**(k-j)
                          for a in range(1, 7) for j in range(k + 1))
        constant = -7**(k-1) * generalized / (2*k)
    return [constant] + [
        sum(d**(k-1) * chi(d if character_on_divisor else n//d)
            for d in range(1, n + 1) if n % d == 0)
        for n in range(1, 15)]



@cache
def form(k, left):
    small = series(k, left)
    return small + [
        sum(d**(k-1)*chi(d if left else n//d) for d in range(1, n+1) if n%d == 0)
        for n in range(len(small), cut+1)]



def simp(v):
 q=[F(x) for x in v];d=lcm(*(x.denominator for x in q));z=[int(d*x) for x in q];g=reduce(gcd,z,0) or 1
 return [x//g for x in z]
@cache
def hp(d,ip,v2,n):
 f=[F(1)]
 for j in range(d//2):f.append(-f[-1]*F((d-2*j)*(d-2*j-1),2*(j+1)*(n+2*d-2*j-4)))
 L=lcm(*(c.denominator for c in f))
 return sum(int(c*L)*ip**(d-2*j)*v2**j for j,c in enumerate(f))
@cache
def fourier(RR,d):
 def conv(a,b):
  return [sum(a[i]*b[j-i] for i in range(j+1))for j in range(28)]
 k=22+d;dim=1+2*(k//3);bs={};ws={}
 for a,l,r in product(range(3,k//2+1,2),(0,1),(0,1)):
  b=k-a;x=list(map(F,conv(form(a,l),form(b,r))));pw=(2*l-1)*((a-1)//2)+(2*r-1)*((b-1)//2);y=[F(7)**pw*u for u in conv(form(a,1-l),form(b,1-r))]
  for i in range(dim):
   c=x[i]
   if not c:continue
   if i not in bs:bs[i]=[z/c for z in x];ws[i]=[z/c for z in y];break
   x=[z-c*t for z,t in zip(x,bs[i])];y=[z-c*t for z,t in zip(y,ws[i])]
 assert len(bs)==dim,(len(bs),dim,d)
 mat=sm.Matrix([bs[i][:22]+[v*7**(RR//2-11+d//2)for v in ws[i][:4]]for i in sorted(bs)])
 return [simp(list(col)) for col in mat.nullspace()]

