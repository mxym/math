# Pure angle-four contacts of ordinary 016s must be whole squares

Zhang, Yongxian. Work on the two rank-38 fourth supports containing true 125 and no true 230 (in particular no true 018,026). **The one-edge four-contact is impossible even if true 228 is present.** The earlier two-star exclusion then leaves only an entire physical square as the common induced graph at angle four. Consequently **D≤173 without 228, D≤183 allowing 228**, where D is the whole graph's ordinary unoriented 016 population. These are genuine upper bounds on two supports, not closures of either support or of rank 38.

## Two true 121s that must simultaneously exist

Use the notation of [the complete two-core census](https://github.com/mxym/math/commit/13ccee04b96641d427f959e216b206ccfec3aaa4). Let f,g be the ordinary lines oriented to agree on the four sites: p,b positive, q,y negative, and pq is the only edge. Write d_i=(3I−A)e_i. Let W=d_b−d_y−f−g and
```
Y=d_q−W,                    V=d_p+W .
```
They are integral charge-one, squared norm 21. Indeed W has charge 0 and squared norm 26: ||d_b−d_y||²=42, ||f+g||²=40, and (d_b−d_y)·(f+g)=28. W(p)=−2 and W(q)=2. The station formula for charge c, d_i·T=7T(i)+2c, gives the two norm-21 calculations directly. Every raw 121 is signed-unit: a +2 or larger would give a nonzero neutral field of squared norm at most 12 by subtracting d_i, below the neutral minimum 14; a −2 or smaller would give a charge-two field of squared norm at most 20 after adding d_i, below the charge-two minimum 22. For the positive double, charge-zero and norm zero would force T=d_i, inconsistent with squared norm 21. Thus Y,V are genuine. Both have the true positive edge pq; y is an additional positive of Y and b is an additional positive of V. Their sum is exactly d_p+d_q.

For completeness each true 121 has five positive and sixteen negative sites. If E_+,E_- are the induced edge counts on these shores, the −4 field equation with charge one gives E_+=1+E_-. At a negative site with d negative neighbors there are 2+d positive neighbors. Summing binom(2+d,2)≥1+2d over the 16 negatives yields at least 16+4E_- positive pair common-neighbor flags, whereas there are only 20−E_+ flags in the whole graph. This forces E_+=1,E_-=0. The edge roots each see seven negatives; every negative sees two positives. The pair pq has exactly one common negative; each pair of an edge root and one of the other three positives has **two** distinct common negatives (all three pairs at that root must attain the codegree limit to supply its seven). Each pair among the three isolated positives has one common negative and one neutral: at each isolated positive its six negative neighbors have four incidences already fixed with the edge roots, leaving a degree-two multigraph on three isolated sites, necessarily a triangle with multiplicity one on each pair. Any zero sees ≤3 positive sites, because if it sees either edge root it cannot see any other positive.

## Complete 28-station screen

The previous complete incidence propagation excluded the (3,3) and (2,3) square-count cases. The supplied verifier regenerates the complete remaining **3,600** rooted (2,2) boards. The common-root tuple (p,q,b,y) is (3,14,0,15) in each named standard core; the verifier confirms it is in the correct true symmetry class. Only true core automorphisms and an exchange of the two sources are used. The vectors Y,V on these 28 vertices are calculable from the full glued adjacency. An exterior vertex is represented by its mask on both 016 cores. Among the 113 admissible balanced single-core masks there are exactly 3,477 matching pairs of masks on the four shared sites, before restricting by the particular board.

Every allowed exterior mask respects the graph codegrees with the named vertices, the independence of height-two exterior sites for either ordinary axis, and the two 121s' signs. On an exterior x the 121 values are
```
Y(x)=−a_q+a_b−a_y,         V(x)=−a_p−a_q−Y(x)
```
for the indicated mask bits a. Both values must be signed-unit, no negative may see a negative site of its own 121, and neither can have another positive edge. The necessary equations for the 71 exterior columns are, in the frozen row order: the total 71; 28 degree remainders; the 378 unordered-pair codegrees 2−A_ij−(A²)_ij; and the two signed populations still missing for each of Y,V. Zero right sides of nonnegative rows eliminate every column using that row. A positive right side on an empty row is an immediate integer contradiction. Additional strict receipts are integer row combinations with nonnegative value on every remaining column and strictly negative value on the prescribed right side. No optimization software is needed to check these.

* 2,095 boards violate the 121 signs, support populations or induced shore degrees on the 28 named sites.
* 1,307 have an impossible positive row on the first exterior shell.
* 195 are separated by the supplied exact prices on the 411 rows.
* Precisely **3** remain after this first stage. The first stage alone is not enough: these three even have feasible fractional exterior marginals in the corresponding relaxation.

## Naming the four missing positive stations

On each of the three boards only p,q and y (respectively b) are positive on the 28-site part of Y (respectively V). Name the two missing positives of Y as X1,X2 and the two of V as Z1,Z2. They are distinct. For instance Y(X)=1 and V(X)=−a_p−a_q−1 forces V(X)=−1 and no adjacency to either edge root. Further Y(X)=1 forces each X adjacent to b and not y; likewise each Z is Y-negative, adjacent to y and not b. A Z must have exactly two Y-positive neighbors and can see only y,X1,X2; similarly an X sees b and exactly one Z. Hence the off-board adjacencies form a **perfect matching** between the two pairs, with no in-pair edges. Enumerating ordered matching possibilities, or both assignments to a fixed pair of labeled Xs, is therefore complete.

For the three boards the complete 121 pair-neighborhood rules above leave exactly eight possible masks on the old 28 vertices for each of the two positive roles. Pairs of equal masks are included (with replacement, since the stations are distinct but their projected masks need not be). For a proposed new positive, every one of its common neighbors with either edge root must be negative; with its isolated named positive it may have at most one common negative and one common zero. Enforcing the real codegree and actual 121 neighborhood counts on the resulting 32-station graphs leaves **12+16+12=40** named completions. The names and matching orientations are retained explicitly.

Each of the other 67 exterior vertices extends an allowed old mask by four bits, now without any positive 121 coordinates left outside. If it is negative it must see precisely two of that 121's five positives and no negatives. If it is zero it can see at most 2+#positive neighbors among already named negatives, by the field equation. All station degree/codegree caps and both ordinary axes' independent height-two rules remain in force. Besides the 32 degrees, 496 codegrees, and total 67, the exact 551-row system includes for each 121 its remaining negative population and the remaining number of negative common neighbors for each of its ten distinct positive pairs (the required counts were proved above). Checking all surviving columns yields:

* 33 named completions have a positive row with no eligible column.
* The last 7 are strictly impossible. Each complete integer receipt has just **five coefficients ±1** and evaluates to −2 on the required row totals and nonnegatively on every eligible column.

No 28- or 32-station completion survives; these are exhaustive logical tests of these two 016s in a 99-vertex graph, not a declaration that every fractional marginal extends.

## Consequences on the two full supports

At a graph nonedge p,q orient all fields using it on the same shore positively. There are s full-square fields and k singleton fields using one of its two actual common caps. Two full fields share the same actual square. Every pair involving at least one singleton, when it exists, now cannot have angular four; in the no230/no026 fourth palette, two common positive sites force either a square four-product or an invoiced one-pair of type K1s or K2 (the latter types have exactly one agreement sign cell of size two and no opposed cell of size two). Thus every such exceptional pair is charged only at its unique same-sign double-agreement nonedge. In particular, across the actual graph,
```
sum_nonedge [binom(k,2)+ks] ≤ K1s+K2 ≤ U .
```
The last inequality is the published [joint true-228 invoice](https://github.com/mxym/math/commit/93aaccdd86bb0b1eb705932c91d7e4bb995c30e6). The sum need not equal U. The true full-square limit s≤5 holds on both supports. With k≥0, 0≤s≤5 one always has k+s/5≤1+binom(k,2)+ks. The 16 singleton and 40 full diagonal incidences of each ordinary 016 therefore give
```
24D = 16D+40D/5 ≤ 4158+U .
```
At U=0 this is D≤173. More strongly at all D in the other support the [original 221-coordinate upper receipt](https://github.com/mxym/math/commit/d0025f380a48ca4588ce92fcee54ee2ab9e19374) retains its positive 259−D coefficient: U≤C−q(259−D). The exact constants are authenticated in the [weighted-edge paper](https://github.com/mxym/math/commit/fc0ca283587bb587457051e38ea1565fa40bdc09). The resulting exact rational upper bound on D is
```
(4158+C−259q)/(24−q)
 =1540262217157776360202250752540313409122853763136017907364050727451741737/
   8401537871191380630861860953437757517114276032824460646135977876237352
 =183.330985442… .
```
This eliminates D=174…228 on the already narrowed no-228 support and D=184…247 on the already narrowed +228 support. In particular the integer 228 and 125 populations were not spent twice. Possible smaller D and the rest of Conway's problem remain open.

Reproduce with `python3 -IB verify.py shallow.b64 deep.b64` (stock Python, no SAT/LP solver, no NumPy). The original C8 representation and complete inverse pricing are mathematical prerequisites as cited. The two certificate files contain integer row indices and multipliers keyed by the full local masks. Undefined keys, basis mismatches, missing positive columns, failed integer signs, or missing covers prevent the full PASS.