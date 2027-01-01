from itertools import combinations, permutations, product
from math import comb
from collections import Counter
v=range(6)
ts=list(combinations(v,3));pair=list(combinations(v,2))
candidates=set()
for s in combinations(ts[1:],7):
    s=((0,1,2),)+s
    if any(sum(i in m for m in s)!=4 for i in v): continue
    if max(Counter(x for m in s for x in combinations(m,2)).values())<=2:candidates.add(s)
assert len(candidates)*20==225*8
def mov(a,g):return tuple(sorted(g[i] for i in a))
def action(s,g):return tuple(sorted(mov(a,g)for a in s))
P=list(permutations(v));types=[]
while candidates:
 s=min(candidates); candidates-={action(s,g)for g in P}
 d=Counter({e:2 for e in pair});d.subtract(e for a in s for e in combinations(a,2))
 E=tuple(sorted(d.elements()))
 groups={tuple(mov(e,g)for e in sorted(set(E)))for g in P if action(s,g)==s}
 types.append((E,[dict(zip(sorted(set(E)),g))for g in groups]))
assert len(types)==3
got=[]
for i,(A,G) in enumerate(types):
 for j,(B,H) in enumerate(types):
  if i>j:continue
  def okay(L):
   block=[set(a)|{x+6 for x in b} for a,b in L]
   return max(len(a&b)for a,b in combinations(block,2))<=2 and max(Counter(e for Z in block for e in combinations(sorted(Z),2)).values())<=2
  R=set(tuple(sorted(zip(A,b)))for b in permutations(B));R={k for k in R if okay(k)}
  # Burnside, using the induced action (a kernel is allowed).
  total=0
  for g,h in product(G,H):
   for k in R:
    w=tuple(sorted((g[a],h[b]) for a,b in k))
    total+=int(w==k)
    if i==j:total+=int(tuple(sorted((b,a)for a,b in w))==k)
  size=len(G)*len(H)*(1+(i==j))
  assert total%size==0;got.append(total//size)
assert sorted(got)==[1,1,2,3,6,19]
print("PASS Burnside",got)
def sqsum(k):
 q,r=divmod(k,8);return (8-r)*comb(q,2)+r*comb(q+1,2)
assert max(e for e in range(29)if 56-e>=36+sqsum(2*e)+sqsum(2*e+8)+2)==4
for a,b in product(range(7),repeat=2):
 # At most 2+b vertices for 4a incidences with <=2 per pair.
 if (4*a)**2>(2+b)*(4*a+4*comb(a,2)) or (4*b)**2>(2+a)*(4*b+4*comb(b,2)):continue
 if a<6 and b>3 or b<6 and a>3:continue
 assert (a,b) in [(0,0),(6,6)]
print("PASS e<=4 and common-pin alternatives")
