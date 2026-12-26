# An active extra minimum station forces eleven expensive sites if its defect column vanishes modulo two

Zhang, Yongxian

In the selected rank-42 no-Fano determinant-49 N333=412, (M,S)=(0,1) frame suppose E=C, and there is exactly one station p carrying the extra charge-one minimum s (its plane residue is zero). **Assume the actual integer column K_p is nonzero.** If K_p is even in every coordinate, there must be at least **eleven distinct nonneighbors of p** with nonzero plane residues of energies 8,12,16,18. In particular E≥6u+22, where u counts the nonzero plane sites. Conversely if E<6u+22 then K_p/7 is integral but not even: it reduces to a nonzero even binary kernel word of weight at least eight, and the row at p in a primitive real frame cannot be binary-silent.

This applies on the actual E=C=212,u=34,m=1,rank_R K=7 sector **without fixing edge count, triangle count or radial signs**. In that case no even K_p is possible, and the four radial families have silent-site budgets 0,1,2,4, respectively (previously 1,2,3,5). This does not exclude E212 or that entire real-rank sector.

### Proof

Write D=3I−A and K=Δ²−D², with Δ symmetric and its charge-one columns of squared norm 23+ε_i. D²=7D+2J. Write s=Δ_p with squared norm 23, so K_pp=ε_p=0. **K is not assumed positive semidefinite**: it is a difference of two squares, and a zero diagonal need not give a zero column. In the stated 35-site seven-mode application K_p is indeed nonzero: if it vanished, by symmetry the entire rank-seven real image, made of true whole-graph minus-four vectors, would be supported on at most 34 sites, impossible by the [unconditional support theorem](https://github.com/mxym/math/commit/bd1df341a5f7c5cffc498367d474ea1e97b13651). Outside this application nonvanishing is an explicit hypothesis, not an inference from a nonzero diagonal.

By the [station frame](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a), K modulo seven is ΦΦᵀ. Its p-column is zero modulo seven, and AK=−4K. For i≠p,
```
v_i = (Δ_i·s−2)/7 is integral,         K_ip/7 = v_i + A_ip.
```
Every ε_i is one of 0,6,8,10,12,16,18 by E=C and the [radial bounds](https://github.com/mxym/math/commit/2da9b9047b2864545748a0919a253a5f143d1225). The [true charge-two minimum 28](https://github.com/mxym/math/commit/5d4970e88b89f03dcd18ab790810e0c231c65710) applies to Δ_i+s of square 46+ε_i+2Δ_i·s. Also Δ_i−s is a **nonzero** neutral integral field, since p is the unique occurrence of s. The [true neutral minimum is 22, and no neutral square 24 exists](https://github.com/mxym/math/commit/1010bf0318cc35d7c7b7fc9eadec37e2b35d8b25). Thus −9−ε_i/2≤Δ_i·s≤12+ε_i/2. Its required residue 2 modulo seven gives −2≤v_i≤2. If v_i=2 then Δ_i·s=16 and ||Δ_i−s||²=14+ε_i. Thus ε_i=0 or 6 is too small and ε_i=10 would give the forbidden 24: only 8,12,16,18 can pay.

Suppose K_p even. Then z=K_p/14 is a nonzero **integer** minus-four field with z_p=0. At every neighbor i of p we have 2z_i=v_i+1≥−1, and so z_i≥0 by integrality. The eigen-equation at p gives Σ_{i~p}z_i=0, hence each of these neighbors has z_i=0. Elsewhere z_i=v_i/2 is −1,0,1. The entire field is signed unit, and its coordinate sum is zero. Its neutral norm lower bound 22 therefore requires at least eleven positive sites. All are nonneighbors and all require v_i=2, with the stated energies. This proves the claimed bound after charging at least two excess units per costly site. No sign of the quadratic form of K was used.

Finally if p were binary-silent in a saturated basis H of the real image then K=HLHᵀ for an integral matrix L would give an even p-column, contrary to the new criterion. At physical 212 and u=34 the excess is 8, less than 22. Since a silent row requires diagonal divisible by eight, omitting p from the [four physical budgets](https://github.com/mxym/math/commit/bf1937de4c126505f07974a1a7bab144d69f806a) leaves 0,1,2,4. As K_p/7 is a whole integral minus-four field, its nonzero binary reduction automatically has even support and weight ≥8 by the rank-free footprint lemma.

Run `python3 -I -B verify.py` for the exact shell table and the four budget counts.