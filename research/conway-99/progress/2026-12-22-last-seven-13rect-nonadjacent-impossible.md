# Every high-13 rectangle with two nonadjacent opposite doubles is impossible
This is a physical exclusion, not just a price by the number of Fanos. Scope: 13-rectangles with nonadjacent opposite doubles in the rank38 final seven-palette as in 78088236 and 4ceebe23. It does not exclude singly or adjacently doubled 13-rectangles, or other angles. The argument itself only needs the cited rank-free Fano intersection and the independent shores of the 020s.

Write h+k=g+l=w, with h,g the aligned high-13 pair, k,l the other parallel high-13 pair. Orient w(t)=2,w(s)=−2 with t not adjacent s. The two different Fano lines are v=h−g=l−k and q=w−d_t+d_s. Both t,s lie outside supp(v), are in supp(q), with q(t)=−1, q(s)=+1. All four fields agree +1 at t, −1 at s. By the marked-ticket proof q·v=0 and at any site other than t,s a nonzero value of any of the four fields cannot have the opposite sign from a nonzero q value. For clarity: if q(z)=+1 and h(z)=−1, k(z)=2−A(t,z)+A(s,z) forces k(z)=+1 adjacent to t where k(t)=+1, contrary to shore independence. The negative case interchanges signs and s,t, and likewise for all four fields.

The public norm14-all-intersect-orthogonal-ten theorem gives J=supp(v)∩supp(q) of size four, one in each pair of signed cells of v and q. In each parallel pair (h,g) and (k,l), at a point z in J exactly one endpoint is nonzero: their difference is ±1 there and both fields are signed units. This one endpoint must agree with q(z). Thus 2w(z)=h(z)+g(z)+k(z)+l(z)=2q(z), whence A(t,z)=A(s,z). They cannot both be one: whichever field has value q(z) would then be adjacent at z to its same-sign site t or s. Every z in J is consequently nonadjacent to BOTH t,s.

Now look only in the Fano q. The two q-positive sites U and two q-negative sites V of J induce a matching (including potentially an empty matching): any edge has opposite signs in BOTH Fanos, and there is only one site per sign-cell. The 4-regular Fano-complement incidence is the symmetric 2-(7,4,2) design, so there is only one q-negative site avoiding U and only one q-positive site avoiding V. These must be t and s. Enumerate 21² unordered choices of (U,V) in the one canonical design. Whenever the cross graph is a matching there are just two cases: either one cross-edge, with both avoiding sites **in J** (impossible since t,s outside supp(v)); or two cross-edges, with the avoiding sites **adjacent** (impossible since t,s nonadjacent). No empty cross graph is possible. This proves P_D,13=0, including native or proportional residuals and regardless of the number of graph Fanos. Consequently all 13-rectangle tariff is accounted by genuine 123s alone in 56e34606; the previously added nonadjacent allowance is deleted, not subtracted from a measured count.

```python
from itertools import combinations
from collections import Counter
A=[{y for y in range(7) if (y-x)%7 not in (0,1,3)} for x in range(7)]
H=Counter()
for U in combinations(range(7),2):
 for V in combinations(range(7),2):
  if any(len(A[x]&set(V))>1 for x in U) or any(sum(y in A[x] for x in U)>1 for y in V):continue
  t,=set(range(7))-A[U[0]]-A[U[1]]
  s,=[x for x in range(7) if not A[x]&set(V)]
  e=sum(len(A[x]&set(V)) for x in U)
  H[e,t in V,s in U,t in A[s]]+=1
assert H=={(1,True,True,False):84,(2,False,False,True):84}
print('PASS',21*21,H)
```
Independent exhaustive JavaScript reconstruction of all 441 shore-pair choices gave the same two matching cases, 84 each, neither permitting the required nonadjacent outside double sites.
