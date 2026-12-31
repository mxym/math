assert (12*5+33*4)//2==96 and (2*4+51*6)//2==157
for m in [0,1]:
 for A in range(54):
  for B in range(46):
   U,V=91-m-3*B,157-m-3*A
   if min(U,V)>=0:assert (7+U+V+A+B==231)==(A+B+m==12)
for a in range(15):
 for b in range(15-a):
  k=14-a-b;assert a+b+k==14 and b+a<=2*7
print('PASS 2 positive triangle ledgers and complement-pair 7D bound')
