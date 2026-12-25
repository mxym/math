from fractions import Fraction as F
from itertools import product
# Normalized anisotropic plane: mark lengths 22 = 1 mod 7, true inner residues k-11.
vec=[(a,b)for a,b in product(range(7),repeat=2)if (a*a+b*b)%7==1]
ip=lambda x,y:sum(a*b for a,b in zip(x,y))%7
diff=lambda x,y:tuple((a-b)%7 for a,b in zip(x,y))
add=lambda x,y:tuple((a+b)%7 for a,b in zip(x,y))
S={3,4,5,6,9,10,11,12,13,16,17,18,19,20}
def ov(a,b):return {k for k in S if (k-11)%7==ip(a,b)}
R={}
for k in S:
 R[k]=set()
 for a,b,c,d in product(vec,repeat=4):
  if k not in ov(a,b) or k not in ov(c,d) or add(a,b)!=add(c,d):continue
  for l in ov(a,c)&ov(b,d):
   h=33+k-l
   if h not in ov(a,d)&ov(b,c):continue
   R[k].add(tuple(sorted((l,h))))
assert {k:v for k,v in R.items()if v}=={3:{(16,20),(17,19),(18,18)},4:{(18,19)},5:{(19,19)},6:{(19,20)}}
for s,good in [(26,{3,6}),(28,{3,4,5,6})]:
 k=33-s//2
 assert {r for r,L in R.items()if any(k in ij for ij in L)}==good
for k,m,z in [(4,58,2),(5,56,0),(6,54,-2)]:
 for a,b,c,d in product(vec,repeat=4):
  if k not in ov(a,b)or k not in ov(c,d)or add(a,b)!=add(c,d):continue
  for l in ov(a,c)&ov(b,d):
   h=33+k-l
   if h not in ov(a,d)&ov(b,c):continue
   x=diff(a,b);y=diff(c,d);ng=tuple(-j%7 for j in y)
   assert (4*(l-k)-m)%7==ip(x,y)
   if k in (4,6):
    assert x!= (0,0) and x in(y,ng)
    if x==y:assert 4*(l-k)-m==z
   else:assert 4*(l-k)-m==0
# Forbidden product -2 on signed 028-fiber labels is a single cycle of length 8.
gg={u:{v for v in vec if ip(u,v)==5}for u in vec}
assert all(len(z)==2 for z in gg.values())
seen={vec[0]}
while (larger:=seen.union(*(gg[u]for u in seen)))!=seen:seen=larger
assert len(seen)==8
def cap(b,t):
 d=6+2*b
 return F(28-F(64*(d+t),27+d+t),63)
# Any z has its two, one, or zero common-core neighbors b; t is the number of
# partner pairs both in Y inside N(z).
assert cap(1,1)==F(4,21) and cap(2,3)==F(4,35)
for b in (1,2):
 for t in range(max(0,6+2*b-7),(6+2*b)//2+1):
  assert cap(b,t)<=cap(b,2*b-1)
assert F(11,56)>cap(1,1) and F(7,56)>cap(2,3)
assert F(9,2*(28+9))>cap(2,3) # positive Gram 56I+2J
assert 12-(F(6)**2/(28+12))>56*cap(1,1)
assert 16*8**2>12*(56+2*12)
assert [int(56*cap(2,t)) for t in (3,4,5)]==[6,5,4]
assert [int(56*cap(1,t)) for t in (1,2,3,4)]==[10,9,8,7]
print('PASS full 8^4 residual tables; all six rectangle types; true k4/k5/k6 split caps 11/10/10 and double-witness 8/6/6.')
