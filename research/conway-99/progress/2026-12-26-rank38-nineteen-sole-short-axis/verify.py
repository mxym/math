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
        H[r,min(W,W1),max(W,W1),W19]+=1
 return H,mother,twos
def main():
 assert L(18)==44 and L(19)==36
 H,m,t=enum()
 assert set(H)=={(10,42,42,47),(10,38,41,48),(10,44,44,49),(10,40,43,50),
                  (12,36,38,42),(12,38,38,42),(14,36,36,42),(14,38,38,42)}
 assert {(i,j)for r,i,j in t if r==8}=={(38,45)}
 caps={18:1,17:4,16:8,15:12}
 for groups in range(19):
  for pairs in range(1+min(groups,caps.get(groups,groups))):
   x=int((groups,pairs)==(18,1))
   assert 3*pairs+x>=4*(groups+pairs)-72
 assert 72*4158==299376
 assert [(B,4*B-299376)for B in (76801,91122)]==[(76801,7828),(91122,65112)]
 print("18-frame mothers", sorted(m.items()))
 print("rank-38 sole short radii/corner pairs/native 19-weight",sorted(H))
 print("PASS: radius 10/12/native 14 only; W44/44 prohibited by unique physical sum. 3N+E10+E12+E14(native)>=4B-299376.")
if __name__=='__main__':main()
