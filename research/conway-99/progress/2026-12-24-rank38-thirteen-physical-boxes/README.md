# The thirteen physical four-corner types, with paid 022 and 028 restrictions on all marking faces

Zhang, Yongxian

Work at rank 38 without supposing any of the shells 016, 026, 337 empty. All variables below count *actual* boxes, not triples of mere pairwise perpendicular vectors and not an independent inventory for each center. On a signed center \(q\) of cost \(s\), use two different splits \(q/2\pm w_i,\ q/2\pm w_j\) into genuine 018s, with half-vectors taken up to sign. The three unoriented perpendicular axes are \(q,w_i+w_j,w_i-w_j\). Their squared norms sum to \(s+4(18-s/4)=72\). The three axes give back the four corners as half-sums, up to signs; hence an unordered axis triple is charged at every actual center of that cost with its literal multiplicity. The cost of each axis is even, at least 16 (two non-antipodal 018s have absolute real product at most ten), not 18 by [the all-rank no-9 theorem](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d), and at most 40 since both other costs are at least 16. Thus the list is exactly the following **possible cost labels**; no claim that each label occurs:
\[
\begin{gathered}
(16,16,40),(16,20,36),(16,22,34),(16,24,32),(16,26,30),(16,28,28),\\
(20,20,32),(20,22,30),(20,24,28),(20,26,26),
(22,22,28),(22,24,26),(24,24,24).
\end{gathered}
\]
A label alone does not certify a genuine box. Retain, for each type with a 028, the number of its 028s having zero residue. For instance \(T_0,T_1\) refer to \((20,24,28)\) with its 028 native or nonnative, \(U_0,U_1\) similarly to \((22,22,28)\); \(Z_j\) denotes \((16,28,28)\) with *exactly* \(j\in\{0,1,2\}\) native 028s. Put \(z_0=\sum jZ_j,\ z_1=\sum(2-j)Z_j\), actual incidences on native and nonnative axes. Do not multiply the \(Z_j\)'s by two again. Let \(X,Y,W\) denote \((16,24,32),(22,24,26),(16,22,34)\), respectively; \(X,Y\) are exactly the supplies in [the 024/022 prices](https://github.com/mxym/math/commit/42f4245ad57878dc522c37d7c14b9fa7b661419b).

## The 022 paid true-38 price

At a fixed actual \(q\) of cost 22, allowed absolute doubled half-products are \(1,3,5,9\), as proved in the cited projector paper. The cases \(1,9\) are exactly one incident actual \(Y,W\) respectively, with 022 occurring once in either box. Delete at most one endpoint from each such bad pair. On the remaining splits only \(\pm3,\pm5\) doubled products occur. Consequently the normalized norm-one five-sphere has only finite products \(\pm1,\pm3\); there are *no residual perpendicular pairs*, i.e. no doubled product seven.

Apply the final 39-point checker in [the true 38 theorem](https://github.com/mxym/math/commit/394810f9803970032b6c9910e8bdc3b178fc61a4) to any choice of one representative per surviving residue. Its two supplementary rows are \(d_0\le2\), now automatic since \(d_0=0\), and the genuine generator bound: nine coherent splits would have ordinary total squared norm \(9/2\), impossible since their half-integral coordinates on the 22 singleton sites of this unit-only shell have squared mass at least \(22/4\). Hence every generator contains at most eight. All preceding rooted three-point Gram/probability constraints still hold: the restrictions involving a 7-product, including both negative \((7,7,3),(7,5,5)\) cycles, are vacuous. Real and finite moment positivities and permutation identities on the retained classes do not invoke missing shells. The earlier 405 three-root/9,541 four-root computations to deduce the \(d_0\)-bound are *not* applied to a defect-containing graph. This gives at most 38 distinct directions after deletion. Equal-residue pairs of different original splits count native \(U\) incidences, summed over both 022 axes. Thus on every face
\[
 (E_7-W-Y)_+^2\le38L_{22}(E_7+4U_0).
\]
Here \(L_{22}\) is the full true unoriented inventory, not the pure-face specialization; explicitly it is
\[
 4G_{018}-28294-\tfrac14(7G_{014}+7G_{020}+G_{024})
 -G_{333}-\tfrac12G_{335}+\tfrac12G_{016}+\tfrac14G_{026}+\tfrac12G_{337},
\]
by averaging the [complete unshifted harmonic equation](https://github.com/mxym/math/commit/7dca05b6cb9b84476ea5477d6272948c569f919e), \(2U=16A+2D+W_{\rm harm}-1316-56f-7S-V\), over the 17,200 planes, using visibility 400 for all six nonsingular shelves and 50 for an unoriented Fano. If the 016 axis and 022 axis of \(W\) are fixed there is at most one box: two distinct half-third-axes with cross product \(z\) would give 018 corner extremes \(z\pm38/4\); to be integral in \([-10,10]\) one needs \(z=\pm1/2\), but each possibility includes forbidden absolute angle nine. Hence \(W\le L_{16}L_{22}\). The same \(Y\) must not be charged separately as stock elsewhere.

## The 028 paid split shelf

For a signed \(h\) of norm 28 the half-splits have square 11. Their absolute real product is an integer \(t\in\{0,1,3\}\), since the corners give \(7\pm t\), of magnitude at most ten and never nine. The cases \(0,1,3\) are genuine \(U,T,Z\), respectively. At this particular \(h\) delete at most one split for each \(t=3\) pair. All remaining products are \(0,\pm1\). Write \(d_h\) for the original number of such bad pairs. Every one determines a distinct physical 016 on this \(h\), since fixing 028 and 016 fixes at most one box (their cost sum \(44>40\): the two-center extreme product proof from the [paid twelve theorem](https://github.com/mxym/math/commit/b8cc76819c46cc2911380d2f0a519b55f03d9364)). Thus \(d_h\le L_{16}\); also \(\sum_{\rm native}d_h=z_0,\sum_{\rm nonnative}d_h=z_1\).

Here [the seven-split proof](https://github.com/mxym/math/commit/eba42de4cd9d88a7ff16f090424641a4cbaa5ecd) applies to this **one retained subfamily**, not the unedited collection. The role of missing shells in its angular input was to leave \(0,\pm1\). For clarity, disjoint private supports follow because \(w_i\pm w_j\) have costs 20,22,24 and these shells are unit-only even with 016 or 026 present: shifting a double by a station would give a charge-one vector of cost at most \(24+23-28=19\) which is impossible. Indeed for a charge-one field of cost at most 19, station shifting any negative double gives charge two of cost below 22, and shifting a positive double gives a neutral of cost below 14 (zero would be a station of cost 23). Thus it is unit, with some k≤4 positive and 11+k negative sites. Each negative sees at least two positives since its neighbor-value sum is two, requiring 11+k≤2 binom(k,2), impossible for 0≤k≤4. All other inputs, including the [arbitrary-unit-028 shore bounds](../2026-12-21-last-six-native28-edge/README.md), the [ordinary-123 and Fano classification of doubles](https://github.com/mxym/math/commit/4fcf55ef73cd6fa732e84f6f970c8a6ab3c35529), private height integer moments, matching, and compressed real Grams for eight selected splits, depend on actual \(h\) and those selected splits, not on absence of a raw 026 or 016 elsewhere. The proof for a nonnative marked-Fano axis even gives six but only seven is needed here. It follows that \(n_h\le7+d_h\). For a nonnative \(h\) the [finite chart](https://github.com/mxym/math/commit/2b989bcb62b507a1c90108153c503f7aaece8c42) for the remaining half-products \(0,\pm1\) further gives at most 15 mixed pairs and \(m\le (34+b)/7\) for the surviving split count \(m\) and mixed pair count \(b\). These are subset statements.

Let \(H_0=C_{028}/2,\ H_1=(G_{028}-C_{028})/2\). Write \(a_4\) for unordered pairs of unoriented true 018 lines with real absolute product four, \(c_4\) for the subset with coincident projective residue. Their unique short difference has norm 28; it is native precisely for \(c_4\). On a native \(h\) the retained count \(m\le7\) satisfies \(m\le6+\binom m2/21\), and all retained pair incidences are \(T,U\). Consequently
\[
 \begin{split}
 c_4 &\le 6H_0+(T_0+U_0)/21+z_0,\\
 a_4-c_4 &\le(34H_1+T_1)/7+z_1.
 \end{split}
\]
If a certified upper threshold \(L_{16}\le D\) is imposed (including \(D=0\)), then at most \(7d_h+\binom{d_h}{2}\) additional pairs involve deleted splits. The original \(d_h\) bad pairs are among these and are not mixed or complementary. Therefore
\[
  T_0+U_0\le21H_0+(D+11)z_0/2,\qquad
  T_1\le15H_1+(D+11)z_1/2,\qquad z_i\le D H_i .
\]
For \(G_{016}=0\) all these loss terms vanish even if 026 and/or 337 are present. None of the derived inequalities by itself excludes a whole marking face.