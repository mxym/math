# The fifth duplicate ticket costs two genuine 026s at every root

Zhang, Yongxian

In the [seven-family graph-wide receipt](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2), if a single actual charge-one field W issues five neutral repeat tickets, **at all five roots both source fields must be true 026 and the two sources have no opposite-signed coincidence anywhere**. No rank or absence is required. In particular any W with even one receipt involving 016, 018, 020, 022 or 024 occurs at **at most four roots**, even if other receipts use two 026s and arbitrarily many 337 marks exist.

Equivalently, if H is the full single bank, let H* be its subpopulation for which every receipt has two true 026s without opposite overlap. The neutral excess RN obeys RN≤4H+H*. Thus with no genuine 026 one has RN≤4H without assuming 337 absent. This does not close any rank, nor does it assert H*=0.

## Complete finite cases for five roots

Take any five different issuing roots, with induced simple graph F. The original [four-/five-root proof](../2026-12-26-neutral-026-four-ticket/README.md) and the seven-family transfer prove |V(F)|≤5 if every issuing root is included; any five independent issuing roots are excluded there regardless of what the source pairs are. Thus only t≥1 edges matter below. The induced graph is triangle-free (the positive neighbors of each root are independent) and its maximum degree is two (each internal neighbor requires a genuine 026 negative path center in one of the two fixed sources). It follows t≤5.

Write s for the positive mass of W, a,b for its numbers of positive/negative double sites; negative mass is s+11. All remaining nonzero entries are units. The four positive and ten negative neighbors of each issuing root must be units. The integer balanced-pair test gives
~~~
β(20−2t,s−2a−5)+β(2t,5)+β(50,s+11−2b) ≤ 20−t.
~~~
Here β(v,n) is the minimum pair sum over n nonnegative integer occupancies whose total is v. First enumerate s=5,…,22 and all possible nonnegative a,b,t. Then enumerate all t-edge simple labeled graphs on five roots up to all 120 relabelings; keep only triangle-free and maximum degree ≤2. Subtract the exact common-neighbor contribution Σ_i C(deg_F(i),2) made by the five roots themselves. Only five cases remain:

| s | a,b | root edges | exact separating right-hand side |
| --: | :-- | :-- | --: |
| 21 | 0,0 | two disjoint edges | −3,948 |
| 22 | 0,0 | one edge | −2,352 |
| 22 | 0,0 | two incident edges | −30,758 |
| 22 | 0,0 | two disjoint edges | −192 |
| 22 | 1,0 | two disjoint edges | −15,261,030 |

## Named-root edge balances with free populations

A nonroot cell (v,Q) records its integer value v of W and its exact subset Q of neighbors among the five roots. Double and zero sites have Q empty. A positive unit Q cannot contain an edge of F, by the independent positive neighbors at every root of that edge. For every named root i, |N_F(i)∩Q|≤2−1_{i∈Q} by graph common-neighbor capacity. Let L=20−t−Σ C(deg_F(i),2) be the entire available pair count at nonroots. For each sign with n single sites and d incoming incidences and other sign (n',d'), retain a cell of height h=|Q| only if C(h,2)+β(d−h,n−1)+β(d',n')≤L. This is a necessary integer pigeonhole inequality, not a model of random incidences.

Cell populations n_x are free nonnegative variables. Enforce all value totals, each root's remaining positive/negative incidences, and each pair's number 2−adj_F(i,j)−|N_F(i)∩N_F(j)| of common **nonroot** neighbors. Write E_xy for total oriented edges from cell x to y (one symmetric variable, same-cell counts both orientations). Exclude edges only if x,y have at least two common named roots, or are both positive with a common named root. Everything else is relaxed to a nonnegative real variable, including same-cell edges in a potentially empty cell. For x=(v,Q), the necessary balances are
~~~
Σ_y E_xy = n_x(14−|Q|),
Σ_y v_y E_xy = n_x(−4v−2−|Q|),
Σ_{y:i∈Q_y} E_xy = n_x(2−1_{i∈Q}−|N_F(i)∩Q|) for every named root i.
~~~
The third row removes the known root-neighbors from the A² count for a nonroot and i. Each case has an integer combination of these rows with nonnegative coefficients in all nonnegative-variable columns but strictly negative right-hand side as shown. Consequently five roots require s=23, since s≤23 always. In the formula s=m1+m2−3−c the two sign sizes are at most 13 and c≥0 counts opposite overlaps across the whole graph. Equality 23 forces m1=m2=13 and c=0 for every receipt of this W, proving the claim.

**Reproduce.** Run `python3 -IB verify.py` with the included cert.json. No numerical solver, no generated graph, no external files and no symmetry hypothesis on the Conway graph. Enumeration quotients only the labels on the chosen five roots. For the independent-five and possible-six obstructions referenced above use the linked preceding verifier.
