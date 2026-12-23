# No022 physical D3: the d=2 case has only two odd-sign types

Same unrooted premises as the d=3 signature theorem 7bdd418f/4034b2ca,
but now there are exactly two double sites per axis, 28 common odd sites,
and 65 common zeros. No rank condition is used. Call an axis mono if
its two doubles have the same sign and orient that sign positive; call
it balanced if it has one of each. Permute the axes to place all m
mono axes first. Opposite doubles must be adjacent when 022 is absent
(as in ec94f9e6); the two same-sign doubles are nonadjacent even without
an absence condition. The doubled sets of different axes are anticomplete.

For each axis let P_i be the number of positive odd signs: it is 12 for
mono, 14 for balanced. The number of odd sites with both i,j positive is
p_ij=(P_i+P_j)/2−7 by orthogonality. Consequently, specifying
t=#(+++) recovers the full vector of eight odd counts by inclusion-exclusion:
for sign-pattern positive support J, take t if |J|=3; p_ij−t if J={i,j};
P_i−sum_{j!=i}p_ij+t if J={i}; and 28−sum P_i+sum p_ij−t if J is empty.
Keep every nonnegative pattern. These formulas exhaust the catalog.

Use the same exact 15-group local-word enumeration and neighbor moments
as 7bdd418f. At each double, the full induced double graph is known; at
an ordinary vertex allow 0..the full size of each signed double group.
At every mono axis, the charge-two field D_{two doubled sites}−v_i is unit:
same proof as ec94f9e6, even simpler because this v_i has no opposite-sign
double. Thus the single-station norm-30 expression has absolute value at
most one. No 230 assumption or signed group cap is imposed on a balanced
axis. The standard-library checker directly tests its prices on every
generated word. All high-count, face and root multipliers are zero; it
needs just ordinary single-018 local degree/height facts and the exact group
counts and first and second neighbor moments. Of 27 feasible (m,t) count
vectors, it excludes all but (0,3),(0,4),(1,3); the 24 exact prices and
original column counts are in its printout. If m=0, reversing one axis
interchanges 3 and 4, so only two physical signature alternatives remain.

In particular at least two of the three axes are balanced, hence carry
actual pairs of adjacent, oppositely signed doubled sites. For an
orthogonal physical labelled pair (f,q) contributing this D3, the two
double sets of v1=f+q, v2=f−q partition their four common support sites.
Their induced intersection therefore contains at least one host edge:
it is either two anticomplete K2s, or one K2 and two isolated points.
These alternatives, not mere overlap size four, apply to actual axes.
Neither of the remaining types is asserted realized or eliminated.

A fresh independent Python standard-library replay checked all 24 exclusions and left exactly (0,3),(0,4),(1,3), with exit zero.

