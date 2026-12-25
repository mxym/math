assert 36+26-2*14==34
assert 34+23-2*(7+4)==35
assert 35+23+2*(-14+2)==34
p=[4,1,3,3]
assert 3*sum(p)==33 and 3*p[0]==12
assert 33+12==45
assert 113-14*7==15<21 and 7-1==6
for tcap in range(10):
 for v in range(3):
  for c in range(6):
   if c+12*v<=tcap:
    assert c-tcap<=-12*v
# E00<=6U135 and U135=W135-60V-6(W234-16V-2B)-9B
assert -60+6*16==36 and 12-9==3
print("PASS: full physical miss X=33G121, cap-11=12G121 and three all-no-026 prices.")
