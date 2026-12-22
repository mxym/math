# At most 21 physical 020 decompositions for each nonadjacent doubled 028; all angular types
On the last rank38 seven-palette (no018/024/026/228/230), let w=h+k be one fixed unoriented neutral norm28 with opposite doubles t,s NONadjacent. Choose w(t)=2,w(s)=−2. The ticket transfer gives the true Fano q=w−d_t+d_s. Fix orientation q; t in q−, s in q+. Every unordered physical 020 decomposition is oriented by this fixed choice of w (no extra factor two). Indeed h,k have h(t)=k(t)=+1 and h(s)=k(s)=−1. They are orthogonal to q, since w·h=14 and (d_t−d_s)·h=14. Units 020 have independent shores here.

For different decompositions let f,g be any one oriented representative from each. Their products a=f·g and 14−a=f·(w−g) both lie in [1,13]: all fields concerned are distinct lines, neutral minimum14 implies each product≤13, and they add to14. Product 11/8 would yield missing 018/024. For 024 a doubled difference would translate to a charge-one norm at most19 (<21), similarly for 018; hence the missing genuine fields exclude their raw differences here. Product 13 (and hence its complementary 1) is excluded by 181a8ba6: that proof does not require a predesignated common square! Product13 forces a Fano-difference pair and parallel mate outright; its proof applies to arbitrary 020 decompositions of w, not only the contributors to the tariff. Consequently the allowed a are precisely a necessary subset of {2,4,5,7,9,10,12}: deleting 8/11 also deletes 6/3.

The original Fano q is nonnative, isotropic by 9d9704cd. As station shifts are native, [w]=[q] in the original residual 6-space. In [q]⊥/⟨[q]⟩, a minus 4-space with Gram diag(1,1,1,3) over F7, f projects to a norm6 vector and w−f to its opposite. Each physical decomposition therefore maps to one projective norm6 line. Distinct decompositions never give equal lines: if the projections coincide up to sign their product must be ±6 mod7, which is 6 or1, excluded by the allowed list. Moreover every two image lines avoid squared product1 (i.e. opposite or same tangent sign ±1). The following exact branch-and-bound on 175 projective lines finds the maximum tangent-free size 21. Witt extension gives transitivity on the chosen first ray. At every recursive step a proper greedy coloring of the remaining candidate graph bounds clique size, so enumeration with this pruning is exact. The attained 21 is only a finite-space negative control, not a host graph or a physical 21-family.

For fixed q, the 7·3=21 ordered (t negative,s positive) nonedges determine w=q+d_t−d_s. Reversing q,w exchanges s,t and gives the same unoriented objects. Thus across d=G014/2 global Fano lines, the number of all nonadjacent-double decomposition edges (not just a single angle and not requiring they contribute a square) is at most 21d·binom(21,2)=4410d. Restrictions from angular flags/cubes may tighten this. No similar unrestricted 21 is claimed for adjacent/single-double w here.

```python
from itertools import product
from collections import Counter
D=(1,1,1,3)
def dot(x,y):return sum(a*b*d for a,b,d in zip(x,y,D))%7
V=[x for x in product(range(7),repeat=4) if dot(x,x)==6 and x<tuple(-a%7 for a in x)]
x=V[0]; L=[v for v in V if dot(x,v) not in (1,6)]
E=[sum(1<<j for j,w in enumerate(L)if dot(v,w)not in(1,6))for v in L]
print(len(V),len(L),Counter(e.bit_count()for e in E),flush=True)
best=1;calls=0;wit=[]
def rec(P,sel):
 global best,wit,calls
 calls+=1
 if not P:
  if len(sel)+1>best:
   best=len(sel)+1;wit=sel.copy()
  return
 col=0;order=[];co=[];rem=P
 while rem:
  a=rem;col+=1
  while a:
   b=a&-a;i=b.bit_length()-1;order.append(i);co.append(col);rem^=b;a&=~(b|E[i])
 for i,c in zip(order[::-1],co[::-1]):
  if len(sel)+1+c<=best:return
  rec(P&E[i],sel+[i]);P^=1<<i
rec((1<<len(L))-1,[])
print('final',best,calls,wit)

assert len(V)==175 and len(L)==126 and best==21 and calls==2638

```
Independent JavaScript BigInt clique implementation matched 175 norm-6 projective lines, 126 admissible neighbors, 2,638 nodes and maximum 21. The necessary complementary-angle exclusions and nonnative Fano quotient were verified in the prior public scope.
