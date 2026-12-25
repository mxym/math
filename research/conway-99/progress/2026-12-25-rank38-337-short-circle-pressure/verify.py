from itertools import combinations
from math import comb
assert __debug__
def Tu(n,k):
 q,r=divmod(n,k);return k*q*(q-1)//2+r*q
def fd(n,k,l=0):
 if k==1:
  if n>=l:yield(n,)
  return
 for j in range(l,n//k+1):
  for q in fd(n-j,k-1,j):yield(j,)+q
def L(m):
 return 14*comb(m,2)-min(Tu(t,4)+Tu(16*m-t,20)+Tu(8*m-t,20)+Tu(9*m+t,51)for t in range(4*m+1))
def anchor(m,k):
 n=m-k;best=10**9
 for ds in range(n+1):
  for d in fd(ds,k):
   bb=sum(q*(q-1)for q in d)
   for p in (range(n-ds+1)if k==4 else[0]):
    for c in (range(n-ds-p+1)if k<=5 else[0]):
     h=n-ds-p-c
     anchor=p+2*ds+2*c+(4 if k==6 else 3)*h
     hcd=(min(4+sum(d[:4]),5+5*d[0])-4)*h if k==6 else 3*d[0]*h
     others=max(Tu(n,k),bb+Tu(n-ds,k)+p*d[0]+c*(d[0]+d[1])+hcd,
        Tu(n-p,k)+(comb(p,2)-p//2)+p*d[0]+(p*c if k==4 else 0))
     if anchor+others>=best:continue
     ns=[ds,p,c,h];ew=[bb,(comb(p,2)-p//2),((comb(c,2)-c//2) if k==5 else Tu(c,k)),Tu(h,k),p*d[0],c*sum(d[:2]),hcd,p*c,0,0]
     ss=[(i,i)for i in range(4)]+list(combinations(range(4),2))
     graph=sum(ew)
     for mask in range(1,16):
      if mask&(mask-1)==0:continue
      ids=[i for i in range(4)if mask>>i&1];ind=sum(u for u,(i,j)in zip(ew,ss)if i in ids and j in ids);graph=max(graph,Tu(sum(ns[i]for i in ids),k)+sum(ew)-ind)
     best=min(best,anchor+max(others,graph))
 return best
def verify_geometry():
 from itertools import product
 def sq(u):return sum(t*t for t in u)%7
 def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
 f3=[u for u in product(range(7),repeat=2) if sq(u)==3];f2=[u for u in product(range(7),repeat=2) if sq(u)==2];assert len(f3)==len(f2)==8
 def cl(x):return min(x,tuple(-z%7 for z in x))
 pr={cl(x)for x in f3};assert len(pr)==4
 for x in pr:assert sum(dot(x,y)==0 for y in pr)==1
 for x,y,delta in product(f3,f3,(0,1)):
  t=4*(delta+dot(x,y))%7
  if delta and t==0:continue # both types would complete k=5
  assert t>=(2 if cl(x)==cl(y)else 0 if dot(x,y)==0 else 1)
 assert all(4*(delta+dot(x,z))%7>=1 for x,z,delta in product(f3,f2,(0,1)))
 for u,v,ss in product([3,4],[3,4],range(3)):
  w=4*(ss+u*v)%7
  if ss<2:assert w>=1
  else:assert w==(2 if u==v else 0)
 for k in (4,5,6):
  for a in product(range(7),repeat=6):
   if sq(a)!=4:continue
   s=sum(a[:k]);du=(a[:k].count(2)==1 and sum(a[:k])==2 and not any(a[k:]))
   if s==0:continue # ruled out by maximality
   if s==1:assert k==4 and sq(a[4:])==3
   if s==2:
    if not du:assert k in (4,5)and a[:k].count(1)==2 and sq(a[k:])==2
   if k==6 and not du:assert s>=4 and(s!=4 or a.count(1)==4)
def main():
 verify_geometry(); ans=[]
 for m in range(18,33):
  ws=[Tu(m,3)]+[anchor(m,k)for k in (4,5,6)]
  q=max(0,(min(ws)-L(m)+6)//7);ans.append(q)
  assert q>=m-18 and 2*q>=3*m-55 and q>=2*m-38
  print(m,L(m),*ws,q)
 assert ans==[0,1,3,4,6,8,10,12,14,17,20,22,24,27,31]
 # m>=32: E of the weighted Q in a uniform 32-subset is 32*31 Q/(m*(m-1)).
 # m(m-1)/32 >= 2m-38, the largest of the 3 affine pieces at these m.
 assert 65**2-4*32*38<0
 for B in (75649,89493,96443,97054):
  n=4158;q=max(0,B-18*n,(3*B-55*n+1)//2,2*B-38*n)
  print('B',B,'forces Q',q,'and', (q+1)//2,'distinct real short pairs')
 print('PASS: all anchor strata, exact finite prices, uniform subset continuation')
if __name__=='__main__':main()
