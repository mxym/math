# Four special Fano sites leave only two labels and at most twenty decompositions
Fix a nonadjacent doubled w=q+d_t−d_s as in 58e66aff. Here q is a unit Fano, t∈q−, s∈q+, and t,s are nonneighbors. The two sites a,b on q+ other than s that miss t, and the two sites c,d on q− other than t that miss s, form J. They induce K2,2: in the Fano-complement model each opposite nonedge (s,t) lies in a nonincidence triple on the corresponding Fano plane line; the two other positives on that line and the two other lines through t have no incidence among them. Equivalently use the 21-pair verification below. The square has no edges to t or s.

For any actual f+k=w, f(t)=k(t)=1 and f(s)=k(s)=−1. The old Fano ticket gives exactly two opposite coincidences of f with q at t,s, and q·f=0 gives exactly two equal-sign coincidences. On q minus {t,s}, w equals q on J and zero elsewhere; neither f nor k opposes q there. Thus both are zero on the eight other q sites and split the four J sites into two complementary 2-subsets. They must each take one q-positive and one q-negative. If f were to take both positive, the signed sum of f on each q shore would be 1. For any neutral −4 field with this common shore sum c, summing Af=−4f on q support gives signed sum 6c on the 15 q-blinds. In this case at least six f-positives are blind. Already three positives of f are in q (t and both J-positives), so at most one positive is height one. Yet f(s)=−1 has four required f-positive neighbors; it sees none of these three q-positive sites of f (t,s nonadjacent; J missed by s), nor any blind site. Contradiction. Swapping f,k excludes taking neither positive. Hence exactly one of each. In particular q and f overlap on the one chosen edge in J and the isolated t,s.

All decompositions may now be oriented by taking f that contains a fixed q-positive site a∈J. Its two-fold label records which q-negative J site it contains. For two f_i,f_j with the SAME label the real product cannot be 4: otherwise f_i·(w−f_j)=10, yielding the true unit020 difference v=f_i−(w−f_j). It cannot have any double since its norm is20 (station translation gives absolute-charge-one cost ≤15), and no228 ensures its same-sign shores independent. But at the four J sites v is q on the two chosen by f_i and −q on their complement; q-positive a and the complementary q-negative site have equal sign in v and are adjacent in the square. This excludes a=4, without excluding the allowable product10. In the earlier allowed list {2,4,5,7,9,10,12}, residue 4 modulo7 has no other representative.

Take the 175 projective norm6 vectors, plus the sign uniquely fixed by the chosen a in each physical field (relative to arbitrary computed representatives). Each pair of like-label vertices with representative product ±3 must then have **signed** product +3, never −3=4. Unlike-label pairs are left unrestricted. A hypothetical size21 physical clique is one of the tangent-free 21-sets from 58e66aff. By projective transitivity, enumerate all those containing the fixed first vector. There are 21 such sets (4781 branch nodes). For each, test all 4 states per vertex (two labels and two signs): in code, if the original product is −3 then sig=1, and the forbidden same-label sign assignment at i is C[j]^sig^1. By globally flipping signs and exchanging the two labels the first state can be fixed to zero. All 21 exact tests fail even this necessary condition. Thus each nonadjacent doubled w has ≤20 unordered 020 decompositions; the full stock of decomposition edges is ≤21d·binom(20,2)=3990d over d unoriented Fanos. A purely finite size20 control does pass the signed-label test; no realization is asserted. This is not a contradiction of the seven-family branch.

```python
from itertools import combinations
A=[{y for y in range(7) if (y-x)%7 not in (0,1,3)} for x in range(7)]
for s in range(7):
 for t in set(range(7))-A[s]:
  U=[x for x in range(7) if x!=s and t not in A[x]]
  V=[y for y in range(7) if y!=t and y not in A[s]]
  assert len(U)==len(V)==2 and all(y in A[x] for x in U for y in V)
from itertools import product
from collections import Counter
D=(1,1,1,3)
def dot(x,y):return sum(a*b*d for a,b,d in zip(x,y,D))%7
V=[x for x in product(range(7),repeat=4) if dot(x,x)==6 and x<tuple(-a%7 for a in x)]
x=V[0]; L=[v for v in V if dot(x,v) not in (1,6)]
E=[sum(1<<j for j,w in enumerate(L)if dot(v,w)not in(1,6))for v in L]
print(len(V),len(L),Counter(e.bit_count()for e in E),flush=True)
hits=0;allh=[];calls=0
def run(P,sel):
 global hits,calls
 calls+=1
 if len(sel)==20:
  hits+=1;allh.append((x,)+tuple(L[i]for i in sel));return
 order=[];color=[];rem=P;k=0
 while rem:
  a=rem;k+=1
  while a:
   b=a&-a;i=b.bit_length()-1;order.append(i);color.append(k);rem^=b;a&=~(b|E[i])
 for i,c in zip(order[::-1],color[::-1]):
  if len(sel)+1+c<21:return
  run(P&E[i],sel+(i,));P^=1<<i
run((1<<len(L))-1,())
print('feasible21',hits,calls,flush=True)
def color(S):
 n=len(S);L1=[[]for _ in S]
 for i in range(n):
  for j in range(i):
   x=dot(S[i],S[j])
   if x in (3,4):
    sig=(x==4)
    L1[i].append((j,sig));L1[j].append((i,sig))
 C=[-1]*n
 def go(d):
  if d==n:return tuple(C)
  opts=None;v=None
  for i,c in enumerate(C):
   if c<0:
    ban={(C[j]^s^1) for j,s in L1[i] if C[j]>=0}
    op=[z for z in range(4) if z not in ban]
    if not op:return None
    if opts is None or len(op)<len(opts):opts=op;v=i
  for z in opts:
   C[v]=z;h=go(d+1)
   if h is not None:return h
  C[v]=-1;return None
 C[0]=0
 return go(1)
assert len(allh)==21 and calls==4781
assert all(color(S) is None for S in allh)
print('PASS: 21/21 fail the signed two-label test')

```
Independent complete standard-library replay verified the Fano K2,2 property, all 21 maximum-size projected cliques at the fixed first ray (4,781 branch nodes) and proved all 21 fail the four-state signed-label condition.
