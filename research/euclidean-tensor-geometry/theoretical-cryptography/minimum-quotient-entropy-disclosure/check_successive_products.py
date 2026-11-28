from fractions import Fraction as F
from math import lcm, prod
from itertools import product

# An exact formal linear combination of logarithms of positive rationals.
def plus(*xs):
    Y={}
    for X in xs:
        for p,v in X.items():Y[p]=Y.get(p,F(0))+v
    return {p:v for p,v in Y.items() if v and p!=1}
def smul(w,X):return {p:w*y for p,y in X.items() if w*y}
def H(q):
    return plus(*[{v:-v} for v in q if v])
def value(X):
    M=lcm(*(v.denominator for v in X.values()))
    return prod((p**(M*w.numerator//w.denominator) for p,w in X.items()),start=F(1))
def same(A,B):return value(plus(A,smul(-1,B)))==1

def bern(p):return (1-p,p)
def distribution(q):
    return tuple(prod(bern(p)[a] for p,a in zip(q,u)) for u in product((0,1),repeat=len(q)))
def split(p,u):
    if p<=u or p>=1-u:return [(F(1),p)]
    v=(p-u)/(1-2*u)
    return [(1-v,u),(v,1-u)]

dims=0; leaves=0; profiles=0
for p in [
    (F(1,2),F(1,3),F(1,8)),
    (F(1,2),F(2,3),F(8,9)),
    (F(0),F(1,2),F(1,4)),
    (F(1,10),F(1,5),F(1,4)),
    (F(1,2),F(1),F(2,3),F(1,3)),
]:
    law=distribution(p);state={p:F(1)}
    for u in (F(1,3),F(1,4),F(1,5),F(1,8)):
        y={}
        for q,w in state.items():
            for option in product(*(split(a,u) for a in q)):
                a=prod((v for v,_ in option),start=F(1))
                r=tuple(v for _,v in option)
                y[r]=y.get(r,F(0))+w*a
        state={q:w for q,w in y.items() if w}
        means=tuple(sum(w*distribution(q)[i] for q,w in state.items()) for i in range(len(law)))
        assert means==law
        l=H(bern(u))
        for q,w in state.items():
            for a in q:
                assert value(plus(H(bern(a)),smul(-1,l)))<=1
            leaves+=1
        avg=plus(*(smul(w,H(distribution(q))) for q,w in state.items()))
        cap=plus(*(H(bern(a)) if a<=u or a>=1-u else l for a in p))
        assert same(avg,cap)
        # All original maximizing coordinate flats have independent
        # quotient labels after every split, including a tie at the cap.
        for keep in product((False,True),repeat=len(p)):
            if any((u<a<1-u and k) or ((a<u or a>1-u) and not k) for a,k in zip(p,keep)):continue
            for q in state:
                assert tuple(a for a,k in zip(q,keep) if k)==tuple(a for a,k in zip(p,keep) if k)
            profiles+=1
        dims+=1
print("exact successive product levels / posterior leaves / active tied budgets:",dims,leaves,profiles)
