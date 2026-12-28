from pathlib import Path
import runpy,itertools
from functools import lru_cache
from collections import Counter
CEN=runpy.run_path(str(Path(__file__).with_name('census.py')));G=CEN['G'];R=G['R'];Z=G['Z'];ids=G['ids'];pop=G['g']['pop']
def setup28(k,l,sw):
 B,ms,ps,rs,cc=CEN['setup'](k,l,sw)
 return B,ms,cc
@lru_cache(None)
def setup32(k,l,t):
 B,ms,base=setup28(k,l,t);B=B+(7,7,8,8);ms=[sum(1<<i for i,s in enumerate(B)if s==j)for j in range(10)]
 c=G['chart'](k,0);h=G['chart'](l,t)
 Y=[[(2 if i==0 else -2 if i==1 else ((Z[u]-(u in(3,4))+(u in(5,6)))//2))-sg[i]for i,u in enumerate(B)]for sg in(c[2]+(0,)*16,h[2][:4]+(0,)*12+h[2][4:]+(0,)*4)]
 arms=[sum(1<<i for i,v in enumerate(y)if v==s)for y in Y for s in(1,-1)]
 cols=[]
 for t,m in base:
  if t not in (2,3,4,5,6,9):continue
  for n in range(16):
   z=m|n<<28;cnt=[(z&v).bit_count()for v in ms]
   if t!=9 and (any(o>v for o,v in zip(cnt,R[t]))or any(cnt[j]!=R[t][j]for j in(7,8))):continue
   if t==9 and not any(0<=u<=2-cnt[2] and 0<=2-cnt[2]+cnt[8]-cnt[7]-u<=2-cnt[2]for u in range(3)):continue
   cols.append((t,z))
 return B,ms,cols,arms
def physical(B,ms,A,cc,arms=None):
 n=len(A);ps=list(itertools.combinations(range(n),2));rs=[(i,j)for i,s in enumerate(B)if s!=9 for j in range(10)]
 rhs=[pop[t]-B.count(t)for t in range(10)]+[2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()for i,j in ps]+[R[B[i]][j]-(A[i]&ms[j]).bit_count()for i,j in rs]
 if min(rhs)<0:return rhs,[],[]
 bad=[sum(1<<j for j in range(n)if i!=j and (A[i]&A[j]).bit_count()==2-(A[i]>>j&1))for i in range(n)]
 sat=[sum(1<<i for i,s in enumerate(B)if s!=9 and (A[i]&ms[t]).bit_count()==R[s][t])for t in range(10)]
 E=[sum((A[i]&m).bit_count()for i in ids(m))//2 for m in arms]if arms else []
 if arms and max(E)>3:return [],[],[]
 pi={v:10+i for i,v in enumerate(ps)};ri={(i,t):10+len(ps)+j for j,(i,t)in enumerate(rs)};ret=[];feat=[]
 for t,z in cc:
  jjs=list(ids(z))
  if z&sat[t]or any(z&bad[i]for i in jjs)or any((a&z).bit_count()>2-(z>>i&1)for i,a in enumerate(A)):continue
  if arms:
   val=(Z[t]-(t in(3,4))+(t in(5,6)))//2
   if val and any((z&arms[j]).bit_count()>3-E[j]for j in((0,2)if val==1 else(1,3))):continue
  feats=[t]+[pi[p]for p in itertools.combinations(jjs,2)]+[ri[i,t]for i in jjs if B[i]!=9];ret.append((t,z));feat.append(feats)
 return rhs,ret,feat
def verify(rhs,ret,feats,entry):
 tag,n,*par=entry
 if tag=='invalid':assert min(rhs)<0;return
 if tag=='edge':assert not rhs;return
 assert len(ret)==n
 if tag=='absent':
  union=set(i for row in feats for i in row);assert not n or any(v>0 and i not in union for i,v in enumerate(rhs));return
 assert tag=='paid'
 gap,pr=par;y=dict(pr);assert len(pr)==len(y) and all(0<=i<len(rhs)for i in y)and all(sum(y.get(i,0)for i in row)>=0 for row in feats)
 assert -sum(rhs[i]*v for i,v in y.items())==gap>0
