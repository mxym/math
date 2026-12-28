from itertools import combinations,permutations
def vec(r):return tuple(r.count(j)for j in range(5))
def dif(a,b):return tuple(i-j for i,j in zip(a,b))
def add(a,b):return tuple(i+j for i,j in zip(a,b))
checks=0
for a,b,c,d in permutations(range(4)):
 for typ in (0,1):
  g=[{a,d},{b,c}]+([{b,d}]if typ else [])
  G=lambda i,j:i!=j and {i,j}in g
  vals=[2 if i in(a,b)else -2 for i in range(4)]
  y=[3*((i==a)-(i==c))-G(i,a)+G(i,c)-vals[i]for i in range(4)]
  assert all(y[i]==1 for i in(a,d))and all(y[i]==-1 for i in(b,c))
  f=vec((4,));y=dif(dif(vec((a,)),vec((c,))),f)
  assert dif(vec((a,d)),y)==add(vec((c,d)),f)
  assert add(vec((b,c)),y)==dif(vec((a,b)),f)
  assert len({a,d}&{c,d})==len({b,c}&{a,b})==1
  checks+=1
for gm in (0,1):
 d=2-7*gm;norm=46-2*d;dot=40-norm//2
 assert (norm,dot)==[(42,19),(56,12)][gm]
 assert dot>(8 if gm else 16)
out=[]
for e in range(5):
 best=0
 for m in range(1<<(e*e)):
  if any(sum(m>>(i*e+j)&1 for j in range(e))>2 for i in range(e)):continue
  if any(sum(m>>(i*e+j)&1 for i in range(e))>2 for j in range(e)):continue
  best=max(best,m.bit_count())
 assert best==min(e*e,2*e);out.append(best)
print(checks,'marked orientations; nonadjacent pole swap 19>16, adjacent 12>8; total degree price',out,'PASS')
