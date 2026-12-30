from math import comb,ceil
n,t=24,7
pp23=lambda k:k*(k-1)//2
assert n-17==t
# A blank forces at least 28 blanks, then at most 71 singleton label pairs.
nblank_min=ceil(5*99/18)
assert nblank_min==28
lowpairs=(99-nblank_min)*21+7*(22*n-7*(99-nblank_min))
assert (8*comb(n,2)-lowpairs)//7==71 < n*(t-1)//2==72
mmin=[85-(18*n+45*k)//t for k in range(1,5)]
assert mmin[:3]==[17,11,4] and (n-1)%7 and 22-mmin[0]<8
assert 18*n+45*3==7*(85-4)
n2=3*(8-4);n1=3*22-2*n2-3*4;n0=99-n1-n2-4
assert (n2,n1,n0)==(12,30,53)and n0-2>4*(n//4)
# Independently regenerate local omission-cover bounds for roots of weight 9 or 10:
for k in (9,10):
 d=n-k;excess=4*(n-k)-14*4
 assert excess in (0,4)
 for others in range(excess+1):
  for number_of_blocks in range(1+d//4):
   missed=d-4*number_of_blocks
   assert missed>0
   if others<4:continue # each missed label would need four neighbors
   assert k==9 and others==excess==4 and missed>=3
   assert (14-others)%4 # four identical five-signatures would give only whole quadruples
# Integer population count. Include all numbers of equal-signature classes, not just best cases.
solutions=0
for n4 in range(25):
 for n7 in range(30):
  for n8 in range(20):
   n6=33+n4-2*n7-3*n8;n5=99-n4-n6-n7-n8
   if min(n5,n6)<0:continue
   q=[n4,n5,n6,n7,n8]
   assert sum((4+i)*v for i,v in enumerate(q))==528
   pnum=8*comb(n,2)-sum(v*comb(4+i,2)for i,v in enumerate(q))
   assert pnum//7<=150
   h4=n7+n8;h5=n6+n7+3*n8
   assert h4<=28 and h5==33+n4-n7
   assert h4+2*6<42 # no two-/three-fold four-signature
   for r in range(7):
    single=n4-4*r
    if single<0 or r+single>6:continue
    if r and (h4<24 or 24*r>3*n7+4*n8):continue
    if r:assert (r,q)==(3,[15,60,0,24,0])
    assert h5<=39 # excludes any repeated five-signature
    need=10-h5//7
    assert n5*need>150;solutions+=1
assert solutions
print('PASS selected 24: blank bound 72>71, local weights 4..8,',solutions,'aggregate records contradict the singleton ledger')
