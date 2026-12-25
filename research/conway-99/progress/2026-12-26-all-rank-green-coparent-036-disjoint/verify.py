from boards import *
from collections import Counter
from caps import cap

def solve(tags):
 F,S,V,D,g,a,w,rows,rown=listrows(tags)
 if min(rown)==0:return 1,0,0
 dom=[[]for _ in range(44)]
 for i,m in rows:dom[i].append(m)
 live=[(1<<len(d))-1 for d in dom];adj={};count=0;incomplete=0
 for i,j in combinations(range(44),2):
  X=[0]*len(dom[i]);Y=[0]*len(dom[j])
  for p,m in enumerate(dom[i]):
   t=m>>j&1
   for q,n in enumerate(dom[j]):
    if n>>i&1==t and cnt(m&n)+t<=2:X[p]|=1<<q;Y[q]|=1<<p
  adj[i,j]=X;adj[j,i]=Y
 br=Counter();failed=Counter()
 def rec(L,dep):
  nonlocal count,incomplete
  count+=1

  while True:
   old=list(L)
   for i in range(44):
    d=L[i]
    for j in range(44):
     if i==j:continue
     k=adj[i,j];x=d
     while x:
      b=x&-x;x^=b
      if not(k[b.bit_length()-1]&L[j]):d^=b
     if not d:failed['ac']+=1;return True
    L[i]=d
   if old==L:break
  for sig in [-1,1]:
   need=0
   for i in range(44):
    if w[i]!=sig:continue
    W=mask(j for j in range(44) if w[j]==sig and j>i)
    need+=min(cnt(dom[i][j]&W) for j in range(len(dom[i]))if L[i]>>j&1)
   if need>1:failed['w']+=1;return True
  nn=min((cnt(d),i)for i,d in enumerate(L)if cnt(d)>1)if any(cnt(d)>1 for d in L)else None
  if not nn:
   M=[dom[i][dr.bit_length()-1]for i,dr in enumerate(L)];t=cap(M,F,S,V,D,g,a,w)
   if t:failed['leaf']+=1;return False
   failed['cap']+=1;return True
  d,i=nn;br[dep]+=1;K=L[i]
  while K:
   b=K&-K;K^=b;L2=L.copy();L2[i]=b
   if not rec(L2,dep+1):return False
  return True
 result=rec(live,0)
 return result,count,br,failed,sum(rown)
if __name__=='__main__':
 assert len(BT)==10 and len(FT)==3
 N=B=C=R=0;last=[]
 for i,b in enumerate(BT):
  for j,k in combinations_with_replacement(range(3),2):
   result,n,br,why,r=solve((b,FT[j],FT[k]))
   assert result and not why['leaf']
   N+=1;B+=n;C+=why['cap'];R+=r
   if n>1:last.append((i,j,k,n,dict(why)))
 assert N==60 and B==221 and C==12
 print('PASS complete physical green/common-parent 036 disjoint at all ranks: boards',N,'integer row candidates',R,'branch nodes',B,'complete 44-site tables rejected by both caps',C,'nontrivial boards',last)
