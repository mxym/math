from itertools import product,combinations
from collections import Counter
P=[p for p in product([-1,1],repeat=3)if len(set(p))>1]
E=[(i,j) for i,j in combinations(range(6),2)if sum(a!=b for a,b in zip(P[i],P[j]))==1]
assert len(E)==6
def dot(a,b):return sum(i*j for i,j in zip(a,b))
def run():
 h=Counter()
 for f in product((-1,0,1),repeat=3):
  if min(f)<0 and max(f)>0:continue
  for S in range(-2,3):
   V=[S+dot(f,p)for p in P]
   if any(v%2 or abs(v)>2 for v in V):continue
   # Multiply per-coordinate identity by six.  t_e = half of the Hamming
   # distance between positive supports, hence 3 times its indicator here.
   l=3*sum((V[i]==2)!=(V[j]==2)for i,j in E)
   r=2*sum(v==2 for v in V)-12*(S==2)+4*sum(f[i]*f[j]for i,j in combinations(range(3),2))-12*(S==-1 and all(f))
   assert l==r
   h[sum(v!=0 for v in f)]+=1
 assert h=={0:3,1:12,2:6,3:4}
 # On a 016 transfer, D heights in the exterior are 0,1,2.
 vals=[(y,k,y+1-k)for y,k in product((-1,0,1),range(3))]
 assert [(y,k)for y,k,q in vals if q==2]==[(1,0)]
 assert [(y,k)for y,k,q in vals if q==-2]==[(-1,2)]
 assert 26+23-28==21 and 4-4==0
 for theta,c in [(2,4),(4,4),(2,3)]:
  for tau in range(theta+1):
   total=14-2*c+2*theta-2*tau
   if theta==2 and c==4:assert total<12
   if theta==4 and c==4:assert total<=14
   if theta==2 and c==3:assert total<=12
 deck=[53,77,83,106,154,166,169,212]
 n=0
 for i,j in combinations(range(8),2):
  for k,l in combinations(range(8),2):
   w=(1<<k)|(1<<l)
   if w&(deck[i]|deck[j]):continue
   assert (deck[i]&deck[j]).bit_count()==2
   assert sum((v&w)==w for v in deck)==2
   n+=1
 assert n==20
 print("PASS 25 unit coordinate patterns, 6 cube edges, 20/784 empty 2x2 patterns, and signed pivot receipts")
if __name__=='__main__':run()
