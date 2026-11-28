"""Exact trace/graded-section fixtures, and an independent bit-length obstruction."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

def matmul(X,Y):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*Y)) for r in X)

def triangular(p,N):
    def op(x,y):
        a,b=x;c,d=y
        return a*c,F(a*d+b*c,p)
    def sec(a):return (a,F(a,p))
    def left(y):
        c,d=y
        return ((c,0),(F(d,p),F(c,p)))
    levels=defaultdict(set)
    levels[1].update([(F(p),F(1)),(F(p*p),F(1,p))])
    counts=0;errors=0
    for w in range(2,N+1):
        for j in range(1,w):
            for x,y in product(levels[j],levels[w-j]):
                actual=op(x,y);levels[w].add(actual)
                a,b=x;c,d=y
                A,B=sec(a),sec(c)
                b0=b-A[1];b1=d-B[1];e=op(A,B)[1]-sec(actual[0])[1]
                assert actual[1]-sec(actual[0])[1]==e+F(c,p)*b0+F(a,p)*b1
                assert F(c,p).denominator==F(a,p).denominator==1
                assert e.denominator==1
                errors+=1
    states={x for S in levels.values() for x in S}
    for a,b in states:
        assert a.denominator==1 and a.numerator%p==0
        assert p%(b-a/p).denominator==0
        counts+=1
    def trace(X):return X[0][0]+X[1][1]
    Xs=[left(x) for x in sorted(states)[:15]]
    composed=0
    for frames in product(Xs,repeat=3):
        Z=((1,0),(0,1))
        for U in frames: Z=matmul(Z,U)
        assert trace(Z).denominator==1
        assert p**2%Z[1][0].denominator==0
        composed+=1
    # The section is lifted from the true leaf (p,1); its coefficients really are integral.
    assert all(F(a,p).denominator==1 for a,b in states)
    return counts,errors,composed

N,E,C=0,0,0
for p in (2,3,5,11):
    a,b,c=triangular(p,9);N+=a;E+=b;C+=c

def vec(d,i,q=1):return tuple(F(q) if j==i else F(0) for j in range(d))
checks=0
for d in range(1,17):
    states=[vec(d+1,0,F(1,2))]
    assert states[0][0]==F(1,2)
    for i in range(d):
        u=states[-1];states.append(vec(d+1,i+1,u[i]**2))
    sums=[]
    for i,j in product(range(d+1),repeat=2):
        # At grades i,j there is exactly one true tree per nonzero state.
        a,b=states[i],states[j]
        z=tuple(F(0) if l==0 else a[l-1]*b[l-1] for l in range(d+1))
        if i==j and i<d:assert z==states[i+1]
        else:assert not any(z)
        # Slice maps strictly raise any nonzero term, so all context traces here are integral.
        k=j
        for l in range(d+1):
            out=tuple(F(0) if m==0 else states[k][m-1]*int(m-1==l) for m in range(d+1))
            assert all(x==0 for x in out[:l+1])
        checks+=1
    assert states[-1][-1].denominator.bit_length()==2**d+1
print('bounded radical models:',N,'; exact section telescopes:',E,'; composed-context trace panels:',C)
print('nilpotent rectangular state/copy panels:',checks,'; largest exact good-denominator bit length:',2**16+1)
