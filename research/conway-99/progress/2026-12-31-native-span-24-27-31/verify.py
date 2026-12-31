"""Native rank ladder using at most two binary eight-words in low real dimension."""
from fractions import Fraction as F
from math import comb

assert __debug__
def K(n,j,w):
    return sum((-1)**a * comb(w,a) * comb(n-w,j-a) for a in range(j+1))

cases=[
    (24,18,{0:36432,1:16445,2:1430,3:6,21:247,22:1606},F(17,7)),
    (27,19,{0:30537,1:15457,2:3682,3:726,24:405,25:465},F(27,5)),
    (31,20,{0:7523502,1:4336542,2:1795640,3:622860,4:157851,5:28455,
            27:7188,28:8841,29:4613},F(201,70)),
]
def gr(k,d):return sum((d+(1<<i)-1)//(1<<i) for i in range(k))
for n,r,a,lower in cases:
    assert min(a.values())>0
    p=[sum(K(n,j,w)*c for j,c in a.items()) for w in range(n+1)]
    assert p[8]>0 and max(p[12:])<=0
    ratio=F(2**(n-r)*a[0]-p[0],p[8])
    assert ratio==lower and ratio>2
    # The six-word case projects to length n-6 and dimension at least n-r-1.
    if n<31:assert gr(n-r-1,9)>n-6
    else:
        assert (n-6,n-r-1)==(25,10)
        assert gr(10,9)==25 and gr(10,10)>25
        assert sum(comb(16,i) for i in range(3))==137>2**(16-9)
    # Three B words have >=18 labels. Disconnected would need >=22.
    assert 3*8-3*2==18 and 3*8-2==22>r
    bound=[1,2,5][r-18]
    assert r+2*bound<n
    print(n,r,p[0],p[8],ratio,'three B words would imply at most',r+2*bound,'labels')
print('PASS: centered real ranks at least 19, 20, 21 respectively')
