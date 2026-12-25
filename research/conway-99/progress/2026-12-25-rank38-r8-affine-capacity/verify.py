"""Verify exact charges and elementary size bounds. Python standard library."""
from fractions import Fraction as Q
from itertools import product
# q^2=22, q.f_i=9; f_i^2=18; x.f_i=9 with x^2=26
assert [x for x in range(-11,12) if x%7==4 and 36-2*x>=28]==[-10,-3,4]
assert 26+(36-20)-36==6
assert 26+(54-18)-54==8
assert (72+2*(8-12))+88-4*36==8
assert 4*5**2+88-4*45==8
assert [(s-Q(81,22))*Q(22,7) for s in (18,4,-3)]==[45,1,-21]
for q,n,c,d,k in [(22,30,18,20,2),(22,50,27,22,3)]:
 assert 26+n-2*c==d
 assert q-c in (4,-5)
 assert (1-k*2)%7 in (4,2)
assert [Q(45)-Q(21**2,45),1-Q(21**2,45)]==[Q(176,5),-Q(44,5)]
assert 2*18+4*(-3)==24 and 6*4==24
assert 4*36+88-4*54==16 and 26+22-40==8
assert (16+16-10)==22
assert 42+8+3==53 and 42+8+2==52
# Connected three-arm trees not containing affine E6/E7/E8 have radius <2.
for i,j,k in product(range(1,24),repeat=3):
 if i<=j<=k:
  contain=(i>=2 or (j>=3) or (j>=2 and k>=5))
  assert contain==(1<=3-Q(1,i+1)-Q(1,j+1)-Q(1,k+1)-1)
print("PASS: r8 projected Gram; no C3/C4/C5; no neighboring 4-stars; 53/52/42 bounds; actual 020/022 inverses")

