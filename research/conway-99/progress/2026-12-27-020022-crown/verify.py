#!/usr/bin/env python3
"""Zhang, Yongxian. Exact angular arithmetic for physical opposite-nonedge invoices."""
from itertools import product,combinations
S={-4,-2,-1,0,1,2,4}
for j in (1,2):
    assert 42+32+2*j-56==18+2*j
    shared=[x for x in (-1,0,1) if abs(16+j+7*(-1-x))<=8]
    assert shared==[1] and 2+j>2
    assert 2+j-14 < -8
    assert [84-14*t for t in range(3)]==[84,70,56]
    total=32+2*j-70//2
    poss=sorted(x for x in range(-8,9) if (x-2-j)%7==0)
    splits=[(x,y) for x,y in combinations(poss,2) if x+y==total]
    assert splits==[(-4,3) if j==1 else (-3,4)]
    assert all(a+7 not in S for a in S)
    cross1=[(a,b,c,d) for a,b,c,d in product(S,repeat=4)
            if a+b==a+c==splits[0][0] and c+d==b+d==splits[0][1]]
    assert not cross1
    neg={-1,-2,-4}
    zero=[(a,b,c,d) for a,b,c,d in product(neg,repeat=4) if
          a+b==c+d==a+c==b+d==j-5 and -2 not in (b,c)]
    assert zero==([] if j==1 else [(-2,-1,-1,-2)])
assert 30+42-56==16 and 50+34-56==28 and 28-22<4*2
for m in (2,3,4,5):
    A=[[i!=j for j in range(m)] for i in range(m)]
    assert all(sum(x and y for x,y in zip(A[i],A[k]))==m-2 for i,k in combinations(range(m),2))
assert 32*259-4158==4130
print('PASS: both charges, shared pivots and mixed heights; 0 single-cross tables, one zero-cross table before the four-positive contradiction; crown common-neighbor count.')
