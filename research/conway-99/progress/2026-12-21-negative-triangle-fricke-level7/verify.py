"""Exact q-coefficient verification for the weight-26 dual-cusp row."""
from fractions import Fraction
def coeff(j,n):
    first=8-j
    if n<first: return 0
    N=n-first
    a=[1]+[0]*N
    for f in range(1,N+1):
        for _ in range(24+4*j+(24-4*j if f%7==0 else 0)):
            for i in range(N,f-1,-1): a[i]-=a[i-f]
    e=[1]+[0]*N
    for d in range(1,N+1):
        for r in range(d,N+1,d):
            e[r]+=4*d
            if 7*r<=N: e[7*r]-=28*d
    return sum(a[i]*e[N-i] for i in range(N+1))
for j in range(-6,2):
    A=[coeff(j,n) for n in range(7,14)]
    B2,B3=[-(Fraction(49)**j)*coeff(-j,n) for n in (2,3)]
    assert A[-1]==-sum(c*x for c,x in zip((574,252,105,40,14,4),A))-49**5*(B3+44*B2)
    print(j,A,B2,B3)
