"""Two actual nonneighboring 123 pins: real triple test, finite perpendicular quotient, six positive-site count."""
from itertools import product,combinations
from fractions import Fraction as F
def run():
 allowed={0,1,2,3,4,7,18}
 # s=F.G; <F,h_y>=0=<h_x,G>. Four signed-parent products are s,-s,-s,7+s.
 # Projective coincidence in any entry would force one of the other products forbidden or both parents opposite.
 sibs={s for s in range(-18,19)if abs(s)in allowed and abs(s+7)in allowed};assert sibs=={-7,-4,-3,0}
 # Norm zero of a combination may be legitimate; use only forbidden 12,16,20,24,26.
 def permitted(v):
  def ip(a,b):
   i,e=divmod(a,2);j,z=divmod(b,2)
   if i==j:return 18 if e==z else -4
   if j<3:return 7
   s=v[i];return (s if e==z else -s)+7*(e==z==1)
  for i,j,k in combinations(range(8),3):
   a,b,c=ip(i,j),ip(i,k),ip(j,k)
   if any(54+2*(u*a+t*b+u*t*c) in (12,16,20,24,26) for u,t in product((1,-1),repeat=2)):return False
  return True
 real=sorted(v for v in product(sibs,repeat=3)if permitted(v))
 assert real==[(-3,-3,-3),(-3,-3,0),(-3,0,-3),(0,-3,-3)]
 V=list(product(range(7),repeat=4))
 def d(x,y):return (sum(a*b for a,b in zip(x[:3],y[:3]))-x[3]*y[3])%7
 U=[x for x in V if d(x,x)==1];R=[x for x in U if x[:3] in {tuple(a*2%7 for a in v)for v in real}] # 1/4=2 mod7
 triples=[T for T in combinations(R,3)if not any(d(a,b)for a,b in combinations(T,2))]
 assert len(R)==8 and len(triples)==2
 A=((1,0,0,0),(0,1,0,0),(0,0,1,0))
 def fit(z,T):
  dd=[d(z,t)for t in T];return set(dd)<={0,1,6} and dd.count(0)<=1
 for B in triples:
  us=[z for z in U if fit(z,A) and fit(z,B)];assert len(us)==2 and all((x+y)%7==0 for x,y in zip(*us)) and d(us[0],us[1])!=0
 vals=[]
 for e in (0,1):
  adj=lambda i,j:e and {i,j}=={0,1}
  n=0
  for pop in product(range(4),repeat=6): # pop[x]=number of splits of d_x-Y
   if any(pop[i]==pop[j]==3 and not adj(i,j) and pop[k]>=2 and not adj(i,k) and not adj(j,k) for i,j in combinations(range(6),2)for k in range(6)if k not in (i,j)):continue
   cost=sum(F(p*(p-1),2*(2 if e and x<2 else 1))for x,p in enumerate(pop));n=max(n,cost)
  vals.append(n)
 assert vals==[8,7]
 print('PASS: 64 oriented real columns -> 4; 2401 residue vectors -> 8 columns -> 2 triples -> one nonisotropic projective line each; six pins split budgets',vals)
if __name__=='__main__':run()
