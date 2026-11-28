#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction as F
from random import Random

def bits(v):return [j for j,c in enumerate(reversed(bin(v)[2:])) if c=="1"]

def tree(t):
    j=t.numerator//t.denominator; assert j>=2
    C=Counter()
    d=0
    while t.denominator>1:
        x=j-2 if t<=F(2*j+1,2) else j-1
        C[d+1+x]+=2**x
        next_=2*t-2-x
        assert j<=next_<=j+1 and next_.denominator<t.denominator
        t=next_;d+=1
    C[d+int(t)]+=2**int(t)
    assert sum(F(k,2**a) for a,k in C.items())==1
    return C

def weighted_bits(x):
    h=x.bit_length()
    if h<=32:return sum(j<<j for j in bits(x))
    k=h//2; a=(1<<k)-1
    lo,hi=x&a,x>>k
    return weighted_bits(lo)+((weighted_bits(hi)+k*hi)<<k)

def seed(alpha):
    d=alpha.denominator
    M0=0
    while d%2==0:d//=2;M0+=1
    u=4
    while F(2*(u+4),2**u)>alpha/2:u+=1
    L=2**u
    k=(4*d*L-1).bit_length()
    lower=(L-2)*(2**k)//L
    b=(lower+d-1)//d
    if b%2==0:b+=1
    D=b*d
    p0=F(D,2**k); e=F(1,L)
    assert 1-2*e<=p0<=1-e and D%d==0 and D%2
    th=p0/L;rho=1-p0-th
    M=max(M0,k+u)
    Y=D**L; W=2**M
    a=th*W*Y;b=rho*W
    assert a.denominator==b.denominator==1
    ai=a.numerator;bi=b.numerator;den=W*Y
    w=F(2**(ai.bit_length()-1),den)
    assert th/2<=w<=th
    # Direct sign sum for the prime-block-independent log D coefficient.
    massA=F(ai,den)
    assert L*massA-p0==0 and p0+massA+F(bi,W)==1
    q=p0*k+F(M*ai-weighted_bits(ai),den)+F(M*bi-weighted_bits(bi),W)
    assert (q*den).denominator==(alpha*den).denominator==1
    assert 0<q<=alpha/2 and e/4<=w<=e
    t=(alpha-q)/w
    assert t>=2 and 2**(t.denominator.bit_length()-1)==t.denominator
    j,remainder=divmod(t.numerator,t.denominator)
    U=t.denominator
    # One compression for every fair split. The bit coefficients choose
    # complete side trees of entropy j-2 or j-1; the last subtree has j.
    E=F(2*(U-1)+(j-2)*(U-1)+remainder+j,U)
    assert E==t and q+w*E==alpha
    if U.bit_length()<=192:
        h=tree(t)
        assert E==sum(F(d*x,2**d) for d,x in h.items())
    return (ai.bit_count()+bi.bit_count()+1,U.bit_length(),j,den.bit_length())

def below_two():
    # All fair binary tree entropies through height 5 via the direct operation.
    D={F(0)};tests=0
    for h in range(1,6):
        D={F(0)}|{1+(x+y)/2 for x in D for y in D}
        exp={F(0)}|{2-F(1,2**j) for j in range(h)}
        assert {x for x in D if x<2}==exp
        tests+=len(D)
    return tests

r=Random(1937)
X=[F(1,3),F(19,37),F(7,1024),F(1),F(2),F(63,7),F(9,4),F(5,11)]
X.extend(F(r.randrange(111,2001),r.randrange(125,701)) for i in range(45))
X.extend([F(2**123+67,2**122+71),F(2**200+41,2**200+61),F(2**77+21,2**80)])
stats=[seed(x) for x in X]
print("rational targets / seed atoms cumulatively / compressed fair-tree steps / max denominator bits:",
      len(X),sum(a for a,b,c,d in stats),sum(b for a,b,c,d in stats),max(d for a,b,c,d in stats))
print("fair-tree direct panels below two:",below_two())
