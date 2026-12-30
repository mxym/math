"""Local signature compatibility and all square colour ledgers; standard library."""
from itertools import combinations, product
from collections import Counter
if not __debug__: raise RuntimeError("assertions required")
rows=(53,77,83,106,154,166,169,212)
def edge(u,v):
 if u>=8>v:u,v=v,u
 return u<8<=v and bool(rows[u]>>(v-8)&1)
sites=range(16);cross=[(p,q)for p in range(8) for q in range(8,16) if edge(p,q)]
squares=[]
for p,q in combinations(range(8),2):
 sh=[a for a in range(8,16) if edge(p,a) and edge(q,a)]
 assert 1<=len(sh)<=2
 if len(sh)==2:squares.append(frozenset([p,q,*sh]))
assert len(squares)==20 and len(cross)==32
# A signed restriction on f's sixteen actual sites; absent entries are known zero.
records=[]
for i,S in enumerate(squares):
 blind=[u for u in sites if u not in S and not any(edge(u,v)for v in S)]
 assert [sum(u//8==s for u in blind) for s in (0,1)]==[2,2]
 for p,q in product([u for u in blind if u<8],[u for u in blind if u>=8]):
  a=tuple((1 if u<8 else -1)*(1 if u in S else -1 if u in (p,q) else 0)for u in sites)
  records.append((i,p,q,a))
def permit(a,b):
 for sign in (1,-1):
  same=[u for u in sites if a[u] and a[u]==b[u]*sign]
  opp=[u for u in sites if a[u] and a[u]==-b[u]*sign]
  if any(sum(a[u]==i for u in opp)>1 for i in (1,-1)):continue
  if all(sum(a[u]==i for u in same)<=1 for i in (1,-1)):return True # zero
  if len(same)<=2 and len(opp)<=1:return True # +1 and unexceptional +2
  if len(same)>4 or len(opp)>2 or any(sum(a[u]==i for u in same)>2 for i in (1,-1)):continue
  if any(edge(u,v)!=(a[u]!=a[v])for u,v in combinations(same,2)):continue
  if any(edge(u,v)for u,v in product(same,opp)):continue
  return True # exceptional +2 OR +4 with no oppositions and a partial square
 return False
adj=[sum(1<<j for j,(y,u,v,b) in enumerate(records)if x!=y and permit(a,b))for x,p,q,a in records]
def omega(mask):
 best=0
 def rec(mask,s):
  nonlocal best
  best=max(best,s)
  if s+mask.bit_count()<=best:return
  free=mask;order=[];color=0
  while free:
   color+=1;q=free
   while q:
    z=q&-q;i=z.bit_length()-1
    free-=z;q=(q^z)&~adj[i];order.append((color,z,i))
  for color,z,i in reversed(order):
   if s+color<=best:return
   rec(mask&adj[i],s+1);mask^=z
 rec(mask,0);return best
adjacent=sum(1<<i for i,(_,u,v,_)in enumerate(records)if edge(u,v))
assert adjacent.bit_count()==48 and len(records)==80
assert omega(adjacent)==10 and omega((1<<80)-1)==16
# At most five occupants at each selected square; split actual 2-pair types E,N and 4-pairs.
# 0: four, 1: adjacent-opposition two, 2: nonadjacent-opposition two
kept=0;counts=Counter()
for m in range(1,6):
 pairs=list(combinations(range(m),2))
 for labels in product(range(3),repeat=len(pairs)):
  colors=dict(zip(pairs,labels));de=[0]*m;dn=[0]*m
  for (x,y),c in colors.items():
   if c:q=de if c==1 else dn;q[x]+=1;q[y]+=1
  if max(x+y for x,y in zip(de,dn))>2:continue
  tr=sum(all(colors[t]for t in combinations(z,2))for z in combinations(range(m),3))
  assert tr<=1
  e,n,d=labels.count(1),labels.count(2),labels.count(0);ue=sum(x>0 for x in de);ua=sum(x+y>0 for x,y in zip(de,dn))
  assert m-2<=d+tr
  assert 2*(m-1)<=2*(e+n+d)-2*tr
  assert 2*(m-1)<=ue+2*n+2*d+tr
  assert 2*(m-1)<=ua+2*d+tr
  kept+=1;counts[m]+=1
assert 50+3*16+2*(2+2+2)-84==26
print('PASS 20 squares, 80/48 source restrictions, first-pass caps 16/10; small square ledgers:',sorted(counts.items()),kept)
