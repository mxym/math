from fractions import Fraction as F
from math import comb, prod as F_product
from itertools import product

def rank(mat):
    A=[list(map(F,row)) for row in mat]
    h=0
    for j in range(len(A[0])):
        p=next((i for i in range(h,len(A)) if A[i][j]),None)
        if p is None:continue
        A[p],A[h]=A[h],A[p]
        for i in range(h+1,len(A)):
            a=A[i][j]/A[h][j]
            if a:A[i]=[x-a*y for x,y in zip(A[i],A[h])]
        h+=1
        if h==len(A):break
    return h

# Rational F = z^t + (z-r)^-u + (z-s)^-v + z^-w,
# mixing a polynomial, interior/exterior poles and a zero pole.
checked=0
for t,u,v,w,a,b in product(range(4),range(1,4),range(1,4),range(1,4),(F(1,2),F(-2,3)),(F(2),F(-3,2))):
    def c(n):
        if n>=1:
            return int(t==n)+(-1)**v*comb(n+v-1,v-1)*b**(-n-v)
        m=-n
        inside=(comb(m-1,u-1)*a**(m-u)) if m>=u else F(0)
        return int(m==w)+inside
    K=8
    h1=[[c(i+j+1) for j in range(K)] for i in range(K)]
    h2=[[c(-i-j-1) for j in range(K)] for i in range(K)]
    d1,d2=rank(h1),rank(h2)
    assert d1==t+v and d2==u+w and d1+d2==t+u+v+w
    checked+=1
print("exact two-sided Hankel-rank panels:",checked)

# For fixed n, verify f_n(w)=(w-a)^n/(1-aw)^(n+1) by two
# independent exact expansions, and verify (1-aw)f_n=(w-a)f_(n-1).
# The same recurrence proves cancellation of adjacent z-layers in (7).
panels=0; regs=0; tensor=0
for a in (F(1,2),F(1,3),F(-1,2),F(2,3)):
    L=33;prev=None
    for n in range(11):
        num=[comb(n,j)*(-a)**(n-j) for j in range(n+1)]
        den=[comb(n+1,j)*(-a)**j for j in range(n+2)]
        explicit=[sum(num[j]*comb(n+k-j,n)*a**(k-j) for j in range(min(n,k)+1)) for k in range(L)]
        coeff=[]
        for k in range(L):
            v=(num[k] if k<=n else 0)-sum(den[j]*coeff[k-j] for j in range(1,min(n+1,k)+1))
            coeff.append(v)
        assert coeff==explicit
        if prev:
            left=[coeff[k]-a*(coeff[k-1] if k else 0) for k in range(L)]
            right=[-a*prev[k]+(prev[k-1] if k else 0) for k in range(L)]
            assert left==right
            regs+=L
        L1=sum(map(abs,coeff[:8]))
        for ell in (1,2,3):
            assert sum(abs(F_product(c)) for c in product(coeff[:8],repeat=ell))==L1**ell
            tensor+=1
        prev=coeff
        panels+=1
print("rational Blaschke slices / adjacent coefficient checks / tensor L1 identities:",panels,regs,tensor)

