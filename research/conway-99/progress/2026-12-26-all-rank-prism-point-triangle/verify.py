from fractions import Fraction as Q
from math import ceil
for p in range(1104):
    k=162162-147*p
    mixed=1029*(13860-12*p)-28*99*231
    assert mixed==14*6*k
assert 49*44==Q(196,9)*99
assert 147*44==28*231
assert [n for n in range(33,82) if n%2 and (9*n-99)%7==0]==[39,53,67,81]
for d in range(3,13):
    negative=5*d-11
    assert ceil(Q(negative+(d-1)*(d-2)-3,7))>=d-2
p=1103
assert 6*(162162-147*p)==126<3*(2772-2*p-462)==312
p=1102;k=162162-147*p
b=ceil(Q(2772-2*p-k//3,3))
assert 3*b-k==345 and ceil(Q(3*b-k,2))==173
print("PASS: all point–triangle fields 39+14l; at P=1103 budget 126 < 312; P<=1102. At 1102 at least 173 distinct nonstation unit fields.")
