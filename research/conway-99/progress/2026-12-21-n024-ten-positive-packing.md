# Distinct norm-24 fields share at most ten positive sites

Zhang, Yongxian

In any SRG(99,14,1,2), each eleven-set is contained in the positive shore of at most one oriented unit neutral field of cost 24. Equivalently, distinct positive twelve-shores intersect in at most ten vertices; the same holds for the negative shores. There are no rank, marking-absence or independent-shore assumptions. The theorem concerns physical fields, not just those in one extension, and does not exclude the whole 024 family.

**Budgets for one field.** Write f=1_P−1_N, Af=−4f, |P|=|N|=12, and Z the 75 other sites. All integral neutral fields of this cost are unit. The two sign shores induce matchings by the [all-rank raw-133 double profile](2026-12-21-raw133-double-profile.md) (alternatively, the three-site path station shift to raw 335). Their common number of edges is e: each signed point has four more opposite-sign than same-sign neighbors. On Z put h=A1_P=A1_N, and H_j=|{z∈Z:h(z)=j}|. Globally d=A1_P satisfies Ad=12·1_P−d+24·1. For z∈Z, each of its h(z) negative neighbors contributes at least 4 to (Ad)(z), whence 24−h(z)≥4h(z), so h≤4.

The P–Z edge count is 120−4e. Each positive pair has two common neighbors, except for the e edges with one. Their contributions within P vanish because P is a matching. The negative sites have P-degrees 4 (12−2e times) and 5 (2e times). Hence
```
Σ_Z h=120−4e,   Σ_Z binom(h,2)=132−e−6(12−2e)−10·2e=60−9e,
H0+H3+3H4=Σ_Z (h−1)(h−2)/2=15−5e.
```
These identities also give e≤3.

**Equal positives.** If two fields have the same P, every new negative must be among the H4 sites of the old field. Hence at most five negatives change each way; a nonzero difference would be a neutral vector of cost at most ten, below the nonzero minimum 14. This rederives the n=12 case of the stronger prior half-shore uniqueness theorem.

**One variable positive.** Write P_f=C∪{a}, P_g=C∪{b} with |C|=11. Every P_f vertex sees at most two P_g vertices (at most one in P_f by the matching, and the one new b), so cannot be in N_g, where at least four P_g neighbors are required. The reverse clash is likewise impossible. The difference is therefore unit; if s negatives change each way its cost is 2t with t=s+1≥7.

Each of the s new negatives of g was an f-zero with height at least 3, because only b was added to P. Every one at height 3 must meet b; there are at most five such sites, since b has at most five negative neighbors in g. Thus
```
s ≤ H4+min(H3,5),     H3+3H4 ≤ 15−5e_f.
```
If e_f≥1 the right side in the second bound is at most ten, so the maximum possible s is six (check H4=0,1,2,3). The same applies if e_g≥1 by reversal. Hence t=7 in any nonindependent case. If both shores are independent, b has only four negative neighbors in g, improving the first bound to H4+min(H3,4); with anomaly at most 15 its maximum is seven (H4=0,…,5). Thus t∈{7,8} exhausts all cases.

**Exclude both remaining differences.** The two shores of a norm-14 difference are independent and 4-regular across, with exterior heights at most one; for norm 16 the same structural statement holds with exterior heights at most two. Here exterior height η means the common number of neighbors on either difference shore. For completeness the norm-14 statement follows by pair quota: seven negative sites each with ≥4 positive neighbors use all 42 positive-pair common-neighbor slots. For norm 16, a same-sign edge would require its endpoints each to have ≥5 opposite neighbors, at most one shared, impossible with only eight. For the 4-regular cross matrix B of size eight write D_ij=2−(BBᵀ)_ij off the diagonal and D_ii=0. D is a loopless degree-two multigraph and BBᵀ=2J+2I−D. For any component of size m, the eight coordinates of Bᵀ1_component sum to 4m and have square sum 2m². Equality in Cauchy forces every coordinate to be m/2, so every component is even. A common exterior neighbor of three positive sites would exhaust all three pair slots between them in D, forming an odd triangle component. This proves η≤2. This short proof is also in [the norm-16 height profile](2026-12-21-neutral-half-shore-packing.md).

Let U be the full support of the difference. On U the original f takes value +1 on a, and −1 on precisely s=t−1 exclusive negatives, for total 2−t. Summing Af=−4f over U and counting the U-neighbors instead gives
```
−4(2−t)=4(2−t)+2Σ_{v outside U} η(v) f(v),
i.e. Σ_ext η f=4(t−2).
```
There are only 11 positive sites outside U. At t=7 the left side is at most 11 rather than 20; at t=8 it is at most 22 rather than 24. Both are impossible. No classification of an angle-17 pair is needed. In particular the two-site additions that complete a fixed positive ten-set are pairwise disjoint, without an assertion of their existence.