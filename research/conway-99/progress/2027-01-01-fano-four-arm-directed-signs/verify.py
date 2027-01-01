from itertools import combinations,permutations,product
from functools import lru_cache
from collections import defaultdict,Counter
@lru_cache(None)
def geom():
 sq=[];V=range(14);E=range(7);H=range(7,14)
 def adj(i,j):return (i<7)!=(j<7) and ((i%7+1)&(j%7+1)).bit_count()%2
 for a,b in product(combinations(E,2),combinations(H,2)):
  if all(adj(i,j)for i,j in product(a,b)):
   s=set(a+b);bs=[{i,j}for i,j in product(E,H)if not {i,j}&s and not any(adj(v,w)for v in (i,j)for w in s|{i,j})];assert len(bs)==1;sq.append((s,bs[0]))
 def arrow(i,j):
  s,w=sq[i];t,b=sq[j]
  if len(s&t)>1:return []
  return [(g,r)for g in (1,-1)for r in (1,-1)if(not s&t or g>0)and all((1 if p<7 else -1)==r for p in s&(t|b))and all((1 if p<7 else -1)==g*r for p in t&(s|w))]
 ar={(i,j):arrow(i,j)for i,j in permutations(range(21),2)}
 out=defaultdict(set)
 for k in (2,3,4):
  pairs=list(combinations(range(k),2))
  for d in permutations(range(21),k):
   for T in product(*(ar[d[i],d[j]] for i,j in pairs)):
    sig,rs=zip(*T);out[sig].add(rs)
 return dict(out)
def run():
 B=geom()
 for k,ns in ((2,2),(3,8),(4,15)):
  m=k*(k-1)//2;S={s:v for s,v in B.items() if len(s)==m};assert len(S)==ns
  for s,v in S.items():
   assert len(v)==2 and all(tuple(-x for x in t)in v for t in v)
   if k==3:
    for (a,b,c) in v:
     u,w,z=s;adj=(a*b,u*a*c,w*z*b*c)
     assert adj==tuple(-1 if u*w*z<0 and x<0 else 1 for x in (z,w,u))
  print('PASS',k,ns,2*ns)
if __name__=='__main__':run()
