# Each individual maximal extension needs at least three distinct selected unit types

Zhang, Yongxian · December 2026

**Theorem.** Let a hypothetical strongly regular graph have parameters (99,14,1,2). Fix **any one** maximal isotropic 7-subgroup H and the associated determinant-49 extension. Its eligible actual fields realize at least three **different types** among 016,018,020,024,026,121,125,127,226,228,230,337. There is no assumption about fields outside this H. This is stronger than saying that the union of the extension populations realizes at least three types. It neither excludes the graph nor says that a particular triple occurs.

The only new localization issue addressed here is that a graph field made in one extension cannot simply be used in another extension. We give the common-extension argument for the Fano endpoints below and check the scopes of the remaining inputs.

### 1. A 24-coordinate certificate leaves just 018 and 024

Use W000=1, the [nine fixed-extension scalar relations](../../unpublished-neighbor-sieve/shared-norm-18/rank36_three_types.py), and the published raw-to-unit subtractions for the twelve selected coordinates. The signs are both counted for neutral fields. All scalar populations are nonnegative; the only additional inequalities needed are U127−U016≥0, 4−W014≥0, and W123−99−7W014≥0. These are the rank-independent site-mark inequalities used in the [three-family cover](../2026-12-20-three-family-cover/README.md). No rank-36/38-specific population bound or Fourier row is taken from the generating script. For each of the 65 pairs other than 018/024, the accompanying exact identity writes the sum of all ten other selected coordinates as a strictly positive constant plus nonnegative multiples of these valid inequalities, modulo the nine base equations. The 65 masks are checked for exact set equality against the complete 66-pair universe minus the one exception. This also covers supports of size zero or one.

### 2. The two Hoffman endpoints of a Fano root are eligible in the **same preselected H**

Assume only 018 and 024 can occur **inside this H**. Eligible graph fields are those whose original seven-class lies in H-perp; their reduced residual space H-perp/H is an anisotropic plane. In particular the eligible class of any isotropic-norm field belongs to H itself. In graph coordinates a field of charge a has center f°=f+(a/9)1, and D=3I−A. Every ordinary site field De_i has original zero seven-class. Addition, negation and charge folding preserve eligibility.

If an eligible Fano root F=1_S−1_R exists (rank-independent norm-14 structure, with seven sites on each side), its known two Hoffman endpoints have different indicators h=−1_I=A1_S−3·1_R−1 and h'=h+F. Both have charge 2. The first identity is just the Fano support description: on S and R the adjacency to S is 0 and 4 respectively; an exterior point sees at most one S, and the fifteen points adjacent to neither shore together with S give I. Centering gives the **exact real-vector identity**
 
    h° = 3F − (D1_S)°,     (D1_S)° = D1_S+(7/9)1.

Consequently [h]=3[F] and [h']=4[F] at seven. In particular both endpoints are eligible in the preselected H. It is not enough merely to find some other extension containing them.

Let B=W014 be the number of signed Fano roots in H, M=W222 its Hoffman cocliques, S0 its extra unit-positive-charge (1,23) marks and n=W018. The [fixed-H residue balance](../../unpublished-neighbor-sieve/shared-norm-18/two-type-residue-balance.md) and [short identities](../../unpublished-neighbor-sieve/shared-norm-18/two-type-short-counts.md) give the same integer n in each of eight signed norm-18 residue classes, M odd positive, 6n=291+5M+16B+2S0 and 42M+49B+9S0≤189. These follow by working in the selected residual anisotropic plane, not by averaging different H. If B>0 then B≥2 and the displayed endpoint identity gives M≥2, hence M≥3. But 42·3+49·2>189. Thus B=0 **in this H** (a Fano root elsewhere is not ruled out).

### 3. The remaining four tuples and the closing contradiction are internal to H

Mark one of its eligible cocliques and apply the [true-Hoffman identities](../../unpublished-neighbor-sieve/shared-norm-18/two-type-true-hoffman.md). All marked translations are by an eligible coclique or an original site field. Their angle exclusions need only the absence of the relevant unit types in H: the auxiliary field b+c_i+c_j+1, in particular, is still H-eligible. Thus the marked inequality 1173−320M−62S0≥0 and, for M=3, 1173−320M−62S0≥4W234, with W234=189−42M−9S0, leave precisely (M,S0,n)=(1,2,50),(1,5,51),(1,8,52),(1,11,53).

For completeness the earlier rank-42 centroid/Johnson argument applies to the fields **eligible in H**, not the entire graph population. Here is a check of its potentially rank-sensitive steps.

* The eight signed norm-four classes and their products live in the anisotropic plane H-perp/H, with square Gram determinant, regardless of the ambient rank. Inner products of eligible neutral fields reduce to those in this plane. The two-source alternatives and dot exclusions therefore use only this plane and the **eligible** absences 014,016,020 and raw026 (the only extra source for raw026 is 121, also absent).
* All sums, differences and site-displacements in the [six-decomposition lemma](../../unpublished-neighbor-sieve/shared-norm-18/two-type-n22-six-decompositions.md) and the [norm-22 Johnson graph](../../unpublished-neighbor-sieve/shared-norm-18/norm22-johnson-double-graph.md) stay eligible. In the one division step, two neutral vectors of equal coordinate parities give integer (c±c')/2; they are still neutral graph fields and their residues are the corresponding half-sums in H-perp since 2 is a unit modulo 7. Thus the lower norm 18 applies to these nonzero half-sums even if there is a norm-14 field *outside* H. The bound on the exceptional slots of a residual-zero norm-28 field uses d_i−c in this same H; there are at most 6S0 slots up to sign. All wedge comparisons use only partners constructed by these operations, and absence of the raw (1,25) shell (its other source 016 is absent here).
* Treat “zero class” throughout as zero **in H-perp/H**. For an isotropic norm all eligible vectors have that class, so the raw count needed in the centroid estimate is W028 itself. For a nonisotropic norm the actual signed count is eight times W. The [marked scalar bridge](../../unpublished-neighbor-sieve/shared-norm-18/two-type-scalar-bridge.py) is derived in dimension 48 at a true Hoffman mark in this extension; it uses no original-lattice rank-42 Fourier rows. This yields W028=−1386+90n+2L and N24/2=−28+6S0+26n−2L, where L=N22/2=4W022 is the eligible number of norm-22 lines. Also L≤172+3S0 from W335≥0.
* With these meanings, form the four eligible signed-class centroids and run the [explicit two-type closure](../../unpublished-neighbor-sieve/shared-norm-18/rank42-two-type-closure.md). Its opposite-endpoint and wedge counting are inequalities for those actual field sets and their 99 coordinates. Write D0 for the number of doubly represented eligible residual-zero norm-28 lines. They give 2D0≤3L+42S0 and hence the necessary inequalities

      sqrt(2)·B0 ≤ T ≤ Tmax,
      B0 = 4n²−7(−28+6S0+26n−2L),
      Tmax = 14(−693+45n+5L/2+21S0)−12n(n−7),

  where T is a sum of four squares of centroid lengths, so T≥0. The checker tries **all** integers 0≤L≤172+3S0 in each of the four tuples and verifies that Tmax<0 or that B0>0 and 2B0²>Tmax². No parity of L or bit of original-rank information is required. This excludes the last pair, finishing the proof for each H separately.

### Reproduction

Run `python3 verify.py` (standard library only). The nine-equation input is included in the 24-column certificate and the generator is included for provenance; the checker needs neither a solver nor pre-rounded floating quantities. Its source rows are those from the nine-equation handoff, and the known combinatorial and marked identities used for the final pair are linked, not asserted as new exhaustions. The global change is the universal quantifier on the fixed H.

The archived checker was replayed separately from development: all 65 pair certificates and all four indicated integer intervals passed. Archive SHA-256: `7a3a95a79e8e451fe20141ee4116c944893e81a7880075b19c6d783aaa2a938a`.
