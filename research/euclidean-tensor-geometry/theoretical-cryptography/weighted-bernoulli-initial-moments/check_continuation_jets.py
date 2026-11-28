from fractions import Fraction as F
from collections import defaultdict
from math import comb

def c_polynomials(m):
    P=[0,1]
    for j in range(1,m+1):
        yield j,P[:]
        Q=[0]*(len(P)+1)
        for h in range(1,len(P)):
            Q[h]+=h*P[h]
            Q[h+1]-=h*P[h]
        P=Q

CP=dict(c_polynomials(36))
def substitute(j,N,x,L):
    return {h*(N+1)-j:c*F(x)**h/F(L)**(h*(N+1)-j)
                  for h,c in enumerate(CP[j]) if c}

pairs=jet_checks=forward=0
for N in range(6,34,2):
    for d in [F(7,3),-F(19,8),F(1,97),-F(111,17)]:
        L=2 if d<0 else F(1,2)
        y=-d/(L-1);x=L*y
        assert x>0 and y>0
        for j in range(1,N+4):
            a,b=substitute(j,N,x,1),substitute(j,N,y,L)
            exponent=N+1-j
            assert min(a)==min(b)==exponent
            assert a[exponent]==x and b[exponent]==y*F(L)**(j-N-1)
            assert all(r>=2*(N+1)-j for r in a if r!=exponent)
            assert all(r>=2*(N+1)-j for r in b if r!=exponent)
            if j<=N:
                assert exponent>0
            if j==N+1:
                assert d+a[0]-b[0]==0
            if j==N+2:
                assert a[-1]-b[-1]==0
            if j==N+3:
                assert a[-2]-b[-2]==L*(1-L)*y!=0
            jet_checks+=1
        # Pair minor and individual two-row Schur limits.
        assert 1-L!=0 and x>0 and y/(L*L)>0
        pairs+=1

def shifted(vals,atoms,h,s):
    return sum(c*(v+s)**h for c,v in zip(vals,atoms))
for n in range(2,14):
    # Standard opposite alternating divided-difference weights agree through N-2.
    at=list(range(1,n+1))
    coef=[(-1)**i*comb(n-1,i) for i in range(n)]
    assert all(shifted(coef,at,h,0)==0 for h in range(n-1))
    nz=shifted(coef,at,n-1,0); assert nz
    # Highest separating coefficient survives any shift of order n-1.
    for s in [F(0),F(3),F(-4,7),F(222,7),F(-128,17)]:
        assert shifted(coef,at,n-1,s)==nz
        forward+=1
print("analytic continuation pairs / exact Laurent jet rows / shifted moment checks:",pairs,jet_checks,forward)
