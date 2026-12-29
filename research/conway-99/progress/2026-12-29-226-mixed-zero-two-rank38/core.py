from itertools import combinations as C,permutations as perm,product
from collections import Counter
from functools import lru_cache
def bit(xs):return sum(1<<x for x in xs)
def pts(m):return tuple(i for i in range(m.bit_length()) if m>>i&1)
def edge(a,i,j):a[i]|=1<<j;a[j]|=1<<i
def image(t,g,o):
 m,ap,d=t;mi=[None]*6
 for i in range(6):mi[g[i]]=g[m[i]]
 return tuple(mi),tuple(sorted(tuple(sorted(g[i] for i in p)) for p in ap)),tuple(sorted(g[i] for i in (set(range(2,6))-set(d) if o else d)))
def cores():
 group=list((tuple(g)+u,o) for g in perm((0,1)) for u in perm(range(2,6)) for o in (0,1))
 seen=set()
 for m in perm(range(6)):
  if any(m[i]==i for i in range(6)) or min(m[:2])<2:continue
  for j in range(3,6):
   ap=((2,j),tuple(x for x in range(3,6) if x!=j))
   for d in C(range(2,6),2):
    t=m,ap,d
    if t in seen:continue
    seen.update(image(t,g,o) for g,o in group)
    yield t
def board(t,pm):
 m,ap,d=t
 rows=[(i,6+m[i]) for i in range(6)]+list(ap)+[(6+i,12+(i not in d)) for i in range(2,6)]
 nr=[0]*28
 for i in range(6):edge(nr,i,i+6)
 edge(nr,12,13)
 for i,r in enumerate(rows,14):
  for j in r:edge(nr,i,j)
 for i in range(14):edge(nr,26,i)
 for i in [0,1]+list(range(14,26)):edge(nr,27,i)
 for i,j in enumerate(pm,16):edge(nr,i,j)
 edge(nr,20,21)
 if any((nr[i]&nr[j]).bit_count()>2-(nr[i]>>j&1) for i,j in C(range(28),2)):return
 return nr
V=[tuple(list(range(2,6))+list(range(8,14))),tuple(range(16,26))]
L=(6,7,14,15);H=(0,1);P=(26,27)
Hmask=bit(H);Pl=bit(P);Ll=bit(L)
Ftc=bit(list(range(2,6))+list(range(22,26)))
neg0=bit(list(range(6,14))+list(range(14,22)))
def mothers(nr):
 options=[[bit(z) for z in C([i for i in v if not nr[i]&Ll],4)] for v in V]
 for ep,eq in product(*options):
  tips=ep|eq
  if any((nr[i]&tips).bit_count()!=1 for i in pts(tips)):continue
  n=tips|Ll|Hmask
  deg=tuple(4-4*(n>>i&1)+4*(Pl>>i&1)+(nr[i]&Pl).bit_count()-(nr[i]&n).bit_count() for i in range(28))
  if min(deg)<0 or max(deg)>4:continue
  f=Ftc&~tips
  k=f.bit_count()
  if sum(deg[i] for i in pts(f))!=8+2*k:continue
  if any(deg[i]<2 for v in V for i in v if not n>>i&1):continue
  yield n,deg,k
def edgec(nr,mask):return sum((nr[i]&mask).bit_count() for i in pts(mask))//2
