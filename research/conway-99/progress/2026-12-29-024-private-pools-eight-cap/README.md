# Eight 018 splittings per 024 axis after two types of actual box defects

Zhang, Yongxian

**Main bound.** At rank 38 without 016 or 020, each actual 024 axis supports at most **eight** unordered splittings into genuine 018s, regardless of 026 or 337. On the entire rank-38 domain,
```
a6 ≤ 8 L24 + X + T′,
```
where X and T′ are the numbers of actual (16,24,32) and (20,24,28) boxes. There is no cost for (22,24,26), even when genuinely present. The proof below first proves a weaker assertion which applies to more sets of splits, then an exact covariance bound on the retained 0/±1 family.

Fix an orientation of a neutral genuine 024 axis h. Let e be the number of physical edges **on one shore**; the two shores have the same internal edge count. From any collection of unordered genuine 018 splittings h/2 ± p in which **both p+p′ and p−p′ are signed-unit for each distinct pair**, the possible sizes are bounded by

|e on each shore|0|1|2|3|
|---|---:|---:|---:|---:|
|number of splittings|11|11|10|8|

The local assertion is rank-free. At rank 38 without 016 and 020 the premise is automatic, even with 026 present. More generally define X, T′ to count the physical boxes (16,24,32), (20,24,28), respectively; the letter T′ is **not** the norm-26 population. In any rank-38 palette,
**a6 ≤ 11 L24 + X + T′**, where a6 counts all genuine 018 pairs of absolute product six and L24 counts unoriented neutral 024s. One may omit all boxes counted by X or T′ whose long companion (032 or 028) is actually unit, and subtract one per 024 owner with e=2 and three per owner with e=3. This complements, rather than assumes, the [20L24+X+Y+8P inequality](../2026-12-29-rank38-weighted-024-code/README.md).

**Why six sites are private.** Every splitting has p²=12. At the 24 support sites of h, p has value ±1/2 because exactly one of the daughters h/2±p is nonzero. Off that support the daughters are opposites; precisely six sites have p=±1, the other 69 have p=0. Write G for the six. Distinct splittings satisfying the premise have disjoint G: at a common site either p+p′ or p−p′ has magnitude two. Thus at most 12 groups exist on the 75-site exterior. No nonunit companion has been silently treated as unit.

In the [complete physical box atlas](../2026-12-24-rank38-thirteen-physical-boxes/README.md) a 024 has companion costs (16,32), (20,28), (22,26), or (24,24). The 016,020,022,024 shells are all unit by the charge-one minimum. The [one- and two-double 026 box theorem](../2026-12-26-all-rank-empty-double-026/README.md) explicitly proves that the 026 in a (22,24,26) box must be **true unit** on every palette. Hence without 016 and 020 no deletions are needed. Otherwise remove at most one splitter for each bad pair, skipping a pair already hit; every such pair uses exactly one 024 position in X or T′. Summing over owners gives the stated all-palette inequality.

**Local arithmetic.** Write P,M for the two 12-point shores. A zero-site z sees the same number j(z) of neighbors in each shore since Ah=−4h. At a P-site of internal degree d the M-degree is d+4; the symmetric equation on M gives equal internal edge counts e. Write W for the sum of binomial(d,2) over all vertices of P and M using their respective internal degrees. Double-counting P-neighbors at the exterior, then common neighbors of unordered pairs from P, gives
```
Σ j = 120−4e,                    Σ binom(j,2) = 60−9e−W.
Σ (j−1)(j−2)/2 = 15−5e−W.
```
Indeed all P-pairs have 2·binom(12,2)−e common-neighbor incidences; the contributions within P and M are W_P and 72+8e+W_M. In particular e≤3 regardless of matching assumptions.

Each G is bipartite, with the signs of p as its two shores, since each genuine 018 has independent sign shores. At z in G all j neighbors in P and j neighbors in M are assigned to opposite daughters by the same independence: if z is positive in the first daughter and negative in the second, its M neighbors can only be negative in the first, and its P neighbors can only be positive in the second. Each signed occupied 018 site has exactly four neighbors on its other shore, so j(z)=4−deg_G(z). Any two sites on the same side of G have at most two common physical neighbors. Thus G has at most seven edges. If its smaller side has size ≤1 there are at most five; if size 2 the union of two neighborhoods has size ≤4 and their intersection ≤2. With a 3:3 partition, eight edges would force two rows of three and hence three common neighbors. With seven edges the only degree-feasible missing pair is in different rows and different columns, since otherwise two full rows or columns have three common neighbors. Consequently
```
Σ_G j ≥ 10;
if Σ_G j = 10, the six j's are 1,1,2,2,2,2, and Σ_G binom(j,2)=4.
```

* Twelve groups require ≥120 total j. Thus e=0, each attains equality and the unused three sites have j=0. Their predicted second moment is 12·4=48, whereas the actual second moment at e=0 is 60.
* At e=2, eleven groups leave nine unused sites of total j≤112−110=2. At least seven unused sites have j=0, but each such site contributes one to the nonnegative last ledger, of total ≤5.
* At e=3 the last ledger vanishes, so all j belong to {1,2}; exactly 108−75=33 sites have j=2. Each six-site group of total j≥10 contains at least four such sites, so at most eight groups occur.

## Ownership, covariance, and the impossibility of nine

Assume now that all products between distinct midpoints are in {0,±1}. This additional condition follows for the whole fiber if the 016 and 020 families are absent; in the general case delete one endpoint of each product 4 or 2 pair as described below. Private pools are disjoint by the proved companion purity. It suffices to rule out exactly n=9 retained splits, selecting any nine if there are more.

For each splitter choose its first daughter; when necessary exchange the two so it has t≤3 positives on its private six-site set. Define a row of 12 signs on P and a row of 12 signs on M: +1 means that the first daughter carries the nonzero sign at that station and −1 that the other daughter does. Let U,V be the resulting n by 12 matrices. On P and M respectively the row sums are 6−2t and 2t−6. Let w=UᵀV be the 12×12 cross-shore array. Each entry belongs to {−9,−7,…,9}. If b rows have even t, the sum of all entries is −Σ(6−2t)²≤−4b. On a row with private edge count ℓ the sum across the 48+2e actual cross edges is 4ℓ−2e. Indeed the two genuine daughters each have 36 positive-negative edges. Of their 72 edges counted with multiplicity, 2Σ_G j are between the private pool and the 24 shores, and 2ℓ are inside the private pool. Thus exactly 72−2(24−2ℓ)−2ℓ=24+2ℓ cross edges have the same parent bit. Consequently the sum of w over actual cross edges is S=4L−2en with L=Σℓ. Each even t implies ℓ≤6, so b≤7n−L.

Write P₀=UUᵀ, Q₀=VVᵀ. Then
```
C = Σ w² = tr(P₀Q₀) = (||P₀+Q₀||²_F−||P₀−Q₀||²_F)/4
  ≤ 144n + 8b(n−b).
```
In fact the diagonals contribute 144n. At off-diagonals P₀+Q₀ equals four times the actual midpoint product since the private pools are disjoint, hence 0 or ±4. For same-parity private t, both entries P₀,Q₀ are divisible by 4: two 12-sign vectors with respective positive counts 9−t_i and 9−t_j have dot congruent to 2(t_i+t_j) modulo 4, and likewise on M. Thus the off-diagonal contribution there is nonpositive. At different parity it is at most 4 per ordered pair. There are 2b(n−b) such ordered pairs.

The verifier generates all six-point bipartite graphs consistent with the necessary degree and common-neighbor caps. This gives exactly 21 private profiles (x,y)=(Σj,Σbinom(j,2)). It convolves nine times, and separately convolves the heights 0,…,7 on the 21 unused points; adding the two ledgers must give (120−4e,60−9e−W). Test all 0≤e≤3 and 0≤W≤min(15−5e,2 binom(e,2)), which includes all real shore shapes. The total L is now (24n−x)/2; allow every 0≤b≤min(n,7n−L). For fixed sum on a prescribed number of entries of w, the minimum sum of squares uses just the two neighboring allowed odd integers bracketing the mean: otherwise transfer two from a larger to a smaller entry to lower energy. On the actual edges impose sum S; on the remaining 96−2e entries use every sum ≤−S−4b in the allowed range. Initially take only these necessary conditions, not an unknown graph.

Exactly **one** ledger meets the upper energy bound: e=2,W=0,x=96,y=42,L=60,S=204,b=3. The minimum energy is 852+588=1440, equal to the ceiling. On the 52 edges exactly 28 entries are 3 and 24 are 5. On the 92 nonedges exactly 30 entries are −1 and 62 are −3: any smaller nonedge sum gives strictly larger energy, and equality forces the minimizing parity distribution. The two shores each have two internal edges and W=0, hence every internal-edge endpoint has internal degree one and opposite-shore degree five. At the two endpoints of such an edge on P, the columns of U are opposites in every row (each daughter's positive shore is independent). Therefore for every one of the 12 sites in M exactly one of its two w entries is positive, forcing exactly one of the two physical cross edges. This would give 12 cross edges from the two endpoints instead of 5+5. The unique remaining ledger is impossible.

For the full rank-38 price delete at most one split per physical X or T′ pair (even if its long axis happens to be unit), to leave only products 0 or ±1. Count actual 024 roots: each such box has one, and a6 counts one short axis per angle-six pair. This gives 8L24+X+T′. The previous more general but weaker private-only bounds require deletion only of nonunit long companions. The calculation follows the method of the [older norm-28 support-energy argument](../2026-12-24-rank38-native-028-seven-splits.md), with different physical populations, Gram, allowed products, and tight-endpoint contradiction; it does **not** assume its no-026 hypothesis.

Run `python3 -IB private.py` and `python3 -IB verify.py`. Pure standard-library checks, no precalculated candidate lists.
