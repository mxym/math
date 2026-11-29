# Toric clock circuits and joint Sturmian word counts

**Abstract.** Take several Sturmian readouts of one totally irrational torus translation along prescribed integral linear forms, with arbitrary phase offsets and independent observation windows. A toric circuit does not allow arbitrary intersecting observation times: it locks the time differences within each connected component of the restricted vector matroid. We give an exact signed sum of interval intersections for sufficiently fine joint word counts, and an exact quotient-zonotope test for a word even before that threshold. The formula separates phase resonances and lattice multiplicities, and gives a sharp maximality test against generic phases. Conversely, a polynomial number of two-speed exact word-count queries recovers the effective labelled normal configuration up to integral coordinate change and signs. The inverse uses a known entry bound and, for polynomial bit-length cutoffs, an explicitly given algebraic translation; an exact count oracle, not the long observed strings, is the input to that inverse algorithm.

## 1. Model and statements

Let \(\mathbb T=\mathbb R/\mathbb Z\), \(d\ge1\), \(k\ge d\), and let the nonzero row vectors \(v_i\in\mathbb Z^d\), \(1\le i\le k\), generate \(\mathbb Z^d\) over \(\mathbb Z\). Write \(V\) for the matrix of these rows and \(\ell_i(x)=v_i\cdot x\pmod 1\). The assumption says that \(V:\mathbb T^d\to\mathbb T^k\) is an embedding. It does not require a basis of determinant 1 to be present among the rows. The chosen real translation \(\alpha\in\mathbb R^d\) satisfies that \(1,\alpha_1,\ldots,\alpha_d\) are linearly independent over \(\mathbb Q\). For phases \(\gamma_i\in\mathbb T\) set \(\theta_i=\{v_i\cdot\alpha\}\in(0,1)\). At time \(j\) the \(i\)-th readout is
\[
 s_i(x,j)={\bf1}\bigl[\{\ell_i(x)-\gamma_i+j\theta_i\}\in [1-\theta_i,1)\bigr].
\]
Only **regular** sequences are counted: choose a single initial point avoiding all readout endpoints at all integer times, and take all time translates of its finite observations. Such points have full Haar measure, and the language is independent of the chosen regular point by minimality. In particular isolated patterns at simultaneous endpoints do not enter the count.

For each \(i\) choose an integer start \(o_i\) and a length \(n_i\ge1\). The selected symbols are the \(n_i\) entries at times \(o_i,\ldots,o_i+n_i-1\) in channel \(i\), with all these intervals translated by the same time when counting occurrences. Let \(P_\gamma(\mathbf o,\mathbf n)\) be the number of distinct tuples of selected strings. The associated **cut** window is
\[
 I_i=[o_i,o_i+n_i]\cap\mathbb Z,\qquad N_i=|I_i|=n_i+1,\qquad
 H_{i,j}=\{x:\ell_i(x)=\gamma_i-j\,v_i\cdot\alpha\bmod1\},\quad j\in I_i.
\]
Write \(g_i(n_i)\) for the largest circular gap among \(\{-j\theta_i:0\le j\le n_i\}\). The lengths, not the phases or the starts, determine these gaps.

For \(S\subseteq[k]\) let \(r(S)\) be the rank of its rows and let \(\mathcal D(S)\) be the connected components of its vector matroid: merge indices linked by a circuit, and leave indices in no circuit as singleton components. Circuits are the minimal nonempty linearly dependent sets. For \(r(S)=d\) put
\[
 \tau(S)=[\mathbb Z^d:\sum_{i\in S}\mathbb Z v_i],
\]
the positive gcd of the absolute order-\(d\) minors. Define the time-alignment set \(J_S\subseteq\mathbb Z^S\) as follows. Take an integer basis of the relations \(\sum_{i\in S}c_i v_i=0\). For each such basis relation \(c\), ask if there exists \(h_c\in\mathbb Z^d\) with
\[
 \sum_{i\in S}c_i\gamma_i=\alpha\cdot h_c\bmod1.
\]
The vector, when it exists, is unique. If any does not exist, set \(J_S=\varnothing\). Otherwise set
\[
 J_S=\left\{\mathbf j\in\mathbb Z^S:
               \sum_{i\in S}c_i j_i v_i=h_c\text{ for all these }c\right\}. \tag{1}
\]
If the relation list is empty, there is no restriction.

Let \(H\) have as its rows any integral basis of the annihilator \(\{z\in\mathbb Z^k:z^{\mathsf T}V=0\}\), transposed into row notation. In particular, for \(k=d\) the matrix \(H\) has no rows. A sufficient common fineness condition is
\[
        \sum_{i=1}^k |H_{a i}|\,g_i(n_i)\le1\quad\text{for every row }a. \tag{2}
\]
For each fixed \(V,\alpha\) this holds whenever each \(n_i\) is sufficiently large, simultaneously for **all** phases and all starts.

**Clock formula.** Every nonempty \(J_S\) consists of one integer vector \(\mathbf j^*\) plus arbitrary common integer time shifts in its separate components \(D\in\mathcal D(S)\). Set \(A_S=0\) if \(J_S=\varnothing\); otherwise set
\[
       A_S=\prod_{D\in\mathcal D(S)}
              \left|\bigcap_{i\in D}(I_i-j_i^*)\right| . \tag{3}
\]
Then the number of toric chambers is the following signed sum for all the stated windows. Under (2) it also equals the word count:
\[
    \boxed{P_\gamma(\mathbf o,\mathbf n)
       =\sum_{r(S)=d}(-1)^{|S|-d}\tau(S) A_S.} \tag{4}
\]
Without (2) the word count need not equal the chamber count. Section 2 gives an exact word test and the multiplicity of a word's chamber lifts at **any** windows. Section 4 gives a complete test for attaining the generic-phase count in the fine regime. Section 5 makes the inverse claim precise.

In particular, with common starts 0 and common length \(n\), an alignable component with time spread \(\Delta_D=\max_{i\in D}j_i^*-\min_{i\in D}j_i^*\) contributes \((n+1-\Delta_D)_+\). For fixed phases the ordinary joint factor complexity is eventually a polynomial in \(n+1\) of degree \(d\). If \(\gamma=Vx_0\) for some \(x_0\), the spread of each component is zero and the sign sum uses \((n+1)^{|\mathcal D(S)|}\) at every sufficiently fine common length. If no two rows are proportional, then the degree-\(d\) part is phase independent and, in any fixed positive-ratio scaling of independent lengths, is the sum of the basis monomials \(\tau(B)\prod_{i\in B}N_i\). The proof and inverse allow proportional rows too.

## 2. Exact word fibres independently of width

We spell out the distinction between a symbolic tuple and a connected component. For one channel, write \(y=\{\ell_i(x)-\gamma_i+o_i\theta_i\}\). The successive word prefix sums are exactly \(\lfloor y+h\theta_i\rfloor\), \(1\le h\le n_i\), by telescoping. As \(y\) increases from 0 to 1, these coordinates are nondecreasing and each jumps at its own distinct point \(\{-h\theta_i\}\). Thus the \(n_i+1\) open arcs separated by these points and 0 have pairwise distinct labels. In the original projection they are the arcs with endpoints \(\gamma_i-j\theta_i\), \(j\in I_i\).

For any tuple of individual arc labels lift the corresponding open circular arcs to intervals \(B_i=(a_i,b_i)\subset\mathbb R\) of width strictly less than 1. Set \(B=\prod_i B_i\). The map \(\mathbb R^k\to\mathbb T^k\) is a homeomorphism from this open box onto the product of arcs. Also
\[
 \operatorname{im}(V:\mathbb T^d\longrightarrow\mathbb T^k)
   =\{z\bmod\mathbb Z^k:Hz\in\mathbb Z^{k-d}\}.
\]
Indeed, the columns of \(V\) are a basis of a primitive sublattice: by the row-generation assumption they have an integral left inverse. Complete the columns to an integral basis of \(\mathbb Z^k\); the complementary dual rows give an integer basis of the annihilator, and any other such basis differs by a unimodular matrix. This proves the displayed identity and \(\ker_{\mathbb R}H=\operatorname{im}_{\mathbb R}V\).

The preimage of the tuple is therefore homeomorphic to the disjoint union
\[
        \coprod_{\nu\in H(B)\cap\mathbb Z^{k-d}}
                 \{b\in B:Hb=\nu\}. \tag{5}
\]
Every nonempty slice is relatively open in an affine \(d\)-plane, bounded and convex. In particular it is connected, is the interior of a \(d\)-polytope in that plane, and is homeomorphic to an open \(d\)-ball. Distinct slices are different components since the continuous map \(b\mapsto Hb\) takes discrete values on the union. Changing integral lifts translates \(H(B)\) integrally, without changing any count or criterion. The tuple is a regular observation precisely when \(H(B)\) meets the integer lattice; in that event the number of its chambers is this lattice-point count. Indeed all nonempty slices correspond to open sets in \(\mathbb T^d\), and a regular dense orbit visits each. No chamber crosses a cut, so summing all the slices counts exactly the chambers. When \(k=d\), the lattice in the zero-dimensional quotient has its single point, as usual.

The width of the \(a\)-th linear coordinate of \(H(B)\) is at most \(\sum_i |H_{a i}|g_i(n_i)\). The coordinate range is an open interval of width at most 1 and cannot contain two integers. Thus (2) forces the entire open box image to contain at most one integer vector, proving word/chamber equality. The irrational rotations of each nonzero row have maximal gaps decreasing to zero, which proves the stated uniformity of (2). For literal chamber counting alone, even a full-rank **sublist not generating** the whole integer lattice has open-ball chambers. A basis sublist gives a finite covering of \(\mathbb T^d\), with each simply connected product of arcs lifting to disjoint affine boxes. Remaining lifted cut planes partition each such box into convex cells.

The width qualification is real. Take \(d=1\), \((v_1,v_2)=(2,3)\), \(\alpha=(\sqrt2-1)/4\), zero phases and \(n_1=n_2=1\). For the tuple \((0,0)\), \(H=(3,-2)\) and
\[
       H(B)=(-2+6\alpha,\ 3-6\alpha),
\]
containing the four integers \(-1,0,1,2\). The two cut lists together have eight distinct points on the circle: four from the first row, six from the second, with the two overlaps at \(0,-\alpha\). Since \(0<\alpha<1/6\), the first bit is 1 only on \((1/2-\alpha,1/2)\) and \((1-\alpha,1)\). The second is 1 only on \((1/3-\alpha,1/3)\), \((2/3-\alpha,2/3)\), and \((1-\alpha,1)\). These intervals exhibit all four tuples, with component counts \(4,2,1,1\). Thus the chamber count is eight but the word count is four.

## 3. Phase alignment and compressed inclusion–exclusion

For \(S\) and a selection of one time \(j_i\) per row, let \(b_i=\gamma_i-j_i v_i\cdot\alpha\bmod1\). Smith form of the row map \(x\mapsto(\ell_i(x))_{i\in S}\) says that its image is precisely the annihilator of its integer relation lattice. This applies even when a single level has several connected components. Consequently the cut intersection is nonempty exactly when \(\sum_{i\in S}c_i b_i=0\bmod1\) for each relation-basis vector \(c\). This condition is exactly (1), by rational independence of \(1,\alpha_1,\ldots,\alpha_d\). Whenever nonempty, the intersection is a translate of the kernel of the row map. That kernel is a finite union of tori of dimension \(d-r(S)\); for full rank it has exactly \(\tau(S)\) points.

For the homogeneous time constraints, take any circuit \(C\). Its relation has dimension one, with all coefficients nonzero. If \(t=(t_i)_{i\in S}\) satisfies all homogeneous equations, then for a circuit relation \(c\),
\[
           \sum_{i\in C} (c_i t_i)v_i=0 .
\]
The new relation is proportional to the old one; hence \(t_i\) is constant on \(C\). Conversely the circuit relations span the rational relation space (subtract a suitable scalar multiple of a circuit relation in a dependent support to eliminate an index, and induct on the support). Thus any vector constant on the circuit components satisfies all homogeneous basis equations. This proves the assertion about integer translations of \(J_S\), since differences of two integer solutions have **integer** component constants; every such constant is allowed. Counting their independent choices in the cut windows gives (3). This argument uses rational circuits to prove the kernel statement, not as a substitute for the full integer relation lattice in the torus image test.

Apply the compactly supported Euler valuation to the complement of the finite list of cut levels. Each chamber contributes \((-1)^d\), by Section 2. All intersections of rank less than \(d\) contribute zero as unions of positive-dimensional tori; the empty-index term is also zero since \(d\ge1\). Intersections containing two distinct times in the same row are empty, by irrationality. Inclusion–exclusion over the remaining selectors gives precisely (4). The finite list may include coincident geometric levels in different rows; inclusion–exclusion and the selector argument are still valid for that indexed list. This is the toric Euler/Zaslavsky mechanism of Ehrenborg–Readdy–Slone, not a new region theorem for arbitrary arrangements. Here its large intersection list has been compressed into the time-lock product for each row subset. For a full-rank partial sublist, the same computation gives its own chamber count, using the last assertion of Section 2.

For common lengths, the clipped affine expressions (3) give the eventual polynomial. Every component has rank at least one and the ranks add, so the degree is at most \(d\). Every tuple of words in any \(d\) independent channels occurs: the row map onto their \(d\)-torus is onto and the product box is open. Adding channels to a profile cannot reduce its size; this proves degree \(d\). When the matroid has no proportional rows, a nonsingleton component has rank at least two, so any dependent full-rank subset has fewer than \(d\) components. This proves the statement about the degree-\(d\) term. As a small example, rows \((1,0),(0,1),(1,1)\) give \(3(n+1)^2-(n+1)\) in the fine zero-phase regime. With only the third phase changed to \(\alpha_1\bmod1\) the correction is \(n\), and with that phase \(1/2\) it is zero. The last assertion follows from rational independence; the preceding correction uses \((j_1,j_2,j_3)=(j_3-1,j_3,j_3)\).

## 4. Generic bound and its exact equality condition

For fixed windows, the basis expression
\[
       G=\sum_{\substack{|B_0|=d\\r(B_0)=d}}\tau(B_0)\prod_{i\in B_0} N_i \tag{6}
\]
is the chamber count for generic phases, and hence the word count for generic phases under (2). More precisely the actual chamber count is at most \(G\), and equality holds if and only if **no circuit of rows has a compatible selection of cut times in the stated windows**. This last test can use (1) and (3) for each circuit, including circuits of rank less than \(d\).

To see the exact deficit, take the finite set of points \(x\) incident to some full-rank cut intersection. Let \(M_x\) be the full-rank matroid on the rows whose cuts contain \(x\) (at most one selected time per row). Its basis count is \(T_{M_x}(1,1)\), and summing this over \(x\) gives \(G\) by counting basis incidences. By grouping the full-rank Euler terms at the same points, the chamber count is \(\sum_x T_{M_x}(1,0)\). As is classical, \(T_{M_x}(1,0)\) counts bases with no broken circuit, with respect to any fixed order. Thus the deficit is
\[
       \sum_x\bigl(T_{M_x}(1,1)-T_{M_x}(1,0)\bigr).
\]
Every summand is nonnegative. If \(M_x\) contains a circuit, its broken circuit is independent and extends to a basis excluded from the second count; then the deficit is positive. Here the local grouping and the no-broken-circuit evaluation are classical (compare Moci, (3) and Lemma 6.1). To detect a dependent incidence of lower rank, complete a basis of the rows in that incidence to a full ambient basis using other rows. The corresponding additional characters restrict to full rank on the identity component of the old kernel, so map that component **onto** the required target torus. Any prescribed cuts in those additional rows can therefore be attained in the same old component. This produces a full-rank point containing the original circuit, proving the iff assertion. Finally each circuit and time selector excludes only an affine level of a nonzero character in phase space. The complement of all these levels, even simultaneously for all integer time selectors, is conull. No genericity of phases is needed elsewhere in the theorem.

## 5. Two-speed inverse from finitely many counts

Assume \(d,k\) are known and \(|(v_i)_a|\le U\) is a given integer bound \(U\ge1\). Write \(\Delta=d!U^d\), bounding all absolute order-\(d\) minors and all \(\tau(S)\). Choose a common integer \(t\ge2\) with \(t>2^{k+1}\Delta\), also large enough that all the queried windows are fine for the unknown normals. A uniform effectively bounded such \(t\) in the algebraic case is given below. For an arbitrary set \(F\subseteq[k]\), request the word count \(P_F(t)\) with all starts 0 and cut counts
\[
                N_i=t^2\ (i\in F),\qquad N_i=t\ (i\notin F).
\]
The phases are fixed across queries but are otherwise arbitrary, and need not be known. In (3) a component contributes at most the least \(N_i\) of its rows. Every full-rank subset not contained in \(F\) thus contributes at most \(\Delta\,t^{2d-1}\), since there are at most \(d\) components and one contains a slow row. Summing absolute errors gives
\[
  \left|t^{-2d}P_F(t)-t^{-2d}C_F(t)\right|\le 2^k\Delta/t<1/2, \tag{7}
\]
where \(C_F(t)\) is the restriction of the signed sum to \(S\subseteq F\). If \(r(F)<d\) it is zero. If \(r(F)=d\), it is the actual chamber count of the fast-row subarrangement, even when the sublist generates a proper sublattice. It is at least \(t^{2d}\), because a basis sublist alone has \(\tau(B_0)t^{2d}\) chambers and adding cuts does not erase all open cells inside any old chamber. Thus comparison with \(1/2\) after normalization tests whether \(F\) spans. At most \(k\) greedy deletion tests starting with the whole set find a basis. For \(|F|=d\), \(t^{-2d}C_F(t)=|\det V_F|\) with the value zero on a nonbasis. Nearest-integer rounding in (7) reads that integer exactly in a single query. This rounding does not assume that two-speed profiles have a small-pointwise error in the phases; the bound is uniform.

These absolute minors recover the effective labelled representation with polynomially many additional queries, by the sign-recovery procedure of Pagaria–Paolini, §5.1, following Lenz. For completeness, view the rows of \(V\) now as labelled columns of a \(d\)-by-\(k\) matrix. In basis coordinates it has the form \([I\mid W]\). Single swaps with the chosen basis reveal \(|W_{ij}|\) by Cramer's rule. In the bipartite nonzero-entry graph (basis rows against other column indices), make a spanning forest positive by row/column sign changes. The row changes correspond to signs on basis columns and an ambient coordinate change, so are allowed. Maintain the known-sign graph, initially this forest. Among missing edges take one with shortest known path between its endpoints. The path plus the edge is an induced even cycle in the full support graph: known chords shorten the chosen path, and an unknown chord would have smaller known-path distance. The submatrix on its alternating rows and columns therefore has exactly two nonzero determinant terms, corresponding to the two perfect matchings of the cycle. Flipping the unknown sign changes the determinant's absolute value between a sum of two positive magnitudes and their absolute difference, which are distinct. Its minor magnitude is another single observed full minor divided by the pivot magnitude, by a multiple basis swap. Resolve the sign and add the edge. At most \(d(k-d)\) such steps are needed.

Multiplying \([I\mid W]\) by the positive pivot magnitude gives an integer matrix. Return its columns in a lattice basis of their generated group (e.g. by Hermite or Smith form). Because the true original columns generate \(\mathbb Z^d\), this operation makes the remaining left equivalence unimodular over the integers. Thus the output is precisely determined up to an ambient \(\mathrm{GL}_d(\mathbb Z)\) change of coordinates and independent signs on labelled columns. The number of count requests is at most \(k+1+2d(k-d)\). This signs-and-forms part is not new; the exact **word-count** realization of the queries, uniform unknown phases and basis search are the additional content. Neither the phases nor the translation itself are claimed recoverable from this count data.

**Uniform cutoff and bit lengths.** Take a known effective presentation of a real number field \(K\) containing \(\alpha_1,\ldots,\alpha_d\). Let \(s=[K:\mathbb Q]\); choose positive integer bounds \(A,D_0\) with \(A\ge1\), all \(|\sigma(\alpha_j)|\le A\), and \(D_0\alpha_j\) algebraic integers. For example use a fixed field with integral power generator and rational coefficients in its power basis; obvious coefficient and conjugate root bounds give these constants in polynomial bit length. The cutoff does not need the phases to be algebraic.

Even without knowing \(V\), the real annihilator of \(V\) is spanned by integer rows of length at most \((d+1)\Delta\) in the \(\ell^1\) norm: take an independent set of \(d\) actual rows, and for each additional row use its determinant-cleared Cramer relation with that set. These relations need not be an integral basis. They suffice for uniqueness in (5) because their values on any lifted preimage are integers, and equal values for this full real span force equality of the full \(H\)-values. For each possible nonzero \(v\) with coordinates bounded by \(U\), put \(\theta=\{v\cdot\alpha\}\); every conjugate has absolute value at most \(M=2dUA+1\). Set \(R=4(d+1)\Delta\). Take the first continued-fraction denominator \(q\ge R\); its predecessor \(q'<R\) and numerator \(p'\in[0,q']\) satisfy \(0<|q'\theta-p'|<1/q\). The nonzero algebraic integer \(D_0(q'\theta-p')\) has absolute norm at least 1. Bounding each other conjugate by \(D_0R(M+1)\) gives
\[
        q < D_0^{\,s}\bigl(R(M+1)\bigr)^{s-1}.
\]
This is uniform over the possible rows; all \(\theta\) are irrational. The first \(q\) points of rotation by \(\theta\) are within \(1/q\) of the matched uniform \(p/q\) grid (using the convergent \(p/q\)); hence their largest gap is at most \(3/q\), since an empty interval longer than \(3/q\) contains a grid point more than \(1/q\) from both ends. Every queried window with at least this many cuts has no larger gap. Taking \(t\) above the displayed integer bound and \(2^{k+1}\Delta\) gives width at most \(3/4\) in all the determinant-cleared annihilator rows, uniformly in \(V\), phases and starts. This proves the required fineness. The construction uses only polynomially many bits for \(t\) in the stated fixed-field presentation, \(d,k,\log U\), and the coefficient lengths of \(\alpha\). A queried word count has at most \(1+\sum_i\log_2 N_i\) bits by the product bound; basis swaps and lattice normal forms have polynomial bit complexity in these sizes. The result does not compute an oracle's answers from a bounded number of individual symbolic samples.

## 6. Exact arithmetic and scope

For forward evaluation, suppose also that the phases and translation are given in a common fixed explicitly real algebraic field. Given the integer rows and one subset \(S\), Smith or Hermite reduction supplies the relation lattice and multiplicity \(\tau(S)\). Solve rational linear equations in power-basis coordinates for the coefficients of \(1,\alpha_1,\ldots,\alpha_d\) in every \(\sum_i c_i\gamma_i\). Accept that relation's right side in (1) if and only if it has an expression with all these coefficients integral. To get the matroid components without enumerating all circuits, choose any rational independent basis of the rows in \(S\) and merge along the fundamental circuits of the other rows. Their relations already form a rational relation basis, so constancy on them forces constancy on all circuits, giving precisely the same components. Append conditions \(j_i=0\) at one chosen row per component when solving (1) over \(\mathbb Q\). Its homogeneous kernel on this section is zero. An integer solution exists exactly when this normalized solution exists and is integral, since the normalizing translations of any integer solution are integers. Count (3) by integer interval extrema. This does not enumerate the individual time selectors.

Each subset computation has polynomial bit complexity in the given field/input representation, including \(\log(|o_i|+n_i+2)\). In particular the determinants and integer row operations can be done with bounded-bit normal-form algorithms; rational coefficients in the solution of (1) are ratios of bounded-size exact minors. A nonzero product in (3) is at most \(\prod_i N_i\), and the signed sum has intermediate magnitudes at most \(2^k\Delta\prod_i N_i\) if \(|(v_i)_a|\le U\). Thus all lengths in the formula remain binary. The forward bound is \(2^k\) times polynomial, not a polynomial-time claim for a variable number of rows, and the exact word count from (4) is restricted to the certified fine regime. Formula (5) gives an exact all-length description but no polynomial complexity claim for counting all its nonempty arc boxes.

The row-generation convention describes the effective torus. More generally, for an integer observation map from a higher-dimensional torus, one can first pass to the image torus and choose a basis of the saturated image lattice; any ambient finite covering or unobserved factor is then discarded. The theorem concerns synchronous discrete time reads of one translation, independent integer windows, and the standard two-cut mechanical channel. It does not assert a result for arbitrary nonmechanical partitions, for irrationality failures, for noncontiguous patterns of sampled symbols, or for face-hit billiard time.
