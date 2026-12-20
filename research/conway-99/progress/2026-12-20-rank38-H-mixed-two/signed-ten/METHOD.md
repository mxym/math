# Two scalar H+B charts excluded by the complete ten-point signed contact block

Zhang, Yongxian · 2026-12-20

Assume a rank-38 Conway 99-graph and the previously labelled 39 old sites O: a triangle and its two 18-vertex wing components H=(0,4,2,477), B=(0,4,2,558), in the scalar harmonic case. The 60 other sites F have three contacts in each component, exactly two on each of the three combined shores. A word is a six-contact binary incidence pattern. Number the scalar charts from zero as in pair-11h1.orbits. We exclude charts 0 and 29; other scalar charts are not decided here.

**An actual integral field.** For each chart, fields.txt gives integer c and a vector s on O, extended by zero on F. Define f=((3I-A)s+c 1)/7. The SRG identity gives (A+4I)f=-2 1 and sum(f)=-11 because sum(s)-9c=7. Its norm is 27, by
49||f||²=7 s^T(3I-A)s +2(sum s)²-22c sum(s)+99c².
On O both fields have three +1, fourteen -1 and twenty-two zeros; the three positive sites span one edge. On F the value is (c minus the sum of s at its six contacts)/7. input.py checks divisibility and unit/zero values on the full, not only retained, F7 domain. Globally f has eight positives P and nineteen negatives N, so exactly five exterior vertices of each sign exist. The argument does not suppose that a shell in the global theta table vanishes. The independent Boolean moment observations supplied with this package discard only individually impossible contact words; allowed.py and input.py reproduce the sign domains: 421/421 on chart 0, 446/446 on chart 29.

**Edge range and budget.** Put e=e(P). At a positive vertex p, d_N(p)=d_P(p)+6; at a negative n, d_P(n)=d_N(n)+2; at a zero vertex z, d_N(z)=d_P(z)+2. Summing P-N incidences gives e(N)=e+5. Each pair of positive vertices has two common neighbors, or one if adjacent. Summing binomial(d_P(v),2) over every v and substituting the identity at negative vertices gives
17-5e = sum_{p in P} binom(d_P(p),2) + sum_{n in N} binom(d_N(n),2) + sum_{z outside P,N} binom(d_P(z),2).
Hence 1<=e<=3. We may omit unprocessed zero sites from this budget, never introduce a required lower bound from unknown edges.

**Enumerate each shore of the signed block.** At every old i, h_i=-2-4 f_i-sum of f at its old neighbors equals its number of external positive contacts minus its number of external negative contacts. For a choice of five positive words the 36 incidences therefore dominate max(0,h_i); the negative five must dominate max(0,-h_i). In both cases the total excess is seven units (30 contacts less 23). sign5.cpp backtracks with the indicated lower quotas, each available old pair's fixed residual capacity, and the fact that distinct far words cannot share three old contacts. At a deficient column it branches over one supplying word and omits earlier words from that column in later branches. Once no column is deficient it branches over the rest in order. Every branch used here completed below the two-billion visitation cap; replay explicitly verifies counts 1,311,409/1,311,409 and 1,094,678/1,168,720. Only pairs of signed shores with identical excess vectors are considered.

For either five-point shore enumerate every internal graph: ten pairs, all 1024 edge subsets. The old edges and old-new edges are known; keep total e or e+5 as applicable. No viable shore has over three new internal edges: the positive old sites already supply one, and the negative old sites supply six or five according to chart. Impose the wedge budget, old common-neighbor capacities, and all F7 bilinear restrictions on the kernel of the four harmonic coordinates on these five far words. For a point r of sign s, if a is its same-sign external degree and b its opposite-sign external degree, the known old neighbors give b=a+s(2+4s+sum_old f). Thus all ten row/column degrees of the still unknown 5 by 5 bipartite adjacency are prescribed.

**Complete the ten-point graph.** As in the earlier H+B harmonic reduction, for a partial set of words write H for their four harmonic columns and R for the old Schur array after eliminating the old 30-dimensional regular block, before subtracting the unknown adjacency. Since the four crossing modes together with their partners saturate the rank bound, (R-A) must vanish as a bilinear form on ker H. When the positive five columns span F7^4, their sole relation is u. For a negative word y choose alpha_y with H_P alpha_y=H_y. Let D=R_PP-A_PP, r_y=R_Py, and m_y its unknown five-bit column of cross edges. Necessarily
u^T m_y = u^T(r_y-D alpha_y) and 0=R_yy-2 alpha_y^T r_y+alpha_y^T D alpha_y+2 alpha_y^T m_y (mod 7).
Test all 32 possibilities, retaining the actual degree and the old/new common-neighbor restrictions. For two remaining negative sites y,z their known mutual adjacency must equal, modulo 7,
R_yz-alpha_y^T r_z-alpha_z^T r_y+alpha_y^T D alpha_z+alpha_y^T m_z+alpha_z^T m_y.
Enumerate these columns with the positive degree totals. This is just the kernel bilinear condition for the explicit lifts e_y-alpha_y. In the original run a deficient positive rank was handled by reversing the signs if possible, or by the direct entire-matrix test if both sides were deficient. The release replay handles *all* deficient positive ranks by the direct test instead: enumerate the five-bit columns to the required row/column sums, apply weak common-neighbor bounds, compute the entire partial nullspace by elementary elimination and test K^T(R-A)K=0. It also independently compares direct and compressed six-point forms on the first 131,072 trials per sector and rechecks the very few near-solutions (all five individual cross-column domains nonempty) without the Schur compression. No time-limited or untested low-rank selections are counted as impossible.

| chart | e | matched excess keys | full-positive-rank signed pairs | all five individual column domains nonempty | deficient-positive-rank signed pairs | full completions |
|---:|---:|---:|---:|---:|---:|---:|
|0|1|729|75,482,811|16|43,075|0|
|0|2|1,224|24,155,037|0|18,861|0|
|0|3|269|25,910|0|25|0|
|29|1|2,946|16,708,298|2|5,668|0|
|29|2|3,583|15,408,308|1|7,459|0|
|29|3|654|140,382|0|52|0|

These are signed *partial configurations*, not graph counts. Since e=1,2,3 exhaust possibilities, neither labeled scalar chart extends. The witnesses and listed standard-library/C++17 recipe are relative to the previously published H+B graph and old Gram generator. The computations on different charts need not be treated as independent proofs of the entire rank-38 branch.

## Replay

Copy the chart data and prerequisites from the companion package with `cp ../scalar-star/pair-11.txt ../scalar-star/anchor_verify.py ../scalar-star/prepare_grams.py .` and run `python3 replay.py` here. This is a lengthy exhaustive replay. The original run included every indicated signed domain. The [extra direct replay](independent-run.txt) has now completed all six chart/edge-count sectors: 786,432 six-point quadratic restrictions agreed with direct nullspace elimination, all 19 near-leaves failed their full ten-site checks, and all deficient-rank tails were checked by the full matrix. This is a replay of the stated finite exclusions, not a global graph result.
