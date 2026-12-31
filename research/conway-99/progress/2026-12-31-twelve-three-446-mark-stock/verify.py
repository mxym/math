from math import comb
assert 99*14//6==231 and 231-7-14*6==140
for n in range(7):
 for mixed in range(7):
  a=6-n-mixed
  if a>=0 and 2*n+mixed==6:assert a==n
ok=0
for a in range(29):
 for b in range(29):
  for k in range(43):
   x,y=84-3*b-k,84-3*a-k
   if min(x,y)<0 or x+y!=140-a-b:continue
   assert k==14-a-b and x==70-2*b+a and a+b<=14;ok+=1
assert ok==120
assert all(2*comb(k,2)<=3*k and 2*k*6*2==24*k for k in range(5))
assert (15*70,3*70)==(1050,210)and 20+160-30==150
print('PASS 120 paired triangle ledgers, 5 mate-edge populations, both marked prices')
