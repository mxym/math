"""Independent exact census; Python standard library only."""
from collections import defaultdict, Counter
from itertools import combinations, permutations
from functools import lru_cache
import sys

def layout():
 edges=[(0,1),(0,2),(0,3),(0,4),(3,4),(5,6),(5,7),(5,8),(5,9),(8,9),(1,6),(2,7)]
 A=[0]*10
 for i,j in edges:A[i]|=1<<j;A[j]|=1<<i
 d=[[],[]];mx={}
 for j in range(10):
  for i in range(j):
   c=2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count()
   if i//5==j//5:
    assert c in(0,1);d[i//5]+=[(1<<i)|(1<<j)]*c
   else:mx[i,j-5]=c
 return A,d[0]+d[1],mx

def domains():
 A,D,cap=layout();C=[[min(1,cap[i,j])for j in range(5)]for i in range(5)]
 r=[[(i,j)for j in range(14)if j!=i]for i in range(14)]
 ltab=[tuple(i for i in range(5)if (1<<i)&s)for s in range(32)]
 sums=[[sum(C[i][j]for i in ids)for j in range(5)]for ids in ltab]
 columns=[];H=(1<<0)|(1<<5);L=sum(1<<j for j in (1,2,6,7))
 for i,tag in enumerate(D):
  base=3+(tag&H).bit_count()-(tag&L).bit_count();own=(127 if i<7 else 127<<7);ok=[]
  q=tuple(2-((tag>>j)&1)-(tag&A[j]).bit_count()for j in range(10))
  for s in range(1<<14):
   if (s>>i)&1 or (s&~own).bit_count()-(s&own).bit_count()!=base:continue
   rr=list(q)
   for j,d in enumerate(D):
    if s>>j&1:
     v=d&(-d);rr[v.bit_length()-1]-=1;rr[(d-v).bit_length()-1]-=1
   if min(rr)<0:continue
   if all(sum(rr[k]for k in pop)<=sum(min(a,b)for a,b in zip(row,rr[5:]))for pop,row in zip(ltab,sums)):ok.append(s)
  columns.append(ok)
 return D,columns

def popbits(m):
 while m:
  s=m&-m;yield s.bit_length()-1;m-=s

def mates():
 D,opts=domains();n=len(D);pairs={}
 for i in range(n):
  for j in range(n):
   if i==j:continue
   pairs[i,j]=[]
   for b in opts[i]:
    z=(b>>j)&1;cap=2-z-(D[i]&D[j]).bit_count()
    pairs[i,j].append(sum(1<<k for k,c in enumerate(opts[j]) if ((c>>i)&1)==z and (b&c).bit_count()<=cap))
 start=tuple((1<<len(p))-1 for p in opts);res=[];row=[0]*n
 def visit(mask):
  rem=[j for j,m in enumerate(mask)if m!=-1]
  if not rem:res.append(tuple(row));return
  i=min(rem,key=lambda j:mask[j].bit_count())
  for a in popbits(mask[i]):
   nr=list(mask);nr[i]=-1;row[i]=opts[i][a]
   for j in rem:
    if i!=j:
     nr[j]&=pairs[i,j][a]
     if nr[j]==0:break
   else:visit(nr)
 visit(start);return D,res

ais=tuple(combinations(range(7),2))
def components(R):
 a=tuple(u&127 for u in R[:7]);b=tuple(u>>7 for u in R[7:])
 return (a,tuple(((R[i]&R[j])>>7).bit_count()for i,j in ais)),(b,tuple((R[7+i]&R[7+j]&127).bit_count()for i,j in ais))

def trans(r):
 p=(1,0,2,4,3,6,5);q=tuple(range(7))+tuple(i+7 for i in p)
 return tuple(sum(1<<q[j]for j in popbits(r[q[i]]))for i in range(14))

def audit(verbose=True):
 D,R=mates();assert len(R)==len(set(R))==3722
 # Pair states remember only their two shores' internal graph and 21 wedge counts.
 sts=sorted(set(a for r in R for a in components(r)) | set(a for r in R for a in components(trans(r))))
 lookup={x:i for i,x in enumerate(sts)};comp=[0]*len(sts)
 for i,(a,counts)in enumerate(sts):
  budget=[2-((a[g]>>h)&1)-(D[g]&D[h]).bit_count()-(a[g]&a[h]).bit_count()-c for (g,h),c in zip(ais,counts)]
  for j,(bb,v) in enumerate(sts):
   if a==bb and all(x<=y for x,y in zip(v,budget)):comp[i]|=1<<j
 bds=[set()for _ in(0,1)]
 for r in R:
  for t,row in enumerate((r,trans(r))):bds[t].add(tuple(lookup[s]for s in components(row)))
 # Label stars a,b,c with their two crossing-arm pairs aligned on ab,ac.
 # The two possible relative matchings on bc are both retained.
 by=[defaultdict(int)for _ in(0,1)]
 for t in(0,1):
  for s,k in bds[t]:by[t][s]|=1<<k
 ans=[0,0];shared=0
 for a,b in bds[0]:
  if comp[a] and comp[b]:
   for c in popbits(comp[a]):
    for d in popbits(by[0][c]):
     if not comp[d]:continue
     shared+=1
     for t in (0,1):
      if any(by[t][g]&comp[d]for g in popbits(comp[b])):ans[t]+=1
 print('pairs',len(R),'distinct shore states',len(sts),'pair state counts',*[len(p)for p in bds],'compatible initial joins',shared,'third completions',ans,flush=True)
 assert ans==[0,0]
 return R
if __name__=='__main__':audit()
