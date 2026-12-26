# A uniform four-root bound for every seven-family neutral repeat field

Zhang, Yongxian

**Theorem (all ranks, no marking absence).** In the [joint seven-family neutral receipt](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2), a fixed actual field W occurs at **at most four** issuing roots. Thus RN7≤4H7, where RN7 counts the excess of neutral records over occupied neutral slots and H7 counts distinct actual fields W=d_p−f−g. The same statement holds for the original four-family ledger and its own neutral bank. No 337 or 026 count, symmetry or palette assumption is needed. In rank 38 we therefore have 4H7+B≥15,304; without 018 we have 4H7+B≥79,877. This is a uniform per-field upper bound, **not** an upper bound on the total H7 and not a nonexistence proof.

The [prior theorem](https://github.com/mxym/math/commit/d1d37671df49fa5fdd68438d86b725d5075dc6f9) left only W with positive mass s=23, every hypothetical fifth-use receipt supplied by two true 026s with no opposite overlap. Five independent roots and all six-root sets are already impossible by the [earlier integer edge prices](../2026-12-26-neutral-026-four-ticket/README.md). We now exclude the entire remaining five-root set using only the actual W and the SRG intersection numbers. The [fifth-use 337 payment](https://github.com/mxym/math/commit/37b91994a5450ac3fbf148a2ba580cb8673b18d8) is subsumed: E5 is zero.

## Enumerating the exact y-neighbor populations

Name five issuing roots. Their induced graph F is triangle-free, has maximum degree two and has at least one edge. At each root W=1, and the neighborhood has precisely four independent positive units and ten negative units. For cells of nonroots use (v,Q), where v∈{−2,−1,0,1,2} is W and Q⊆[5] is its exact named-root neighborhood. Doubles and zeros have Q empty. If a,b are the positive/negative double counts, the nonroot positive-single count is 23−2a−5 and the negative-single count is 34−2b. The number of zero sites is 42+a+b. Write β(n,h) for the least binomial pair sum over h integral bins receiving n incidences.

The initial height, root-pair and triangle restrictions are exactly those in the s≤22 preceding verifier, now with s=23. For every pair i,j of roots the fixed available **nonroot** common-neighbor count is c_ij=2−adj_F(i,j)−|N_F(i)∩N_F(j)|. Having enumerated all triangle-free root graphs up to root-label permutations and all feasible a,b, enumerate the populations as follows:

1. Assign the populations of all positive cells of height |Q|≥2, and of all negative cells of height ≥3. Each choice is bounded by the unused capacities of all root pairs in Q. Debit their incidences and pair capacities. Discard overdrawn and impossible balanced-pair remainders only.
2. Each remaining pair capacity uniquely fixes its negative height-two cell. The required four/ten neighbor counts fix all height-one populations by sign and root. The prescribed total of each sign fixes the empty-Q remainder.
3. Quotient by permutations of the five named roots preserving F, never by a purported automorphism of the unknown 99-vertex graph.

For reproducibility the following are all configuration counts; omit impossible shape/mass pairs, not unresolved ones. In the table M1 means one edge, P3 two incident edges, M2 two disjoint edges and P3+M1 its indicated disjoint union.

| a,b | M1 | P3 | M2 | P3+M1 |
| --- | ---: | ---: | ---: | ---: |
| 0,0 | 163 | 9 | 36 | 1 |
| 0,1 | 6 | 0 | 1 | 0 |
| 1,0 | 78 | 9 | 36 | 1 |
| 1,1 | 0 | 0 | 1 | 0 |
| 2,0 | 0 | 0 | 8 | 1 |

These are 350 profiles in 13 nonempty entries. Each comes with a strict integer certificate.

## Capacities of individual cells and the general integer moment cut

Use the same named-root edge balances for degree, W and each common-neighbor count as in the [s≤22 proof](https://github.com/mxym/math/commit/d1d37671df49fa5fdd68438d86b725d5075dc6f9), now with cell sizes n_i fixed. For nonroots retain a nonnegative edge variable E_ij for each allowed cell pair; E_ii counts both orientations. Chosen capacities E_ij≤n_i n_j and E_ii≤n_i(n_i−1) follow from simplicity. Cells with a common named root cannot be positive-positive adjacent, and cells sharing two named roots cannot be adjacent. These linear constraints alone have signed integer separating certificates for 332 profiles. The last 18 need only 45 additional individual inequalities in total.

Add back the five roots as singleton cells. All root–cell and root–root directed edge totals are known. For arbitrary integers u_i and t_i on *all* cells, let the graph vector y be constant u_i there. At each vertex x in cell i the value k_x=(Ay)_x is integer. Therefore
~~~
0 ≤ Σ_x (k_x−t_i)(k_x−t_i−1).
~~~
Since A²=12I−A+2J, we have Σ_x k_x²=12||y||²−yᵀAy+2(Σy)². The valid **linear** inequality in the unknown cell edges is thus
~~~
Σ_i (2t_i+1) Σ_{x in i} (Ay)_x + yᵀ A y
≤ 12 Σ_i n_i u_i² + 2(Σ_i n_i u_i)² + Σ_i n_i t_i(t_i+1).
~~~
This needs no positive definite approximation and is exact for every integral test u,t. Each stored inequality is reinstantiated from its two complete integer vectors, subtracting known root incidences and dividing only by a common integer factor. The verifier checks the sign of every moment multiplier. An integer combination of the ordinary rows and these inequalities is nonnegative on every remaining nonnegative edge/slack variable and has negative right-hand side. The smallest strict integer margin over all 350 prices is 1.

**Reproduce.** Run `python3 -IB verify.py` in this directory. The standard-library program independently generates all five-root shapes, sign/double cases, actual populations, allowed edges and integer-moment columns. It rejects missing, extra or duplicate certificates. cert.b64 contains six gzip JSON parts (one per line), not hypotheses, population data or stored acceptance flags. For lower masses, the independent-root and six-root checks use the linked local predecessor verifiers. No graph instance, floating point library or optimizer is needed for replay.
