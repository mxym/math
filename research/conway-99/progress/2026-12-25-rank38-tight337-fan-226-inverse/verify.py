"""Exact small original/native fan and four-corner tests; stdlib."""
from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from hashlib import sha256
from math import comb
import sys
p=Path(sys.argv[1]); assert sha256(p.read_bytes()).hexdigest()=='4bb4d3462450c1a7e4e47e6b47294768e2ba70e7a509fcbdc0dccc93e7615b07'
ss=spec_from_file_location("oldshort",p);pr=module_from_spec(ss);ss.loader.exec_module(pr)
def improved5(m):
 # The old four-class accounting with ONE extra genuinely disjoint combined payment.
 k=5;n=m-5;best=10**9
 for ds in range(n+1):
  for d in pr.fd(ds,5):
   b=sum(q*(q-1)for q in d)
   for c in range(n-ds+1):
    h=n-ds-c;nc=[ds,c,h]
    # Beyond 3h at the anchors: each H of sum=3 sees every C nonorthogonally;
    # a more expensive H paid at least one additional at the anchors.
    # For the duplicate links one still has >=3*d[0] using any H.
    w=[b,comb(c,2)-c//2,pr.Tu(h,5),c*sum(d[:2]),3*h*d[0],h*int(c>0)]
    keys=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    wb=sum(w)
    for mask in range(1,8):
     ret=sum(wi for wi,(i,j)in zip(w,keys)if not(mask>>i&1 and mask>>j&1))
     wb=max(wb,ret+pr.Tu(sum(z for i,z in enumerate(nc)if mask>>i&1),5))
    best=min(best,2*ds+2*c+3*h+wb)
 return best
def six(m,cap):
 pat=[a[::-1]for a in combinations_with_replacement(range(4),6)if sum(u*u for u in a)%7==4 and sum(u!=0 for u in a)>1]
 out=[]
 for h in range(m-5):
  for n in pr.fd(m-h,6,1):
   cost=sum(x*(x-1)for x in n)+pr.Tu(h,6)+h*min(sum(u*v for u,v in zip(n,a))for a in pat)
   if cost<=cap:out.append((cost,n,h))
 return out
def weightsum3():
 for a in product(range(7),repeat=5):
  if sum(a)!=3:continue
  for t in range(7):
   if (sum(q*q for q in a)+t*t)%7!=4:continue
   for i in range(5):
    for j in range(i):
     for z in (3,4):assert (a[i]+a[j]+t*z)%7
def check():
 weightsum3()
 for m in (19,21,24,25):
  print(m,'four-anchor',pr.anchor(m,4),'five-anchor',improved5(m),'absolute-six')
 for m,q,n in [(19,1,(3,3,3,3,3,4)),(21,4,(3,3,3,4,4,4)),(24,10,None),(25,12,None)]:
  cap=pr.L(m)+7*q;assert min(pr.Tu(m,3),pr.anchor(m,4),improved5(m))>cap
  ww=six(m,cap)
  if n is None:assert not ww;continue
  assert ww==[(2*sum(comb(k,2)for k in n),n,0)];assert cap-ww[0][0]<min(3*(k-1)for k in n)
  print('forced signed repetitions',m,ww)
 m=21;L=26;n=(3,3,3,4,4,4)
 assert pr.L(m)==L and sum(k*(k-1)for k in n)-7*4==L
 # g=9D_P+D_H-5*1 - sum b: check norm and charge, values at the four corners.
 t=37*m*m-2*(19*comb(m,2)+L)
 norm=t+50*(9*9+1)-40*9+99*25+44*5*(9+1)-2*m*(26*9-2+33*5)
 assert norm==26 and 2*9+2+45-3*m==2 and (27-2-5-m,-18+3-5+m)==(-1,1)
 # The pointwise row deficit is bounded since g,b have opposite positives.
 for s in n:assert (2*(s-1)+4)//7==1
 # Conditional block occupancy: the only 4 vertices fixed by every source.
 for count in range(0,85):
  vals=(count,16*m-count,8*m-count,9*m+count)
  if min(vals)<0:continue
  if 14*comb(m,2)-sum(pr.Tu(z,k)for z,k in zip(vals,(4,20,20,51)))==L:
   for z,k in zip(vals,(4,20,20,51)):assert 0<z//k and (z+k-1)//k<m
 # True four-corner orthogonal projection: Gram of D_P, D_H, 1.
 coeff=[F(28,65),F(2,65),F(-15,65)]
 K=[[50,-20,-22],[-20,50,-22],[-22,-22,99]]
 assert [sum(x*y for x,y in zip(row,coeff))for row in K]==[26,-2,-33]
 assert sum(x*y for x,y in zip(coeff,[26,-2,-33]))==F(1219,65)
 rej={}
 for ed in product(*(range(k//2+1)for k in n)):
  if sum(ed)!=4 or tuple(sorted(ed[:3]))!=ed[:3] or tuple(sorted(ed[3:]))!=ed[3:]:continue
  def inv(k,e):
   x=F(2*e,28)+F(k-2*e,21);return x/(1-2*x)
  slack=F(65,49)-sum(inv(k,e)for k,e in zip(n,ed))
  if slack<0:rej[ed]=slack
  print('matching pattern',ed,'exact Schur slack',slack)
 assert rej=={(0,1,1,0,0,2):F(-69,50960),(1,1,1,0,0,1):F(-155,20384)}
 print('PASS: two native fans, genuine226 inverse, physical Gram 7 -> 5, Q24>=11 and Q25>=13')
if __name__=="__main__":assert __debug__;check()
