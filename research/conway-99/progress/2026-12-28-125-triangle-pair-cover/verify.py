from itertools import combinations,product
from fractions import Fraction
from collections import Counter
M=[x for x in product(range(3),repeat=3)if max(a+b for a,b in combinations(x,2))<=2]
assert len(M)==11
def vt(A):
    return tuple(sum(A[i][b]for i in range(3)if i!=a)for a,b in product(range(3),repeat=2))
def trans(x):return tuple(x[3*b+a]for a,b in product(range(3),repeat=2))
P=[]
for A in product(M,repeat=3):
    w=vt(A);c=sum([0,6,8,9][sum(s)]for s in A)
    P.append((w,trans(w),c))
hist=Counter();tight=None
for r,_,i in P:
    for _,c,j in P:
        t=tuple(a+b for a,b in zip(r,c))
        if max(t)>5:
            hist['skip']+=1;continue
        k=sum(v>0 for v in t);w=i+j
        assert 84*k>=10*w,(r,c,i,j)
        if w and 84*k==10*w:tight=(k,w)
        hist['keep']+=1
assert len(P)**2==sum(hist.values())==1771561 and tight==(5,42)
# Physical Gram and count polynomials, directly from the edge numbers on Z.
for e in range(29):
    n=12;eg=2+16+e
    no=21*n+2*n*n-14*eg+99-22*n
    assert no==123-14*e
    if e>=6:assert no<33 or no-33<2*(16-2*e)
from math import comb,ceil,floor
for pi in range(1387):
    q0,q1,q2,q3=3696-pi,16632+3*pi,4158-3*pi,pi
    assert q0+q1+q2+q3==comb(231,2)-99*comb(7,2)
    assert q1+2*q2+3*q3==693*6**2 and q2+3*q3==2*2079
    assert (9*q0+q1)-ceil(Fraction(20*q2,7))==floor(38016+Fraction(18*pi,7))
print('PASS',hist,'nonzero equality (K, price in twelfths)',tight,'all 1387 prism polynomials')
