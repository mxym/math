from itertools import product
from math import comb
from fractions import Fraction as F
# Twice midpoint, W and Z on each possible coordinate kind.
roles={'shared_root':(-2,[0],[0]), 'other_root':(2,[0],[0]),
       'iwing':(0,[-1,1],[-1,1]),'jwing':(-1,[-1,1],[0]),
       'kwing':(-1,[0],[-1,1]),'outside':(0,[-2,0,2],[-2,0,2])}
ct=bad=0
for name,(m,ws,zs) in roles.items():
    for w,z in product(ws,zs):
        a,b=F(m+z-w,2),F(m-z+w,2);ct+=1
        assert a.denominator==b.denominator==1
        if max(abs(a),abs(b))>1:
            bad+=1
            assert name=='outside' and {a,b}=={-2,2}
assert (ct,bad)==(19,2)
assert 9+12+12-2*3==27 and 12+12-2*3==18
assert 27+23-2*(2*7+2)==18 and 18+23-28<21
for j,k in product(range(2),repeat=2):
    assert min(1+j,1+k)>=1
assert [e for e in range(29) if 56-e >=19+4*(5+e)]==[0,1,2,3]
for n in range(15):
    assert comb(n+2,2)==1+2*n+comb(n,2)
print('PASS: 19 signed local coordinate cases; both double cases reflect to a positive double; positive-edge cap 3.')
