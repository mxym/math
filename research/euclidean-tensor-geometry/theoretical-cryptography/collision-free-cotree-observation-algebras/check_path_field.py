"""Exact quadratic-field path collisions and rational pair-assignment checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations
from math import prod


class Q5:
    def __init__(self,a=0,b=0):
        if isinstance(a,Q5):
            self.a,self.b=a.a,a.b
        else:
            self.a,self.b=F(a),F(b)

    def __add__(self,o):
        o=Q5(o)
        return Q5(self.a+o.a,self.b+o.b)

    __radd__=__add__

    def __neg__(self):
        return Q5(-self.a,-self.b)

    def __sub__(self,o):
        return self+-Q5(o)

    def __rsub__(self,o):
        return Q5(o)+-self

    def __mul__(self,o):
        o=Q5(o)
        return Q5(self.a*o.a+5*self.b*o.b,self.a*o.b+self.b*o.a)

    __rmul__=__mul__

    def __truediv__(self,o):
        o=Q5(o)
        d=o.a**2-5*o.b**2
        return self*Q5(o.a/d,-o.b/d)

    def __eq__(self,o):
        o=Q5(o)
        return (self.a,self.b)==(o.a,o.b)

    def __hash__(self):
        return hash((self.a,self.b))

    def positive(self):
        if self.a>=0 and self.b>=0:
            return self.a>0 or self.b>0
        if self.a<0 and self.b<=0:
            return False
        if self.b>0:
            return 5*self.b**2>self.a**2
        return self.a>0 and self.a**2>5*self.b**2


def raw(w):
    # P_4 unlabelled induced shape is determined by its vertex and edge
    # counts on each possible subset size. No formula (8) is used.
    out=defaultdict(int)
    for k in range(5):
        for s in combinations(range(4),k):
            e=sum(j-i==1 for i,j in combinations(s,2))
            out[k,e]+=prod(w[i] for i in s)
    return dict(out)


def thinning(w):
    odds=[x/(1+x) for x in w]
    out=defaultdict(int)
    for k in range(5):
        for s in combinations(range(4),k):
            e=sum(j-i==1 for i,j in combinations(s,2))
            out[k,e]+=prod(odds[i] if i in s else 1-odds[i] for i in range(4))
    return dict(out)


quad=0
for v in (1,2,3,4):
    for sign in (-1,1):
        for offset in (7,9,11):
            T=Q5(offset*v); y=Q5(v); x=Q5(2,sign)*y
            a,d,b,c=(Q5(1)/z for z in (T+x,T-x,T+y,T-y))
            w=(a,b,c,d); w2=(c,a,d,b)
            assert len(set(w))==4 and all(z.positive() for z in w)
            assert w2 not in (w,w[::-1]) and raw(w)==raw(w2)
            assert thinning(w)==thinning(w2)
            total=sum(w)
            assert raw(tuple(x/total for x in w))==raw(tuple(x/total for x in w2))
            quad+=1

assignments=0
for ws in combinations_with_replacement(range(1,11),4):
    seen={}
    for w in set(permutations(ws)):
        sig=tuple(sorted(raw(w).items()))
        rep=min(w,w[::-1])
        assert seen.get(sig,rep)==rep
        seen[sig]=rep
        assignments+=1
print('Exact Q(sqrt(5)) path collisions / rational assignments separated:',
      quad,assignments)
