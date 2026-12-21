from fractions import Fraction as F
from math import comb

N=16
def product(A,B):
    p=[1]+[0]*(N-1)
    for n in range(1,N):
        a=A+B*(n%7==0)
        def c(j):
            return ((-1)**j*comb(a,j) if j<=a else 0) if a>=0 else comb(-a+j-1,j)
        p=[sum(p[i-n*j]*c(j) for j in range(i//n+1)) for i in range(N)]
    return p
basis=[[0]*(8-j)+product(24+4*j,24-4*j) for j in range(1,-7,-1)]
assert basis[-1][14]==1
assert product(48,0)[:2]==[1,-48]
def inverse(k):
    a=[int(i==k) for i in range(N)]
    cs=[]
    for i,col in enumerate(basis,7):
        cs.append(a[i])
        a=[x-cs[-1]*y for x,y in zip(a,col)]
    return cs
r5=[inverse(k)[6] for k in range(7,15)]
r6=[inverse(k)[7] for k in range(7,15)]
assert r5==[4018,1512,525,160,42,8,1,0]
assert r6==[52,48,24,28,16,12,4,1]
inds=[7,8,10,11,12,13,14]
quad=[F(1029,12)*( a*(1-F(n,7))-F(2*r5[n-7],7)+F(124*r6[n-7],343))
      for n,a in zip(inds,[574,252,40,14,4,1,0])]
assert quad==[-96829,-38643,-4522,-1219,-69,26,31]
