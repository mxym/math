# Rich 230 fields avoid the extremes of a lone Fano line

Zhang, Yongxian

**Scope.** This excludes the endpoint angle 15 for any rich 230 in a fixed extension with exactly one Fano line. In the rank-42 \(\{026,125,230\}\) face, existence of that line forces (M=50) or (51), and the witnessed same-residue pair can share the same Fano profile. It does not rule out this rank-42 face.

Work in one eligible maximal extension H of a hypothetical SRG(99,14,1,2). Suppose H has exactly one neutral014 line, oriented as r=1_P−1_N. Its two eligible Hoffman cocliques are C_+=W∪P and C_−=W∪N; W is the independent 15-set missing the support. Every other eligible Hoffman coclique C meets each endpoint in one, omits W, and selects one vertex in each signed Fano shore. This follows from the 1/8/15 overlap theorem, uniqueness of the 15 exchange line, and the Fano endpoint geometry: if C met W, it would meet neither shore; then the 7 vertices of one shore would demand 28 contacts with C but every vertex outside the shore pair has at most one contact to that shore. Any two distinct nonendpoint cocliques overlap in at most eight. Write c_C=−1_C.

Let b be a true charge-2 norm-30 field (four +1, twenty-six −1) in H. Its coclique angle is in {1,8,15}. Indeed the only possible product congruent to one modulo seven in the coordinate range is in {1,8,15,22}, and a product 22 gives neutral norm8 by b−c_C. Call b rich if it has at least 28 cocliques at angle8.

## Projection identities

Let E be the real −4 eigenspace, with projector Π=(3I−A+J/9)/7. For charge2 fields, write b°=b+(2/9)1 and c°=c+(2/9)1. These belong to E; normal shift subtracts 44/9 from their usual dot products. The station Gram on W is B=(3I+J/9)/7, since W is independent, with inverse (7/3)(I−J/42) and ||Π1_W||²=10. Since r vanishes on W, the W span and r are orthogonal. Let v' denote the orthogonal residual of v in E after removing these two spaces.

For any nonendpoint C, P_W c_C°=(1/3)Π1_W, perpendicular to r, with squared norm 10/9. Consequently (c_C°)' has squared norm16 and its inner product with a distinct nonendpoint residual is at most2. If u=b(W), then
  (b°)'·(c_C°)' = 2−u/3                 at angle8;
  ||(b°)'||² = 226/9 − (b·r)²/14
     − (7/3)[ Σ_{x∈W} b_x² + 4u/9 +20/27 −(u+10/3)²/42 ].
The last term follows by applying B inverse to the coordinate evaluations b°|W.

Since each support vertex of r has 4 neighbors across, each exterior vertex not in W has one per sign, and W is anticomplete to the support, A1_{P∪N}=2·1+2·1_{P∪N}−2·1_W. Taking its product with b and using Ab=−4b−4·1 yields u=3b(P∪N)+6. Together with b·c_{C+}=−u−b(P), and analogously for C−, this determines u and b·r from endpoint angles.

## No extreme fifteen for rich b

The endpoint pattern (1,15) is impossible: it requires |b·r|=14, forcing all seven vertices of one signed Fano shore to be positive in b, which has only four positives.

For (15,15), u=−12, b·r=0, and residual b squared norm at most 12 (use Σ_W b_x²≥12). For m simultaneous angle-eight nonendpoint cocliques, their sum has squared norm at most 14m+2m², but its product with residual b is 6m. Therefore 3m²≤14m+2m² and m≤14. Neither endpoint is middle.

For (8,15), orient r so these are the angles on C+,C−. Then u=−9, b(P)=1, b(N)=−6 and b·r=7. This follows directly by the preceding linear formulas. The set N has seven coordinates, exactly six −1 and one 0, call the latter x. For rich b, there are m≥27 nonendpoint middles. Since the residual sum's product with residual b is 5m, Cauchy's inequality forces
  ||(b°)'||² ≥25m/(14+2m) ≥675/68 > 16/3.
The exact residual norm formula bounds it by 10; if any b-positive is in W, the integer sum −9 forces Σ_W b_x²≥11 and thus the norm is at most 10−14/3=16/3, impossible. It follows that the residual squared norm is exactly 10.

Let H_C be the number of the m nonendpoint middles containing x. The point x is Fano-negative and anticomplete to W. Here Π1_W(x)=5/21, so P_W c_C°(x)=5/63. Furthermore P_W b°(x)=(5/21)(u+10/3)/10=−17/126, because its station pairing at x is constant on W. Removal of the r component contributes −(b·r)r_x/14=+1/2. Thus (b°)'(x)=0+2/9+17/126+1/2=6/7, whereas Σ_C(c_C°)'(x)=m/7−H_C. The residual vector v=Σ_C(c_C°)'−(m/2)(b°)' satisfies
  ||v||²≤14m−m²/2;     v_x=−2m/7−H_C≤−2m/7.
In particular m≤28; for 27≤m≤28 the squared-norm bound is at most 27/2 while v_x²≥(54/7)²>27/2, a contradiction.

Thus the only endpoint profiles for a rich b are (1,1), (8,8), (1,8) and its swapped form. No independence hypothesis on b's positives was used here.

## Real same-residue pair refinement (rank 42 palette {026,125,230})

In this specific palette, the independently verified populations give M∈{50,51} if the lone Fano line exists, and H_rich≥211,238 respectively. All rich fields have independent positive shore by the general edge-bearing bound. There are eight signed residue classes of a fixed nonzero norm in the determinant-49 anisotropic plane. In the asymmetric (1,8) case, reflection b↦b−r (for b·r=7) gives a genuine 230 in the same residue class: the charge stays two, norm is 30, and every raw charge2 norm30 is unit (a +2 shifts down to charge1 norm17; a −2 shifts up to charge3 norm33 with a positive coordinate, and larger absolute values violate the same floors). Reflection swaps the two endpoint angles and fixes every other angle, so pairs rich fields. Choose the +7 member of every pair. For each residue class count the two symmetric profiles and these asymmetric representatives as three separate groups. If every such group had size at most k, then H_rich≤8(1+1+2)k=32k; hence some group contains ≥7 at M50 or ≥8 at M51. These chosen fields share a residue and a fixed Fano angle, so no pair difference of norm14 (the only line is r, which cannot be perpendicular to itself). The original integer occupancy argument with 28 middle cocliques per field forces two in this same group to share at least fourteen. Their difference has norm 28,42,56 or70.

In the asymmetric group, norm70 is impossible for any same-orientation pair regardless of common-coclique count. For such a b, its reflection is unit, so b is nonnegative on P and nonpositive on N. The formula with (1,8) gives b(P)=2, b(N)=−5, leaving only two positives outside Fano support. Two such fields thus have ≥3 shared negatives on N, and mixed-sign overlaps only outside Fano support, at most four in all. Their ordinary dot product is ≥−1, whereas norm70 requires dot −5.

If the selected pair in the (8,8) group has norm70, then it has at least twelve shared nonendpoint middles. Its sum has W restriction exactly twelve −1 and three zero. To see this, set z=b+b' and u=z(W)=−12. Its charge4 center has square 274/9. The two Fano angles vanish. The projection on the W span has norm square (7/3)[Σ_W z_x²+8u/9+80/27−(u+20/3)²/42]. The residual square is 22 for the minimum Σ z_x²=12, and at most 52/3 if that integer sum is larger (it increases by at least two). At angle(8,8), the residual C product with z is 8. With m≥12 nonendpoint middles, Cauchy's inequality needs residual square ≥64m/(14+2m)≥384/19>52/3. Therefore the W values are 12×−1 and 3×0. Any mixed-sign occurrences on W must be among the remaining three zero sites; the individual signs on those three sites are not determined.

Public prior ingredients: the physical Fano endpoint theorem and W geometry are in research/conway-99/marked-coset-shells/README.md and the introductory facts of research/conway-99/four-root-exclusion/README.md; the overlap and angle inputs and population certificates are respectively the public commits 2821797a, 9f6ee3b8, 183fdf0 and 113e1422. The source for the single-Fano M=50/51 exact interval is the accompanying two-axis 180-orbit replay.


## Two-axis certificate for M=50 or 51

Now restrict to the rank42 graph-wide selected palette {026,125,230}. There is only one maximal extension. The two physical Fano endpoints are the actual 22-cocliques A,B with |A∩B|=15. The chart orders the two axes and averages the two possible orders; this does not assume a graph automorphism. A chart key (a,t,d,e) specifies charge, raw cost and the two ordinary dot products. Subtracting a constant folds charge modulo nine; translating by either physical endpoint or taking the negative gives exact orbit equalities on the averaged shell counts. Both endpoint marks are native, so translations preserve the residue, and the normalized nonzero shell counts are actual populations divided by eight; isotropic residues are counted literally. Centered products have numerators 9d−22a, 9e−22a, and the centered endpoint Gram has diagonal 154 and off-diagonal 91 in the denominator-nine normalization.

An actual third C has sizes (|C∩A|,|C∩B|,|C∩A∩B|) equal to (1,1,0), except for the two literal endpoints (22,15,15) and (15,22,15). The Fano line yields K014(7,−7)=1. Other compulsory literal rows have the following sources:
- There are 99 literal stationary marks d_x of charge 1 cost 23. Their axis products are 4−7[x∈A] and 4−7[x∈B], so the four occupancy counts come from a 15/7/7/70 partition.
- Every physical edge xy supplies D_E=d_x+d_y of charge2 cost36. Each recorded axis sees product 8−7|E∩A| or 8−7|E∩B|, with no edge internal to either coclique. The two per-set edge incidence totals are 14·22. The overlap incidence is 10·15+88, obtained from 14·15 edges meeting A∩B and 28 cross edges between the two size-seven Fano shores.
- Every physical triangle T supplies D_T of charge3 cost39 with axis products 12−7|T∩A| and 12−7|T∩B|. In each 22-coclique, 7·22 triangles meet the coclique; the two overlap counts add the 7·15 triangles through common sites and the 28 triangles with one endpoint in each opposite Fano shore. These station, edge and triangle labels are individually different as their +3 or +2/+1 stations identify the pivot set.
- C+d_x gives cost39 if x∈C and cost53 otherwise. In the latter case its literal +3 identifies x, giving injectivity across C. The former cost39 flags are precisely the disjoint station–coclique part of the established literal-339 inventory, disjoint from literal triangles; the +2 point identifies x. The distributions are given by the three membership sizes above.
- D_E−c_C at an edge E avoiding C gives cost42 native, and has two adjacent +2 marks on E, which distinguish the edge; its other sites cannot have positive value bigger than one. Therefore these forward labels are injective and disjoint from the simultaneously counted negatives, whose positive magnitude two occurs at most once. The edge distributions are obtained from the three individual 22-coclique degree equations. For A,B,C the number of edges simultaneously meeting A,B but missing C is 88+10|A∩B|−4(|A∩B|+|A∩C|+|B∩C|)+2|A∩B∩C|; inclusion–exclusion gives the remaining three bins. The literal charge calculations or sign of the output may equivalently be checked directly in regenerate.py.

The zero-centered ordinary folds, rank48 polar harmonic identities and rank44 level-seven two-cusp identities are the same public sources as in rank42-middle-incidences. To check the filed bounds, run python verify.py, which uses only the standard library. To independently regenerate every inequality starting from the bundled public source formulas, run python regenerate.py rebuilt.json with python-flint and SymPy installed (no optimizer), then python verify.py rebuilt.json. The exact rank is 157 out of 180, leaving 23 free coordinates. The nonnegative linear combinations bound the actual M between 99/2 and 23866253409/467544934, hence M is 50 or 51. Two additional checked bounds on K339(19,19) are recorded for reuse and are not needed for this conclusion.


The [self-contained replay archive](rank42-one-fano-rich.tar.gz) has SHA-256 `7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b`. Extract it before running the commands above.
