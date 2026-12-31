"""Five-by-five cores with at least one six-positive charge-five field."""
from itertools import combinations,product
from collections import Counter,defaultdict
b=int.bit_count
def adj(rows):
 k=[r<<5 for r in rows]+[sum(1<<i for i,r in enumerate(rows)if r>>j&1)for j in range(5)]
 return k
Kc=adj([31^(1<<i)^(1<<((i+1)%5))for i in range(5)])
Kn=adj([15,9,19,22,28]) # four columns 0..3 path in order, 4 is exceptional; triple rows include column 4.
def hist(K,spec):
 h=[1]*5+[2-b(K[j]) for j in range(5,10)];g=[2-b(K[j]) for j in range(5)]+[1]*5
 for A,ss in ((h,0),(g,1)):
  a=sum(x*(x+1)//2 for x in A)+sum(z[1+ss]*(z[1+ss]+1)//2 for z in spec)
  if a!=6:return
 pp=Counter((m,h,g)for m,h,g in spec)
 for i in range(10):
  for j in range(i):
   den=2-((K[i]>>j)&1)-b(K[i]&K[j])-sum(1 for m,x,y in spec if m>>j&1 and m>>i&1)
   if den<0:return
   m=(1<<i)|(1<<j);pp[m,-1,-1]+=den
 # First add exact remaining negative-H single neighbors; then total degree determine other sign. No exception is re-used as such a singleton.
 for i in range(10):
  hits=[(x,y,n)for (m,x,y),n in pp.items()if m>>i&1]
  rem=14-b(K[i])-sum(n for x,y,n in hits)
  nh=10+4*h[i]+sum(h[j]for j in range(10)if K[i]>>j&1)+sum(x*n for x,y,n in hits)
  if nh<0 or rem<nh:return
  pp[1<<i,-1,0]+=nh;pp[1<<i,0,-1]+=rem-nh
 pp[0,0,0]+=89-sum(pp.values())
 if min(pp.values())<0:return
 pp=Counter({z:n for z,n in pp.items()if n});T=[2]*5+[-2]*5;V=[3-b(k)if i<5 else b(k)-3 for i,k in enumerate(K)]
 vt=lambda m,x:-2*b(m&31)-b(m>>5)-3*x
 tt=lambda m,x:-b(m&31)-x
 O=[(m,x,y,n,tt(m,x))for(m,x,y),n in pp.items()if tt(m,x)%2]
 if sum(n for m,x,y,n,t in O)!=12 or any(abs(t)!=1 for m,x,y,n,t in O):return
 if sum(n*t for m,x,y,n,t in O)!=0:return
 if sum(n*vt(m,x)**2 for(m,x,y),n in pp.items())+sum(v*v for v in V)!=14*(sum(map(b,K))//2)-162:return
 if sum(n*tt(m,x)**2 for(m,x,y),n in pp.items())!=12:return
 # H/J positives only see negatives in six-positive coordinate, and no more than a single zero in the five-positive one.
 for i in range(10):
  for sf,arr in ((1,h),(2,g)):
   if arr[i]!=1:continue
   vals=Counter(arr[j]for j in range(10)if K[i]>>j&1)
   for z,n in pp.items():
    if z[0]>>i&1:vals[z[sf]]+=n
   if vals[1] or vals[0]!=vals[-2]:return
 return pp,O
def candidates():
 for k,K in enumerate((Kc,Kn)):
  ex=[((0,1,-1),)]if k else [((0,1,-1),(m,2-b(m),-2))for m in range(1,1024)if 0<=b(m)<=3 and -1<=2-b(m)<=0 and not (2==b(m)and m&31) and b(m&31)<=2]
  for sp in ex:
   r=hist(K,sp)
   if r:yield k,K,sp,*r
if __name__=='__main__':
 c=Counter();class0=defaultdict(list)
 for k,K,sp,p,O in candidates():
  ar=tuple(sorted(Counter({s:sum(n for m,x,y,n,t in O if (b(m&31),b(m>>5),t)==s)for m,x,y,n,t in O for s in [(b(m&31),b(m>>5),t)]}).items()))
  v=sp[-1][0];class0[(k,b(v&31),b(v>>5),ar)].append(v)
 for x,li in class0.items():print(x,len(li),li)
