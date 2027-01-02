from collections import Counter
from itertools import combinations
bit=lambda i:1<<i
s=[{(i+j)%7 for j in (0,1,2,4)} for i in range(7)]
def tr(s):return [{j for j,r in enumerate(s) if i in r} for i in range(7)]
total=0
for v in (s,tr(s)):
 assert all(len(r)==4 for r in v) and all(len(a&b)==2 for a,b in combinations(v,2))
 for h in range(7):
  X={p for p in range(7) if h not in v[p]};assert len(X)==3
  # The 15 blind sites contribute zero. Every (p,q) contact has multiplicity 2-Apq.
  L=[(p,q,i) for p in range(7)for q in range(7)for i in range(2-(q in v[p]))]
  assert len(L)==70
  sf=[3*(p in X)+int(h in v[p])-2 for p in range(7)]+[-3*(q==h)-sum(q in v[p]for p in X)+2 for q in range(7)]
  lf=[(q==h)-(p in X) for p,q,i in L]
  assert sf==[1 if p in X else -1 for p in range(7)]+[-int(q==h) for q in range(7)]
  cap=[(p,q,i) for (p,q,i),z in zip(L,lf)if z==1]
  assert len(cap)==4 and {p for p,q,i in cap}==set(range(7))-X and all(q==h for p,q,i in cap)
  assert Counter(sf+lf+[0]*15)=={1:7,-1:29,0:63}
  assert sum(sf+lf)==-22 and sum(i*i for i in sf+lf)==36
  assert all(p in X and q!=h for (p,q,i),z in zip(L,lf)if z==-1)
  assert sum(z==-1 for z in lf)==24 and sum(z==1 and q==h for (p,q,i),z in zip(L,lf))==4
  total+=1
assert 7*12+2*(3-1)**2==92 and 3*(7+4)-(-7+4)==36 and (92+36-2*36)//4==14
assert total==14 and (7-1)*total==84
print('PASS: 14 directed marks per Fano axis, 70 bright slots in each test, 7 isolated positives and 29 negatives, +84 isolate marks beyond baseline.')
