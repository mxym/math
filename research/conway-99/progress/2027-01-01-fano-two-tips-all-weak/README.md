# With two single tips all ten pairs of a five-axis pencil are weak

Zhang, Yongxian

In station rank 38, let five distinct Fano axes contain the same vertex. Call a tip single if the incident edge belongs to exactly one of these five axes. **If there are exactly two single tips, no pair has absolute product four.** In particular in the full 32-axis layer there are at most **30** such pairs. With N,T the true 018 and 026 counts respectively, this gives **T+13N≥539** uniformly. Neither assertion excludes a full entrance.

## Excluding one strong pair

Call pairs of absolute product four strong and the other pairs weak. The [two-strong exclusion](../2027-01-01-fano-two-single-tips-at-most-one/) leaves at most one strong pair at a fivefold station with two single tips. With exactly one, the nine double tips have multiplicities 2 on that pair, 1 on seven pairs and 0 on the other two. Every label has double-tip degree at most four with multiplicity, as each axis uses four tips. An independent enumeration of all ten ternary pair multiplicities gives exactly two orbits, with 30 and 60 labelled matrices.

Apply the signed-diagram generator, template and blind-set filters and then the residual-degree and simultaneous-row test of the cited proof, using the new two-orbit domain. In the generator, the two endpoints of every mate pair have disjoint label sets; the pairs of labels at multiplicity one must have a mate across the exclusive triples. Quotient only by relabeling the matching and by permutations preserving the two colored graphs. At each remaining matching enumerate the remote negative triplets and quotient by the actual stabilizer. The remote positive sets are determined by the four selected tips. The row search checks adjacency on their support union and, for each row separately, requires a simple graph of the prescribed remaining degrees among allowed exterior pairs of tips. The filters keep incomplete searches. The two rows of the census are

    mate lists   keys    signed    orbits   templates   blind   row nodes   survivors
      2256         41      1710     1005        896       491      1039          0
      2466        143      9057     5850       5364      3350      3820          0

In a second implementation the four diagrams retained at a preliminary bound of 40 recursive nodes failed at 43, 60, 51 and 54 nodes. No budget stop is a rejection. The included replay uses the full bound directly on all 3,841 inputs.

## Global consequence

Now assume F=32. Write h for the total number of strong pairs, k for station occupancy, δ=5−k, D=Σδ² and a,b,c,d,z for the respective counts of deficits one through five. Set E=331−D−2h. As in the [preceding count](../2027-01-01-fano-two-single-tips-at-most-one/), the single degrees at k=1,2,3,4,5 are even and at least 4,4,2,2,2. The total half-excess is L=E−99−c−d+z.

There are at most 0,0,1,2,3 strong pairs at k=0,1,2,3,4, respectively. With k=5 and single degree two there are none by the local theorem. With k=5 and larger single degree there are at most eight double tips, hence at most four strong pairs. Each such exceptional site uses at least one unit of L. Since every strong pair shares four physical vertices,

    4h ≤ 3a+2b+c+4L.

We already have h≤32. Reuse the [weighted class and individual row tests](../2027-01-01-fano-two-single-tips-34-table/), replacing the local strong-pair test by this inequality. The 32-pair case fails at the population step. The 31-pair case gives three population lists, 28 blind-total choices and four aggregate tables, none surviving individual row tests. At h=30 six tables still pass; no realization is claimed.

Finally, 292(binom(F,2)−h)−18600F is at least −454252 when F≤31 by [the 31-axis result](../2027-01-01-fano-31-and-026-price-517/) and is at least −459128 for F=32. In the [joint edge price](../2027-01-01-ordinary-two-way-price-546/), N=0 already gives T≥546. Otherwise

    2399(T+13N) ≥ 1749321 − 459128 + 964N ≥ 1291157 > 538·2399.

**Replay:** run `python3 -IBu verify.py` with the sibling folder `2026-12-31-fano-seven-light-sixteen` present (or pass that folder as the first argument), then `python3 -IBu deficits.py`. The local replay needs Python 3.10+ and GNU C++17. NATIVE=1 enables optional compiler tuning. The counting check uses standard Python only and prints the surviving aggregate tables for h=30.

