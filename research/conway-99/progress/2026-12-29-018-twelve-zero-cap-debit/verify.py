"""All arithmetic is integer, and uses no solver or extra libraries."""
import itertools as it,json,subprocess,tempfile
from collections import Counter
from fractions import Fraction
from pathlib import Path
from functools import lru_cache
P=Path(__file__).resolve().parent
load=lambda f:json.loads((P/f).read_text())
pc=int.bit_count
def tbl(core):
 A=[x<<9 for x in core]+[sum(((x>>j)&1)<<i for i,x in enumerate(core))for j in range(9)]
 pairs=list(it.combinations(range(18),2)); idx={p:19+i for i,p in enumerate(pairs)}
 b=[81]+[10]*18+[2-((A[i]>>j)&1)-pc(A[i]&A[j])for i,j in pairs]
 assert min(b)>=0
 ms=[];cs=[];cols=[]
 for s in range(4):
  for U in it.combinations(range(9),s):
   u=sum(1<<i for i in U)
   for V in it.combinations(range(9,18),s):
    v=sum(1<<i for i in V);m=u|v;T=U+V
    col=[0]+[i+1 for i in T]+[idx[i,j]for i,j in it.combinations(T,2)]
    if any(b[i]==0 for i in col)or any(pc(A[i]&m)>1 for i in T):continue
    c=sum(9-pc(A[i]|A[j]|w)for S,w in ((U,v),(V,u)) for i,j in it.combinations(S,2))
    ms.append(m);cs.append(c);cols.append(col)
 assert len(set(ms))==len(ms)
 return A,b,ms,cs,cols
def group(A):
 R=tuple(v>>9 for v in A[:9]);T=A[9:];n=9
 gram=lambda r:[[pc(x&y)for y in r]for x in r]
 g=gram(R)
 out=[]
 for d,t,flip in ((R,T,0),(T,R,1)):
  if len(set(t))<9:raise AssertionError
  index={x:i for i,x in enumerate(t)};h=gram(d);p=[]
  def walk():
   a=len(p)
   if a==n:
    c=[sum(1<<p[k] for k in range(n) if m>>k&1)for m in T]
    if all(x in index for x in c):
     z=tuple(i+9*flip for i in p)+tuple(index[x]+9*(1-flip)for x in c)
     assert sorted(z)==list(range(18))
     assert all(((A[i]>>j)&1)==((A[z[i]]>>z[j])&1)for i in range(18)for j in range(18))
     out.append(z)
    return
   for i in range(n):
    if i not in p and sorted(g[a])==sorted(h[i])and all(g[a][l]==h[i][k]for l,k in enumerate(p)):
     p.append(i);walk();p.pop()
  walk()
 gg=set(out)
 assert len(gg)==144 and all(tuple(x[y[i]]for i in range(18))in gg for x in gg for y in gg)
 return out
def orbit25(core,price):
 A,b,ms,c,col=tbl(core);n=len(ms);gg=group(A);idx={m:i for i,m in enumerate(ms)}
 perm=[[idx[sum(1<<p[i]for i in range(18) if m>>i&1)]for m in ms]for p in gg]
 assert all(c[j]==c[i] for p in perm for i,j in enumerate(p))
 reps=[min(v)for v in zip(*perm)];rr=sorted(set(reps));nrank={k:i for i,k in enumerate(rr)};mid=[nrank[k]for k in reps];nv=len(rr)
 safe=[min((b[row]for row in co if row),default=9)for co in col]
 # The mean variables count per member of an orbit, not per whole orbit.
 constraints=[Counter()for _ in b];rhs=b.copy();caps=[];Z={};adj=[[]for _ in ms]
 for i,co in enumerate(col):
  for k in co:constraints[k][mid[i]]+=1
 @lru_cache(None)
 def ori(i):return [p for p in perm if p[i]==reps[i]]
 for i,m in enumerate(ms):
  for j in range(i,n):
   v=ms[j];cap=m&v
   if (i==j and safe[i]<2)or pc(cap)>1:continue
   if cap and A[cap.bit_length()-1]&(m|v):continue
   x,y=(j,i)if mid[i]>mid[j]else (i,j);a=reps[x];z=min(p[y]for p in ori(x))
   if mid[x]==mid[y]:z=min(z,min(p[x]for p in ori(y)))
   if (a,z)not in Z:
    Z[a,z]=nv+len(Z)
    for k,l in ((i,j),(j,i)):
     caps.append({Z[a,z]:1,mid[k]:-(safe[l]-(i==j))})
   e=Z[a,z];adj[i].append((e,j))
   if i!=j:adj[j].append((e,i))
 for i in rr:
  m=ms[i]
  for k in range(-1,18):
   row=Counter(e for e,j in adj[i]if k==-1 or ms[j]>>k&1)
   target=14-pc(m) if k==-1 else 2-((m>>k)&1)-pc(A[k]&m)
   row[mid[i]]-=target;constraints.append(row);rhs.append(0)
 cost=[0]*(nv+len(Z))
 for j,v in enumerate(c):cost[mid[j]]+=v
 q,dual=price
 assert len(dual)==len(constraints)+len(caps) and max(dual[len(constraints):])<=0 and q>0
 slack=[q*x for x in cost]
 for row,wt in zip(constraints+caps,dual):
  for k,v in row.items():slack[k]-=wt*v
 val=sum(w*v for w,v in zip(dual,rhs))
 assert (len(gg),nv,len(Z),len(constraints),len(caps),min(slack),Fraction(val,q))==(144,10,254,362,508,0,9)
 print('tail=25, group 144; 10 population and 254 physical edge classes; 362 equations, 508 bounds; exact minimum certified >=9 (even -> >=10)')
def main():
 with tempfile.TemporaryDirectory()as td:
  r=subprocess.run(['node',str(P/'catalog.cjs')],cwd=td,stdout=subprocess.PIPE,check=True,text=True)
  assert [int(s.split()[2])for s in r.stdout.splitlines()if s.startswith('level ')]==[1,3,10,41,188,777,1746,981,68]
  cores=json.loads((Path(td)/'core18.json').read_text());assert cores==load('cores.json') and len(cores)==26
 d=load('prices.json');vlist=[];nc=0
 for k,core in enumerate(cores):
  A,b,ms,c,co=tbl(core);q,du,v=d[k];assert len(du)==len(b) and q>0
  assert min(q*val-sum(du[i]for i in col)for val,col in zip(c,co))>=0
  assert sum(x*y for x,y in zip(du,b))==v;vlist.append(Fraction(v,q));nc+=len(ms)
 assert min(vlist[:-1])==12 and vlist[-1]==0
 print('26 complete core classes, total',nc,'physical incidence columns; per-core certified lower prices:',','.join(map(str,vlist)))
 orbit25(cores[-1],load('tail.json'))
 import runpy
 runpy.run_path(str(P/'small.py'))['close10'](cores[-1],*tbl(cores[-1]))
 print('PASS: each actual unoriented 018 debits >=12 (+0+) flags over the two charge-one source families. No full-graph realization asserted.')
if __name__=='__main__':main()
