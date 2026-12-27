# Whole-rank first-use prices at 77–85 from one minimum-cost source star

Zhang, Yongxian

This is an alternative **fixed-founder, full neutral ledger** for a Conway graph at any rank, without any absent-mark assumption. It covers the complete c=81 shell, not just cases without true 018. One can choose a ledger giving
```
                       H81+2H83+2H85 ≤ P26;
```
or a ledger giving the lower cutoff
```
  H77−H77^(24,24) + H79 + H81 + 2H83 + H85 ≤ P26.
```
Here H_c is the number of *distinct actually issued* charge-one fields W at cost c under the stated choice. H77^(24,24) is the genuine 24,24 portion, not an arbitrary raw shell. P_i counts strictly eligible physical directed neutral records of source size i. In the latter ledger one has also **2H77^(24,24)≤P24**, whence the entire H77 is covered using P26+P24/2 on the right. Stronger versions below spend the source banks on all other mixed records simultaneously. Different choices of ledger do not give inequalities on a single predetermined family of W. The total RN of rooted neutral repeats is nevertheless identical for all choices.

## A weighted clique lemma

At a fixed slot and within a single source-size block, form the graph on the actual distinct directed source fields. For the following two weights on a pair let d be their squared Euclidean distance; unlisted distances have weight zero:
```
              d =     14   16   18   20   22
              A:       2    2    1    0    0
              B:       1    2    1    1    1.
```
For either weight, and any source probabilities t_x≥0 summing to one, the weighted pair expectation satisfies
```
                 2 Σ_{x<y} w(x,y)t_x t_y ≤ 1.             (1)
```
To see this, if a supporting pair x,y has zero weight, keeping t_x+t_y fixed makes the objective affine in that split. Put their entire mass on whichever endpoint does not decrease the value. Iterate to a positive-weight clique. On a positive clique of graph A no two weight-two edges meet: their two outgoing steps would be actual 014/016 fields on different lines of absolute product at most four by the [joint short-line theorem](https://github.com/mxym/math/commit/fd056a72957b77cdf3b15518c2a810e286b259c0), so the squared distance between their other endpoints is ≥14+14−2·4=20>18. On one line two different such steps must be opposite, giving squared distance ≥56. For B the same proof uses only two 016 steps, so the lower distance is 16+16−8=24>22 (or 64 if opposite). Thus the weight-two pairs form a matching on every remaining clique. On a clique the objective is 1−Σ t_x²+2Σ_heavy t_x t_y≤1 by 2t_x t_y≤t_x²+t_y² and the matching. This argument needs no claim that distinct arbitrary short tickets in the original star form a matching, and no angular theorem about two 018s.

For any chosen 0≤λ≤1 the weights λA+(1−λ)B therefore satisfy (1), **on the original full vertex set** by linear combination. Its values are 1+λ,2,1,1−λ,1−λ at d=14,…,22. At uniform probabilities on k vertices, some vertex has weighted degree at most k. Choose one of minimum such degree. These are two alternate endpoints of a convex family of feasible selections; the minimizing founder may change with λ.

## One fixed-founder ledger with simultaneous budgets for every true source size

Fix a parameter λ_i for each eligible size i=16,18,20,22,24,26. At every occupied slot choose the smallest eligible source size i. On the block of all sources of that size there, choose its minimum-weighted-degree source for λ_i as above, breaking ties by any fixed ordering. This is the **one founder** for all sources in the slot, including larger ones. The star and its usual (W,p) receipt are therefore injective. No large input is paired twice as a nonfounder.

Let M_i be the count of every mixed ticket with larger source of size i, regardless of cost. For a pure i,i pair put J_i(d) for the number of its actually issued tickets with squared difference d (cost c=4i−5−d). For d≤22 every counted W is absolutely private, i.e. has only its issuing root anywhere in the full ledger, since even an adjacent second root needs d≥30 by the [physical two-root theorem](https://github.com/mxym/math/commit/761df68b8cfd39bc2a172b4b6bcb49d578abf1e6). Thus every J in the next display is **also a distinct-field count**, not a price only for reuses:
```
 M_i + (1+λ_i)J_i(14) + 2J_i(16) + J_i(18)
                    + (1−λ_i)[J_i(20)+J_i(22)]  ≤ P_i.       (2)
```
Whenever the slot's founder size is smaller than i, each size-i physical record there pays one of the M_i mixed edges; no pure edge is then charged there. With founder size exactly i, the weighted pure degree is ≤ the number of size-i records in this same slot. Every physical record fixes the slot, proving (2) simultaneously for **all six sizes** in this one ledger. No 337 is a neutral source. The [unconditional rank-38 calibration](https://github.com/mxym/math/commit/4eaf12f9afc1d4d69b0f5907372c8deeea91748c) gives P26=26T−2E+B1−M≤26T−3B1−2B2, the M in that formula being the previously defined cap count, not this section's M_i.

## Whole shell accounting

The rooted costs are odd and satisfy c=2(a+b)−5−d, d≥14. Thus every W with c≥79 involves a true 026 source; none with c≥83 is mixed. The possible pure-026 d corresponding to c=77,79,81,83,85 are exactly 22,20,18,16,14. At c77 the unique size pair without a 026 is 24,24 with d=14. Every field at such a cost is uniquely rooted even if the source sizes are mixed: d≤104−77−5=22<30. Taking λ_26=1 gives the first headline; at c81 all mixed fields are contained in M26 with coefficient one. Taking λ_26=0 gives the second, since all compared mixed c=77,79,81 tickets are paid within M26. All the other mixed size-26 tickets remain chargeable on the left in addition to the displayed shell portions. Choosing λ_24=1 in **the same** latter ledger gives the stated 2H77^(24,24) upper bound, alongside all other terms in (2) for size 24. Alternatively, in the absence of true 018, d=18 is empty, so the [short matching price](https://github.com/mxym/math/commit/fd056a72957b77cdf3b15518c2a810e286b259c0) already gives H81+2(H83+H85)≤P26.

For any fixed parameters there is an exact interpretation in terms of RN: let Z_i be the pure i,i receipts outside d=14,16,18,20,22. Every other pure ticket is in exactly one J_i(d), all mixed tickets are in exactly one M_i, and RN=Σ_i P_i−O for O occupied neutral slots. Summing (2) and subtracting these equalities gives
```
 Σ_i [ λ_i J_i(14)+J_i(16) ] ≤ O + Σ_i [ Z_i+λ_i(J_i(20)+J_i(22)) ].
```
The graphwide lower RN≥U−B (U=15304 on rank 38; U=79877 when 018 is absent) may be used with (2), but the unpriced lower-cost pure populations remain. **No branch exclusion** or upper bound on those residual populations is asserted. No assumption about relative abundance of different kinds of slots is used.