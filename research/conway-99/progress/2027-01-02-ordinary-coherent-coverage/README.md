# Coverage of a coherent ordinary family on the 99 physical sites

Zhang, Yongxian. In any hypothetical SRG(99,14,1,2), take a family of actual ordinary 016 axes oriented so every pair has product +2. No Seidel rank, palette, Fano or extension condition is imposed.

| Family size | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|
| Maximum number of sites it misses | 15 | 11 | 9 | 8 | 5 | 3 |

The entries are upper bounds, not constructions. For eighteen use the [stronger one-empty theorem](../2027-01-02-ordinary-eighteen-one-empty/README.md). In the [rank-42, 34-ordinary case](../2027-01-02-ordinary-orthogonal-eighteen-seventeen/README.md), the two coherent buckets have sizes 18+16 or 17+17. In either case at least 93 of the 99 sites occur in **both** buckets. No assumption about the number of Fano axes is required. An additional linear consequence: if a family of size n has occupancies m(x) and B(k) denotes the tabulated bound, then for k≤n,
```
sum_x binom(n−m(x),k) ≤ binom(n,k) B(k).
```
Both sides count (or bound) the incidences between an omitted physical site and a k-subfamily.

**Separate shore moments.** Distinct coherent fields have just two intersection sites and agree there by the [no-light result](../2027-01-02-all-rank-ordinary-no-light-pair/README.md). The possibility that both sites are on the same shore is excluded by the [complete all-rank pure-red theorem](../2026-12-28-allranks-pure-red-two-edge-complete/README.md), using its preceding zero/one/three/four-edge cases, and reversal covers both signs. Thus the positive and negative incidence matrices each have column Gram 7I+J. With m denoting the multiplicity at a site, on either occupied shore the first two sums are 8n and n(n+7). Cauchy forces at least ceil(64n/(n+7)) occupied sites on each shore. At any occupied site of multiplicity m the other seven same-shore sites of each of its m fields are disjoint across fields; there are at least 1+7m occupied sites on this shore.

Orient the fields so there are at least as many occupied positive sites as negative ones; give **every empty site** sign +1. Let e be the resulting sign function, L its sum, and assume there are at least z empty sites. Now L is odd and L≥z. There are at most (99+L)/2−z occupied positives, and exactly (99−L)/2 occupied negatives. This choice of the signs on the empty sites is essential; the occupancy inequalities are not asserted for arbitrary sign completions.

**Sign-cut and price.** We recall the formulas of the [438-edge cut proof](../2027-01-02-ordinary-eighteen-cut-438/README.md), retaining n as a parameter rather than specializing to eighteen. Write d for opposite-sign degree, q=9−d, K=sum(q), s=em. Since (A+4I)e/2=eq satisfies A(eq)=3eq+L, the totals of q², eq, mq, q are (7K+L²)/2, 9L, 0, K. In particular 7K+L²≥18L. Every graph edge has one triangle mate, so every cut has an even number of edges, and K≡3 mod4. The bounds −495≤K≤891 follow from 0≤d≤14. The k active tips for an occupied site's m four-element blocks contain no matched pair within any block, and different blocks meet at most once. Each tip has load at most min(4,floor((k−1)/3)); sum of binom(load,2) is at most binom(m,2), and 6m≤binom(k,2)−max(0,k−7). Balancing the 4m incidences therefore gives the function min_tip in the checker, and d≥min_tip(m).

For a site put a=n+7, H=(6237−18K+L²)a−8064n and J'=11K−L². Projection of e after removing the coherent fields from the −4 space, and projection into the +3 space, give H,J'≥0 and the two necessary diagonal inequalities
```
2[e((63−18q)a−504m)+La]² ≤ H[(56−9m)a+9m²],
2(11eq−L)² ≤ 42J'.
```
These are the two single-site Cauchy inequalities in the linked cut proof, where the projection onto the family is 8s/(n+7) because the Gram is 14I+2J. They include the case of a zero residual.

For each n and each sign-cut budget the code regenerates every permitted site, prices the columns
```
(1, m, m², e, em, em², q², eq, mq, q, [m=0])
```
and checks nonnegativity. The first ten sums are fixed: (99,16n,2n(n+7),L,0,0,(7K+L²)/2,9L,0,K). The signed square sum vanishes by the separate-shore identity. The last is at least z, so its price coefficient must be nonpositive. A strictly negative price at the target with last entry z excludes that budget. For thresholds one above each asserted bound, all eligible budgets are excluded. At the tabulated bound the checker also lists the budgets not excluded by these particular prices (no sufficiency or extremal realization).

Run `python3 -IBu verify.py` in this directory. Only Python standard-library exact integer arithmetic is used; no solver, cached incidence matrices or other directories are needed.
