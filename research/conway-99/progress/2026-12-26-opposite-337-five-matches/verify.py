from math import comb
from fractions import Fraction as F
from itertools import permutations
def T(n,k):
    q,r=divmod(k,n)
    return (n-r)*comb(q,2)+r*comb(q+1,2)
def w(m):
    return 6*comb(m,2)-min(T(4,t)+2*T(12,8*m-t)+T(51,9*m+t) for t in range(4*m+1))
assert [w(m) for m in range(2,9)]==[6,6,8,2,-9,-18,-33]
x=F(236,89)
assert x/2+(x-8)/3+2*(9+x)/51==0
assert x*x/4+(8-x)**2/6+(9+x)**2/51==F(2453,267)
assert (F(2453,267)-6)/2==F(851,534)
def n(k,h,W):
    return 37*k+2*(18*comb(k,2)-W)+60+h*h*32+99-48*k-32*h*k-66*k+88
for W in range(-20,10):
    assert n(4,2,W)==27-2*W
    assert n(5,2,W)==n(5,3,W)==30-2*W
for t in range(5):
    for v in range(5):
        assert min(t,v)+(8-v)+(8-t)+9+min(t,v)==25-abs(t-v)
for b,dt,d in [(1,1,2),(-1,1,-2),(-1,-1,-1),(0,-1,1)]:
    observed=[5*b-dt-h*d+1 for h in [2,3]]
    assert observed=={(1,1,2):[1,-1],(-1,1,-2):[-1,1],(-1,-1,-1):[-1,0],(0,-1,1):[0,-1]}[b,dt,d]
def rank(A):
    a=[row[:] for row in A]; r=0
    for j in range(len(a[0])):
        p=next((i for i in range(r,len(a)) if a[i][j]%7),None)
        if p is None:continue
        a[p],a[r]=a[r],a[p]; row=[y*pow(a[r][j],-1,7)%7 for y in a[r]]
        for i in range(r+1,len(a)):a[i]=[(v-a[i][j]*y)%7 for v,y in zip(a[i],row)]
        r+=1
    return r
def det(A):
    s=0
    for p in permutations(range(len(A))):
        u=(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
        for i,j in enumerate(p):u*=A[i][j]
        s+=u
    return s%7
out=[]
for edges in [[],[(0,1,1)],[(0,1,2)],[(0,1,1),(0,2,1)],[(0,1,1),(2,3,1)]]:
    A=[[18 if i==j else -1 for j in range(5)] for i in range(5)]
    for i,j,h in edges:A[i][j]=A[j][i]=-1-h
    out.append((det(A),rank(A)))
    if edges==[(0,1,2)]:assert all((r[0]-r[1])%7==0 for r in A)
assert [d for d,r in out]==[0,1,0,1,5] and out[2][1]==4
print("PASS: exact four-block floors, two physical field norms and root profiles; five-long Gram (det mod7,rank)",out)
