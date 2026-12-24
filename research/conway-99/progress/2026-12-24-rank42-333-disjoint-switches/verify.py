from itertools import product, combinations as pairs
from collections import Counter
from functools import cache
C=tuple(a for a in product(range(7),repeat=2)if sum(x*x for x in a)%7==5)
J={3,4,5,6,9,10,11,12,13,16,17,18,19,20}
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def parts(n,k):
 if k==1:yield (n,);return
 for m in range(1,n-k+2):
  for p in parts(n-m,k-1):yield (m,*p)
@cache
def sigs(h,m):
 v=next(a for a in product(range(7),repeat=2)if (6*dot(a,a)-18*h)%7==0)
 K=[a for a in C if (6*dot(v,a)+9*h)%7==0]
 cross={(a,b):[x for x in J if x+h in J and (x+h-4-3*dot(a,b))%7==0]for a in K for b in K}
 assert all(len(t)<=1 for t in cross.values())
 out=set()
 for k in range(1,min(m,len(K))+1):
  for U in pairs(K,k):
   if any(not cross[a,b] for a,b in pairs(U,2)):continue
   for ns in parts(m,k):
    if any(n>=2 and not cross[a,a]for a,n in zip(U,ns)):continue
    c=Counter()
    for a,n in zip(U,ns):
     if n>=2:c[cross[a,a][0]]+=n*(n-1)//2
    for i,j in pairs(range(k),2):c[cross[U[i],U[j]][0]]+=ns[i]*ns[j]
    out.add(tuple(c[x]for x in range(3,8)))
 return out
def hist(h,e,s):
 def go(k,n,u,v,hi):
  if k==2:
   b2=v;b1=u-2*v;b0=n-b1-b2
   if min(b0,b1,b2)>=0:yield(b0,b1,b2)
   return
  for c in range(1+min(n,u//k,v//(k*(k-1)//2))):
   yield from go(k-1,n-c,u-k*c,v-k*(k-1)//2*c,hi)
 yield from go(7,99-2*h,10*h-4*e,h*h-7*h-9*e-s,())
def price(n,p,m):
 if p<0 or p>n*m:return 10**9
 if not n:return 0
 a,b=divmod(p,n)
 return n*a*a+b*(2*a+1)
def run(h):
 N0=33-h
 res=[]
 for e in range(h+1):
  den=4*h*h-18*h-72*e
  if den<=0:continue
  pools=sorted({z for s in range(2*e+1)for z in hist(h,e,s)})
  okall=[];low=[]
  for m in range(1,16):
   def minc(b):
    best=10**9
    for i in range(min(b[0]*m,((2*N0-2*h+2*e)*m)//2)+1):
     p2=i+(2*h-2*e-N0)*m;p1=m*N0-i-p2
     best=min(best,price(b[0],i,m)+price(b[1],p1,m)+price(b[2],p2,m))
    return best
   bmin=min([minc(b)for b in pools] or [10**9])
   ok=[]
   for ss in sigs(h,m):
    E=N0*m+2*sum(x*n for x,n in zip(range(3,8),ss))
    if E>=bmin and (2*E + (h-22)*m*m)*den>=14*h*h*m*m:ok.append(ss)
   if not ok:break
   okall+=ok;low.append(len(ok))
  assert not ok, 'first impossible subfamily must be tested'
  if okall:res.append((e,len(low),max(x[0]for x in okall),max(x[3]for x in okall)))
 print(h,res,flush=True);return res
if __name__=='__main__':
 expected={
 13:[(0,10,4,45),(1,6,2,15),(2,2,1,1),(3,2,0,1)],
 14:[(0,12,4,36),(1,8,4,16),(2,5,1,6),(3,2,0,1),(4,1,0,0),(5,1,0,0)],
 15:[(0,7,4,0),(1,4,4,0),(2,4,2,0),(3,3,1,0),(4,1,0,0),(5,1,0,0),(6,1,0,0)],
 16:[(0,4,6,0),(1,4,6,0),(2,3,3,0),(3,3,3,0),(4,3,3,0),(5,1,0,0),(6,1,0,0),(7,1,0,0)],
 17:[(1,2,1,0),(2,2,1,0),(3,2,1,0),(4,2,1,0),(5,2,1,0),(6,2,1,0),(7,1,0,0),(8,1,0,0),(9,1,0,0)]}
 for h in range(13,18):assert run(h)==expected[h]
 types=set()
 for h in range(13,18):
  for ss in sigs(h,2):
   k=3+ss.index(1);g=33-h-k;types.add((*sorted((h,g)),k))
 assert types=={(13,14,6),(13,17,3),(14,14,5),(14,15,4),(14,16,3),(15,15,3)}
 print("six rectangle types",sorted(types),"PASS")
