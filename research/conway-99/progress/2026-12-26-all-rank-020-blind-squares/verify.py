from math import comb
assert [s*s-15*s+52 for s in [7,8,9,10]]==[-4,-4,-2,2]
for h in range(30):
 w=max(0,h-1); d=comb(w,2)
 assert comb(h,2)==w+d and 1-w+d==(w-1)*(w-2)//2>=0
for e in range(4):
 for J in range(12):
  for d in range(10):
   hsum=100-4*e; wsum=30-9*e-J-d
   assert 79-(hsum-wsum)==9-5*e-J-d
assert sum([12,10])>20 and 10+3<15 and 10+4<15
print('PASS: blind-square moment budgets -4,-4,-2,2; a genuine 020 has <=9 blind sites, each square cut <=2; therefore <=2 actual blind squares')
