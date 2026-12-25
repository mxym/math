from collections import Counter
from itertools import product
def match(s):
 if not s:
  yield ();return
 for k in range(1,len(s)):
  for a in match(s[1:k]+s[k+1:]):yield (tuple(sorted((s[0],s[k]))),)+a
def opts(pos):
 p=set(pos);n=set(range(12))-p
 return [({e:1 for e in a}|{e:-1 for e in b}) for a in match(tuple(sorted(p))) for b in match(tuple(sorted(n)))]
v=opts(range(6));assert len(v)==225
H=Counter()
for d in range(7):
 v2=opts(tuple(range(d,6))+tuple(range(6,6+d)))
 for w,z in product(v,v2):
  keys=w.keys()&z.keys();p=sum(w[k]==z[k] for k in keys);n=len(keys)-p;r=3-d+p-n
  H[r,d,p,n]+=1
assert sum(H.values())==7*225**2
A={r:{(d,p,n):v for (rr,d,p,n),v in H.items()if rr==r}for r in range(2,6)}
assert A[5]=={(0,2,0):8100,(1,3,0):1800}
assert A[4]=={(0,1,0):21600,(1,2,0):8100,(2,3,0):144}
assert set(k for k in A[3] if k[2])=={(2,3,1),(2,4,2)}
assert set(k for k in A[2] if k[2])=={(2,2,1)}
for r,neutral,charged in ((3,18,26),(2,20,28),(1,22,30)):
 t=33-2*r;assert (t+23-2*(14+2),t+23+2*(-14+2))==(neutral,charged)
print('PASS 354375 signed shared-wing matching comparisons; absolute 5/4 never have opposite dark overlap; low-field transfer costs 18/26,20/28,22/30.')
