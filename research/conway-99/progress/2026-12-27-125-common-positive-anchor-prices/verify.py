from itertools import product
from math import comb
base=lambda k,e:100-15*k+2*k*k-14*e
for k in range(2,8):
 for e in range(min(2,k//2)+1):
  assert base(k,e)-11*(k-2)-2*(k-2*e)==122-28*k+2*k*k-10*e
assert base(1,0)-21==66
assert base(2,0)-14==64
assert base(2,1)-14==50 and base(2,1)==64
assert base(3,0)-21==52 and base(3,1)-21==38 and comb(5,3)-3==7
assert [base(4,e)-d for e,d in enumerate([42,32,22])]==[30,26,22]
assert base(4,0)-40==32
assert 32+23+2*(7*(-2)+2*2)==35
# A further positive or a double after the 4 known +1's; no other option.
assert [i for i in range(-20,21) if i*(i+1)==2]==[-2,1]
assert 14-(4+2*3)==4
print('PASS: root floors 66,64,50-or-64,52,38; four-isolate d42→230; d40→232 or 335; 5U232+U335 marked sets, not pair multiplicities.')
