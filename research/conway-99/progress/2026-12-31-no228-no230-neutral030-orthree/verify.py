from itertools import product,combinations,permutations
from functools import lru_cache
from collections import defaultdict,Counter
from pathlib import Path
import sys, subprocess
from collections import Counter
V=range(16);bs=range(4);pair=tuple(combinations(bs,2))
ip=tuple(tuple(2*(v>>i&1)-1 for i in bs)for v in V)
fm=[tuple(r)+tuple(r[i]*r[j]for i,j in pair)for r in ip]
def fd(ds,i,j):return ds[pair.index(tuple(sorted((i,j))))]
def act(ds,x,p):return tuple(ip[x][i]*ip[x][j]*fd(ds,p[i],p[j])for i,j in pair)
def mapcode(v,x,p):return sum((v>>p[i]&1)<<i for i in bs)^x
group=[(x,p,tuple(mapcode(v,x,p)for v in V))for x in V for p in permutations(bs)]
def form(ds):
 return min(act(ds,x,p)for x,p,g in group)
def cap(norm):return 1 if norm==36 else 2 if norm<=40 else 3 if norm<=46 else 4
@lru_cache(None)
def makeds(ds,n,j):
 edge={};vcap=[]
 for v in V:
  for b in bs:
   edge[v,b]=cap(39+sum(ip[v][i]*ip[v][k]*fd(ds,i,k)for i,k in pair if i!=b and k!=b))
  vcap.append(cap(42+sum(ip[v][i]*ip[v][k]*fd(ds,i,k)for i,k in pair)))
 H=defaultdict(list);a=[];limlist=[min(edge[i,b]for b in bs)for i in V];suf=[sum(limlist[k:])for k in range(17)]
 def visit(i,rem):
  if rem>suf[i]:return
  if i==16:
   if rem:return
   r=tuple(sum(w*fm[v][k]for v,w in enumerate(a))for k in range(10))
   if max(map(abs,r[:4]))>3+j:return
   H[r].append(tuple(a));return
  L=min(limlist[i],rem)
  for b in bs:
   u=i^(1<<b)
   if u<i:L=min(L,edge[i,b]-a[u])
  for w in range(L+1):
   a.append(w);visit(i+1,rem-w);a.pop()
 visit(0,n);return H,vcap
def trans(g,pc):
 v=[0]*16
 for k in V:v[g[k]]=pc[k]
 return tuple(v)
@lru_cache(None)
def balanced(pop,size):
 return tuple(sum(1<<i for i in ids)for ids in combinations(range(len(pop)),size)if all(sum(ip[pop[i]][j]for i in ids)==0 for j in bs))
@lru_cache(None)
def labeled(pop,roots,links):
 if not roots:return {tuple((v,0)for v in pop)}
 out=set()
 for t in product(*[balanced(pop,8-2*links[r].bit_count())for r in roots]):
  if any((v&w).bit_count()+(links[roots[i]]&links[roots[j]]).bit_count()>2 for (i,v),(j,w)in combinations(enumerate(t),2)):continue
  out.add(tuple(sorted((v,sum(1<<r for u,r in zip(t,roots)if u>>j&1))for j,v in enumerate(pop))))
 return out

def iso(a,g,p):
 return tuple(sorted((g[v],sum(1<<pk for k,pk in enumerate(p)if m>>k&1))for v,m in a))

def replay(ds,np,nm,target):
 j=np+nm;L=15-2*j-np+nm;R=30-4*j-L
 H,cv=makeds(ds,L,j);B,_=makeds(ds,R,j)
 X=set()
 for r in H:
  ss=B.get(r[:4]+tuple(2*t-k for k,t in zip(r[4:],ds)),())
  for a in H[r]:
   for b in ss:
    if all(x+y<=c for x,y,c in zip(a,b,cv)):X.add((a,b))
 cnt=len(X);au=[g for x,p,g in group if act(ds,x,p)==ds]
 reps=[]
 while X:
  a,b=min(X);q={(trans(g,a),trans(g,b))for g in au}
  if np==nm:q|={(y,x)for x,y in q}
  X-=q;reps.append((a,b))
 inputs=[]
 def cc(pc):return tuple(v for v,t in enumerate(pc)for k in range(t))
 def mc(a,g):return tuple(sorted(g[v]for v in a))
 for aa,bb in reps:
  a,b=cc(aa),cc(bb);aut=[g for g in au if mc(a,g)==a and mc(b,g)==b]
  for e in range(1+np*nm):
   lk=() if j==0 else (0,)if j==1 else (2,1)if e else (0,0)
   xl=labeled(a,tuple(range(np,j)),lk);xr=labeled(b,tuple(range(np)),lk)
   K=set(product(xl,xr));gp=tuple(range(j))
   while K:
    x,y=min(K);K-={(iso(x,g,gp),iso(y,g,gp))for g in aut}
    inputs.append([len(inputs),L,R,j,0,*lk,*(u for vv in x+y for u in vv)])
 data=''.join(' '.join(map(str,row))+'\n'for row in inputs)
 result=subprocess.run([sys.argv[1]],input=data,text=True,capture_output=True,check=True)
 rows=[list(map(int,l.split()))for l in result.stdout.splitlines()]
 assert len(rows)==len(inputs) and [v[0]for v in rows]==list(range(len(inputs)))
 assert all(gone==0 for _,gone,nodes in rows)
 stats=cnt,len(reps),len(rows),sum(v[2]for v in rows)
 assert stats==target,(stats,target)
 print('PASS',ds,(np,nm),stats,flush=True)
 return len(rows)
if __name__=='__main__':
 forms=sorted({form(ds)for ds in product((-1,1),repeat=6)})
 assert len(forms)==3
 targets=[[(60,4,148,148)],[(1092,116,6596,6596)],[(164,13,13,13),(4231,240,3196,3196),(41640,694,22030,22030)]]
 total=0
 for ds,expected in zip(forms,targets):
  f=any(fd(ds,i,k)*fd(ds,i,z)*fd(ds,k,z)<0 for i,k,z in combinations(bs,3))
  layers=[(1,1)]if f else [(0,0),(1,0),(1,1)]
  assert len(layers)==len(expected)
  for (np,nm),target in zip(layers,expected):total+=replay(ds,np,nm,target)
 assert total==31983
 print('PASS all four-split good forms; no marked case survives.')
