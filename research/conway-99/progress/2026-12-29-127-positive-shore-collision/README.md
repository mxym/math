# Equal-positive-shore collisions for genuine 127 fields: an injective short-axis ledger

Zhang, Yongxian

For any hypothetical SRG(99,14,1,2), count unordered pairs of distinct genuine positive-charge 127 fields sharing precisely the same eight positives. Their difference, up to sign, is an **injective** map into the ordinary 016 axes and the true 024 and 026 axes with independent shores. In particular
```
sum_P binom(m(P),2) <= D016 + L024,ind + L026,ind .
```
Here m(P) is the number of actual 127s with positive set P, and all three axis counts are unoriented. No rank or palette assumption. A positive shore containing >=2 edges is always unique; a one-edge shore can only collide through 016. Without any 016 every fixed P has multiplicity at most two, and without 016/024/026 it has multiplicity at most one. A no-026 graph therefore realizes at least A127-D016-L024 distinct positive eight-sets. This is not an upper bound on the total number of possible positive eight-sets of the graph.

## Single and joint witness counts

Let Y=1_P-1_N, |P|=8, |N|=19. At a negative site deg_P=2+deg_N, and at a positive deg_N=6+deg_P, so e(N)=5+e(P). Write e=e(P), and W(S)=sum_{x in S} binom(deg_S(x),2). The total number of witnesses to pairs of P at sites outside P is 56-e-W(P). On N alone their number is
```
sum_N binom(2+deg_N,2)=39+4e+W(N).
```
These counts use one common neighbor for an adjacent pair and two otherwise.

Suppose another field has negatives N'. Put C=N\N', C'=N'\N, U=N intersect N', and |C|=|C'|=k. Each point in C' is outside P,N but has at least two P neighbors, so k+W(N)<=17-5e-W(P); similarly for N'. At u in U the common number d=deg_P(u)-2 is its internal degree in **either** negative shore. Put W_U=sum_U binom(d,2). Inclusion-exclusion of the two witness counts over N,N' gives
```
sum_U binom(2+d,2) >= 22+9e+W(P)+W(N)+W(N').
```
But binom(2+d,2)<=3+3 binom(d,2) for every nonnegative integer d, and W(N),W(N')>=W_U. Hence 22+9e+W(P)<=3(19-k)+W_U. Substituting the first bound proves the key cutoff
```
4k+14e+2W(P) <= 52.
```

## Difference-axis moments

The true neutral difference f=1_C-1_C' obeys Af=-4f, so its two k-point shores have equal edge count a. For an exterior point x let t_x be its number of neighbors in either shore (the two numbers agree). Counting incidences and pairs in one shore gives
```
sum_ext t=10k-4a,     sum_ext binom(t,2)=k(k-7)-9a-W(C)-W(C').
```
In particular k>=7. Equality 7 forces all exterior heights <=1, whereas sum_P t=2k+2a+sum_U t>=14 on only eight points. The latter equality follows by counting all P-neighbors of the C negative sites using their degrees inside C and U.

Write c(v)=v(v-1)/2 for any integer. Summing c(t-1), subtracting the linear lower bounds t-2 on P and 1-t on U, gives the exact nonnegative slack
```
sum_P c(t-2) + sum_U c(t) + sum_{ext outside P,U} c(t-1)
   = (k-10)^2 -4-7a-W(C)-W(C').
```
This is the [charge-one shore collision identity](../2026-12-28-125-positive-shore-unique/README.md) evaluated at positive size eight. Thus k=8,12,13 are the only possibilities. When e=1 only k=8 survives; e>=2 allows none. All three remaining k force a=0, so the axis has independent shores.

## Recover the physical pair from the axis alone

For k=8 or 12 the slack vanishes. On P all heights are 2 or 3, on U they are 0 or 1, and all other exterior points have height 1 or 2. For k=8 the entire binomial height budget is eight: all eight positives have height two, no other point can have height two, and sum_P t=2k+sum_U t forces every point of U blind. Hence P is precisely the high set and U is precisely the blind set. For k=12, sum_P t=24+sum_U t and |P|=8 force all eight positives to have height three, all U blind. Again P and U are precisely those two intrinsic sets. This recovers the mothers 1_P-1_U-1_C and 1_P-1_U-1_C', unordered.

For k=13 the first joint cutoff is tight: e=W(P)=0, |U|=6, W_U=W(N)=W(N')=4, and d=1 or 2 at each u by the equality condition in binom(2+d,2)<=3+3c(d). Four elements of U have degree two in each negative shore, two have degree one. These exhaust all ten negative degree incidences in either field, so every point of U is blind to f. Equality in the inclusion-exclusion witness bound also says that every site outside P,N,N' has at most one P neighbor. It follows from the old 127 field equations that every external site outside U satisfies
```
t_x + deg_U(x) = 6 if x in P;   t_x + deg_U(x) <= 3 otherwise.
```
On P this gives sum_P t=26. For eight nonnegative integers of sum 26 the minimal sum of c(t-2) is two, attained only with six threes and two fours (discrete convexity). No P height can be zero within slack five: such a zero already costs three and requires at least five units of excess above three on the others, each costing at least one. Each additional blind outside P,U consumes one unit of slack, so there are between six and nine blind sites overall.

If there are at most eight blind sites, two choices of six blind sites U,U' differ by at most two replacements. The values deg_U(x),deg_U'(x) at a fixed x can therefore differ by at most two. A point of P cannot change membership because the two degree thresholds six and at most three are separated by three; candidate positives are never blind and so cannot have moved into U'. If exactly nine are blind, the three additional blind sites consume all remaining slack: P consists of the six height-three sites and two height-four sites, and every other exterior point has height 0,1 or 2. Thus P is again forced. With this common P and C fixed, distinct U,U' would yield the nonzero neutral signed difference 1_U-1_U' of square <=6; this contradicts k>=7 per shore for every nonzero neutral signed-unit field. Hence the unoriented axis alone recovers at most one physical mother pair globally, also at k=13.

## No-016 multiplicity bound

With no 016, distinct negative sets on a fixed P intersect in at most seven sites, as their distance k is at least twelve. All are drawn from K={x outside P:deg_P(x)>=2}. The single-field witness bound gives |K|<=36-5e-W(P)-W(N)<=36: subtract the excess binomial weights over one at the nineteen negatives and use nonnegativity elsewhere. Three 19-sets with pair intersections at most seven have union at least 36. If equality holds, their triple intersection is empty, all 36 sites exhaust K, and e=W(P)=W(N)=0. For each of the three fields the 17 candidates outside its N exhaust the entire outside-N witness budget, so each has exactly two P neighbors. Every site of K is outside at least one N, and hence has exactly two P neighbors. But then every N has internal degree identically zero, contradicting e(N)=5. This proves the asserted bound two.

Run `python3 -IB verify.py` (standard library). The numerical checks supplement the counting proof, with no sampling or graph-existence assumption beyond the stated parameters.
