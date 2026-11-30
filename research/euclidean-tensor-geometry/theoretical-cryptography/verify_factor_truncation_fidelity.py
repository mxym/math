"""Exact arithmetic regressions for repeated MPS projection examples."""
if not __debug__:
    raise RuntimeError("Run without -O")
from fractions import Fraction as F

# Q(sqrt(2), i) basis (1,sqrt(2),i,i sqrt(2)).
ONE=(F(1),F(0),F(0),F(0))
ZERO=(F(0),)*4
I=(F(0),F(0),F(1),F(0))
W=(F(0),F(1,2),F(0),F(1,2))

def mul(a,b):
    out=[F(0)]*4
    for k,u in enumerate(a):
        for j,v in enumerate(b):
            val=u*v
            if k&j&1:val*=2
            if k&j&2:val*=-1
            out[k^j]+=val
    return tuple(out)

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def neg(a):
    return tuple(-v for v in a)

def times(q,a):
    return tuple(q*v for v in a)

def conjug(a):
    return (a[0],a[1],-a[2],-a[3])

def sqnorm(a):
    z=mul(conjug(a),a)
    assert z[2:]==ZERO[2:]
    return z

def aqsign(x,y):
    """Sign of x+y sqrt(2), exact rational comparisons."""
    if not x:return (y>0)-(y<0)
    if not y:return (x>0)-(x<0)
    if (x>0)==(y>0):return 1 if x>0 else -1
    w=x*x-2*y*y
    assert w
    return (1 if w>0 else -1)*(1 if x>0 else -1)

def power(a,n):
    b=ONE
    for _ in range(n):b=mul(b,a)
    return b

def pauli(kind,x):
    if kind=="X":
        return x^3,ONE
    if kind=="Y":
        # -YY; signs for Y|0>=i|1>, Y|1>=-i|0>.
        return x^3,(neg(ONE) if x in (1,2) else ONE)
    if kind=="Z":
        return x,(neg(ONE) if x in (1,2) else ONE)
    raise ValueError(kind)

def apply(a,b,p,v):
    out=[mul(a,z) for z in v]
    for x,z in enumerate(v):
        y,c=pauli(p,x)
        out[y]=add(out[y],mul(b,mul(c,z)))
    return out

def fixed_gate():
    # T conjugated to a I+b P, comparison genuine in both XX and ZZ forms.
    a=times(F(1,2),add(ONE,W))
    b=times(F(1,2),add(ONE,neg(W)))
    p,q=sqnorm(a),sqnorm(b)
    assert p==(F(1,2),F(1,4),0,0) and q==(F(1,2),F(-1,4),0,0)
    assert aqsign(p[0]-q[0],p[1]-q[1])>0
    assert add(p,q)==ONE
    starts=([ONE,ZERO,ZERO,ZERO],[times(F(1,2),ONE)]*4)
    ends=([ZERO,ZERO,ZERO,ONE], [times(F(1 if x in (0,3) else -1,2),ONE) for x in range(4)])
    for gates,v,w in zip(("XYXY","ZZZZ"),starts,ends):
        exact=v[:]
        approx=v[:]
        norm=ONE
        for P in gates:
            exact=apply(a,b,P,exact)
            before=apply(a,b,P,approx)
            # Before each truncation the state is a|A>+b|B> times a common scalar.
            # These are the two product Schmidt vectors; p>q strictly.
            partner=apply(ZERO,ONE,P,v)
            va=mul(a,norm)
            vb=mul(b,norm)
            assert before==[add(mul(va,x),mul(vb,y)) for x,y in zip(v,partner)]
            norm=va
            approx=[mul(norm,z) for z in v]
        assert exact==w
        actual_overlap=ZERO
        for x,y in zip(exact,approx):
            actual_overlap=add(actual_overlap,mul(conjug(x),y))
        assert actual_overlap==ZERO
        assert sqnorm(norm)==power(p,4)==(F(17,64),F(3,16),0,0)
    print("PASS Clifford+T: XX/-YY and ZZ variants, fidelity 0, retained norm (17+12 sqrt(2))/64")

def bp(a,b,k):
    """Integer Gaussian power."""
    x,y=1,0
    while k:
        if k&1:x,y=x*a-y*b,x*b+y*a
        a,b=a*a-b*b,2*a*b
        k>>=1
    return x,y

def high_norm():
    # An exactly rational small-angle unitary. No floating values used.
    M,L=4096,3217
    a,b,d=M*M-1,2*M,M*M+1
    assert a*a+b*b==d*d and a>b>0
    x,y=bp(a,b,L)
    d2=d**(2*L);p=a**(2*L)
    assert x*x+y*y==d2
    assert p*1000>999*d2
    assert x*x*10**6<d2
    print("PASS 3217 rational rotations: retained norm squared >.999, fidelity <.000001")

def angular_regression():
    # Equal angle lies in positive-bound regime iff real endpoint >=0 and
    # at every intermediate partial angle <= pi/2; cos repeatedly exact.
    for k in range(1,36):
        a,b,d=10**4-1,200,10**4+1
        x,y=1,0
        for _ in range(k):
            x,y=x*a-y*b,x*b+y*a
            assert x>0 and y>0
        dd=d**(2*k)
        assert (x*x+y*y)==dd
        # Unnormalized vs normalized fidelity are respectively
        # (retained squared norm)*cos^2(k angle) and cos^2(k angle).
        assert 0<x*x<=dd
        assert 0<a**(2*k)<=dd
    print("PASS 35 positive-angle sharp examples, exact Gaussian recurrence")

if __name__=="__main__":
    fixed_gate();high_norm();angular_regression()
