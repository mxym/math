from fractions import Fraction as Q
for j in range(1,8):
 assert 24+52-32+2*(26-7*j)==96-14*j
assert 96-14*6==12 and 96-14*5==26
for d in (2,3):
 n=(Q(70,3)-Q(14*d,4))
 for h in range(2,6-d):
    x=n-7*h
    assert (x*Q(6,7)==-1 if d==3 else x*Q(3,7)==7-3*h)
assert 4*pow(18,36,7)*(18+3*37)%7==5 and 5 not in {x*x%7 for x in range(7)}
assert 26+23-4*7==21 and 34+23-6*7<21
for e in (1,-1):
 assert {7*f+8*e for f in (0,-e)}=={e,8*e}
print("PASS: no j=6; true common third; small midpoint distances, rank-38 determinant and real 121 inverse.")
