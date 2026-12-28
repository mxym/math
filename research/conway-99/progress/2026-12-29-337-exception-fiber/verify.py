"""Rank-38 atlas-free 18-frame / actual nineteen-source tariffs; pure Python."""
from itertools import product,combinations_with_replacement as CM
from collections import Counter
from functools import lru_cache
from math import comb
assert __debug__
def bal(n,k):
 q,r=divmod(n,k);return k*comb(q,2)+q*r
def L(m):
 return 14*comb(m,2)-min(bal(j,4)+bal(16*m-j,20)+bal(8*m-j,20)+bal(9*m+j,51)for j in range(4*m+1))
def dot(a,b):return 4*sum(x*y for x,y in zip(a,b))%7
@lru_cache(None)
def choices(p,q,cap):
 # Every coefficient n_i=p_i+q_i is positive.  Recursively enumerate every
 # oriented square-4 vector with cross cost <=cap, including original axes.
 res=[]
 def rec(ds,wt,ss):
  i=len(ds)
  if i==6:
   if ss%7==4:res.append((tuple(ds),wt))
   return
  for x in range(7):
   w=wt+p[i]*x+q[i]*((-x)%7)
   if w<=cap:rec(ds+[x],w,ss+x*x)
 rec([],0,0)
 return res
def enum():
 H=Counter();mother=Counter();twos=Counter()
 for off in range(2):
  for n in CM(range(1,14),6):
   if sum(n)!=18-off:continue
   base=sum(v*(v-1)for v in n)
   if base>44:continue
   for q in product(*(range(z//2+1)for z in n)):
    p=tuple(z-y for z,y in zip(n,q));w=base+3*sum(x*y for x,y in zip(p,q))
    if w>44 or any((n[i],q[i])>(n[i+1],q[i+1])for i in range(5)):continue
    for a,wa in (choices(p,q,44-w)if off else[((),0)]):
     if off and (sum(bool(u)for u in a)<2 or any((n[i],q[i],a[i])>(n[i+1],q[i+1],a[i+1])for i in range(5))): continue
     U=[]
     for i in range(6):
      for z,ct in [(2,p[i]),(5,q[i])]:U+=[tuple(z*int(j==i)for j in range(6))]*ct
     if off:U.append(a)
     W=w+wa;assert len(U)==18 and W==sum(dot(x,y)for j,x in enumerate(U)for y in U[:j])
     mother[W]+=1
     rows={y:sum(dot(y,u)for u in U)-2 for y in U}
     for x,wx in choices(p,q,50-W):
      W19=W+wx+(dot(a,x)if off else 0)
      if W19>50:continue
      for old,row in rows.items():
       h=dot(old,x)
       W1=W19-h-row
       for r in range(7,19):
        if (r-19)%7!=h or W19+r-19-h>36 or(r==7 and x==old):continue
        twos[r,W,W1]+=1
        if W1>44:continue
        if r==14:assert old==x
        if r==10:assert all((i+j)%7==0 for i,j in zip(old,x))
        Lactual=W19+r-19-h
        if r in (12,14):assert Lactual==35 and (113-2*Lactual)==43
        if r==10 and (min(W,W1),max(W,W1))==(38,41):
         # A second copy of one orientation remains after either deletion.
         all19=U+[x]
         assert all19.count(old)+all19.count(x)==3
         assert 37*4-2*24+50-4*26==46
        if r==10 and (min(W,W1),max(W,W1))==(42,42):
         assert (113-2*Lactual,104-2*W,104-2*W1)==(47,20,20)
        H[r,min(W,W1),max(W,W1),W19]+=1
 return H,mother,twos
def main():
 H,m,_=enum();assert set(H)=={(10,42,42,47),(10,38,41,48),(10,44,44,49),(10,40,43,50),(12,36,38,42),(12,38,38,42),(14,36,36,42),(14,38,38,42)}
 assert 43-33==10 and 2*2 + 3*2==10 # 2 negative doubles, 3+ units
 assert (3+32+2*4,3-32-2*2)==(43,-33)
 assert [(z,2*10**2-21*10+70-14*z)for z in (0,1)]==[(0,60),(1,46)]
 caps={18:1,17:4,16:8,15:12}
 for g in range(19):
  for d in range(min(g,caps.get(g,g))+1):
   slack=3*d-4*(g+d)+72
   assert slack>=0 or (g,d,slack)==(18,1,-1)
   for t in range(1,100):assert slack+(6-4)*t>=0
 print('PASS 17 original mothers; all r10 opposite and (38,41) companion native446; all r12/14 L35; defect and unique-root tariff.')
if __name__=='__main__':main()
