from collections import Counter
import itertools
def shparts(m):
 def r(seq):
  if not seq:yield ();return
  a,*rs=seq
  for k in (0,1,2):
   for b in itertools.combinations(rs,k):
    for t in r([i for i in rs if i not in b]):yield ((a,)+b,)+t
 return list(r(list(range(m))))
def r7(A):
 B=[list(v)for v in A];nr=0
 for j in range(len(B[0])):
  k=next((i for i in range(nr,len(B))if B[i][j]%7),None)
  if k==None:continue
  B[k],B[nr]=B[nr],B[k];inv=pow(int(B[nr][j])%7,-1,7)
  for i in range(nr+1,len(B)):
   c=B[i][j]*inv%7
   if c:
    for p in range(j,len(B[i])):B[i][p]=(B[i][p]-c*B[nr][p])%7
  nr+=1
  if nr==len(B):break
 return nr
def shrun(m):
 pp=shparts(m);pr={}
 def dat(g):
  key=tuple(sorted(map(len,g),reverse=True))
  d=sum(len(c)for c in g if len(c)>=2);b=sum(len(c)>=2 for c in g); mask=sum(1<<(i*m+j) for c in g for i,j in itertools.combinations(c,2))
  return key,d,b,mask
 tab=[dat(v)for v in pp]
 for item in tab:pr.setdefault(item[0],item)
 cnt=Counter();ex={}; hist=Counter()
 for kp,i1 in pr.items():
  _,dp,bp,ep=i1
  for kq,dq,bq,eq in tab:
   if kq<kp:continue
   cnt['test']+=1;E=ep|eq
   en=10*m-2*(dp+dq)+4*(bp+bq)-(ep^eq).bit_count()
   if en>70:continue
   cnt['budget']+=1
   mat=[[10 if i==j else 2*((E>>(min(i,j)*m+max(i,j)))&1)for j in range(m)]for i in range(m)]
   G=[[mat[i][j]+10-mat[0][i]-mat[0][j] for j in range(1,m)]for i in range(1,m)]
   r=r7(G);hist[r]+=1
   if r>6:continue
   cnt['rank']+=1
   if any(mat[i][j]==2 and sum(mat[i][k]==2 and mat[j][k]==2 for k in range(m))>=2 for i in range(m) for j in range(i)):continue
   cnt['finish']+=1
 return cnt,hist,ex
if __name__=='__main__':
 cnt,hist,ex=shrun(9)
 assert tuple(cnt[x] for x in ('test','budget','rank','finish'))==(101356,3531,54,0)
 assert dict(hist)=={8:3177,7:300,6:54}
 print('PASS',cnt,hist)
