from pathlib import Path
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
from itertools import product
from fractions import Fraction as F
from math import ceil
import sys
assert __debug__
p=Path(sys.argv[2]); assert sha256(p.read_bytes()).hexdigest()=='a96d6084f96c19b316099faa9bc84c0d745a3bbff5e3190b347e8110272db628';s=spec_from_file_location('fiber',p);fb=module_from_spec(s);s.loader.exec_module(fb);pr=fb.pr
assert pr.L(18)==44 and (pr.Tu(18,3),pr.anchor(18,4),pr.anchor(18,5))==(45,42,40)
assert set(fb.six(18,39))=={((3,3,3,3,3,3),0,36),((2,3,3,3,3,4),0,38)}
assert all(39-c<3*(min(n)-1)for n,h,c in fb.six(18,39));assert not fb.six(18,35)
cap=pr.L(20)+21;assert cap==51 and min(pr.anchor(20,4),pr.Tu(20,3))>cap
c=list(fb.cases(20,cap));assert len(c)==4;print('m20 five-anchor rows and nodes',len(c),sum(fb.enumeration(20,cap,*x)for x in c))
assert all(h==0 and cap-z<3*(min(n)-1) for n,h,z in fb.six(20,cap));assert len(fb.six(20,cap))==3
for a in product(range(7),repeat=5):
 if any(a) and sum(x*x for x in a)%7==0:assert sum(a)>=5
m=18;L=36;aa,bb,c=8,1,-4
assert 2*aa+2*bb-9*c-3*m==0 and (3*aa-2*bb+c-m,-2*aa+3*bb+c+m)==(0,1)
assert 18*m*m+19*m-2*L+50*(aa*aa+bb*bb)-40*aa*bb+99*c*c-44*c*(aa+bb)-2*m*(26*aa-2*bb-33*c)==104-2*L
assert 32-11==21 and 2*(104-2*(40-F(8,16))-11)==28 and 2*(104-2*39-11)==30
for seven in (False,True):
 k=21 if seven else 22;X,Y,D=(12,-218,11)if seven else(11,-201,10)
 for m in range(0,70):
  N=max(0,m-18+int(m>=k),ceil(F(7*m-137,6)),ceil(F(m*(m-1),64))if m>=32 else 0)
  assert D*N>=X*m+Y
 # for m>=70, m(m-1)/64 already dominates the affine price and grows faster
 assert D*70*69>64*(X*70+Y) and D*2*70>=64*X
 vals=[ceil(F(X*B+Y*4158,D))for B in [75649,89493,96443,97054]]
 if seven:assert vals[2:]==[22807,23474]
 else:assert vals[1]==14867
print('PASS: matching-extremum cube; N_m>=m-17 for m>=22; seven: m>=21; N>=22807/23474')
