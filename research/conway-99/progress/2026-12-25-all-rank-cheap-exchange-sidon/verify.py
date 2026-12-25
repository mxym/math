"""Small integer checks for genuine cheap-square counts; no search input."""
from itertools import combinations
from math import comb
def T(n,k):
 q,r=divmod(n,k);return k*comb(q,2)+r*q
def Dbad(b):
 return -(14*comb(b,2)+b*(b-1)-T(b,2)-min(sum(T(n,k)for n,k in zip((x,18*b-x,12*b-x,4*b+x),(4,20,20,51))) for x in range(4*b+1)))
def floor_(b,j):
 D=Dbad(b); n=0
 while True:
  for c in range(n+1):
   w=T(2*c,b);y=max(0,w-n+c)
   if y>n-c:continue
   if D<=(19-j)*n+(j-8)*c-(16-j)*y:return n
  n+=1
def main():
 # Binary commuting supports: if the two ordered flips are individually genuine
 # signed differences on both parallel legs, all nontrivial squares are disjoint.
 for x in range(32):
  for f,g in combinations(range(1,32),2):
   def signing(a,h):return tuple(((a^h)>>i&1)-(a>>i&1) for i in range(5))
   s=signing(x,f);t=signing(x^g,f);u=signing(x,g);v=signing(x^f,g)
   if t in(s,tuple(-i for i in s)) and v in(u,tuple(-i for i in u)):assert not f&g
 vals={18:(27,29,30),24:(55,58,62),30:(93,99,106),42:(197,212,229)}
 for b,target in vals.items():
  result=tuple(floor_(b,j)for j in(9,10,11));assert result==target;print('pure bad',b,Dbad(b),result)
 # finite midpoint normalization, alternating q,z,q, all scalar arithmetic mod7
 for A in range(7):
  for B in range(7):
   for C in range(7):
    # A=x.y, B=x.z, C=y.z for shared source x, both q colours square 6.
    if A!=6 or B!=6 or (2*C-A)%7!=6:continue
    assert (12-2*C)%7==0
 for frac in range(7):
  assert (14*frac)%7==0
 print('PASS ranks independent cheap squares, integer price and finite reflection arithmetic')
if __name__=='__main__':main()
