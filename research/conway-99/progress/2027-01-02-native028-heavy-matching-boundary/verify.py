"""Exact finite checks for both orientations together (no sign factor)."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
ss=lambda A,B:sum(x*y for x,y in zip(A,B))
for m in (1,2,3,4,5):
 for C in range(0,2*m*m+1):
  # Signed 2m+2m matched roots; charge zero.
  DS2=21*(4*m)-7*(4*m-2*C); DSz=7*4*m
  assert DS2-2*m*DSz+28*m*m==14*(C-2*m*m+4*m)
# Necessary zero graphs, each tuple records the anticomplete columns.
def zeros(m,three=True):
 rows=list(combinations(range(m),2))
 for z in product(rows,repeat=m):
  cols=[tuple(i for i,rr in enumerate(z)if j in rr)for j in range(m)]
  ds=list(map(len,cols))
  if max(ds)>2 or min(ds)<1:continue
  if m==3 and ds.count(2)<2:continue
  yield z,cols
cnt=Counter()
for z,c in zeros(3):
 assert list(map(len,c))==[2]*3 and len(set(z))==3
 cnt[3]+=1
assert cnt[3]==6
for z,c in zeros(4):
 assert set(map(len,c))=={2}
 literal=[i for i in range(4)if sum(rr==z[i]for rr in z)>1]
 assert len(literal) in (0,4)
 if literal:assert len(set(z))==2
 else:
  for i in range(4):
   oth=[j for j in range(4)if len(set(z[i])&set(z[j]))==1]
   assert len(oth)==2
  for i in range(4):
   near=[j for j in range(4)if len(set(z[i])&set(z[j]))==1]
   assert len(near)==2 and len(set(near))==2 and i not in near
   for j in near:assert len(set(z[i])-set(z[j]))==1
   # X endpoints in those two distinct, anticomplete matching rows.
   for d,e in product(range(3),repeat=2):
    vals=(2-d,d,2-e,e)
    assert 1 in vals or (vals[:2].count(2)==vals[2:].count(2)==1)
  for i in range(4):
   # Adjacent-row test visits each nonzero block (i,j).
   for j in range(4):
    if j in z[i]:continue
    assert any(j in rr and len(set(rr)-set(z[i]))==1 for rr in z)
 cnt[4,len(literal)]+=1
assert cnt[4,0]==72 and cnt[4,4]==18
for m in (3,4):
 # Each stationary root in a zero-variance case has 2+(opposite-matched-degree)=m.
 assert 2+(m-2)==m
for h in range(6):
 assert (34<=6*h+8*(5-h))==(h<=3)
def cap_hits(t):
 return t*((4-t)//2)
assert sum(map(cap_hits,(2,1,1)))==4
for g in range(31):
 g3=30-g;V=2*g;hmax=(90+(90-V))//2
 assert hmax==2*g+3*g3
 assert 4*g+3*g+6*g3==7*g+6*g3
 for a in range(25):
  for b in range(21):
   if 5*a+6*b<=4*g:assert a+2*b<=4*g//3
print('PASS: three-root-edge 6 permutations; four-root-edge 72 eight-cycles and 18 double rectangles; m5 h<=3; g1 four global flags.')

