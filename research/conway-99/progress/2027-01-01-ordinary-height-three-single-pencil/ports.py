from itertools import combinations,permutations,product
from collections import Counter,defaultdict
import json
from pathlib import Path
G=json.load(open('core18.json'));S=json.load(open('coreparts2.json'));id=lambda m:[i for i in range(16)if m>>i&1]
def F(row,p):return sum((row>>u&1)<<j for j,u in enumerate(p))
from ordinary import A
weak=[[p for p in combinations(range(s,s+8),2)if (A[p[0]]&A[p[1]]).bit_count()==1]for s in (0,8)]
def deck(a,b):
 m=sum(1<<q for q in a+b)
 return m if all((A[t]&m).bit_count()<=2-(m>>t&1)for t in range(16))else 0
dual={deck(a,b)for a in weak[0]for b in weak[1]}-{0}
assert 0<len(dual)<=64
per=(0,7,5,3,1,6,4,2)
assert sorted(F(z,per)for z in A[8:])==sorted(z>>8 for z in A[:8])
outs=[sum(1<<v for v in (i,j))for i in range(8)for j in range(8,16)]+sorted(dual)
def build(mode):
 T=defaultdict(set)
 for x in range(8):
  for y in range(8,16):
   if A[x]>>y&1:continue
   P=[u for u in range(8)if u!=x and not(A[y]>>u&1)]
   N=[u for u in range(8,16)if u!=y and not(A[x]>>u&1)]
   for p,n in product(permutations(P),permutations(N)):
    body=tuple(F(A[u],n)for u in p);cap=tuple(2-(A[i]&A[j]).bit_count()for t in (p,n)for i,j in combinations(t,2))
    # All non-B nonblind neighbors of the height-three point have B-height one by the unconditional height-three theorem.
    forbidden=sum(1<<u for u in id(A[x]) if F(A[u],p).bit_count()>1)+sum(1<<u for u in id(A[y]) if F(A[u],n).bit_count()>1)
    if mode<2:forbidden=0
    for role in (0,1,2):
     if role==2:
      for m in outs+[0]:
       if not (m>>x&1 or m>>y&1 or m&forbidden):T[body,cap,2,0].add((F(m,p),F(m,n),(m&A[x]).bit_count(),(m&A[y]).bit_count()))
      continue
     a,b=(x,y)if role==0 else(y,x)
     for u in id(A[a]):
      if A[b]>>u&1 or A[u]&forbidden:continue
      T[body,cap,role,1].add((F(A[u],p),F(A[u],n),(A[u]&A[a]).bit_count(),(A[u]&A[b]).bit_count()))
     for m in outs:
      if m>>a&1 and not m>>b&1 and not m&forbidden:T[body,cap,role,0].add((F(m,p),F(m,n),(m&A[a]).bit_count(),(m&A[b]).bit_count()))
 return T
def configurations(mode):
 T=build(mode);g3={}
 for j,g in enumerate(G):
  c=[sum((z>>i&1)<<u for u,z in enumerate(g))for i in range(9)]
  H=[]
  for pp,nn in product(combinations(range(9),3),repeat=2):
   u=sum(1<<p for p in pp);v=sum(1<<q for q in nn)
   if any((g[i]&g[k]).bit_count()>=2 for i,k in combinations(pp,2))or any((c[i]&c[k]).bit_count()>=2 for i,k in combinations(nn,2)):continue
   if any((g[i]&v).bit_count()!=1 for i in pp)or any((c[k]&u).bit_count()!=1 for k in nn):continue
   if any((g[i]&v).bit_count()>2-(u>>i&1) for i in range(9))or any((c[i]&u).bit_count()>2-(v>>i&1)for i in range(9)):continue
   H.append((u,v))
  g3[j]=H
 maps=[];h=Counter()
 for j,*r in S:
  g=G[j];c=[sum((z>>i&1)<<u for u,z in enumerate(g))for i in range(9)];data=[]
  for mp,mn in zip(r[::2],r[1::2]):
   p=id(mp);n=id(mn)
   body=tuple(F(g[i],n)for i in p);need=tuple((row[a]&row[b]&~z).bit_count()for row,z,s in ((g,mn,p),(c,mp,n))for a,b in combinations(s,2))
   dl={(ro,member):set()for ro,member in product((0,1,2),(0,1))}
   for (body2,cap,ro,mem),w in T.items():
    if body2==body and all(u<=v for u,v in zip(need,cap)):dl[ro,mem].update(w)
   data.append((p,n,dl))
  OK={}
  for mp,mn in g3[j]:
   choices=[]
   for ro,z in product((0,1),range(3)):
    pick=[[q[2:] for q in dl[ro,int(i==z)] if q[:2]==(F(mp,p),F(mn,n))]for i,(p,n,dl)in enumerate(data)]
    if all(pick) and (not mode or any((sum(t[0]for t in S),sum(t[1]for t in S))in ((0,1),(1,2))for S in product(*pick))):choices.append((ro,z))
   pick=[[q[2:] for q in dl[2,0] if q[:2]==(F(mp,p),F(mn,n))]for p,n,dl in data]
   if any(sum(t[0]for t in S)==sum(t[1]for t in S)<=2 for S in product(*pick)):choices.append((2,-1))
   if choices:OK[mp,mn]=choices
  maps.append(OK);h[len(OK)]+=1
 assert sum(map(len,g3.values()))==160
 return maps

def run(mode):
 M=configurations(mode);hit=defaultdict(list);avoid=defaultdict(list)
 for i,r in enumerate(M):
  for key,rows in r.items():
   K=(S[i][0],*key)
   for role,k in rows:
    if role==2:avoid[K].append(i)
    else:hit[K].append((i,role,k))
 different=max((len({a[0]for a in lst})for lst in hit.values()),default=0)
 two=[(K,i,j,role,k)for K,h in hit.items()for i,role,k in h for j in avoid[K] if j!=i]
 print('filter',mode,'single-hit masks',len(hit),'maximum different partitions at one hit mask',different,'one-hit one-avoiding ordered labelled choices',len(two),flush=True)
 if mode==0:assert len(hit)==12 and different==1
 if mode==2:assert not hit and not two
 return two
if __name__=='__main__':
 run(0);run(1);run(2)
