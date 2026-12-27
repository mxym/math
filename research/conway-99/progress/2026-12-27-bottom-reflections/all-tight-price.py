#!/usr/bin/env python3
"""Primitive-integer accounting after exclusion of all three-consecutive tight fields."""
import json,hashlib,sys
from pathlib import Path
from itertools import product
from collections import Counter
def read(f,sha):
 z=next(l.strip()for l in reversed(Path(f).read_text().splitlines())if l.startswith('[['))
 assert hashlib.sha256(z.encode()).hexdigest()==sha
 return json.loads(z)
lr=read(sys.argv[1],'48672a7e569b82c8d0e4ed5975a198241a32927edea69d90cfd6481adc7a25e0')
pr=read(sys.argv[2],'213bccede89d4a7b2be5980a221711f6e873dea861d6ec19a998476fba4c634a')
B={101,160,211}
inc={tuple(k)for e in pr if not any(k[0]in B for k in e)for k in e};dead={r[0]for r in lr if not r[-1]}
H=Counter();T=Counter();W1=[];twos=Counter();fine=Counter();num=0; E5=[]; Wfull=[]
for i in sorted(set(r[0]for r in lr)-dead):
 roots=[r for r in lr if r[0]==i];a=len(roots)
 aa=[]
 for v in roots:
  src,p,q,t,_,_,sp=v;eligible=tuple(v[:3])in inc
  one=[]
  for h,c,k in sp:
   if c==2 and not eligible:continue
   delta=2*h+(h if t==1 else 0);base=12*(c-2)-11*delta
   assert k>0 and base>=0
   one.append((c==2,(2*base)//t,c,t,h,2*(c-2-delta)//t))
  aa.append(one)
 # In the physically proved reflection graph no vertex has two tight neighbours.
 configs=[q for q in product(*aa)if sum(t[0]for t in q)<=1]
 assert configs;score=min(sum(t[1]for t in u)for u in configs)
 L=min(sum(not t[0]for t in u)for u in configs)
 if a==2:
  assert score>=24 and L>=1
  if i in B:assert score>=48 and L==2
 if a==1 and score>=24:W1.append(i)
 if a==1 and min(sum(z[5]for z in v)for v in configs)>=2:Wfull.append(i)
 if a==2:
  shortage=[v for v in configs if sum(z[5]for z in v)<2]
  if i in B:assert all(sum(z[5]for z in v)>=4 for v in configs)
  if shortage:
   assert all(all(z[2:5]==(8,1,2) for z in v) for v in shortage)
   E5.append(i)
 H[a,L]+=1;T[a,score]+=1
 fine[i]=score
assert dict(H)=={(1,0):27,(1,1):8,(2,1):82,(2,2):187}
assert len(W1)==8 and Wfull==W1
assert E5==[200,228,258,259,262]
print('PASS: full Delta retained at loss of X; 2X <= J(1,2,8). Five possible centres:',E5)
print('PASS: original populations W >= (11/12) Delta + T_2 + B + T_1(extra8)')
print('Extra one-edge IDs:',W1)
print('Guaranteed loose arrows (source degree,lower count):',sorted(H.items()))
print('12th-weight minimum receipts, scaled by 24, for all live positive-edge types:',sorted(T.items()))
