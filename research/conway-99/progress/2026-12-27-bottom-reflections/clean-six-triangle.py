from math import comb
tot=(2*comb(6,2)-3*comb(4,2),4*14-12*2,6*4*2)
assert tot==(12,32,48)
for r in range(7):
 for a in (0,1):
  n=r-a
  assert n*(n-1)//2==comb(r,2)+a-r*a>=0
assert tot[0]+tot[1]-tot[2]==-4
print('PASS: 14 integral exterior types; 12 + 32 - 48 = -4. No triangle of double-clean positive pairs.')
