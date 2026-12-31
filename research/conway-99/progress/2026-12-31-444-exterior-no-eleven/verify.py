from fractions import Fraction as Q
from itertools import combinations
from math import comb
if not __debug__:raise RuntimeError("assertions required")
assert (13-11)*(13-12)<9
assert [a for a in range(7)if 4*a>=3*(13-a)]==[6]
assert [k for k in range(0,14,2) if 26-k//2>=21 and 7*k-46>=14]==[10]
assert 7-(13-10)<6
for k in range(14):assert 21*26-7*(104-4*k)+26-28==4*(7*k-46)!=0
for d,n,q,D,L,L0 in [(8,10,18,25,74,52),(7,8,14,16,47,36)]:
    limit=(324*n+16*n*(n-1)-Q(324*n*n,d-1))/2
    assert int(limit)==D
    m=n-(d-1)
    assert 7*m<=D<min(7*m+5,7*(m+1))
    assert 2*(n-1)==q
    G=[[18 if i==j else 3 if i//2==j//2 and i<2*m else 4 for j in range(n)] for i in range(n)]
    a=[[(x//(1 if i<2*m else 2))%2 for x in row] for i,row in enumerate(G)]
    assert [v.index(1) for v in a]==[i^1 if i<2*m else i for i in range(n)] and all(sum(v)==1 for v in a)
    t=Q(100,576)
    c=Q(3,d*(d+2))-t/d
    assert Q(6,d+4)>t and c>0 and Q(3,(d+2)*(d+4))-(Q(6,d+4)-t)/d+c==0
    assert (576*476+q*144*44)//(576**2*c)==L and (576*476)//(576**2*c)==L0
    print('PASS dimension',d,'deficit budget',D,'angle-twelve degree <=',q,'lines <=',L,'without angle twelve <=',L0)
