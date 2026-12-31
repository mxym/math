from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter,defaultdict
import sys,time,json
k=int(sys.argv[1]);A=list(combinations(range(k),2));u=(1<<k)-1;t=11-k
pairs=[(1<<i)|(1<<j)for i,j in A]
def b(m,perm): return sum((1<<perm[i])for i in range(k)if m>>i&1)
def canonq():
 seen=set();out=[]
 for x in product(range(3),repeat=len(A)):
  q=tuple(sum(1<<j for j in range(k)if j!=i and (x[A.index(tuple(sorted((i,j))))]==1+(i>j)))for i in range(k))
  if q in seen:continue
  pp=[sum((q[i]>>j&1)<<i for i in range(k))for j in range(k)]
  if max(sum(x.bit_count()for x in q),0)<(sum(y*(y-1)//2 for y in [5*k//11+int(i<5*k%11) for i in range(11)])-len(A)):continue
  for p in permutations(range(k)):
   ip=[p.index(i)for i in range(k)]
   seen.add(tuple(b(q[z],p)for z in ip));seen.add(tuple(b(pp[z],p)for z in ip))
  out.append(q)
 return out
def alltypes(q):
 # In row v, these are the k different 016-positive marks actual at that delta+ vertex.
 S=tuple((1<<i)|a for i,a in enumerate(q));once=[sum(z>>i&1 for z in S)for i in range(k)]
 two=[sum((z&w)==w for z in S)for w in pairs]
 arc=[0 if not(q[i]>>j&1 or q[j]>>i&1)else 1 for i,j in A]
 if any(v>1+h for h,v in zip(arc,two))or max(once)>5:return {}
 left=tuple(5-x for x in once);upper=tuple(1+h-x for h,x in zip(arc,two))
 # all pair collisions consumed at most twice; record exact pair-diagram.
 d=defaultdict(list);mac=[(m,tuple(i for i in range(k)if m>>i&1),tuple(h for h,y in enumerate(pairs) if m&y==y))for m in range(1<<k)]
 def rec(n,lo,r,c,st):
  if n==0:
   if any(r):return
   g=sum(1<<h for h,aa in enumerate(c)if aa+1==arc[h])
   if any(1+arc[h]-a not in (1,2)for h,a in enumerate(c)):return
   if any(1+arc[h]-a==2 and not arc[h]for h,a in enumerate(c)):return
   # g iff last remaining slack zero and arc
   d[g].append(tuple(st));return
  must=sum(1<<i for i,v in enumerate(r)if v==n);ban=sum(1<<i for i,v in enumerate(r)if not v)
  for mask,I,K in mac[lo:]:
   if mask&must!=must or mask&ban or any(c[h]==0 for h in K):continue
   # physical common-neighbor limit between root from row S and this root
   if any((z&mask).bit_count()>2 for z in q) or any((z&mask).bit_count()>2 for z in st):continue
   rec(n-1,mask,[v-((mask>>i)&1)for i,v in enumerate(r)],[v-((mask&y)==y)for v,y in zip(c,pairs)],st+[mask])
 rec(t,0,left,upper,[]);return d
def mix(q,p,n,pm,mm,h):
 # Full ++ and -- double must be a true same-sign square.
 U=[(1<<i)|v for i,v in enumerate(q)]+list(p);V=[(1<<i)|v for i,v in enumerate(n)]+list(mm)
 pos=[v&~(1<<i) if i<k else v for i,v in enumerate(U)];neg=[v&~(1<<i)if i<k else v for i,v in enumerate(V)]
 need=[0]*t
 for z,m in enumerate(pairs):
  if h>>z&1:
   l=[i for i,x in enumerate(U)if x&m==m];r=[i for i,x in enumerate(V)if x&m==m];assert len(l)==len(r)==2
   for i,j in product(l,r):
    if i<k:
     if not neg[j]>>i&1:return
    elif j<k:
     if not pos[i]>>j&1:return
    else:need[i-k]|=1<<(j-k)
  # All common neighbors in delta of both members in a same-sign double must be precisely the two shared.
 for i0,i1 in combinations(range(11),2):
  v0=pos[i0]|((need[i0-k]<<k)if i0>=k else(sum((a>>i0&1)<<(k+j)for j,a in enumerate(mm))))
  v1=pos[i1]|((need[i1-k]<<k)if i1>=k else(sum((a>>i1&1)<<(k+j)for j,a in enumerate(mm))))
  if (v0&v1).bit_count()>2:return
 return(q,p,mm,h,need)
def run():
 Q=canonq();stats=Counter();out=[]
 for q in Q:
  n=tuple(sum((q[i]>>j&1)<<i for i in range(k))for j in range(k))
  d=alltypes(q);e=alltypes(n);ss=set(d)&set(e);stats['q']+=1;stats['single']+=bool(d or e);stats['joint']+=bool(ss)
  for h in ss:
   for pp,mm in product(d[h],e[h]):
    stats['panels']+=1;r=mix(q,pp,n,None,mm,h)
    if r:out.append(r)
 print('signed roots',k,stats,len(out),flush=True)
 json.dump(out,open('o22-'+str(k)+'.json','w'),separators=(',',':'))
if __name__=='__main__':run()
