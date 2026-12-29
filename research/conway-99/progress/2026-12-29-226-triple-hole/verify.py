from itertools import product,combinations
from math import comb
old=[(s,r,18-r-s)for s in (14,15,16,17)for r in (1,2) if (r==1 or s==14)]
ok=[(s,r,d,n)for s,r,d in old for n in range(20-r,20)if s!=17 and (d==0 or n>20-r)]
assert ok==[(14,2,2,19)]
sig=set();count=0
# Complete all common-empty wing distributions with size 2+d_i.
for a in range(3):
 b=2-a
 M=[tuple(combinations(range(2+d),2))for d in(a,b)]
 for A,B,C,D in product(M[0],M[0],M[1],M[1]):
  ia=len(set(A)&set(B));ib=len(set(C)&set(D))
  if ia>1 or ib>1 or ia+ib>2:continue
  count+=1;sig.add((a,b,ia,ib))
assert sig=={(1,1,1,1)}
inverse=[]
for a in range(3):
 j=2-a;v=34-2*a-5*j+4*comb(j,2);inverse.append((j,v))
assert inverse==[(2,28),(1,27),(0,30)]
assert 8*comb(19-6,2)==624 and 2*comb(15-4,2)==110
print("PASS",old,ok,count,sorted(sig),inverse,624,110)
