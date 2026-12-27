# Both-sided open-pair receipts exclude the whole invariant singleton case
Zhang, Yongxian

## Scope and coverage
In the selected rank-42 determinant-49, N333=412, (M,S)=(0,1), E=C=212, u=35, m=1, r=6 physical case the zero native station p cannot have t=1 ordinary neighbor. The exchange-end case of t=1 was already excluded by 6c79fc5. In the invariant case C=F={c}, the upstream 37-station signed census (0d0ab7f) forces p positive; it left 47 coupled parent spectra. The two radial matchings (40723d7b) discarded 118 of 210 charts, leaving 92 charts across 39 parents with h(c)=3,4,5. The present certificate removes every remaining chart; no dependence on the later third-star h=5 partial reduction. Together with the published t=0 exclusion, any actual selected r=6 case now has t at least 2. This does not close all r=6, rank 42, or the Conway problem.

## Double-open inequality
For an induced set S, an open pair is a nonneighbor pair in S with exactly one common neighbor in S. Its exact number is (M-2e)/2-3T-4C4. The graph has exactly one common neighbor per edge and two per nonedge, and the neighborhood of any point induces a matching of seven edges.

Write X=H union {p} (36), U=N_X(p) (13), R=X minus (U union {p}), Y=X union {c} (37), W=V minus Y (62), and A=N_X(c). For every point v≠p let h=d_X(v), c(v)=1 if v~c else 0. Comparing N(v) with N(p) shows d_R(v)=h-2+c(v), including at v=c. Write u(v)=d_U(v) and y=d_Y(v). For S=X or Y, any i in U, set S_i=N_S(i) minus {p}, m_i=d_S(i)-1 and
G_i(S) = sum over v in S_i of d_R(v) - m_i(m_i-1).
There are at least G_i(S) open pairs (i,z) in S with z in R. In detail, count incidences i-v-z. A nonneighbor z has at most two common neighbors; each double is charged at cost two to a unique unordered pair of vertices in S_i, necessarily nonadjacent since they share both i and z. A neighboring z that was counted belongs to S_i and has exactly one possible common neighbor v; charge that to the edge {v,z} inside S_i, at most twice per edge. Therefore the subtraction of two per unordered pair suffices, even when G_i<0. The endpoint types identify i, so adding over any subset is valid.

* In X each z outside X with u(z)=2 names a distinct open pair of U, centered at p: the other common neighbor is z outside X. Each z in R with u(z)=1 names an open pair (p,z). These are disjoint from all the (i,z) just proved.
* In Y, p has its complete star, so every w in W similarly names a distinct pair within U union {c} with unique internal common neighbor p. Additional exact open pairs (c,z) with z in R occur when z is not adjacent to c and d_A(z)=1: A is exactly the set of c's neighbors available inside Y. These pairs, and the G_i(Y) pairs, have pairwise disjoint endpoint classes.

Thus for every I subset of U,
R_X >= # {z outside X: u=2} + # {z in R: u=1} + sum_{i in I}G_i(X),
R_Y >= 62 + # {z in R: c(z)=0,d_A=1} + sum_{i in I}G_i(Y).
We take every union of three classes: the unique p-star mate u* of c, other negative members of U, and other neutral members. Their sizes, indicators and neighbor counts are directly recovered from the inherited radial charts. For a broadly priced parent we only use I empty or all U, i.e. the same inequalities with two groups of size zero.

## Certificate and reproduction
The new selector chooses a nonnegative unit sum over the upstream joint spectrum tuples (MX,MY,RX,RY,pcount,mass), not independent scalar maxima. Its physical identities are MX=sum_X h², MY=sum_Y y², pcount=# {v in X nonadjacent c: d_A(v)=2}, mass=sum_{v in A} h(v). The sums of station columns and spectrum weights are 99 and 1 respectively. Each integer row price has nonnegative inequality prices, nonpositive coefficient on every allowed column, and strictly positive right side. No floating solver in the checker. 81 separate exact prices handle 39 parents and all 92 residual charts. A negative last key -1 prices its entire parent at once.

Use the same signed-ladder and 37-site inputs as the upstream two-star checker; last argument is the directory holding the published two-star charts.py and prices.json. Example:
```
OPENBLAS_NUM_THREADS=1 python3 -B verify.py SPECTRAL_BASE OPENSTAR_LADDER R6_FIXED R6_FIVE
```
Optional last two integers split zero-based parent indices as [start,stop). All 47 parents are traversed, including the 8 already empty.
