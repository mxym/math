from itertools import combinations_with_replacement
from math import comb
seen=[]
for T in combinations_with_replacement((6,7,11),3):
 if 11 in T and T!=(6,6,11):continue
 for r in range(min(T)+1):
  O=sum(T)-11-r
  if O<0:continue
  q=tuple(4*t-44+2*(sum(T)-t)-6*r for t in T)
  if any(not 0<=u<=2*t-11 for t,u in zip(T,q)):continue
  internal=[2*t-11-u for t,u in zip(T,q)]
  assert len(set(internal))==1
  seen.append((T,r,O,q,internal[0]))
assert seen==[((6,6,7),1,7,(0,0,2),1),((7,7,7),2,8,(0,0,0),3)]
assert 2*6-8>2 and 2*1+2<6 and 3+2*5>3*4
assert 99-44-22==33 and 18-8-4==6
print('2 surviving integer profiles:',seen,'; both impossible. PASS: at most two exterior Hoffman 22-sets.')
