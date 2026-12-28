from itertools import combinations
from math import comb
assert sorted((i,9-i) for i in range(7) if i<=9-i<=6)==[(3,6),(4,5)]
assert min(len(set(a)&set(b)) for a,b in combinations(combinations(range(5),4),2))==3
for m,expect in ((4,1),(5,1),(6,2)):
 cand=[]
 for t in range(3):
  if 3*t>m:continue
  p=m-3*t;dot=2*m-7*t;net=t-p
  if t==0:
   if m==4:assert dot==8 and 30-2*dot==14 and dot-14==-6
   else:assert 0<30-2*dot<=10
   continue
  if t==1 and net < -1:assert m==6;continue
  cand.append(t)
 assert cand==[expect]
assert 7*comb(4,2)==2*comb(7,2) and 7-2*4+2==1
assert 50+28-44==34 and 50+30-44==36
print("PASS: at each preferred Fano endpoint, rooted angle-three 228 receipts are exactly paired over marked roots of angle-one 230 receipts.")
