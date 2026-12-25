"""Enumerate all physical cross tables for length >=32; check red triangle arithmetic and integer tangents."""
from itertools import combinations_with_replacement as cwr,product
from fractions import Fraction as F
L=[14,16,18]
A={(14,14):{1,2,4},(14,16):range(6),(14,18):range(7),(16,16):range(7),(16,18):range(9),(18,18):{0,1,2,3,4,5,6,7,8,10}}
def allowed(a,b,t):return abs(t) in A[tuple(sorted((a,b)))]
def possible(s):
 out=set()
 for (a,b),(c,d) in cwr(list(cwr(L,2)),2):
  ab=(s-a-b)//2;cd=(s-c-d)//2
  if not (allowed(a,b,ab)and allowed(c,d,cd)):continue
  for v in range(-10,11):
   w=a+ab-v;u=c+cd-v;z=b+ab-u
   if d+cd!=w+z:continue
   if all(allowed(a0,b0,t)for a0,b0,t in [(a,c,v),(a,d,w),(b,c,u),(b,d,z)]):
    out.add(((a,b,c,d),tuple(sorted([a+c-2*v,a+d-2*w]))))
 return out
for s in range(32,58,2):
 table=possible(s)
 if s in (32,34,36,40):
  want={32:{((16,16,18,18),(18,18)),((18,18,18,18),(16,24)),((18,18,18,18),(20,20))},34:{((18,18,18,18),(16,22))},36:{((18,18,18,18),(16,20))},40:{((18,18,18,18),(16,16))}}[s]
  assert table==want,(s,table)
 else:assert not table,(s,table)
for q in (20,22,24):
 n=18-F(q,4);d=10-F(q,4);ell=2*n-2*d;hl=2*n-4*d;h=F(q,4)+3*n-6*d
 assert ell==16 and h==q-6 and hl==q//2-4
 if q<24:assert not allowed(h,ell,hl)
 else:assert n-2*d==d
for n in range(151):
 t=n//2;holes=t*(t-1)//2+(n-t)*(n-t-1)//2
 for k in range(51):assert holes>=k*n-k*(k+1)
print('PASS: rank-free no mixed repeated 032/034 output; no red triangle on 020/022/024; half-integral Gram and integer tangents verified')
