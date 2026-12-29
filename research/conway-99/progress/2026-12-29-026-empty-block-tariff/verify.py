from itertools import product
def labelled(e):
 count=0;best=999;shape=set();end=2**e-1
 for m in range(1<<(e*e)):
  a=[(m>>(e*i))&end for i in range(e)]
  ld=[x.bit_count()for x in a];rd=[sum(x>>i&1 for x in a)for i in range(e)]
  if any(i>2 for i in ld+rd):continue
  if any(ld[i]==rd[j]==2 and a[i]>>j&1 for i in range(e)for j in range(e)):continue
  cost=sum(6//(i+1)for i in ld+rd)
  if cost<=best:
   if cost<best:best=cost;shape.clear();count=0
   count+=1;shape.add((ld.count(2),rd.count(2),ld.count(0)+rd.count(0)))
 return best,shape,count
def counts(e):
 plans=[]
 for a,b,k in product(range(e+1),repeat=3):
  l=e-k-a-2*b;r=e-k-2*a-b
  if min(l,r)>=0:plans.append((8*(a+b)+6*(k+l+r),(a,b,l+r)))
 h=min(z[0]for z in plans);return h,{z[1]for z in plans if z[0]==h}
if __name__=='__main__':
 for e,goal in enumerate((0,6,12,16,22)):
  n,s,k=labelled(e);assert(n,s)==counts(e) and n==goal
  if e>=3:assert s=={(1,1,0)}
  print(e,n,s,k)
