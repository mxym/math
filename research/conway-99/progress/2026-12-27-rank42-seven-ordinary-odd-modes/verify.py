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
      res[F]+=1;rp.setdefault(F,[]).append((a,ef,qs,v))
 return res,rp
assert [b for b in range(38) if (14*b-303)**2<=7*555] == list(range(18,27))
for e,t,expected in [(117,0,[13,922,1566]),(118,1,[21,1025,1622])]:
 D=490-2*e; E=203+e; edge_left=E-3*(e-t-14)
 p=pool(e,t)[1];caps=Counter();cnt=Counter()
 for F,records in p.items():
  n=(64+F)//2; T=64-n
  for a,c,q,v in records:
   fixed_contacts=(14*F-q-2*c)//2
   h=max(0,a-fixed_contacts)
   if h>edge_left:continue
   tr2plus=2*E-12*T-a+(D-q)//2-h
   for b in range(18,27):
    z=n+b-38;r=n-z-1
    assert z>=0 and r>0 and 32*(a-3*z)<(r+1)*E
    if 32*a<32*(3*z-4*r)+E:continue
    if 1024*r*(tr2plus-9*z)<r*E**2+(32*(a-3*z)-E)**2:continue
    caps[F]=max(caps[F],b);cnt[b,F]+=1
 assert sorted(caps.items())==[(2,22),(4,22),(6,22),(8,21),(10,20)]
 assert [cnt[22,F] for F in (2,4,6)]==expected
 print('PASS',e,t,'outer boundary edges',edge_left,'b caps',sorted(caps.items()),'b=22 formal tuples',expected)
 assert min((64-f)//2-b for f,b in caps.items())==7
print('PASS: seven or more genuine independent antisymmetric whole-graph +3 fields')
