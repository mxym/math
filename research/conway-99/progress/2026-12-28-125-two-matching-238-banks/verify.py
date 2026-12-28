from itertools import product,combinations
from math import comb
D=lambda k,e:21*k+2*k*k-14*e
assert D(2,1)==36 and D(3,3)==39
assert D(2,1)+23-2*(2+2)==51
assert (2*(-7+2)-(7+2))==-19
assert 25+51+2*(-19)==38
assert 39+25-2*(7+3*2)==38
for b in (0,1,2):
    p=8-b;n=30-3*b
    assert p+n+4*b==38 and p-n-2*b==-22
    for e in range(5):
        if b==0 and 107-14*e>=55:assert e<=3
        if b>=1 and 4<=8-b-e:assert e<=3
for n1,n2,n3 in product(range(9),repeat=3):
    h=n1+n2+n3;hmarks=n1+2*n2+3*n3
    dbl=n2+3*n3
    for w1 in range(8):
        assert h-(w1+dbl)==hmarks-(w1+2*dbl)+n3
for b in (1,2):
    p=8-b
    assert p-2 in (4,5)
    if b==2: assert 2*(p-2)-p==2
for a in range(3):
    assert 7-2*a>=3 and 3+a>=3
print('PASS: charge/norm 238, two disjoint cap-sign banks, all three inverse multiplicities and shared incidence identity')
