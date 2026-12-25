from itertools import combinations,product
from collections import Counter,defaultdict
from functools import lru_cache

class Board:
 def __init__(self,cross):
  self.cross=cross; mt=[(0,1),(2,3),(4,8),(5,9),(6,7),(10,11),(12,13)] if cross else [(i,i+1) for i in range(0,14,2)]
  self.mt=mt;self.mate={i:j for p in mt for i,j in (p,p[::-1])}
  self.A=[e for e in combinations(range(14),2) if e not in mt];self.index={e:i for i,e in enumerate(self.A)}
  self.near=[{0,2,4},{1,3,5}]; self.double=sum(1<<i for i,(x,y) in enumerate(self.A) if y<6)
  self.co=[sum(1<<i for i,e in enumerate(self.A) if x in e) for x in range(14)]
 def single(self,oldq,side):
  sg=self.near[side];ng=self.near[1-side]
  E={6:2,7:2,8:(3 if oldq==8 else 2)}
  if oldq!=8:E[oldq]=1
  deg={s:4-int(self.mate[s] in sg) for s in ng}
  deg.update({s:h-int(self.mate[s] in sg) for s,h in E.items()})
  items=tuple(sorted(deg)); forbidden={tuple(sorted((7,oldq)))}
  @lru_cache(None)
  def gen(vertices,vals):
   if not vertices:return (0,) if not any(vals) else ()
   v,*r=vertices;d,*rv=vals;r=tuple(r);out=[]
   if d>len(r) or sum(vals)%2:return ()
   possible=[j for j,u in enumerate(r) if rv[j] and (v,u) in self.index and (v,u) not in forbidden]
   for con in combinations(possible,d):
    uv=tuple(a-int(j in con) for j,a in enumerate(rv));M=sum(1<<self.index[v,r[j]] for j in con)
    out.extend(mm|M for mm in gen(r,uv))
   return tuple(out)
  return gen(items,tuple(deg[i] for i in items))
 def all(self):
  d=defaultdict(set)
  for q in ([9] if self.cross else range(8,14)):
   stores=[self.single(q,s) for s in (0,1)]
   print('case',self.cross,q,'shores',list(map(len,stores)),flush=True)
   for p,n in product(*stores):
    if p&n:continue
    selfkey=((p|n)&self.double)
    d[selfkey].add((p,n))
  return d
def transformed_orbit(B):
 from itertools import permutations
 bts=range(2)
 for perm in permutations(range(3)):
  for flip,a,b,c in product(bts,repeat=4):
   h=[2*perm[i//2]+(i%2^flip) for i in range(6)]
   h.extend([6,7,8,9]);h.extend(10+2*((i//2)^a)+(i%2^(b,c)[i//2]) for i in range(4))
   yield flip,[1<<B.index[tuple(sorted((h[i],h[j])))] for i,j in B.A]
def bits(x):
 return [i for i in range(84) if x>>i&1]
def main():
 import sys
 B=Board(False); D=B.all(); n=sum(map(len,D.values()))
 assert len(D)==49 and n==92268
 universe=set().union(*D.values())
 syms=list(transformed_orbit(B)); assert len(syms)==96
 cnt=Counter()
 while universe:
  k=universe.pop();pb,nb=map(bits,k);orb=set()
  for rev,tab in syms:
   u=sum(tab[i] for i in pb);v=sum(tab[i] for i in nb)
   orb.add((v,u) if rev else (u,v))
  assert len(orb-universe)==1
  universe-=orb;cnt['fields']+=len(orb);cnt['field_orbits']+=1
  p,n=min(orb)
  for q,m in D[(p|n)&B.double]:
   if (p&~q).bit_count()!=5 or (n&~m).bit_count()!=5 or p&m or n&q:continue
   print(*bits(p&~q),*bits(n&~m),*bits(q&~p),*bits(m&~n),file=outfile);cnt['pair_tests']+=1
 assert (cnt['fields'],cnt['field_orbits'],cnt['pair_tests'])==(92268,2853,7776)
 print('prepared',dict(cnt))
if __name__=='__main__':
 import sys
 with open(sys.argv[1],'w') as outfile:main()
