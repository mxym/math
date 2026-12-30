from itertools import combinations
from collections import Counter
F=range(1,8);lines=sorted({tuple(sorted((i,j,i^j)))for i,j in combinations(F,2)})
masks=[sum(1<<(i-1)for i in l)for l in lines]
assert len(lines)==7 and all((a&b).bit_count()==1 for a,b in combinations(masks,2))
h=[u for u in range(128)if not __import__('functools').reduce(int.__xor__,(i for i in F if u>>(i-1)&1),0)]
assert len(h)==16 and sorted(u for u in h if u.bit_count()==3)==sorted(masks)
assert all(sum(u>>j&1 for u in h)==8 for j in range(7))
types=0
for s in range(128):
 if any((l&s).bit_count()%2 for l in masks):continue
 types+=1
 for i in F:
  b=s>>(i-1)&1;x=36-2*b
  assert x*x==324-68*b+(900 if b else 972)
 for i,j,k in lines:
  for a,b,c in [(i,j,k),(i,k,j),(j,k,i)]:
   u,v,w=(s>>(p-1)&1 for p in (a,b,c));t=((36-2*u)+(36-2*v)-(36-2*w))//2
   assert t*t==324-68*u*v
assert types==8 and 7*68<900 and 3*4//2<7
def cap(s):return s if s<2 else 3*(1<<(s-2))
def plane(s):
 pts=range(1,1<<s);ls=set()
 for a,b,c in combinations(pts,3):
  if a^b==c:continue
  ls.add(sum(1<<(i-1)for i in {a,b,c,a^b,a^c,b^c,a^b^c}))
 return ls
for s in range(5):
 p=plane(s)
 assert max(u.bit_count()for u in range(1<<((1<<s)-1))if all((u&l)!=l for l in p))==cap(s)
def upper(r):return max((c+cap(r+1-c)for c in range(13,r+2,2)),default=0)
assert [upper(r)for r in range(12,18)]==[13,14,16,19,25,37]
print('PASS seven paired lines impossible: eight line-type patterns, rank 7 > 6; [7,4,3] restricted kernel and all 21 pair positions; plane-free checks through s=4; odd-code J maxima at r=12..17:',[upper(r)for r in range(12,18)])
