from psd import possible
from itertools import combinations,product
from collections import Counter
from functools import lru_cache
def hi(t,a,nmin=8,threshold=-1):
 R=range(t);ed=list(combinations(R,2));pms=[sum(1<<j for j in R if (min(i,j),max(i,j))in ed[:a])for i in R]
 S=range(1<<t);pc=int.bit_count
 hi=[m for m in S if pc(m)>=2][::-1];pr=[(1<<i)|(1<<j)for i,j in ed]
 cap=tuple(2-int(pms[i]>>j&1)-pc(pms[i]&pms[j])for i,j in ed)
 V=[Counter(),Counter(),Counter()] # M,I,B
 best=-1;cnt=Counter();rows=[];bestat={}
 def gen(z,cap):
  nonlocal best,rows
  if z==len(hi):
   if any(cap):return
   M,I,B=V; hm=sum(M.values());hh=sum(I.values());hd=[sum(j for c,j in M.items()if c>>i&1)for i in R];id=[sum(j for c,j in I.items()if c>>i&1)for i in R];bd=[sum(j for c,j in B.items()if c>>i&1)for i in R]
   csup=[sum(j*(pc(c)//2)for c,j in B.items()if c>>i&1)for i in R]
   ei=[min(I.get((1<<i)|(1<<j),0)for j in R if i!=j) if t==3 else 0 for i in R] # cap of adjacent I pairs wholly inside N(p)
   # An I--I pair wholly inside N(p) must have exactly two different two-positive labels containing p.
   for singles in product(*(range((-pc(pms[i])-hd[i])%2,15,2)for i in R)):
    k=[pc(pms[i])+hd[i]+singles[i]for i in R]
    if any(v%2 for v in k):continue
    ir=[6+pc(pms[i])-k[i]//2 for i in R];br=[14-k[i]-ir[i] for i in R]
    if any(ir[i]<id[i]or br[i]<bd[i]for i in R):continue
    yl=hh+sum(ir[i]-id[i]for i in R)
    mg=hm+sum(singles)
    # n is even, n>=8; abs mass fixes blind I and M0.
    for n in range(max(nmin,(t+mg+1)//2*2),46+2*t,2):
     b=22+t-n//2-yl
     if b<=threshold:break
     if n==8:
      if a or b!=10-t:continue
     
     # every blind I sees 14 B, pairwise codegree 2, via Cauchy
     nb=99-n-(22+t-n//2)
     # exact parity identity n(n-4)-5e(O) = sum of internal gamma + external parity defect.
     # 4 e(I) increases e(O) and each actual match reduces the external defect by 8.
     gamma=lambda k:(k-2)*(k-4)//2
     alpha=sum(hd)+sum(singles)
     e0=2*alpha+2*n-8*t
     cost=sum(gamma(k0)for k0 in k)+sum((4 if pc(c)==2 else 12)*j for c,j in I.items())+sum(4*j for c,j in B.items()if pc(c)==3)
     if n*(n-4)<5*e0+cost:continue
     if b and (14*b)**2>nb*(14*b+2*b*(b-1)):continue
     if any(2*b>4*br[i]+csup[i]-max(0,ir[i]-k[i]-2*ei[i])for i in R):continue
     if not possible(t,n,a,pms,M,I,B,singles,k):continue
     if b>best:best=b;rows=[]
     bestat[n]=max(bestat.get(n,-1),b)
     if b==best:rows.append((n,tuple(singles),k,list(M.items()),list(I.items()),list(B.items())))
   return
  m=hi[z];x=[k for k,p in enumerate(pr)if p&m==p];mx=min(cap[k]for k in x)
  for k in range(mx+1):
   cc=list(cap)
   for j in x:cc[j]-=k
   for u in range(k+1):
    for v in range(k-u+1):
     vals=[u,v,k-u-v]
     for j in range(3):V[j][m]=vals[j]
     gen(z+1,cc)
  for c in V:c.pop(m,None)
 gen(0,cap)
 return best,bestat,rows
if __name__=='__main__':
 for t,bounds in [(2,[10,8]),(3,[10,8,5,2])]:
  for a,b in enumerate(bounds):
   z,d,r=hi(t,a,threshold=b);assert z<0,(t,a,z,r)
   print('verified',t,'positive sites',a,'edges, blind doubles at most',b,flush=True)
