# Actual norm-38 difference axes for double-positive 230 near pairs

Zhang, Yongxian

Let V count positive-charge genuine 230s (four positive and 26 negative sites). Use half squared distance r. In either surviving no-127 support of the first rank-38 entrance, select a maximal matching of 230 pairs that share at least **one** positive site and have r≤18, of size M. Delete its endpoints (only). In the residual family select a maximal matching of pairs sharing **at least two** positive sites with r=19, of size N. The final unmatched family has no common-positive-pair distance ≤19: the first distance range was already absent before stage two. The published [double-positive capacity](https://github.com/mxym/math/commit/2d570c91f3b53b1432a2ef55995adac0f64a82d0) therefore gives
```
                    M+N ≥ 3455 / 3458           (without / with 228).
```
This uses the two successive maximal matchings, not deletion from an old matching with a presumed new covering property.

Let A and B denote the actual unoriented nonunit and unit neutral norm-38 **difference axes**, respectively (one may enlarge either to its actual whole-shell population). Let H count genuine charge-positive 444 fields. All the following inverse bills are rank-free once the residual family has the stated minimum distance for pairs with a common positive site:
```
            N ≤ 20B + A + min(A,1155H).
```
In rank 38 one may replace 1155 by 1100. These are concrete load bounds, not a claim that any of these three shell populations are small enough to contradict M+N.

## Crossing the two representations

Fix one sign of δ and write w_i=v_i−δ for every representation at distance 19 from stage two. Distinct representations cannot share a field: indeed δ²=38 and v_i·δ=19, w_i·δ=−19. For s=r(v_i,v_j)=r(w_i,w_j), the cross distances are
```
                   r(v_i,w_j)=r(w_i,v_j)=19+s.
```
This follows by orthogonality of δ and v_i−v_j. Two arbitrary 230s always have r≤38, since only their eight positive occurrences can enter opposite-sign agreements. At r=38 all eight must be opposite and there can be no same-sign agreement, so their sum is an actual 444: it consists of 44 negatives and no positive entries (its sum is −44 and square 44).

If δ is nonunit, reverse its sign if necessary so it has a positive double. Every v_i is positive there, so s≥19 by the residual property and every cross distance is 38. There cannot be three representations. Pick a common positive site of v_1,w_1 (there are at least two). Two other representations would have to be negative there on *both* their fields to oppose the first pair's positives; the two latter representations would then have a same-sign agreement in a cross pair of distance 38. Thus there are at most two representations. If there are two, their common cross sum
```
                    h=v_1+w_2=v_2+w_1
```
is one genuine 444 with two different unordered antipodal decompositions. These claims need no classification of the number or positions of doubles.

If δ is a unit field, no site can occur as a positive in two of its realizations. On the zero part of δ, a positive site is positive in both members of its pair; on its +1 or −1 part it is positive in only the corresponding member, the opposite member being zero. Thus a reused positive would be positive on the same side of both representations, forcing s≥19 as before. It then meets a positive or zero in a cross pair, instead of the obligatory negative. A norm-38 unit axis has 61 zero positions and 38 single positions. Each inverse pair uses eight positive occurrences counting its internal common sites twice; across different pairs the capacities are two per zero and one per single. Consequently at most floor((122+38)/8)=20 inverse pairs. If restricted to pairs with exactly two common positives, at least four single positions are used per pair, giving the separate bound nine. The 20 bound permits arbitrary mixtures of the intersection sizes.

## Actual 444 refund

For a fixed 444 h and one of its 55 zero sites p, orient each antipodal decomposition h=v+w in the residual family by v(p)=1, if possible. Both orientations cannot occur at p. Its neutral midpoint displacement z=v−h/2 satisfies z²=19, z(p)=1. Distinct such decompositions have distinct v with common positive p, hence z_i·z_j=19−r(v_i,v_j)≤0. For m such decompositions, Z=Σz_i therefore has Z²≤19m. If m=8 then Z is integral, Z(p)=8, its neighbor sum is −32 since AZ=−4Z, and its sum elsewhere is 24. Thus
```
     Z² ≥ 8² + C14(32) + C84(24) = 164 > 152 = 19·8,
```
where Ck is the least integral square sum in k coordinates of prescribed sum (balanced entries). By taking subsets m≤7. For any repeated nonunit δ mark one of its double sites p: it is zero in h, and both decompositions can be oriented positive at p. For fixed h,p and an unordered pair of marked decompositions there is at most one possible unoriented δ with a double at p. Indeed writing z,z' for their displacements oriented positive at p, the two crossing difference axes are z+z' and z−z' up to sign; only the first has a double at p. The repeated axes have z·z'=0. Consequently the total excess from second representations is at most 55·binom(7,2)H =1155H. This remains valid if an axis has several eligible marked sites: choose one deterministically.

At rank 38, seven pairwise orthogonal such z_i are impossible: their mod-7 Gram is 5I of rank seven; the neutral z_i belong to the saturated six-dimensional Gram quotient of the cited double-positive proof, since 2 is invertible at 7. Hence at m=7 at most twenty of the 21 decomposition pairs at p can contribute, giving 1100H. For all the bounds above, using the same δ with opposite input orientation does not pay it twice.

## A low-cost subclass

If a distance-19 pair shares exactly k=3 or 4 positive stations P, let e be the number of physical edges inside P and put D_P=Σ_{p∈P}(3I−A)e_p. Then Q=v+w−D_P has charge 4−k, and its square is
```
       82 + (21k+2k²−14e) − 44k,
```
i.e. 31−14e (k=3) or 22−14e (k=4). For k=3 a unit-charge cost below 21 is impossible. For k=4, at e=1 the square 8 is below the least nonzero neutral cost; at higher e it is negative. Thus both intersections are independent. For k=4 the actual Q is a signed **unit 022** (a double at norm 22 would shift to unit charge ≤17); Q(p)=−1 on all P. For fixed signed Q and P, the pair is unique in the residual family: two different decompositions of D_P+Q at distance 19 have cross half distances adding to 19, but both would be ≥19 on common P. This gives a separate upper bound 2 binom(11,4)L22 for this four-positive subclass. It is an optional physical bill, not a condition that all distance-19 pairs share four positives.

Run `python3 -IB verify.py` for the small integer checks.
