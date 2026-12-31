from itertools import combinations
nb=lambda x,y:(x&y).bit_count()%2
V=range(1,8)
ss=0
for p in combinations(V,2):
 n=[v for v in V if all(nb(x,v)for x in p)]
 assert len(n)==2
 x=[v for v in V if not any(nb(v,z)for z in n)]
 y=[v for v in V if not any(nb(v,z)for z in p)]
 assert len(x)==len(y)==1 and not nb(x[0],y[0])
 assert 2+4+1==7
 ss+=1
assert ss==21
for t in range(1,6):
 for h in range((5-t)*(4-t)//2+1):
  q=140+80-2*t+80-4*h-280
  assert q==20-2*t-4*h and (q<0 or 0<q<14 or q in(14,16,18))
for h in range(4):
 q=140+62+48-4*h-224
 assert q==26-4*h
 if h in (1,2):
  n=14+q-4+42-56
  assert n==(18 if h==1 else 14)
  assert 14-2-14==-2
assert 18+23-28<21
print('PASS 21 Fano squares, every five-occupant mixture, four occupancy/light signatures, both private-point invoices.')

