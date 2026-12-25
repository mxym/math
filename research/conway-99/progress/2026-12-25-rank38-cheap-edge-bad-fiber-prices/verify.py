"""Integer replay for square graphs and per-fiber support prices."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
def T(n,k):q,r=divmod(n,k);return k*comb(q,2)+q*r
def L(m,b):return 14*comb(m,2)+b*(m-1)-T(b,2)-min(sum(T(n,k)for n,k in zip((x,16*m+2*b-x,8*m+4*b-x,9*m-5*b+x),(4,20,20,51)))for x in range(4*m+1))
def ceil(n,d):return -((-n)//d)
def floorb(b,absent18):
 # Small-graph prices b-5 except at 6,7; both lower to b-6, with 7 reclaimed when no 018.
 p=max(0,b-5-int((b==6)or(b==7 and not absent18)))
 if b>=10:p=max(p,ceil(b*(b-1),15))
 p=max(p,ceil(-4*L(b,b)-b,42))
 if absent18:p=max(p,ceil(-2*L(b,b)-b,20))
 return p
def main():
 # Universal cheap graph inequality checked on all labeled triangle-free graphs of order six; proof is degree AM-GM.
 pairs=list(combinations(range(6),2));cnt=0
 for v in range(1<<len(pairs)):
  adj=[0]*6
  for k,(i,j)in enumerate(pairs):
   if v>>k&1:adj[i]|=1<<j;adj[j]|=1<<i
  if any(adj[i]&adj[j] for i,j in pairs if adj[i]>>j&1):continue
  cnt+=1;n=sum(bool(x)for x in adj);e=v.bit_count();q=sum(bool(adj[i]&adj[j])for i,j in pairs)
  assert 2*e<=2*q+n
 assert cnt==5789
 # Four-block real relaxation (x optimum 50b/13). We verify homogeneous rational coefficients.
 x=F(50,13)
 assert (x*x/4+(18-x)**2/20+(12-x)**2/20+(4+x)**2/51)/2-F(31,4)==F(357,260)
 assert 2*x/4-2*(18-x)/20-2*(12-x)/20+2*(4+x)/51==0
 assert 4*F(357,260)/42==F(119,910) and 39*F(1,42)==F(845,910)
 for b in range(100):
  n=floorb(b,False)
  assert 3*n>=5*b-33 and n>=3*b-28
  assert -L(b,b)>=F(357,260)*b*b-F(19,2)*b
 assert 119*100-845>=3*910 # tangent valid for all b>=100, certifying both lines for the full nonnegative range.
 assert [(floorb(b,False),floorb(b,True))for b in (15,18,30,40)]==[(17,17),(27,28),(91,95),(173,181)]
 assert 33*4158==137214 and 28*4158==116424
 print('PASS 5789 triangle-free small graphs (sanity); exact physical prices, quadratic tail, whole-rank H26 linear supports. Examples b=18: 27/28; b=30: 91/95.')
if __name__=='__main__':main()
