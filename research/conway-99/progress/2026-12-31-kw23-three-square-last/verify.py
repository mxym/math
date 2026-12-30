from itertools import combinations,product,combinations_with_replacement
from collections import Counter
from functools import reduce
from operator import xor
from pathlib import Path
from math import comb
Q4=list(range(1,16));freq=set()
for defects in combinations_with_replacement(Q4,3):
 raw=[sum((x&y).bit_count()%2 for x in defects)for y in range(16)]
 if any(t%2 for t in raw):continue
 cols=tuple(raw[y]//2 for y in range(16));assert max(cols)==1 and sum(cols)==12
 missing=[i for i,v in enumerate(cols)if not v];assert len(missing)==4 and all(i^j in missing for i,j in product(missing,repeat=2))
 freq.add(cols)
assert len(freq)==35
print('PASS all 680 defect triples, 35 puncturable simplex complements')
n=12
E=[(sum(1<<i for i,v in enumerate(range(5,16))if (a&v).bit_count()%2))for a in range(16)]
W=[i for i,e in enumerate(E)if e.bit_count()==5]
print('W',W,[E[i]for i in W],flush=True)
def plane(b):return [reduce(xor,(v for i,v in enumerate(b)if k>>i&1),0)for k in range(1<<len(b))]
base=next(x for x in combinations(W,4)if len(set(plane(x)))==16)
ix=plane(base);rot=lambda t:((t&1)<<0)|((t&2)<<2)|(t&4)|((t&8)>>2)
H=[0,255,3855,4080];A=[]
for v in product(range(4),repeat=3):
 u=tuple(1<<a for a in (0,)+v)
 if u>tuple(map(rot,u)):continue
 S0=plane(u);S=[S0[ix.index(i)] for i in range(16)]
 f=tuple(s.bit_count()==3 for i,s in enumerate(S)if i in W);assert all(S[i].bit_count() in [1,3]for i in W)
 A.append((S,f))
def gen():
 S=Counter()
 for comb in combinations_with_replacement(range(len(A)),3):
  u=[A[t][0]for t in comb]
  if any(a^b^c for a,b,c in zip(*(A[i][1]for i in comb))):continue
  D=[((E[i]<<12)|(u[0][i]|u[1][i]<<4|u[2][i]<<8))^h for i in range(16)for h in H];S['first']+=1
  if any(w and (w.bit_count()<8 or w.bit_count()in(9,10,11))for w in D):continue
  oc=[w for w in D if w.bit_count()==8];ext=sorted(set(oc)-set(H))
  if any((w&h).bit_count()>2 for w in ext for h in H):continue
  S['codes']+=1
  # Each nontrivial four-intersection component is a triangle of disjoint square blocks; no component with >=4 squares.
  yes=True
  for w in ext:
   ns=[u for u in ext if (u&w).bit_count()==4]
   if len(ns) not in [0,2] or (ns and ns[0]^ns[1]!=w):yes=False;break
  if not yes:continue
  S['triangle-code']+=1
  yield comb,ext
 assert len(A)==36 and S=={'first':2490,'codes':238};print('PASS census',len(A),S,flush=True)
if __name__=='__main__':
 cnt=Counter((len(ext),sum(1 for u,v in combinations(ext,2)if (u&v).bit_count()==4)//3)for c,ext in gen())
 assert not cnt;print('PASS exactly-three-square components only: zero codes; kw J=23 impossible.')


