# Disjoint true-129 pairs with bounded ordinary difference norm

Zhang, Yongxian

Same remaining rank-38 seven-type face and raw 335 correction as in the 97,651 vertex-cover theorem. There are **at least 13,714 vertex-disjoint pairs of true 129s with the same isolated-positive star and actual ordinary squared difference ≤52**. At squared difference ≤50, there are at least **13,136 disjoint pairs**. These are ordinary h=f−g bounds, not bounds on its translate or on the number of distinct h. With a choice between two nonzero orthogonal witnesses, an even larger matching is forced as detailed below.

For clarity, an edge in each of these simple graphs means there is at least one qualifying star and witness. Distinct edges of the asserted matching do not reuse an original 129 field. Let C be any vertex cover for a chosen edge property, and let K' be an upper bound for the total number of isolated signed-root flags on fields outside C. As before
\[
 |C|\ge U-2U_4/3-K'/3 \ge U-\tfrac{20}3G335-K'/3;
\]
the previously certified exact floor expression is strictly greater than 196749.08850. The endpoint cover of a maximal matching has size twice the matching size.

At an isolated positive root p the prescribed six negative neighbors R include k complete matching edges, s=6−2k singly negative edges and k+1 entirely zero edges. For k=0,1,2,3 there are respectively 448,1680,840,35 masks per root. For two fields sharing this signed star put h=f−g and j=f+g+1+d_p+D_R. These are integral neutral fields with h⊥j and ||h||²+||j||²=94−14k. Indeed B=1+d_p+D_R has square 106−14k by the station Gram on p∪R, and B·f=B·g=−32. Thus 2f+B,2g+B both have square 94−14k, giving the identity. h is nonzero, j(p)=0, and on the link j is +1,−1 on each of the s singleton axes (the + at the old negative) and zero elsewhere. In particular j≠0 for k<3. If k=2, j cannot have norm 14: every nonzero neutral norm-14 field is signed unit and has height at most one at its zero sites. For example the positive pair budget is m(m−7)=0 for m=7 in the ordinary blind-set identity. Since neutral norms are even and ≥14 when nonzero, **k=2 gives ||h||²≤50**, and equality gives genuine 016 j with the four signed neighbors at p forming two entire matching edges. k=3 always gives ||h||²≤52; if j≠0 it gives ≤38 and otherwise, for fixed f, its partner g=−f−B is unique.

**Exact affine bound.** Center f by 1/9, so v=f+1/9 lies in the −4 eigenspace with squared norm 250/9. Write μ for the common minimum-norm affine star center in the uncentered coordinates. Projection onto the image of the fourteen neighbor-coordinate evaluations gives residual squared radius (73−7k)/4. To verify this without a numerical solve, let Q=27I−9A+J so Q/63 is the spectral projector. The three eigenvalues of the fourteen-seat principal Q_N on within-mate differences, mate-constant contrasts, and constants are 36,18,32. If r_a∈{0,1} indicates whether seat a is in R, then
\[
 (Q_N^{-1}v_N)_a=(1-3r_a-r_{a'})/72
\]
where a' is its mate. This follows directly by multiplying by Q_N. The residual norm is \(250/9-63 v_N^TQ_N^{-1}v_N=(73-7k)/4\); for example Σr_a=6 and Σr_a r_{a'}=2k. The value at p is already fixed by the neighbor sum. Each of the 84 outside vertices x is uniquely labeled by its two parents a,b on distinct axes: two non-mate neighbors of p have exactly one other common neighbor, and each nonneighbor of p has exactly two common neighbors with p. On x the uncentered projection is
\[
 \mu_x=(u_a+u_b-4)/8,\quad u_a=3r_a+r_{a'}.
\]
Indeed \(Q_{xN}Q_N^{-1}v_N−1/9\) uses the row 1−9·1_{a,b}. The sum of μ on the exterior is −6, as it is for each f.

For n fields in a bin,
\[
 \sum_{i<j}\|f_i-f_j\|^2
  =n^2(73-7k)/4-\big\|\sum_i(f_i-\mu)\big\|^2 .
\]
The last term is bounded below by rounding the 84 coordinates of nμ to integers with their fixed total −6n. Take the floor in each coordinate and raise the required number of entries by one in increasing order of incremental squared cost. This is the exact minimum for the unconstrained integer sums since increments are monotone and the target is the sum of the reals. No assertion that the minimizer comes from fields is needed. For the caps below the only rounding improvement essential for threshold 52 is k=0,n=3: rounding costs 21/4, giving total squared distance at most 159, less than 3×54. The attached few-line standalone verifier also checks all other referenced thresholds.

**Independent-set capacities by signed-star type.** Entries are upper bounds on numbers of fields from *one* bin outside the specified edge graph.
|qualifying property|k0|k1|k2|k3| total K' |minimum vertex cover|minimum matching|
|---|---:|---:|---:|---:|---:|---:|---:|
|actual h squared ≤52|2|2|1|1|507969|27427|13714|
|actual h squared ≤50|2|2|1|2|511434|26272|13136|
|nonzero h or j squared ≤46|1|1|1|2|300762|96496|48248|
|nonzero h or j squared ≤44|4|1|1|2|433818|52144|26072|
|nonzero h or j squared ≤42|5|1|1|2|478170|37360|18680|
|nonzero h or j squared ≤40|7|1|1|2|566874|7792|3896|

Explanation of the ordinary rows: for k=0 the squared-distance average for 3 members is ≤53 (so two suffice if all distances ≥54), and for 4 it is ≤143/3<52. More strongly, for three actual fields in one signed star the integral charge-one field g=f1+f2+f3+B has square 175−14k−Σ_{i<j}||f_i−f_j||²: expand using B·f_i=−32, ||B||²=106−14k and ||Σ f_i||²=261−Σ||f_i−f_j||². Every integral charge-one field has square at least 21: at square ≤19 its defect Σx(x+1) is ≤8. A +2 pivot translates by −d_x to a neutral field of norm ≤10, impossible (zero would make the original a station of norm 23). Greater positive values already cost >8. A negative entry ≤−2 needs positive neighbor sum ≥6 by the eigenrow, impossible as at most three positive units remain. For a unit field with P≤4 positives there are P+11 negatives, each seeing at least two positives; hence P+11≤2·binom(P,2), false for P≤4. This uses only the neutral floor 14 and common-neighbor cap 2. Thus three fields at k=0 could not all have squared difference at least 52, since g would have square at most 19. This yields cap 2 also at ordinary cutoff 50. For k=1 a triple has average at most 95/2<52. For k=2 the absolute bound 50 and k=3 the bound and unique antipode above give the displayed caps. For the two-witness rows k=1,2 have sum ≤80 with both nonzero; k=3 failed pairs can only be its unique antipode. At k=0 any pair has sum 94, and the smaller of the two nonzero even norms is ≤46. For thresholds 44,42,40 an independent set would have all ordinary squared distances ≥46,44,42 respectively. The rounded distance bounds on 5,6,8 fields respectively show the capacities 4,5,7. Finally K' is 99 times the dot product of the first four columns with (448,1680,840,35). Subtract K'/3 from the *unrounded* rational 335 certificate before taking the ceiling. The sets of disjoint edges in different rows may overlap; their counts are not additive.

**Residual condition at ordinary cutoff 46.** If there is no actual difference of squared norm ≤46 inside a bin, k=0 has at most three fields (four give average 143/3<48), k=1 at most two (three give average 95/2<48), and k=3 at most two. At k=2 the only possible larger-than-46 differences have square 50: 48 would give a nonzero norm-18 j, excluded on this face. If two fields occupy such a bin, their j is therefore an ordinary 016 whose p is height two and whose two P–N edges are both matched there. The elementary sphere bound gives at most two fields since a k=2 triple has average 251/6<48. Defining M as the total of these two-complete-edge high sites over *oriented* 016 fields, at most 10M such exceptional bins can appear (at j,p the singleton negative seats R are the two j-positives in the link, and the other two whole negative edges are selected from five axes). Thus for the actual ≤46 difference graph alone,
\[
 |C|\ \ge\ U-\tfrac{20}3G335-
 (555786+\min(83160,10M))/3 .
\]
This last inequality is symbolic only; no small whole-face upper bound for M is assumed.

Independent exact replay: the prior six rows and revised ordinary ≤50 capacity row were reproduced by a fresh root-side execution of the exact rational checker. The three-field charge-one argument was checked algebraically; different matching bounds need not be disjoint.
