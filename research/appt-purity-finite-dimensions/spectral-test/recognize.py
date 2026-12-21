"""Exact APPT test for the two cases in README.md. Integers/Fractions only."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from functools import lru_cache
from math import comb


def slots(p, loops):
    return tuple((i,j) for j in range(p) for i in range(j+int(loops)))


def capacity(p, loops):
    return comb(p,2)+int(loops)*p


def psd(A):
    """Rational symmetric elimination, including zero pivots."""
    B = [list(map(F,row)) for row in A]
    for i,row in enumerate(B):
        d = row[i]
        if d < 0:
            return False
        if d == 0:
            if any(row[i+1:]):
                return False
            continue
        for j in range(i+1,len(B)):
            if B[j][i]:
                c = B[j][i]/d
                for k in range(i+1,len(B)):
                    B[j][k] -= row[k]*c
    return True


def tail_table(tmax, c, b, loops):
    """Rows indexed by vertex count, columns by number of selected slots.
    Each entry is the maximum b^2 1^T (2c I-b A)^(-1) 1, or None on
    failure of strict positive definiteness for some graph.
    """
    c,b = F(c),F(b)
    T = [[F(0)]]
    for t in range(1,tmax+1):
        last = T[-1]
        v = t-1+int(loops)
        row = []
        for f in range(capacity(t,loops)+1):
            vals = []
            if f < len(last):
                x = last[f]
                vals.append(None if x is None else x+b*b/(2*c))
            if f >= v:
                x = last[f-v]
                d = 2*c-2*b*int(loops)
                vals.append(None if x is None or x>=d else x+(b+x)**2/(d-x))
            if not vals:
                raise ArithmeticError((t,f))
            row.append(None if None in vals else max(vals))
        T.append(row)
    return T


@lru_cache(maxsize=512)
def counts(p, total, edges):
    """Sufficient integer histograms, including all integer-hull vertices."""
    if total < 0 or not 0 <= edges <= (p-1)*total:
        return ()
    if p == 1:
        return ((total,),)
    out = set()
    for i,j in combinations(range(p),2):
        rest = [k for k in range(p) if k!=i and k!=j]
        for vals in product(range(min(total+1,p)),repeat=len(rest)):
            a = total-sum(vals)
            w = edges-sum(v*k for k,v in zip(rest,vals))
            y,r = divmod(w-i*a,j-i)
            if r or not 0<=y<=a:
                continue
            l = [0]*p
            for k,v in zip(rest,vals):
                l[k] = v
            l[i],l[j] = a-y,y
            out.add(tuple(l))
    return tuple(sorted(out))


def subtract(A, ij, val):
    i,j = ij
    A[i][j] -= val
    A[j][i] -= val


def cores(p, c, b, loops, upper, lower, K):
    P = slots(p,False)
    Q = slots(p,True)
    S = Q if loops else P
    # It suffices to test initial sets in the product partial order.
    # We include every subset, which is simpler for bounded p.
    for k in range(min(K,len(S))+1):
        for edges in combinations(S,k):
            for up in permutations(P,len(upper)):
                for down in permutations(Q,len(lower)):
                    A = [[2*c if i==j else F(0) for j in range(p)] for i in range(p)]
                    for e in edges:
                        subtract(A,e,b)
                    for e,w in zip(up,upper):
                        subtract(A,e,w)
                    for e,w in zip(down,lower):
                        subtract(A,e,w)
                    yield k,A


def rational(x):
    if not isinstance(x,(int,F)):
        raise TypeError("Use integers or fractions.Fraction")
    return F(x)


def appt(m, c, b, K, upper=(), lower=(), loops=False):
    """Test the two spectral ends. No normalization needed.

    Upper end: c + upper[i] + b for i<K when loops is False.
    Lower end, starting at the smallest eigenvalue: c - lower[i] - b
    for i<K when loops is True. Missing entries use zero increments.
    """
    upper = tuple(map(rational,upper))
    lower = tuple(map(rational,lower))
    c,b = rational(c),rational(b)
    if (not isinstance(m,int) or m<2 or not isinstance(K,int)
        or not 0<=K<=capacity(m,loops) or c<=0 or b<0):
        raise ValueError((m,c,b,K))
    for seq,s in ((upper,False),(lower,True)):
        if (len(seq)>capacity(m,s) or min(seq,default=0)<0
                or tuple(sorted(seq,reverse=True))!=seq):
            raise ValueError(seq)
    if c < (lower[0] if lower else 0)+(b if loops and K else 0):
        raise ValueError("Negative eigenvalue")
    p = min(m,max(1,len(upper)+1,len(lower)))
    T = tail_table(m-p,c,b,loops)
    z = b*b/(2*c)
    for k,A in cores(p,c,b,loops,upper,lower,K):
        for t,row in enumerate(T):
            d = m-p-t
            g = K-k-p*t
            for f in range(max(0,g-(p-1)*d),min(len(row)-1,g)+1):
                for l in counts(p,d,g-f):
                    x = row[f]
                    if x is None:
                        return False
                    B = [[A[i][j]-x-z*sum(l[max(i,j)+1:]) for j in range(p)]
                         for i in range(p)]
                    if not psd(B):
                        return False
    return True
