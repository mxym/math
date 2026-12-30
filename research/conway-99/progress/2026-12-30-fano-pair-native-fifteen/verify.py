"""Independent finite arithmetic for the two-Fano native capacity."""
from itertools import product
from fractions import Fraction as Q
from math import gcd,lcm
from functools import reduce

def endpoints():
 p={(0,2),(1,1),(3,6),(4,5),(6,10),(7,9)}
 p|={(b,a) for a,b in p}
 ok=[(a,b,c,d) for (a,b),(c,d) in product(sorted(p),repeat=2) if (a,c) in p and (b,d) in p and a+d-b-c==2]
 assert ok==[(5,4,4,5)]
 t=(3*(5+4)-6)//7;assert t==3 and 3*9-6==7*t
 cs=[x for x in range(t+1) if x-2==0 and x-1>=0];assert cs==[2]
 # 2 shared blinds, 2 private roots each side, 11 bright each side.
 assert 15-2-2==11 and 2*15-2==28
 assert 27*22+22**2-18*33==22**2
 assert 2*22**2==968 and 968//11==88
 for k in range(1,11):
  assert all((k*h)%11 for h in range(1,7))
 # P_{-4}=K/63. Isolated differences are 27-eigenvectors of K_B.
 d=14-2*Q(63,27);assert d==Q(28,3) and d*d>4
 print("PASS all endpoint matrices:",ok,"; projected signed Fano Gram",d,"on diagonal, 2 off diagonal")

def trees():
 # A rooted unlabeled tree is exactly a multiset of smaller rooted branches;
 # sorted integer identifiers give one construction per rooted isomorphism type.
 sub=[()];size=[1];types={1:[0]};found={}
 def multis(lo,left):
  if not left:yield ();return
  for i in range(lo,len(size)):
   if size[i]>left:break
   for q in multis(i,left-size[i]):yield (i,)+q
 for n in range(2,11):
  idx=list(multis(0,n-1));types[n]=list(range(len(sub),len(sub)+len(idx)));sub+=idx;size +=[n]*len(idx)
 assert [len(types[n]) for n in range(1,11)]==[1,1,2,4,9,20,48,115,286,719]
 # 2*w(child)=w(parent)+sum w(grandchild); solve every proper subtree
 # for the ratio child/parent; a nonpositive pivot forbids positive weights.
 ratios=[]
 for i,kids in enumerate(sub):
  if any(ratios[j] is None for j in kids):ratios.append(None);continue
  den=2-sum((ratios[j] for j in kids),Q())
  ratios.append(1/den if den>0 else None)
  if den!=0:continue
  def weights(a,value):
   yield value
   for b in sub[a]:yield from weights(b,value*ratios[b])
  w=list(weights(i,Q(1)));m=lcm(*(x.denominator for x in w));integers=[int(m*x)for x in w]
  total=sum(integers)//reduce(gcd,integers);found.setdefault(size[i],set()).add(total)
 assert found=={5:{6},6:{8},7:{10,12},8:{12,18},9:{14,30},10:{16}}
 assert all(a%11 for ss in found.values()for a in ss)
 assert all(k%11 for k in range(3,11)) # cycles
 assert 16-16//11>14 and all(j-j//11>14 for j in range(16,100))
 print("PASS",len(sub),"rooted tree types; possible positive primitive sums for critical trees of sizes <=10",found)
if __name__=='__main__':endpoints();trees()
