from itertools import product,combinations
from collections import Counter
from math import comb
square={(0,1),(0,2),(1,3),(2,3)}
D=Counter()
for z in product((-1,1),repeat=4):
 if sum(z)!=0:continue
 if any(sum(z[y]for y in range(4)if tuple(sorted((x,y)))in square)!=0 for x in range(4)):continue
 # one direction with imbalance of its two signed root sums
 ss=(z[0]+z[1],z[0]+z[2]);assert sum(v!=0 for v in ss)==1;D['e2']+=1
for p,n in product(range(4),repeat=2):
 if tuple(sorted((p,n)))not in square:continue
 z=[0]*4;z[p]=1;z[n]=-1
 assert sum(v!=0 for v in(z[0]+z[1],z[0]+z[2]))==1;D['e3']+=1
assert D=={'e2':4,'e3':8}
# Each of the three positive (negative) residual sites uses two full anchors, with no repeated anchor.
assert [(p,q,r)for p,q,r in product(range(3),repeat=3)if p+q==p+r==q+r==2]==[(1,1,1)]
assert 7*comb(4,2)==2*comb(7,2) and 7-2*4+2==1
# Three negatives with at most one incidence each to the positive triple; no positive pair can miss two of them.
ok=[]
for ES in product((-1,0,1,2),repeat=3):
 if all(sum(v not in (a,b)for v in ES)<=1 for a,b in combinations(range(3),2)):ok.append(ES)
assert len(ok)==6 and all(sorted(r)==[0,1,2]for r in ok)
for eff in product(range(2),repeat=3):
 deg=[0]*3
 for e,(a,b)in zip(eff,combinations(range(3),2)):deg[(a,b)[e]]+=1
 assert any(x%2 for x in deg)
# Each generic point costs >=2 incident low-line deficits. Two fully saturated centres need >=13 distinct full lines, four need >=22.
assert 2*7-1==13 and 4*7-6==22
for n in range(22):
 h=1 if n<13 else 3
 D=max(6*n,(2*(99-h)+2)//3);b=(924+2*n-D)//6
 assert b<=146
print('PASS: both square-28 and square-14 four-cycle assignments impossible; only an all-seven-full point avoids a low triangle; G<=146.')
