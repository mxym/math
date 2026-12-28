from itertools import combinations,permutations,product
from collections import Counter,defaultdict
M16=[(53,77,83,106,154,166,169,212),(85,90,102,105,141,147,170,180),(58,86,89,101,149,163,172,202),(86,89,101,106,149,154,163,172),(85,90,102,105,150,153,165,170)]
def prep(cols):
 n=len(cols);S=range(n);rows=[sum(1<<j for j,v in enumerate(cols) if v>>u&1) for u in S]
 ed=[(u,v) for u,v in product(S,repeat=2) if cols[v]>>u&1]
 hp=[m for m in combinations(ed,2) if m[0][0]!=m[1][0] and m[0][1]!=m[1][1] and (rows[m[0][0]]&rows[m[1][0]]).bit_count()<2 and (cols[m[0][1]]&cols[m[1][1]]).bit_count()<2 and not (rows[m[0][0]]>>m[1][1]&1 or rows[m[1][0]]>>m[0][1]&1)]
 return ed,hp
def assign(x):
 for j in range(1,4):
  ed1=tuple(sorted((x[0],x[j])));ed2=tuple(sorted(z for k,z in enumerate(x) if k not in (0,j)))
  yield tuple(sorted((ed1,ed2)))
def make(cols):
 es,hp=prep(cols);masks=lambda t:tuple(sum(1<<z[k] for z in t) for k in (0,1));out=set()
 for h in hp:
  pm,nm=masks(h);bk=[e for e in es if not (pm>>e[0]&1 or nm>>e[1]&1)]
  for tr in combinations(bk,3):
   u,v=masks(tr)
   if u.bit_count()!=3 or v.bit_count()!=3:continue
   for w in assign((h,)+tuple((t,) for t in tr)):out.add(w)
  for t in hp:
   p2,n2=masks(t)
   if h>=t or pm&p2 or nm&n2:continue
   for e in bk:
    if p2>>e[0]&1 or n2>>e[1]&1:continue
    for w in assign((h,t,(e,),())):out.add(w)
 return out
def gl(cols):
 n=len(cols)
 colid={m:i for i,m in enumerate(cols)}
 for p in permutations(range(n)):
  c1=tuple(sum(1<<p[a] for a in range(n) if m>>a&1)for m in cols)
  if set(c1)==set(cols):yield p,tuple(colid[m]for m in c1)
def orb(w,g):
 p,q=g
 return tuple(sorted(tuple(sorted(tuple(sorted((p[a],q[b])for a,b in t))for t in e))for e in w))
def rootgen(cols):
 G=list(gl(cols));d=make(cols);oo=[]
 for w in sorted(d):
  if w not in d:continue
  os={orb(w,g)for g in G}
  assert min(os)==w and os.issubset(d);d-=os;oo.append((w,len(os)))
 assert not d
 return oo
if __name__=='__main__':
 for j,cs in enumerate(M16):
  o=rootgen(cs);print(j,len(prep(cs)[1]),len(o),sum(s for w,s in o),flush=True)
