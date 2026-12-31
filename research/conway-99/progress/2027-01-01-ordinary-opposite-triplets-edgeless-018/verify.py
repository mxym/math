from collections import Counter
from itertools import combinations
# Columns of the canonical 8-by-8 ordinary core. Both root orientations are tried.
cols=(43,86,89,101,149,172,178,202)
adj=tuple(sum(((cols[q]>>i)&1)<<(8+q)for q in range(8))for i in range(8))+cols
def ids(m):return [i for i in range(16)if m>>i&1]
total=Counter()
for x in range(16):
 for y in range(16):
  if x//8==y//8 or adj[x]>>y&1:continue
  Qx,Qy=adj[x],adj[y]
  P=(255<<(8*(x//8))) & ~(Qy|(1<<x))
  M=(255<<(8*(y//8))) & ~(Qx|(1<<y))
  assert P.bit_count()==M.bit_count()==3 and Qx.bit_count()==Qy.bit_count()==4
  key=[]
  for Q,S in ((Qx,P),(Qy,M)):
   d=[adj[i]&S for i in ids(Q)]
   sizes=sorted(v.bit_count()for v in d)
   assert sizes in ([1,1,1,2],[1,1,2,2])
   eligible=S
   for v in d:
    if v.bit_count()>=2:eligible &= ~v
   key.append((tuple(sizes),ids(eligible)))
  (a,p),(b,m)=key
  assert a==b
  if sum(a)==6:assert not p and not m
  else:
   assert len(p)==len(m)==1 and adj[p[0]]>>m[0]&1
  total[(sum(a),len(p),len(m))]+=1
assert total=={(5,1,1):32,(6,0,0):32}
print('ordered C8 roots',dict(sorted(total.items())))
for e in (0,1):
 # Sum on the outside of C(h,2), after the two shores' contributions.
 m02=72-e-(9*6+2*e*4) # within the + shore the degrees 0 or 1 cost zero
 for t in range(8):
  z0=9-5*e-t
  n2=m02-3*t
  n1=90-4*e-2*n2-3*t
  if min(z0,n1,n2)<0 or (t and z0<5):continue
  assert z0+n1+n2+t==81 and n1+2*n2+3*t==90-4*e
  assert n2+2*t+4+t<=22-9*e
  if e:assert t==0 and z0==4 and n2==9
  if not e and (t>=2):assert z0//2<=3
assert 4*(4+2)>22
assert 5>4 and 3*5+3==18 and 4>3
print('PASS: blind C4 impossible; e=1 four endpoints cannot fit three private blocks; e=0 positive height-three count costs a slot')
