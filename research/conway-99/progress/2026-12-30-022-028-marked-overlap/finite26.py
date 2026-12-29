from itertools import product,combinations,permutations
from collections import Counter
def dot(x,y):return (sum(a*b for a,b in zip(x,y))+2*x[4]*y[4])%7
from time import monotonic
def piv(v):
 a=[list(t) for t in v];p=0
 for i in range(5):
  k=next((k for k in range(p,len(a))if a[k][i]%7),None)
  if k is None:continue
  a[p],a[k]=a[k],a[p]; a[p]=[t*pow(a[p][i]%7,-1,7)%7 for t in a[p]]
  for k in range(len(a)):
   if k!=p:a[k]=[(b-a[k][i]*c)%7 for b,c in zip(a[k],a[p])]
  p+=1
 return p
P=(1,0,0,0,0);V=[(t,*x)for t in (4,5)for x in product(range(7),repeat=4)if dot((t,*x),(t,*x))==1]
orig=[P]+V
N=len(orig); adj=[];isv=[]
for i,x in enumerate(orig):
 a=b=0
 for j in range(N):
  d=dot(x,orig[j])
  if d in (2,3,4,5):
   a|=1<<j
   if d in (2,5):b|=1<<j
 adj.append(a);isv.append(b)
def findanchors(t,k):
 # Ordered line labels, anchored signs fixed positive against P. Full Witt for independent tuples.
 # Even dependent tuples in a degenerate span are distinguished by all linear equations (evaluate by RREF on the transposed columns).
 def key(y):
  gram=tuple(dot(orig[i],orig[j])for i,j in combinations(y,2))
  a=[[orig[i][j]for i in y]for j in range(5)];p=0
  for i in range(len(y)):
   k=next((k for k in range(p,5)if a[k][i]%7),None)
   if k is None:continue
   a[p],a[k]=a[k],a[p];a[p]=[t*pow(a[p][i]%7,-1,7)%7 for t in a[p]]
   for k in range(5):
    if k!=p:a[k]=[(b-a[k][i]*c)%7 for b,c in zip(a[k],a[p])]
   p+=1
  return gram,tuple(tuple(r)for r in a[:p])
 W={(0,)}
 for s in range(1,k):
  z={}
  for y in W:
   A=adj[y[0]]
   for i in y:A&=(isv[i]if t==5 else adj[i]^isv[i])
   while A:
    b=A&-A;A-=b;i=b.bit_length()-1
    yy=(*y,i);z.setdefault(key(yy),yy)
  W=set(z.values())
 return W
def count(anchors,limit,maxn,tag):
 result=Counter()
 for y in anchors:
  A=adj[0];cost0=0
  mask=sum(1<<i for i in y)
  for i in y:A&=adj[i]
  cost0=sum((isv[i]&mask).bit_count()for i in y)//2
  def rec(pts,org,m,c):
   result[m,c]+=1
   if m==maxn:return
   while pts:
    bit=pts&-pts;pts^=bit;i=bit.bit_length()-1
    k=c+(isv[i]&org).bit_count()
    if k<=limit:rec(pts&adj[i],org|bit,m+1,k)
  rec(A,mask,len(y),cost0)
 print(tag,'count',len(anchors),'hist',{m:sorted(t for mm,t in result if mm==m)for m in range(len(next(iter(anchors))),maxn+1)},flush=True)
 return result
if __name__=='__main__':
 W=findanchors(4,4)
 count(W,9,9,'Y4 max9')
 W=findanchors(4,6)
 print('Y6',len(W),'positive types',[(tuple(dot(orig[i],orig[j])for i,j in combinations(w,2)),piv([orig[i]for i in w]))for w in W],flush=True)
if __name__=='__main__':
 a=count(findanchors(4,4),6,9,'independent low-V threshold')
 assert len(findanchors(4,4))==8
 assert min(k for (n,k) in a if n==7)==2 and min(k for (n,k) in a if n==8)==4 and not any(n==9 for n,k in a)
 assert len(W)==1
 w=next(iter(W));assert piv([orig[i]for i in w])==5 and all(dot(orig[i],orig[j])==4 for i,j in combinations(w,2))
