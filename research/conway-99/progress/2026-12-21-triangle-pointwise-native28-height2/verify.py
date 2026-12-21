from math import comb
from fractions import Fraction as F

N=15
def mul(a,b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(N)]
def prod(a,b):
    out=[1]+[0]*(N-1)
    for n in range(1,N):
        r=a+b*(n%7==0)
        def c(j):
            return ((-1)**j*comb(r,j) if j<=r else 0) if r>=0 else comb(-r+j-1,j)
        out=mul(out,[c(k//n) if k%n==0 else 0 for k in range(N)])
    return out
def sigma(n):
    return sum(d for d in range(1,n+1) if n%d==0)
E=[1]+[4*sigma(n)-28*(sigma(n//7) if n%7==0 else 0) for n in range(1,N)]
def inverse_col(n,harm):
    a=[int(k==n) for k in range(N)]
    for j in range(1,-7,-1):
        p=prod(24+4*j,24-4*j)
        b=[0]*(8-j)+(mul(p,E) if harm else p)
        c=a[8-j]
        a=[x-c*y for x,y in zip(a,b)]
    return c
inds=(7,8,9,10,11,12,13,14)
r2=[inverse_col(i,False) for i in inds]
r4=[inverse_col(i,True) for i in inds]
assert r2==[52,48,24,28,16,12,4,1]
assert r4==[48,0,0,0,0,0,0,1]

# affine coordinates 1,a7,a8,a10,a11,a12
n=[7,8,10,11,12,13,14]
s=[F(c*i,154)+(F(168,23) if i==7 else F(14,23) if i==14 else 0)
   for c,i in zip(r2[:2]+r2[3:],n)]
A13=[113176,7,-2,7,2,1]
A14=[668968,-253,25,8,3,1]
Y28x49=[-46424,35,25,8,3,1]
a=[-3481,353,86,35,11,4,-13]
assert [(F(-40320-8708504) if i==0 else s[i-1]-a[i-1])+F(7,253)*Y28x49[i]
        +(s[-2]-a[-2])*A13[i]+(s[-1]-a[-1])*A14[i] for i in range(6)]==[0]*6
p=[113,-12,-7,-4,-3,-1,-2]
agg=[231*x+6*i*y for x,i,y in zip(a,n,p)]
assert [(231*8708504 if i==0 else agg[i-1])+agg[-2]*A13[i]+agg[-1]*A14[i]
        for i in range(6)]==[-13886208,8820,0,0,0,0]
assert [(x-y)//21 for x,y in zip([281,576,728,878,438,355],
        [113,-12,-7,-4,-3,-2])]==[8,28,35,42,21,17]
print('Two cusp rows, affine identity, aggregate and congruence: OK')
