# Translation stabilizers of compressed signed progression arrays

**Scope.** All weights are explicit rational numbers. The arrays are sums of progression *multiplicity* arrays on a finite abelian group. Overlaps add with sign; taking the support or a set union is a different operation.

## 1. Statement and encoding

Let \(G=\prod_{j=1}^n\mathbb Z/b_j\mathbb Z\), with positive \(b_j\) in binary. No prime decomposition of the \(b_j\) is supplied or required. Translations act by \(\tau_v h(x)=h(x-v)\); let \(\delta_a\) denote the unit mass at \(a\). For \(v\in G\) and a nonnegative binary integer \(\ell\), write
\[
B(v,\ell)=\sum_{h=0}^{\ell-1}\tau_{hv}.
\]
This is a group-algebra operator, with repetitions counted when the segment wraps. Specify \(k\) directions \(v_1,\ldots,v_k\). An input array is described as
\[
 f=\sum_{i=1}^{s}c_i
 \left(\prod_{j=1}^{k}\prod_{h=1}^{e_{ij}} B(v_j,\ell_{ijh})\right)\delta_{a_i},
 \qquad e_{ij}\le D,
\]
where both the shifts \(a_i\) and the rational weights \(c_i\) are explicit, and the factors of each product are listed. Neither the group rank \(n\) nor the number of terms \(s\) is bounded.

**Theorem.** For fixed \(k,D\), the complete translation stabilizer
\[
 S_f=\{t\in G:\tau_tf=f\}
\]
has a deterministic construction in time polynomial in the binary input size. It is output by generators in the given coordinates, or by a Hermite basis of its preimage in \(\mathbb Z^n\). Given two arrays \(f,g\) whose combined direction list and multiplicities meet the same bounds, one can compute whether \(\tau_t f=g\) for any \(t\), and output the complete nonempty solution set as \(t_0+S_f\). In particular, if \(G=\mathbb Z/N\mathbb Z\) then the least positive circular period, with period \(N\) for a trivial stabilizer, is computed without listing the entries.

## 2. Compressed differences without loss of equality

It suffices to consider integer weights, clearing all denominators by the same integer for both arrays. For a subgroup \(H\) let
\[
\mathcal A_H=\frac1{|H|}\sum_{v\in H}\tau_v.
\]
The operators are idempotents and \(\mathcal A_H\mathcal A_K=\mathcal A_{H+K}\), since every element of \(H+K\) has the same number of representations as a sum from \(H\) and \(K\). Write \(H_J=\langle v_j:j\in J\rangle\) for \(J\subseteq[k]\), with \(H_\varnothing=\{0\}\). For \(I\subseteq[k]\) put
\[
P_I=\prod_{j\in I}\mathcal A_{H_{\{j\}}}
       \prod_{j\notin I}(1-\mathcal A_{H_{\{j\}}})
    =\sum_{J\supseteq I}(-1)^{|J\setminus I|}\mathcal A_{H_J}.
\]
They are pairwise orthogonal idempotents summing to the identity and commute with every translation. On the range of \(P_I\), \(\tau_{v_j}\) is the identity for \(j\in I\). For \(j\notin I\), \(1-\tau_{v_j}\) is injective on that range: a vector fixed by \(\tau_{v_j}\) is fixed by the corresponding average, whereas all vectors in \(\operatorname{im}P_I\) are annihilated by this average. Thus the operator
\[
E_I=\prod_{j\notin I}(1-\tau_{v_j})^D
\]
is injective there. Both sides of \(\tau_t f=g\) are equal if and only if the corresponding pairs \(E_IP_I\tau_tf,E_IP_Ig\) are equal for all \(I\).

For each \(I\) the array \(E_IP_If\) equals \(P_I h_I\) for a sparse point-mass sum \(h_I\). To get \(h_I\), in each summand of \(f\) replace the factors of active direction \(j\in I\) by the scalars \(\ell_{ijh}\). For inactive \(j\notin I\), replace the product of segment factors by
\[
(1-\tau_{v_j})^{D-e_{ij}}\prod_{h=1}^{e_{ij}}(1-\tau_{\ell_{ijh}v_j}).
\]
Indeed, \((1-\tau_v)B(v,\ell)=1-\tau_{\ell v}\) in the group algebra, including for \(\ell=0\), and the active replacement holds after \(P_I\). There are at most \(2^D\) expanded terms per inactive direction, by \((D-e+1)2^e\le 2^D\). In particular the number of point masses is at most \(s\,2^{kD}\); all locations use binary scalar multiplication in \(G\). This step does not expand any segment into its entries.

Use the scaled arrays \(f_I=|G|E_IP_If\), and similarly \(g_I\). Applying \(\mathcal A_{H_J}\) to \(\delta_a\) gives \(\mathbf 1_{a+H_J}/|H_J|\), so each scaled array is a list of at most \(s\,2^{kD+k}\) coset indicators with integer coefficients. The only subgroups in these lists are the \(H_J\). These arrays need not be sparse as functions, and they are never expanded on \(G\).

## 3. Correlation is a table of finitely many coset families

For coset indicators, the exact correlation is
\[
\big\langle \mathbf 1_{a+H},\tau_t\mathbf 1_{b+K}\big\rangle
   =|H\cap K|\,\mathbf 1_{a-b+H+K}(t).
\]
In fact the two translated cosets intersect precisely for the indicated differences; if nonempty their intersection is a coset of \(H\cap K\). In our lists \(H_J+H_K=H_{J\cup K}\), so even after taking correlations the total number of subgroup types is at most \(2^k\).

Compute the coset table for \(C(t)=\sum_I\langle g_I,\tau_t f_I\rangle\) by multiplying out pairs of coset entries, combining equal cosets within each subgroup type and discarding zeros. Compute \(R=\sum_I(\|f_I\|_2^2+\|g_I\|_2^2)\) from the self-correlation tables at zero. The exact, unnormalized real inner product gives
\[
 R-2C(t)=\sum_I\|g_I-\tau_tf_I\|_2^2.
\]
It follows that the desired relation is exactly \(2C(t)=R\). This is a criterion for equality, not an identity between original and transformed distances; it uses positivity of squares for rational-valued arrays.

Here is how to use the criterion without enumerating \(G\). Suppose family \(j\) in the table has \(m_j\) listed cosets of a given subgroup, with associated weights. A profile selects one listed coset of that family, or declares there is no hit. Because cosets of one subgroup are disjoint, every point has a unique profile and the score \(C\) is constant there. Keep only profiles whose selected coefficients sum to \(R/2\) (equivalently test twice their sum against \(R\)).

The region for a profile is the intersection of its selected cosets, minus the union of all listed cosets in the no-hit families. For a given no-hit family the factor for avoiding it is \(1-\sum_a\mathbf 1_{a+H}\); expanding the product of these factors requires at most one chosen coset per no-hit family in each term. The count of a profile, also with an optional extra coset excluded, is therefore an inclusion-exclusion sum of coset intersection counts, with one further subtraction per term for the optional exclusion. The same sum works with extra fixed coordinates or an interval in one coordinate. Summed over profiles, the number of elementary counts before the polynomial overhead is at most \(\prod_j(2m_j+1)\): each family contributes \(m_j\) selected-coset possibilities or \(m_j+1\) inclusion-exclusion possibilities for its no-hit choice. Impossible profiles simply count zero.

## 4. Computing coset counts, witnesses, and the subgroup

Let \(\Lambda=\operatorname{diag}(b_1,\ldots,b_n)\mathbb Z^n\). Preimages of group subgroups are full-rank lattices \(L\supseteq\Lambda\). Their sizes in \(G\) are \(\det\Lambda/|\det L|\), using the determinant of a basis for \(L\). To intersect two affine cosets with lifted bases \(U,V\) and representatives \(a,b\), solve \(Uu-Vv=b-a\) over \(\mathbb Z\). A particular solution gives a common representative, and the images under \(U\) of the first-coordinate blocks of a basis of the homogeneous kernel generate the intersection lattice. Polynomial-time Smith and Hermite forms provide these operations and keep subsequent lattice bases of polynomial bit size. Further affine coordinate equalities are ordinary coset intersections.

For a single coordinate \(j\), a nonempty coset \(a+H\) projects to \(a_j+\pi_j(H)\) in \(\mathbb Z/b_j\). If the cyclic subgroup \(\pi_j(H)\) has step size \(d\mid b_j\), then \(d\) is the gcd of \(b_j\) and the \(j\)-coordinates of generators of \(H\). Every occupied coordinate has exactly \(|H|/(b_j/d)\) preimages. The number of representatives in an integer interval \([u,v]\subseteq[0,b_j-1]\) is consequently
\[
\frac{|H|}{b_j/d}\left(\left\lfloor\frac{v-a_j}{d}\right\rfloor-
                   \left\lfloor\frac{u-1-a_j}{d}\right\rfloor\right).
\]
This proves the claim about counts also for large \(n\); there is no fixed-dimensional integer-point oracle in the proof. Once a feasible profile is known, binary search in each coordinate, conditioning on the earlier chosen coordinates, locates one witness with \(O(n+\log|G|)\) count queries.

For the stabilizer, run the self-matching test with an optional excluded subgroup \(K\), initially trivial. If there is a witness outside \(K\), adjoin it and repeat. The new \(K\) is still contained in \(S_f\), and its order at least doubles at each strict enlargement. After at most \(\lfloor\log_2|G|\rfloor\) enlargements, the first unsuccessful query certifies \(K=S_f\). For the mixed matching task, omit the exclusion and find a witness \(t_0\) if any; all other solutions differ from \(t_0\) by elements of \(S_f\). In the cyclic case the gcd of \(N\) and stabilizer generators (or \(N\) if none) is the least positive circular period.

The table construction uses at most \(s^2\,2^{2kD+3k}\) pair entries before combining (use the total number of terms for two arrays). For \(M\) final entries in a table, profile search costs at most \((2M+1)^{2^k}\) times a polynomial in the binary input length, with \(k,D\) fixed. Each arithmetic input and intermediate coefficient has polynomial bit length: the lengths are multiplied only within explicit factor lists, average denominators divide \(|G|\), and correlation coefficients have a single further group cardinality factor and a sum over polynomially many pairs. This is a bit complexity statement for fixed \(k,D\), not a uniform polynomial bound as those parameters vary.

## 5. Scope example, checks, and prior work

For \(G=(\mathbb Z/2u)\times(\mathbb Z/2v)\), let \(v_1=(2,0)\), \(v_2=(0,2)\) and \(H=\langle v_1,v_2\rangle\). Full segments of lengths \(u,v\) in these directions give a convolution equal to \(\mathbf 1_H\). The sum of that array and its translate by \((1,1)\) has stabilizer exactly \(H+\langle(1,1)\rangle\): it is the indicator of that subgroup. The stabilizer can thus extend outside all the \(H_J\) used in the correlation table. The integers \(u,v\) can be arbitrarily large.

Independent exact small-group checks compared direct multiplicity expansion with the projected differences, correlation tables, and full stabilizers and transporters for 1,500 signed inputs, including 4,118 wrapped intervals, 11,142 projected-array comparisons, 57,262 individual correlation comparisons, and 138 proper nontrivial stabilizers. Profile inclusion-exclusion and coordinate search were separately compared with explicit candidates (676 counts and 230 positive witnesses). A separate check compared 2,500 coordinate-fiber interval counts against explicit cosets. These are checks of the identities, not the source of the general bounds.

Orthogonal decomposition by periods for explicitly supplied cyclic signals has prior work, including Muresan and Parks, [*Orthogonal, Exactly Periodic Subspace Decomposition*](https://doi.org/10.1109/TSP.2003.815381), and Vaidyanathan, [*Ramanujan Sums in the Context of Signal Processing, Part I*](https://authors.library.caltech.edu/records/3c8eh-xc275). For concatenation-based compressions, Lifshits, [*Solving Classical String Problems on Compressed Texts*](https://arxiv.org/abs/cs/0604058), §IV.A, treats word periods in straight-line-program representations. Levy and Shapira, [*Computing Consecutively Maximal Periodic Patterns Over APT Compressed Data*](https://doi.org/10.1109/DCC62719.2025.00028), study local repeated patterns of monotone sequences represented by an arithmetic-progression tree. The integer-lattice subroutines used here are standard, in particular Kannan and Bachem, [*Polynomial Algorithms for Computing the Smith and Hermite Normal Forms of an Integer Matrix*](https://doi.org/10.1137/0208040). The point of the present argument is the joint reduction from bounded-direction segment convolutions to few subgroup families and exact affine-coset profiles, with variable ambient group rank and signed weights. It asserts no complexity for arbitrary compressed representations or for the supports of overlapping arrays.
