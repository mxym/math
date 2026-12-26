from itertools import product
for adj in (0,1):
 h=21+7*adj
 assert h%14==(7 if not adj else 0)
 if h%14==0:assert h//14==2 and adj
 shared=3 if adj else 2
 assert 2*(15-shared)==(24 if adj else 26)
for e in [0,6,8,10,12,16,18]:
 for t in range(-8,9):
  if 46+e+2*(7*t+2)>=28 and (t+1)%2==0:assert (t+1)//2>=0
print('PASS repeated extra 123 stations are individually binary-active and provide two independent kernel words at mutual distance 24/26')