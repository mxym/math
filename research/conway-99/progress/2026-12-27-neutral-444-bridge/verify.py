from itertools import combinations,combinations_with_replacement as cr
from math import comb
from fractions import Fraction as F
sizes=(16,18,20,22,24,26)
for k in (3,4):
 for ns in cr(sizes,k):
  cs=[F(a+b,2)+27 if k==3 else F(2*(a+b)+61,3) for a,b in combinations(ns,2)]
  assert sum(cs)-(k-2)*sum(ns)+5*comb(k,2)==(96 if k==3 else 152)
  if k==4 and all(c.denominator==1 for c in cs):assert all(a in (20,26) for a in ns)
  if k==4 and all(a in (20,26) for a in ns):
   for j,nx in enumerate(ns):
    dots=[F(76-nx-n,6) for i,n in enumerate(ns) if i!=j]
    assert nx+sum(dots)==38+F(4*nx-sum(ns),6)
assert 96+116-168==152+116-224==44
assert 44*4//2==88 and (88-55)//3==11 and 6*16//4==24
assert [x+y for x,y in zip([4,2,1,0,-1,-2],[-4,-2,-2,0,0,0])]==[0,0,-1,0,-1,-2]
# Replay both averaging inequalities on all labelled graphs through six vertices.
for k in range(1,7):
 qs=list(combinations(range(k),2))
 for m in range(1<<len(qs)):
  N=[0]*k;E=[]
  for i,(a,b) in enumerate(qs):
   if m>>i&1:N[a]|=1<<b;N[b]|=1<<a;E.append((a,b))
  e=len(E)
  if not e:continue
  ce=[(N[a]&N[b]).bit_count() for a,b in E];sumc=sum(ce);T=sumc//3
  assert sumc*k>=e*(4*e-k*k)
  if T:
   q4=4*sum((N[a]&N[b]&N[c]).bit_count() for a,b,c in combinations(range(k),3)
             if N[a]>>b&N[a]>>c&N[b]>>c&1)//4
   assert q4*k>=T*(6*e-2*k*k)
if __name__=='__main__':
 import sys,json,gzip,hashlib
 if len(sys.argv)>1:
  buf=gzip.decompress(open(sys.argv[1],'rb').read());assert hashlib.sha256(buf).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
  A=json.loads(buf)['native'];w,g=([F(x or '0') for x in A[k]] for k in ('W444','G444'))
  assert len(g)==138 and all(z==344*t for z,t in zip(g,w))
  assert hashlib.sha256(','.join(str(x) for x in g).encode()).hexdigest()=='441a8649c60565b5708d9a1c6b2f3ffa96de91db60832d9b391704ffda00dc6a'
 print('PASS: mixed thresholds, 444 costs and root counts, all labelled simple graphs on at most six points')