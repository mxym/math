from itertools import product,combinations
from functools import lru_cache
from math import prod
h=[0]*9
for m in range(256):
 S=[j for j in range(8)if m>>j&1]
 e=sum((a^b).bit_count()==1 for a,b in combinations(S,2))
 h[len(S)]=max(h[len(S)],e)
assert h==[0,0,1,2,4,5,7,9,12]
@lru_cache(None)
def p(n):return max((h[k]+p(n-k) for k in range(1,min(n,7)+1)),default=0)
assert p(20)==25
assert 12+max(p(t)+(12-t)//2 for t in range(9))==23
for sig in (1,-1):
 W=[w for w in product((1,-1),repeat=3)if prod(w)==sig]
 for cols in product(W,repeat=3):
  r=list(map(sum,zip(*cols)));k=sum(abs(i)==3 for i in r)
  assert k!=2 and prod(1 if a>0 else -1 for a in r)==(sig if k else -sig)
assert 116-3*25==41
L=[]
for u in range(67):
 for v in range((66-u)//2+1):
  for w in range((66-u-2*v)//3+1):
   n=u+2*v+3*w;D=924+2*n-6*126
   if D>=41*u+49*v+54*w and 3*D>=594-6*n:L.append((n,u,v,w))
assert sorted(L)==[(8,0,1,2),(9,0,0,3)],L
print('PASS: actual <=3 cube axes; all 256 subsets; 20 remote grid edges <=25 (<=23 with an eight-orbit); isolated deficit >=41; 126 only two macros.')
