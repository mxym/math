"""Exact fractional ideals and saturation in the class-number-two field Q(sqrt(-5))."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm


def E(a,b=0): return F(a),F(b)

def add(x,y): return x[0]+y[0],x[1]+y[1]

def scale(x,a): return x[0]*a,x[1]*a

def mul(x,y):
    a,b=x;c,d=y
    return a*c-5*b*d,a*d+b*c

def conjugate(x): return x[0],-x[1]

def norm(x): return x[0]**2+5*x[1]**2

def inv(x): return scale(conjugate(x),1/norm(x))

def power(x,n):
    if n<0:return power(inv(x),-n)
    a=E(1)
    while n:
        if n&1:a=mul(a,x)
        x=mul(x,x)
        n>>=1
    return a


def egcd(a,b):
    r,s,t,u=1,0,0,1
    while b:
        q,v=divmod(a,b)
        a,b=b,v
        r,s=s,r-q*s
        t,u=u,t-q*u
    return (a,r,t) if a>=0 else (-a,-r,-t)


def hnf(vs):
    q=lcm(*(v.denominator for x in vs for v in x))
    v=[(int(a*q),int(b*q)) for a,b in vs]
    g,x=0,0
    for a,b in v:
        g0,i,j=egcd(g,b)
        x=i*x+j*a
        g=g0
    assert g>0
    h=gcd(*(a-b//g*x for a,b in v))
    assert h>0
    return E(F(h,q)),E(F(x%h,q),F(g,q))


O=hnf([E(1),E(0,1)])
P=hnf([E(2),E(1,1)])
Q=hnf([E(3),E(1,1)])
R=hnf([E(3),E(1,-1)])


def pin(x): return hnf([x,mul(x,E(0,1))])

def plus(I,J): return hnf(list(I)+list(J))

def times(I,J): return hnf([mul(a,b) for a in I for b in J])

def ideal_norm(I): return I[0][0]*I[1][1]

def reverse(I): return hnf([scale(conjugate(x),1/ideal_norm(I)) for x in I])

def divide(I,J): return times(I,reverse(J))

def ipow(I,n):
    if n<0:return ipow(reverse(I),-n)
    a=O
    while n:
        if n&1:a=times(a,I)
        I=times(I,I)
        n>>=1
    return a

def contains(I,z):
    (a,_),(b,c)=I
    x,y=z
    v=y/c
    return v.denominator==1 and ((x-v*b)/a).denominator==1

def integral(I): return all(v.denominator==1 for x in I for v in x)

def parts(I):
    q=lcm(*(v.denominator for x in I for v in x))
    a,b=times(pin(E(q)),I),pin(E(q))
    g=plus(a,b)
    return divide(a,g),divide(b,g)


def integral_norm_fibre(n):
    for y in range(-isqrt(n//5),isqrt(n//5)+1):
        r=n-5*y*y
        a=isqrt(r)
        if a*a==r:
            yield E(a,y)
            if a:
                yield E(-a,y)


def reduced_vector(I):
    x,y=I
    def sq(x):return x[0]**2+x[1]**2
    while True:
        if sq(y)<sq(x): x,y=y,x
        q=round((x[0]*y[0]+x[1]*y[1])/sq(x))
        if not q:return x
        y=add(y,scale(x,-q))


def small_principal_table():
    a={}
    for f,g in product(range(1,7),repeat=2):
        if f*g>6:continue
        for b in range(f):
            I=E(f),E(b,g)
            if all(contains(I,mul(z,E(0,1))) for z in I):
                a[I]=next((x for x in integral_norm_fibre(f*g) if contains(I,x)),None)
    return a


TABLE=small_principal_table()


def class_and_generator(I):
    q=lcm(*(v.denominator for x in I for v in x))
    J=times(pin(E(q)),I)
    z=reduced_vector(J)
    assert contains(J,z)
    small=divide(pin(z),J)
    assert ideal_norm(small)<=6 and small in TABLE
    a=TABLE[small]
    if a is None:
        return 1,None
    g=scale(mul(z,inv(a)),F(1,q))
    assert pin(g)==I
    return 0,g


def integral_root(x,n):
    N=norm(x)
    assert N.denominator==1
    N=int(N)
    lo,hi=0,1<<((N.bit_length()+n-1)//n)
    while hi-lo>1:
        m=(hi+lo)//2
        if m**n<=N:lo=m
        else:hi=m
    r=hi if hi**n==N else lo
    if r**n!=N:return None
    return next((a for a in integral_norm_fibre(r) if power(a,n)==x),None)


def iroot_integer(I,n):
    if I==O:return O
    k=int(ideal_norm(I))
    if n>k.bit_length()-1:return None
    for r in (O,P):
        U=times(I,ipow(r,n))
        c,a=class_and_generator(U)
        if c:continue
        for y in (a,scale(a,-1)):
            b=integral_root(y,n)
            if b is not None:
                H=divide(pin(b),r)
                assert ipow(H,n)==I
                return H
    return None


def iroot(I,n):
    A,B=parts(I)
    u,v=iroot_integer(A,n),iroot_integer(B,n)
    return divide(u,v) if u is not None and v is not None else None


def strip(I):
    A,B=parts(I)
    def one(J):
        while plus(J,P)==P:J=divide(J,P)
        return J
    return one(A),one(B)


def refine(S):
    S=set(S)-{O}
    while True:
        pair=next(((a,b,plus(a,b)) for a,b in product(sorted(S),repeat=2)
                   if a<b and plus(a,b)!=O),None)
        if pair is None:return sorted(S)
        a,b,g=pair
        S-={a,b}
        S|={g,divide(a,g),divide(b,g)}-{O}


def main():
    assert ipow(P,2)==pin(E(2))
    assert times(P,Q)==pin(E(1,1)) and times(P,R)==pin(E(1,-1))
    assert times(Q,R)==pin(E(3)) and plus(Q,R)==O
    assert class_and_generator(P)[0]==1 and class_and_generator(Q)[0]==1
    assert integral_root(E(2),2) is None and iroot(pin(E(2)),2)==P
    assert iroot(Q,1<<80) is None and iroot(O,1<<80)==O

    checked=0
    for e in product(range(-2,3),repeat=3):
        if not any(e):continue
        I=ipow(P,e[0])
        for H,n in zip((Q,R),e[1:]):I=times(I,ipow(H,n))
        c,a=class_and_generator(I)
        assert c==sum(e)%2
        for m in (2,3,4):
            J=iroot(I,m)
            assert (J is not None)==all(v%m==0 for v in e)
            if J is not None: assert ipow(J,m)==I
            checked+=1

    ap,am=E(1,1),E(1,-1)
    data=[E(2),E(3),power(ap,4),power(am,-3),scale(power(ap,2),F(1,2))]
    raw=[v for a in data for v in strip(pin(a))]
    J=[]
    for I in refine(raw):
        for m in reversed(range(1,int(ideal_norm(I)).bit_length())):
            H=iroot_integer(I,m)
            if H is not None:
                J.append(H)
                break
    assert set(J)=={Q,R}
    for H in J:
        c,_=class_and_generator(H)
        a=class_and_generator(times(H,P if c else O))[1]
        assert strip(pin(a))==(H,O)

    powers=0
    for i,j,k,s in product(range(-2,3),range(-2,3),range(-2,3),(1,-1)):
        x=scale(mul(power(ap,i),power(am,j)),s*F(2)**k)
        den=lcm(*(a.denominator for a in x))
        for m in (2,3,4,5):
            yes=(i%m==j%m==k%m==0 and (m%2 or s==1))
            oracle=integral_root(scale(x,den**m),m)
            assert (oracle is not None)==yes,(i,j,k,s,m)
            if oracle is not None:assert power(scale(oracle,F(1,den)),m)==x
            powers+=1
    print("nonprincipal fixed-field class table, ideal roots, primitive atoms, element-power comparisons:",
          len(TABLE),checked,len(J),powers)


if __name__=="__main__":main()
