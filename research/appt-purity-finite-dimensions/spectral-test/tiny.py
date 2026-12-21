"""Small cross-check by direct assignment, independent of graph elimination."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod
from recognize import appt


def det(A):
    d = len(A)
    return sum((-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])*
               prod(A[i][j] for i,j in enumerate(p)) for p in permutations(range(d)))


def direct(m,c,b,K,upper=(),lower=(),loops=False):
    hi = [(i,j) for i in range(m) for j in range(i+1,m)]
    lo = hi+[(i,i) for i in range(m)]
    def values(S,b,d):
        v = [b*int(i<K)+(d[i] if i<len(d) else 0) for i in range(len(S))]
        # Short supports only in this small test.
        l = len([x for x in v if x])
        for e in permutations(S,l):
            if all(v[i]!=v[i-1] or e[i-1]<e[i] for i in range(1,l)):
                yield tuple(zip(e,v))
    for head in values(hi,0 if loops else b,upper):
        for tail in values(lo,b if loops else 0,lower):
            A = [[2*c*int(i==j) for j in range(m)] for i in range(m)]
            for (i,j),x in head+tail:
                A[i][j] -= x
                A[j][i] -= x
            for k in range(1,m+1):
                for J in combinations(range(m),k):
                    if det([[A[i][j] for j in J] for i in J])<0:
                        return False
    return True


def test():
    count = [0,0]
    def compare(*args):
        x = appt(*args)
        y = direct(*args)
        if x!=y:
            raise ArithmeticError((args,x,y))
        count[int(x)] += 1
    for m in (2,3,4):
        for loops in (False,True):
            for K in range(m*(m-1+2*int(loops))//2+1):
                for b in (1,3,4,6):
                    compare(m,6,b,K,(),(),loops)
    for loops in (False,True):
        for k in (1,2,3):
            for a in (0,2,5,8,12):
                for d in (0,1,2):
                    compare(3,6,3,k,(a,),(d,),loops)
    for k in range(1,7):
        for a in (0,3,6,9,12):
            compare(4,6,3,k,(a,),(),False)
    for r in (F(1,2),F(13,48),F(5,14)):
        compare(3,1,r,2,(r,r/2),(r,),False)
    print("Direct assignment check. False, true:",*count)
    print("PASS")


if __name__ == "__main__":
    test()
