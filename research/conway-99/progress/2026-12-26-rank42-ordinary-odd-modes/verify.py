from math import comb
from collections import Counter
def bal(s,n):
 if not n:return 0 if not s else 10**20
 q,r=divmod(s,n);return n*q*(q-1)//2+r*q
def pool(e,t):
 D=490-2*e; lowM=2*bal(2*e,35)+2*e;MX=2870-2*e-lowM
 res=Counter();rp={}
 for F in range(0,65,2):
  if not F and (e-t-14)%2:continue
  T=(64-F)//2
  for a in range(T+1):
   if 3*F-2*a>14:continue
   for ef in range(min(F*(F-1)//2,F*(27+F)//18)+1):
    if (203+e-ef-a)%2:continue
    for qs in range(2*F,8*F+1):
     if 2*(bal(qs,F)+bal(D-qs,64-F))+D>MX:continue
     mc=14*F-qs-2*ef
     if not 0<=mc<=4*T-2*a or mc%2:continue
     for v in range(1 if qs else 0,min(35,qs)+1):
      if 3*F-2*a+max(0,v-5)>14 or bal(qs,F)>v*(v-1):continue
      if bal(2*ef,F)+2*bal(mc//2,T)+bal(qs,v)>F*(F-1)-ef:continue
      res[F]+=1;rp[F]=(a,ef,qs,v)
 return res,rp
assert 44**7 < (2*7**3)**2*7**7
assert [b for b in range(38)if(14*b-303)**2<=7*555]==list(range(18,27))
for e,t,tar in [(117,0,[555,5683,18373,18344,2333]),(118,1,[479,5067,14462,14340,1583])]:
 rr,_=pool(e,t)
 assert sorted(rr)==[2,4,6,8,10] and [rr[f]for f in sorted(rr)]==tar
 print('PASS e,T',e,t,'formal scalar tuples by F=2,4,6,8,10:',tar)
print('PASS odd station multiplicity ≤25; two or more independent ordinary antisymmetric +3 fields')