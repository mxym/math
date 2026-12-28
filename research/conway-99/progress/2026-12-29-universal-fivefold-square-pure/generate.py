from pathlib import Path
import runpy
o=runpy.run_path(str(Path(__file__).resolve().with_name('templates.py')));B,A=o['B'],o['A']
from collections import Counter
from itertools import permutations,product,combinations

def source():
 s=[str(len(B))]
 for row in sorted(B):
  P=[0,1,4,7,12,13,14,15];N=sorted(set(range(16))-set(P));W=[]
  for k in range(3):
   for sp,sn in product(combinations(P,k),combinations(N,k)):
    tt=sp+sn;m=sum(1<<v for v in tt)
    if any((row[i]&m).bit_count()>2-(m>>i&1)for i in range(16)):continue
    if any((row[i]&row[j]).bit_count()>1-(row[i]>>j&1)for i,j in combinations(tt,2)):continue
    W.append(m)
  assert len(W)==113
  s.append(' '.join(map(str,[*row,len(W),*W])))
 return s
s=source()
T=sorted(B);perm=[]
for flip,px,nx,reverse in product((0,1),repeat=4):
 z=[((1-(i//2))if flip else i//2)*2+((i%2)^(px if i<2 else nx))for i in range(4)]
 zz=[4,5,6,7] if not reverse else [7,6,5,4]
 if flip:zz=[xx^1 for xx in zz]
 m=[]
 for row in T:
  best=None
  for bits in product((0,1),repeat=4):
   u=z+zz+[8+2*z[q//2]+(q%2^bits[q//2])for q in range(8)];inv=sorted(range(16),key=lambda j:u[j]);row2=tuple(sum((row[inv[k]]>>inv[j]&1)<<j for j in range(16))for k in range(16))
   if best is None or row2<best:best=row2
  m.append(T.index(best))
 perm.append((reverse,m))

# Test all binary patterns once; each selected bit labels the current opposed pair.
import sys
def words():
 typ=[(bits[0],bits[-1])for k in T for bits in [B[k]]]
 nbase=len(T);assert nbase==40
 can=bytearray(nbase**5)
 def enc(v):
  n=0
  for j in v:n=n*nbase+j
  return n
 nums=[];pat=Counter();nn=0
 for mask in range(32):
  opts=[[j for j,tp in enumerate(typ)if tp==(mask>>i&1,mask>>((i-1)%5)&1)]for i in range(5)]
  for tt in product(*opts):
   nn+=1;n=enc(tt)
   if can[n]:continue
   nums.append(n);pat[mask.bit_count()]+=1
   for r,m in perm:
    t=tuple(m[x]for x in tt)
    if r:t=tuple(reversed(t))
    for j in range(5):can[enc(t[j:]+t[:j])]=1
 assert sum(can)==nn and len(nums)==sum(pat.values())
 print('words',nn,'orbitcount',len(nums),'types',sorted(pat.items()),file=sys.stderr)
 return nums
if __name__=='__main__':print('\n'.join([*s,*map(str,words())]))

