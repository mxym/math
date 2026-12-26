from itertools import product
for r in (1,2,3):
 for u in range(-10,11):
  n0=42+14*r-14*u;n2=50+14*r+14*u
  if n0>=22 and n2>=28:assert abs(u)<=r+1
 assert 42+14*r-14*(r+1)==28
for q,a in product(range(15),range(2)):
 if abs(q-4+a)<=1:assert q in ((3,4,5)if not a else (2,3,4))
assert set(46-2*(2-7*a)for a in range(2))=={42,56}
for r,a,b,c in product((2,3),range(2),range(2),range(2)):
 if (r,a)not in ((2,1),(3,0)):continue
 if 65+14*(b+c-a)==23+14*r:assert b==c==0
print('PASS neutral-28 signed-unit on ordinary sites, maximal exterior star and next-star restrictions')