# Far rank forced on 35 non-saturated triangle shells

Zhang, Yongxian.

Assume an SRG(99,14,1,2) whose Seidel-equivalent Gram `G=3I-A+4J` has rank 38 over F7. Fix an ordered root triangle; W is its 36-vertex cubic wing graph (twelve vertices per shore), C is its 36-by-60 physical near/far incidence matrix, and t is the full column rank of the 60 far vertices in the global marked space. The 89 inputs are exactly the d=3 survivors of the earlier [three-eight-cycle enumeration](../2026-12-20-rank38-nonsaturated-three-eights.md), with its original fixed-colour chart labels. They do not represent all triangle shells.

**Result.** On 35 charts t must equal 36: 12 two-component and 21 connected charts of principal rank 32, and the rank-31 charts (10,961) (three components) and (36,3110) (connected). Consequently the far principal Gram also has rank 36 and nonsquare discriminant, and the far graph has a 24-dimensional 3-eigenspace modulo 7. The other 54 charts are not classified by this test. None of the 35 physical shells is excluded *merely* by this far-rank result, and the 89 inputs must not be counted again as new graphs.

**Componentwise neutrality.** A component S of W has size m divisible by 6: the transverse bijections make the shore sizes equal and each shore has its own mate matching. Every far point has exactly m/6 contacts with S. To see this over the reals, the sum of the 60 contact counts is 10m. Their squared sum is `1_S^T C C^T 1_S=5m²/3`: in the full two-step identity, subtract the paths through the root/near block. Its near block contributes `W²` and the matrix C₀ of matching-root indicators (`C₀[i,j]=1` iff i and j have the same shore), so `CC^T=12I-W-W²+2J-C₀`. Use W1_S=3·1_S and equal shore sizes. The variance is zero. For any scalars a_j constant on the components S_j with weighted sum Σ m_j a_j=0, the near vector z_i=a_j (zero elsewhere) is therefore a full column relation modulo 7: the root sums vanish, Wz=3z and C^T z=0. We call these the component contrasts.

By the [complementary-rank result](../2026-12-20-rank38-complementary-far60.md) and the [native-field test](../2026-12-20-rank38-double-aligned-far-spectrum.md), a deficit 36−t gives a space of that dimension of additional native words h in im G, supported on the 36 near sites after removing the two root differences; their three shore sums vanish and (3I-W)h=0. For each component contrast z we have z·h=0, since im G is perpendicular in the *coordinate* pairing to every full column relation. Hence Σ_{i∈S_j}h_i is proportional to m_j, with a common factor for all j. Neutrality and 36 nonzero mod 7 force this factor to vanish. Thus imposing zero sum separately on *each component* is necessary. This argument does not assert that all component contrasts are native.

The standard and divided norm tests from the cited native-field result give `h·h=0` and `k^T (3I-W)k/7=0 mod 7` for an integral lift k of h. For clarity the second expression is lift-independent since (3I−W)k is zero mod 7. One may use shore-neutral lifts to prove its necessary vanishing for native fields, then any integral representatives to compute it.

**Do not count component constants on one shore.** Suppose a surviving h is componentwise constant on a fixed shore (values a_j). Shore neutrality implies Σ(m_j/3)a_j=0. Subtract the component contrast with these values from the full column relation h. The remainder is a relation supported on the other two shores, hence is zero by [global independence of any two wings](../2026-12-20-rank38-two-wings-independent.md). Then h was the contrast. But h has zero sum on every component, and every possible size 6,12,18,24,30,36 is nonzero modulo seven, so h=0. This applies to *any* one of the three shores. It is stronger than merely rejecting near vectors supported on two shores.

**Finite calculation.** `python check.py` (Python 3, NumPy; no network, external solver or tolerance). `charts.json` lists the two old pi permutations and the 89 triples of old ID, R-mate matching index, and shell metadata; the final four entries in each row's check vector give harmonic dimension, number of all projective lines, survivors after both quadratic tests, and survivors after the shore check. The R-mate indices are the zero-based recursive pairing order of the earlier chart catalogue. The principal rank and number of components are recomputed, not assumed. The script forms an F7 basis H for the simultaneous nullspace of the cubic Laplacian, shore sums and component sums, then enumerates every projective coefficient vector in first-nonzero-entry-one form. Both polar matrices are evaluated in integer arithmetic, with an exact division by seven before the second reduction.

|remaining projective directions|number of charts|
|--:|--:|
|0|35|
|42|36|
|56|4|
|392|11|
|2826|2|
|2842|1|

There is a dimension bound even when the single-vector filter does not return an empty set. For each shore, retain, on that shore within each component, the differences of coordinates relative to one fixed site of that component. The map from the entire native deficit space to these differences is injective by the component-contrast argument above. Compute the rank of that map on the larger component-neutral harmonic space. The minimum of the three ranks bounds the deficit from above. This gives the following mutually exclusive groups of *certified lower bounds*: t≥36 for 35 charts, t≥35 for 38 further charts, t≥34 for 13, and t≥33 for the last 3. The last three bounds need not be attained.

A nonzero direction passing this computation has only met necessary finite tests. The computation neither certifies a native word on that line nor supplies any missing contact word or far adjacency.
