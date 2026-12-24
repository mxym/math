# A test on individual common-slot switches: six prescribed sites, the remote common negatives, and a supported kernel

Zhang, Yongxian

Let a,b be two different true unit 337s sharing the same actual positive root q and independent four-zero neighbors Q. N(q) is seven matching edges; the mates of Q are M and the six leftover neighbors are T0. Write d_Q(v)=|N(v)∩Q|, d_z=(3I−A)e_z, S_q=Σ_(z∈Q)d_z+2d_q, g=b−a and 2s=g². Both fields take −1 on the ten neighbors N(q)∖Q. Every point outside N[q] corresponds to its two nonmate parents in N(q), and each nonmate pair in N(q) has exactly one such remote point (its other common neighbor besides q). In particular the six pairs from Q determine six **different** remote sites R_Q with d_Q=2: a remote point has just two q-parents. Among the 84 remote sites the parent-count pools d_Q=0,1,2 have sizes 42,36,6.

## Moving the secondary positive, including both potential doubles

Let p be the positive of b other than q and x that of a other than q, and assume p≠x. Both are nonneighbors of q. Write i=−a_p, j=−b_x in {0,1}, k=i+j, ε=1_(p~x), and ℓ=s−k. Define C=N_a∩N_b where N_a,N_b are negative sets, L=N_a∖C and R=N_b∖C. The two exclusive-negative sets have size ℓ−1 each. The weighted positive and negative shores of the difference are respectively P=1_L+e_p, X=1_R+e_x, with g=P−X; a double occurs exactly when the corresponding positive root lies in the opposite field's negative set. The shores are disjoint vectors, each of mass ℓ. Their squared norms are ℓ+2i and ℓ+2j, as follows either by direct counting or from g²=2s. Put
```
e_+ = P^T A P/2 = e(L)+d_L(p),
e_- = X^T A X/2 = e(R)+d_R(x),       ē = (e_++e_-)/2 .
```
The equation Ag=−4g gives e_+−e_-=4(j−i), hence ē is an integer. The common negatives are ten near q and D=C∖N(q) of size 26−s+k far away. Set δ=d_L(p)+d_R(x); n_r=|{y∈D:d_Q(y)=r}|; Lmiss=|R_Q∖D|; J0=|{y∈D:y sees neither p nor x}|; and Cleft=(2−ε)−|D∩N(p)∩N(x)|≥0.

Two exact nonnegative budgets are
```
e(D)+δ+n0+Lmiss =20−s−k+ē+ε,
ē=3(s−20)−5k+2ε+e(D)+d_Q(p)+d_Q(x)+J0+Cleft+2n0+n1.
```
Thus even an isolated medium-cost switch must satisfy these restrictions; no repeated line or repeated transverse corner is being assumed.

Here are the edge counts. Every y∈L is negative in a, far from q, and every y∈R is negative in b and far from q. The eigen-equations on L and R give respectively
```
d_D(y)=d_Q(y)+1_(y~x)−d_L(y),   d_D(y)=d_Q(y)+1_(y~p)−d_R(y).
```
At p,x the same equations in the field where they are nonpositive give
```
d_D(p)=4−4i+ε+d_Q(p)−d_L(p);
d_D(x)=4−4j+ε+d_Q(x)−d_R(x).
```
For y∈D one has d_L(y)=d_Q(y)+1_(y~x)−d_D(y) and d_R(y)=d_Q(y)+1_(y~p)−d_D(y). For y∈Q the two values are 6+1_(y~x)−d_D(y) and 6+1_(y~p)−d_D(y): q is a positive neighbor and the matching mate a common negative. Count the edges from D to L∪R both from D and from L∪R and substitute the Q formulas. This gives
```
4(e(D,Q)−e(D))=48+d_Q(p)+d_Q(x)+d_L(x)+d_R(p)
                −2(e(L)+e(R))−d_D(p)−d_D(x).
```
On the two changed roots, Ag=−4g yields d_R(p)=d_L(p)+4+4i−ε and d_L(x)=d_R(x)+4+4j−ε. Consequently e(D,Q)−e(D)=12+2k−ε+δ−ē. Since e(D,Q)=|D|−n0+6−Lmiss, this proves the first budget. Also
```
δ = s−20−5k+3ε+d_Q(p)+d_Q(x)+J0+Cleft,
n0+Lmiss=s−20−k+2n0+n1 .
```
These two substitutions give the second budget.

### A separate upper bound from an actual midpoint

The weighted midpoint c=a−(A P−3X−1) is unchanged when the two inputs and two shores are interchanged, since (A+3I)g=−g. It has charge ℓ−6. In detail, P^T A X=4(ℓ+2i)+2e_+, a·P=1−ℓ−i, a·X=1+j; substitution in A²=12I−A+2J gives
```
||A P−3X−1||²=2ℓ²−25ℓ+99+4i−10j−14ē,
a·(A P−3X−1)=26−2ℓ+4i−3j,
c²=2ℓ²−21ℓ+84−4k−14ē.
```
Blindness gives c_q=2. The field c−d_q has charge ℓ−7 and squared norm 2ℓ²−25ℓ+103−4k−14ē. Adding n·1 changes the charge to ℓ−7−9n and the squared norm by −22n(ℓ−7)+99n². Use the integer charge floor |11 times charge| and the established short neutral/charge-one floors when applicable. For instance at s=18 and k=0,1,2 one obtains ē≤9,7,6 respectively: n=1 gives charges 2,1,0 and costs 158−14ē,131−14ē,108−14ē. The charge-one floor is 21; a neutral vector in the last case has cost congruent to 10 mod 14, so cannot be zero and has cost at least 14. These are necessary bounds, not assertions that all intermediate values occur.

At s=18 with unit independent shores (k=0,ē=0), ε=1 is impossible: p,x would each have ≥5 neighbors in the eight-point D and then share ≥2 of them despite being adjacent. Hence ε=0, e(D)+n0+Lmiss=2. At least four of the six explicitly prescribed Q-pair sites are in D, e(D)≤2, and the other defects share the same budget. For s=20,k=ē=0 the second identity forces ε=0, and the first says D is exactly all six Q-pair sites and is independent. In fact p and x each see four of them, forming two different 4-cycles on the four Q-parent labels: their D neighborhoods have size four by the displayed D(p),D(x) formula and d_Q(p)=d_Q(x)=0. Each Q vertex can see at most two of these through either p or x since it is nonadjacent to both; the eight parent incidences force each Q vertex to occur twice in either four-edge set. Their cycles are different by the common-neighbor cap. At s≥21 no unit, independent-shore switch moving a secondary positive can occur at this genuine common slot, by ē≥3(s−20)+2ε. Without independence or with doubles this corollary does not apply.

## Same two positives

If the unchanged second positive is p, the nonzero switch has no doubles. Its signed shores U,V each have s vertices and e(U)=e(V)=e. Here |D|=25−s. Let h_p=d_U(p)=d_V(p); the value p is on neither shore and is not adjacent to q. Counting as above gives a different identity
```
e(D)+h_p+n0+Lmiss = 23−s+e.
```
To see this directly, the two shore equations imply Σ_(z∈D)h(z)=Σ_(z∈Q)h(z)−2e+h_p. A far common negative z has h(z)=d_Q(z)+1_(z~p)−d_D(z), while a Q-site has h(z)=6+1_(z~p)−d_D(z). The positive p has d_D(p)=8−h_p+d_Q(p). Substitution gives e(D,Q)−e(D)=8−e+h_p, as required. The existing symmetric midpoint on this face has (c−d_q)²=2s²−25s+89−14e and charge s−7. The different-positive formula must not be substituted with p=x.

## Individual-root decoding before using a shell as supply

Let H=a+b−S_q be the actual neutral complementary direction of cost 76−2s. Conversely start with an actual integral neutral H of that cost, a root q, and its required near signature (0 at q, −1 on the four independent Q, +1 on their mates, zero on the six others). In the remote zone u(y)=H(y)−d_Q(y) equals a(y)+b(y) in any realization because S_q(y)=−d_Q(y). This alone determines all far common negatives D={u=−2}. In the moving-positive case there is no remote u=+2, and all 2−k remote entries +1 are simple moving roots. Each doubled moving root must be selected from u=0. In the same-positive case there is exactly one remote +2, the unchanged positive p, and no +1. Reject any incompatible integer value, cardinality or eigenspace cost.

For a candidate choice of secondary roots construct the prospective support S of g. In the moving case it consists of all remote u=−1 sites and the two roots p,x; at the two roots the absolute weights w_y are 1+i,1+j and elsewhere on S one. In the unchanged case S={u=−1}, with all weights one. The total **weighted** number of induced edges is
```
w^T A[S,S] w /2 = 4s+4ē
```
because the signed field has g^T A g=−8s. Thus ē itself is computable from the proposed rooted H without choosing a switch orientation. In the same-positive case read h_p=|N(p)∩S|/2; in both cases the relevant boxed defect test, e(D), all Q-pair sites, and the midpoint upper cost are accessible using the physical graph and this one candidate. In particular n0(D) equals the number of remote entries H=−2 (also for the weighted case) and n1(D)=|{y outside N[q]:d_Q(y)=1,H(y)=−1}|.

For an exact test, retain only sign vectors v on S with |v_y|=w_y, with the specified signs at changing positives, and with
```
(4I + A[S,S])v=0 .
```
This **local principal** equation suffices for the zero extension to be a genuine neutral −4 field: 4I+A is real positive semidefinite, so zero quadratic energy implies that the whole matrix kills the extension. One may first reject a nonsingular principal block, or a support vertex of weighted degree below 4w_y. Given such a signed g take a,b=(H+S_q∓g)/2 and check both have unit entries, cost 37, the specified two positive sites, and any additional second-root eligibility required by the selected basis. Their charge-three equations follow from those of H,S_q and g. Conversely every true pair passes and is obtained in this way. A direct full-integer matrix kernel, or a principal nonsingularity witness over a small prime as a one-way rejector, requires at most 2s sites (at most 36 at radius 18). This is an exact individual-invoice test for a proposed graph and actual H, not a way to count all H without a graph.

In particular for the same fixed untrimmed cross-root basis, E_s is bounded by the number of **actually rooted** (H,q) passing these necessary tests, or the exact decoding test, with the one globally assigned q-baseline if known. No extra factor per possible p,x or sign is needed: every (H,q) fixes its near signature, hence the assigned baseline, then its unique possible surplus partner. These are admissible substitutions in the complete-mixed receipt lower bound, including the true multiple-anchor increment of 71770d90. The physical distribution of these qualified individual flags has not been globally bounded below the necessary demand. Treating raw shells in the tens of millions as though every member passes the test would discard precisely the new restrictions.
