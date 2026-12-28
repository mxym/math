from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def cyc(s): return {tuple(sorted((s[k-1],s[k]))) for k in range(4)}
def grids(inter):
 return ((0,1,2,3),{0:(4,5,6,7),1:(0,4,5,6),2:(0,1,4,5)}[inter])
@lru_cache(None)
def autos(k,t):
 A,B=grids(k);s=max(A+B)+1;pp=[]
 for flip,a,ea,b,eb in product(range(2),range(4),(-1,1),range(4),(-1,1)):
  U,V=(B,A)if flip else(A,B)
  pairs=list(zip(A,(U[(a+i*ea)%4]for i in range(4))))+list(zip(B,(V[(b+i*eb)%4]for i in range(4))))
  d=dict(pairs)
  if set(d.values())!=set(range(s))or any(d[x]!=y for x,y in pairs):continue
  for zz in permutations(range(s,t)):pp.append(tuple(d[i]for i in range(s))+zz)
 return sorted(set(pp))
def maingraphs():
 seen=set();n=0
 for k in [0,1,2]:
  A,B=grids(k);s=max(A+B)+1;fixed=cyc(A)|cyc(B);U,V=set(A),set(B)
  for t in range(s,10):
   free=[(x,y)for x,y in combinations(range(t),2) if not ({x,y}<=U or {x,y}<=V)]
   if k:free=[(x,y)for x,y in free if x>=s and y>=s]
   for ne in range(min(4,len(free))+1):
    for extra in combinations(free,ne):
     E=fixed|set(extra)
     if any(sum((x in S)^(y in S)for x,y in E)>2 for S in (U,V)):continue
     rr=tuple(sum(1<<u for u in range(t)if tuple(sorted((i,u)))in E)for i in range(t))
     if any((rr[i]&rr[j]).bit_count()>2-(rr[i]>>j&1)for i,j in combinations(range(t),2)):continue
     n+=1
     # quotient ONLY extras; the group is by construction a literal relabelling of the two distinguished squares
     mix=min(tuple(sorted((min(pi[i],pi[j]),max(pi[i],pi[j]))for i,j in extra)) for pi in autos(k,t))
     seen.add((k,t,mix))
 for k,t,mix in sorted(seen):
  A,B=grids(k);E=cyc(A)|cyc(B)|set(mix);rr=tuple(sum(1<<u for u in range(t)if tuple(sorted((i,u))) in E)for i in range(t))
  yield n,(k,t,mix),rr
def arrays(rr):
 t=len(rr);n3=9-t;nh=[40+3*n3,30-3*n3,n3]
 pairs=list(combinations(range(t),2))
 rhs=nh+[14-r.bit_count()for r in rr]+[20]*t+[2-(rr[i]>>j&1)-(rr[i]&rr[j]).bit_count()for i,j in pairs]
 cols=[]
 for m in range(1<<t):
  bits=[m>>i&1 for i in range(t)]
  if any(bits[i]*bits[j]and (rr[i]&rr[j]).bit_count()>=2-(rr[i]>>j&1)for i,j in pairs):continue
  if any((m&rr[i]).bit_count()>2-bits[i]for i in range(t)):continue
  for h in range(1,4):
   if not nh[h-1]:continue
   cols.append([int(h==j)for j in (1,2,3)]+bits+[h*b for b in bits]+[bits[i]*bits[j]for i,j in pairs])
 return rhs,cols
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def verify():
 prices=json.loads((D/'prices.json').read_text());ns=nc=0;mg=None;opens=[];hist=Counter()
 for n,tag,rr in maingraphs():
  k,t,mix=tag;ix=str(rr);rhs,cols=arrays(rr);ns+=1;hist[k,t]+=1
  if k==0 and not mix:opens.append((k,t));continue
  pr=prices.pop(ix);assert len(pr)==len(rhs)and all(type(j)is int for j in pr)
  assert all(dot(pr,c)>=0 for c in cols)
  gap=-dot(pr,rhs);assert gap>0;nc+=len(cols);mg=gap if mg is None else min(mg,gap)
 assert n==722 and opens==[(0,8),(0,9)] and not prices
 print('labelled=%s representatives=%s priced=%s exact-columns=%s min-gap=%s residual=%s'%(n,ns,ns-len(opens),nc,mg,opens));print('counts by intersection and size:',sorted(hist.items()));print('PASS: only two disjoint isolated four-cycles, optionally with one isolated point')
if __name__=='__main__':verify()
