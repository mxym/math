from itertools import combinations,combinations_with_replacement,product
from collections import Counter
def b(n):return n.bit_count()
def legal(m):
 if any(b(x&y)>2 for x,y in combinations(m,2)):return False
 return all(sum(q&k==q for k in m)<=2 for q in range(64)if b(q)==2)
def roots(U,m):
 # Exact five-by-five bipartite kernel eligibility for this one square.
 cols=[q&U for q in m];G=[sum((q>>j&1)<<k for k,q in enumerate(cols))for j in range(6)if U>>j&1]
 deg=[b(v)for v in G];dg=[b(v)for v in cols]
 if any(v<2 or v>4 for v in deg+dg)or max(deg.count(4),dg.count(4))>1:return []
 if not(13<=sum(deg)<=16):return []
 for bnk in (cols,G):
  db=[v for v in bnk if b(v)==4];zz=[v for v in bnk if b(v)==2]
  if any(v&w for v,w in combinations(zz,2))or db and any(v&~db[0]for v in zz):return []
 out=[]
 for p in range(64):
  if p&~U or b(p)!=2:continue
  qs=[k for k,q in enumerate(cols)if q&p==p]
  if len(qs)!=2:continue
  r=sum(1<<k for k in qs)
  if sum(b(q&p)==0 for k,q in enumerate(cols)if k not in qs)>1:continue
  if sum(not((1<<j)&(p|~U))and not(any(cols[k]>>j&1 for k in qs))for j in range(6))>1:continue
  if all(q&p for k,q in enumerate(cols)if k not in qs) and all((1<<j)&(p|~U)or any(cols[k]>>j&1 for k in qs)for j in range(6)):continue
  out.append(p)
 return out
def full():
 hi=[m for m in range(1,64)if b(m)==3];qu=[m for m in range(1,64)if b(m)==4];MX=0;ex=None;num=Counter()
 for F in ([],*([m]for m in qu)):
  ns=range(5,8)if not F else [4]
  for k in ns:
   for X in combinations(hi,k):
    masks=F+list(X)
    if not legal(masks):continue
    avail=set()
    for u in range(6):
     U=63^(1<<u)
     if any(b(m&U)>3 for m in masks):continue
     M=[m for m in masks if b(m&U)==3]
     if len(M)==5:avail.update(roots(U,M))
    num[len(avail)]+=1
    if len(avail)>MX:MX=len(avail);ex=(masks,avail)
 assert MX==6 and num=={0:33222,5:1512,6:5760}
 print('six positives',MX,ex,sorted(num.items()),flush=True)
 cat=[m for m in range(32)if 2<=b(m)<=4];MX=0;ex=None;num=Counter()
 for ms in combinations(cat,5):
  if not legal(ms):continue
  rs=roots(31,ms);num[len(rs)]+=1
  if len(rs)>MX:MX=len(rs);ex=(ms,rs)
 assert MX==8 and num=={0:15652,2:240,3:120,4:120,5:192,6:120,8:15}
 print('five positives',MX,ex,sorted(num.items()),flush=True)
if __name__=='__main__':full()
