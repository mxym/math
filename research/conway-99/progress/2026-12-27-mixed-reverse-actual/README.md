# Reverse pricing the genuine 125/127 mixed bank

Zhang, Yongxian. Work on the two rank-38, genuine-125 fourth supports without genuine 018, 026 or 230. The theorem is about **the same distinct outputs** from [the mixed-bank theorem](https://github.com/mxym/math/commit/fea603f674ca1378c6797e22268a202fe6213541), not unrestricted populations of all 125s/127s. No global exclusion is claimed.

Write D for the unoriented genuine 016 population, b_i for the number of unordered distinct pairs of absolute inner product i. Retain the published classes O0,O2,Z of product-zero pairs, K0,K1,K2 of product-one pairs with respectively 0,1,2 opposed sites in the acute orientation, and C for physical edge quartets. Then I=K1+2K2−4C, P=4Z−2C. Write a,r at each actual nonedge for its same-/opposite-shore 016 occupancies, where r≤2. Let n2 count the r=2 nonedges; X=Σar, V=Σ_p binom(k_p,2) with k_p the number through p; E_small=sum over all physical edges of the number of product-1 and product-2 016 pairs through that edge (with multiplicity per actual edge).
Set H=Σ binom(a−r,2) where binom(x,2)=x(x−1)/2 for **all integer x, including negatives**. Thus H≥0.

**Exact reverse mixed-bank balance, both supports:**

    4I+3P = V+64D−b1−4O2−2E_small−22C−2H.

Proof. For an acutely oriented pair of fields tabulate the sizes i,j of its two aligned cells (++,−−) and k,l of its opposed cells (+−,−+). Its V contribution is i+j+k+l, to X it contributes (i+j)(k+l); aligned–opposed site pairs are never physical edges, since in one field both sites have the same sign. Its contribution to Ca=Σ binom(a,2) is Σbinom(cell,2) as both shores are independent. The opportunity for an opposite/opposite site pair is ij+kl; these pairs are partitioned exactly between n2 and actual common edges. At |angle|=4 all four of these pairs are actual edges of the physical common square ([square-only proof](https://github.com/mxym/math/commit/1e813dcd2bd4c5ca5d7f6944e7f0b9f66c20cade)); for Z both common opposite/opposite pairs are physical edges. The other zero classes have none. Therefore n2+E_small is the sum of ij+kl only over |angle|=1,2. The older signed cell classification cited in the mixed-bank theorem is enough. Up to permuting signs, we get:

|class|V|X|Ca|n2+E_small|b1|O2|
|---|---:|---:|---:|---:|---:|---:|
|O0|0|0|0|0|0|0|
|O2|2|1|0|0|0|1|
|Z|4|4|0|0|0|0|
|K0|1|0|0|0|1|0|
|K1 (same-sign aligned sites)|3|2|1|0|1|0|
|K1 (mixed aligned sites)|3|2|0|1|1|0|
|K2|5|6|1|3|1|0|
|b2|2|0|0|1|0|0|
|b4|4|0|2|0|0|0|

The signed polynomial identity at each nonedge gives H=Ca+n2+32D−X since Σr=32D. In each row V−b1−4O2+2X−2Ca−2(n2+E_small) returns 0,0,12,0,4,4,8,0,0, respectively. Thus its sum is 4K1+8K2+12Z=4I+3P+22C, proving the formula. All debits are for genuine graph objects. In particular the sign of −2H is not a continuum inequality.

**Scope.** For k_p≤m, V≤floor(16D/m) binom(m,2)+binom(16D modulo m,2)≤8(m−1)D by convexity. The universal m=42 gives a two-support upper 4I+3P≤392D−b1, with all displayed nonnegative debits retainable. Only **no 228** is covered by [m=23](https://github.com/mxym/math/commit/b29075935da79a84f3aacc87da271a3d259842cd), the published odd-deficit D≤141 (99·23−16D≥9). Its simpler upper is 240D−b1, again before debits.

This upper and the earlier lower bracket the **same** bank; they cannot be added as separate reimbursements. In particular the earlier lower 45132 at D=259 is disputed by neither bound: that no-228 endpoint has subsequently been excluded. The currently certified upper does not meet a contradictory lower over all remaining D.

## The numerical *actual* ceilings (no 228 only)

In the no-228 case C=K2=K1s=0, I=K1 and P=4Z. In particular P and 4I+3P are multiples of four. An exact simultaneous envelope on the original 221 inventory coordinates augmented by I,P,O2 and 18 nonedge counts gives

    4I+3P≤32128,    P≤9660,    I+P≤10213,    I≤6357.

These are four distinct dual objectives in the same physical relaxation; the stated numbers need not be jointly attainable. The rational unrounded upper values start 32131.129…, 9663.625…, 10213.129…, 6357.818…. Fractions, not those decimals, are checked in the replay. In particular the lower bounds for the *entire* genuine 125 population are not lower bounds for the subpopulation I.

Here are **all additional fact types actually used by the four receipts**. Write x[a,r] for the number of nonedges of the indicated occupancies. There are 4158 nonedges. One native 016 contributes 56 same-shore nonedges and 32 opposite-shore nonedges, including sixteen unique half-diagonals; any other occupied same-shore diagonal is on exactly one physical full square with at most five sources. A half-diagonal has a=1 and cannot also be full (see the [no-228 reciprocal-slot analysis](https://github.com/mxym/math/commit/cf5b8b29dee3a1599e7b8fc2700b0b83eee2ff1a)). Thus 0≤a≤5, 0≤r≤2, and Σ_r x[1,r]≥16D. All x≥0, Σx=4158, Σax=56D, Σrx=32D. By the table above, Σarx=O2+P+2I and Σbinom(a,2)x=2b4. Also I≤b1, V=b1+2b2+4b4+P+2I+2O2≤176D. We have n2=Σ_a x[a,2]≤b2+I from the n2+E_small column, and n2≤2L022+I: the [inverse theorem for 022](https://github.com/mxym/math/commit/d76a77889a52210176e72e2d62c6d7365e840d4a) caps opposite-nonedge b2 tickets by twice the unoriented genuine 022 inventory, and any other such overlap here is an actual K1d counted in I. As usual I,P,O2≥0. These constraints and D≤141 on this support suffice, with the named rows from the pinned atlas. Each certificate is checked on all 242 coordinates; no optimizer, package install or rounding tolerance is used. The numerical receipts use V and the pairwise signed decompositions; they do **not** presume an independent allowance for the nonnegative debits in the boxed two-support balance.

Replay: `python3 -IB reverse.py LOADER INPUT_ZIP BASE_PY REPLAY_TAR_GZ JOINT_B64 prices.json`. Reuse exactly the five hash-pinned inputs from the [original high-D price](https://github.com/mxym/math/commit/977f1d90639e3a896f8ae4c12a12f7b7d7754430), in that order. This is a reverse supply certificate, **not** a contradiction or a rank-38 exclusion.

Independent cold replay: four 242-coordinate certificates all passed with the stated bounds; row counts (97/64, 97/64, 95/65, 20/5) in the order 4I+3P, P, I+P, I.
