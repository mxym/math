# Exact EA and Walsh-dual counts in a ten-variable bent stratum

Consider ten-variable bent Boolean functions of degree five, outside the completed Maiorana–McFarland class \(\mathcal M^\#\), having a three-dimensional space of affine derivatives. This is the maximum affine-derivative dimension among degree-five functions in that outside class. We finish the **finite EA count of this stratum**, not of all ten-variable bent functions.

There are **15,363 polar-frame EA orbits** and **83,982 complete EA classes**. If Walsh duality is also allowed, these numbers become **10,887** and **58,214**, respectively. In particular **6,411** of the polar-frame EA orbits and **32,446** of the complete EA classes are invariant under Walsh duality. The largest actual number of complete EA classes over a single polar-frame EA orbit is **137**, attained by **exactly two** polar-frame EA orbits. The earlier bound of 257 was before the residual stabilizer acted.

Let \(r\) denote the dimension of the radical of the affine-array form of the polar frame. Here is the complete count by \(r\).

| \(r\) | polar EA orbits | complete EA classes | polar orbits, with duality | complete classes, with duality | dual-fixed complete EA classes |
|---:|---:|---:|---:|---:|---:|
| 0 | 4,828 | 9,656 | 3,250 | 6,500 | 3,344 |
| 2 | 8,525 | 41,375 | 5,864 | 26,912 | 12,449 |
| 4 | 1,806 | 25,384 | 1,569 | 18,648 | 11,912 |
| 6 | 193 | 7,009 | 193 | 5,614 | 4,219 |
| 8 | 11 | 558 | 11 | 540 | 522 |
| **total** | **15,363** | **83,982** | **10,887** | **58,214** | **32,446** |

Every count here weights each equivalence class once. It does not give the fraction of individual truth tables having a self-dual representative, and dual-fixed does **not** mean literal equality with the Walsh dual.

## 1. Input classification

We use two previously proved, pinned results: the [affine-derivative normal form](https://github.com/mxym/math/blob/fa47ae48b6b53bb9d033ad8aac7faf111d3ff55c/research/euclidean-tensor-geometry/theoretical-cryptography/bent-outside-mm-affine-derivative-extremum.md) and the [lower-term and Arf classification over an eight-slice polar frame](https://github.com/mxym/math/blob/1872c12882771c63984df584362a2fff94a180cf/research/euclidean-tensor-geometry/theoretical-cryptography/bent-ten-affine-slice-arf-classes.md). They characterize the functions in question as
\[
 f(u,v,z)=u\cdot v+g_v(z),\qquad
 u,v\in\mathbb F_2^3,\quad z\in\mathbb F_2^4,
\]
with all eight \(g_v\) nonsingular quadratic bent forms, allowing affine terms. Write \(A_v\) for the alternating polar matrix, \(A=(A_v)_v\), and encode a polar matrix by the six upper entries \(12,13,14,23,24,34\). The Pfaffian is
\[
 q(a)=a_{12}a_{34}+a_{13}a_{24}+a_{14}a_{23}.
\]
All chosen matrices have \(q(A_v)=1\). A frame is admissible precisely when
\[
    \sum_v A_v\ne0,\qquad
    \bigl(\operatorname{span}\{A_v\}_v\bigr)^{\perp_{\beta_q}}
                       \text{ has no nonzero }q\text{-zero}.
\tag{1}
\]
These tests implement exactly the specified degree and outside-class conditions. They are not tests for all bent functions.

Let \(L\) be the 16-dimensional space of arrays \(v\mapsto t_v\in\mathbb F_2^4\) that are affine in \(v\). Write
\[
 B_A(s,t)=\sum_v s_v^{\mathsf T} A_v t_v,\qquad
 R_A=\operatorname{rad}B_A .
\]
All frame comparisons are common congruence by \(\mathrm{GL}_4(2)\) and label permutation by \(\mathrm{AGL}_3(2)\), with Walsh duality of the function giving \(A_v\mapsto A_v^{-1}\). Over a fixed frame, the nonzero covectors in \(R_A^*\) each give one lower-term type before taking its stabilizer, and the zero covector gives two types distinguished by the invariant Arf bit. Both of those types are fixed by frame transformations, including duality, in the pinned classification.

Consequently for a stabilizer \(\mathcal S\), which may be the ordinary or the extended stabilizer, the number of full classes over that frame orbit is
\[
              1+\frac1{|\mathcal S|}\sum_{D\in\mathcal S}
                            2^{\dim\ker(D|_{R_A}-I)} .
\tag{2}
\]
In fact a linear action and its contragredient on covectors have the same fixed-point dimensions element by element. The leading 1 is the one additional type replacing the single zero-vector orbit by two Arf types. We compute the average in (2) and independently compare it to explicit union of the radical-vector orbits for every counted frame.

## 2. Why small weighted graphs exhaust the polar frames

The split six-dimensional Pfaffian quadratic space is isometric to
\[
 V_8=\{x\in\mathbb F_2^8:\operatorname{wt}x\text{ even}\}/\langle\mathbf1\rangle,
 \qquad q(x)=\operatorname{wt}x/2\bmod2 .
\]
Its norm-one vectors are the 28 unordered pairs of vertices, represented by their indicator vectors, and its nonzero singular vectors are the 4-subsets modulo complementation. The verifier selects a hyperbolic basis by elementary orthogonality to make this isometry explicit, checks all 64 quadratic values, and builds the norm-one dictionary. The standard Klein correspondence identifies the congruence subgroup with \(A_8\); an explicit construction also appears in [John Murray's construction of \(\mathrm{GL}_4(2)\cong A_8\)](https://www.jstor.org/stable/20459753). The verifier checks this particular map without a precomputed group table: it enumerates every invertible matrix, induces its permutation on the 28 pairs, recovers a permutation of the 8 vertices by intersecting two edges at each vertex, and verifies that the 20,160 images are distinct and even. Inversion of the polars is the swap of the three opposite pairs of entries on norm-one matrices; the verifier checks its inverse-matrix identity and the corresponding odd involution of the vertices. Thus congruence plus duality on the frame is exactly \(S_8\).

An ordered tuple of eight polar matrices gives an eight-edge multigraph \(W\) on eight vertices after forgetting the affine labels but remembering multiplicities. In this model the two conditions in (1) have a direct independent check:
* The first excludes vertex odd-degree sets empty or all eight vertices, since summing the pair-indicators gives the degree parity vector modulo \(\mathbf 1\).
* The second excludes any union of connected components of the unweighted support having four vertices. Indeed the Pfaffian polar pairing with a 4-subset is the parity of edge-endpoint intersection; it vanishes on every chosen edge if and only if no edge crosses that subset.

An admissible support has at least four distinct edges; a span of at most three polars would have orthogonal complement of dimension at least three, which cannot be anisotropic over \(\mathbb F_2\). Equivalently the component criterion forces a component of size at least five, or the partition \(3+3+2\), also implying the lower bound on edges. The verifier tests both the graph formulation and the direct Pfaffian formulation on every retained multigraph candidate.

For every simple support of size at most eight the checker traverses its entire \(S_8\) orbit using adjacent transpositions. It enumerates every 28-bit subset of each size, taking the first unseen set as an orbit representative. This gives simple support counts
\[
                      1,1,2,5,11,24,56,115,221
\]
at sizes \(0,1,\ldots,8\), with all \(4,791,323\) labeled supports counted once in the orbit-size check. For a representative with \(j=4,\ldots,8\) edges it lists all compositions of eight into \(j\) positive multiplicities, taking the least vector in its support-automorphism orbit. This gives 1,758 weighted types for the support range, 1,371 satisfying (1). For each chosen weighted support the code retains all its vertex automorphisms, with their parities and induced edge permutations.

For each weighted representative reattach the eight label positions. Regard its eight occurrences as initially distinct tokens, even if some carry the same edge. There are only
\[
                         [S_8:\mathrm{AGL}_3(2)]=30
\]
orbits of distinct-token arrangements on the affine labels. Forgetting token identities maps these *surjectively* onto the \(\mathrm{AGL}_3(2)\) orbits of arrangements of the actual repeated edges. Generate from those 30 representatives, discard duplicates, and enumerate the 1,344 transformations at each surviving label representative to get exact transporter lists. The verifier checks that the union has size \(8!/\prod_e w_e!\) for every distinct ordered multiplicity vector it uses. The remaining polar-frame comparison is by the weighted graph automorphisms, acting on these small label-orbit lists.

With duality, all weighted graph automorphisms are allowed. For ordinary EA, use only the even ones. If the full weighted multigraph has an odd automorphism, its \(S_8\) orbit is a single \(A_8\) orbit already at the unlabelled-weight stage. Otherwise it splits into two \(A_8\) orbits. In that case count one and multiply by two, since Walsh duality bijects the two parts including the lower-term classes. There are 186 such split weighted types. At the later label stage odd automorphisms need not preserve a particular label orbit; the code tests orbit membership on the full ordered frame rather than inferring it from the unlabelled multigraph. This distinction is necessary for both the ordinary and dual counts.

## 3. Stabilizers and lower-term action

Use the congruence convention \(\rho(M)(A)=M^{-\mathsf T}AM^{-1}\); its induced \(A_8\) action is the one tested in the checker. A pair \((\sigma,\varphi)\), where \(\sigma\) is a weighted graph automorphism and \(\varphi\in\mathrm{AGL}_3(2)\), stabilizes a frame exactly when
\[
                         A_{\varphi(v)}=\sigma(A_v)
                 \quad\text{at each of the eight labels}.
\tag{3}
\]
The transporter list at each representative supplies **every** \(\varphi\) for a given \(\sigma\), even when repeated polar entries permit many of them for the same color action. Distinct vertex automorphisms inducing the same color permutation also remain distinct. That last point matters because they can act differently on the radical.

If \(\sigma\) is even, find \(M\) with \(\sigma=\rho(M)\) and apply
\[
                           t'_{\varphi(v)}=M t_v .
\]
For odd \(\sigma\), write \(\sigma=\rho(M)\iota\), where \(\iota(A)=A^{-1}\), and apply
\[
                           t'_{\varphi(v)}=M A_v t_v .
\]
The factor \(A_v\) in this second expression is essential. It is the dual radical isomorphism from the pinned lower-term classification. It is not a mere relabeling by an odd vertex permutation. The odd map squares to identity before composing with congruence, and conjugates \(\rho(M)\) to \(\rho(M^{-\mathsf T})\) on both polars and \(t\). Thus it supplies exactly the extended action, not a larger equivalence.

For the numerical certificate use the 16 affine basis vectors obtained by putting \(1,v_1,v_2,v_3\) in a single coordinate. The \((i,j)\) four-by-four block of \(B_A\) is \(\sum_v \ell_i(v)\ell_j(v)A_v\), with \(\ell_i\) these four basis affine functions. Compute its kernel over \(\mathbb F_2\). For each stabilizer pair, transport a basis of the kernel and check the transport at **all eight labels**. Expressing the differences \(t'-t\) in the 16-dimensional ambient coordinates gives the rank in (2). As a separate check enumerate the at most \(256\) vectors of the radical and union each vector with its actual image under every stabilizer element; the number of components agrees with the fixed-point average in every fiber. Every transported vector is explicitly checked to belong to the radical.

Summing (2) over the selected frame orbits gives the displayed table. As a reproducible extremal example, in label order \(0,\ldots,7\) the polar tuple
\[
                         (18,35,57,19,60,19,19,19)
\]
has \(r=8\) and ordinary stabilizer of order two. The two fixed-point counts are \(256\) and \(16\), so (2) gives \(137\). The ordinary enumeration has exactly two polar-frame EA orbits with this fiber size and none larger. The Walsh-dual involution preserves \(r\); for any of the counted sets, if the original orbit count is \(N\) and the count after also identifying duals is \(M\), the count fixed by duality is \(2M-N\). This is how the last column is obtained.

## 4. Coverage checks and reproducibility

Using orbit sizes directly for the graph multiplicity and affine-label stages gives \(357{,}740{,}893{,}440\) admissible ordered polar frames and \(1{,}572{,}538{,}544{,}640\) ordered pairs of a frame and a vector in its radical. Reconstructing these counts from stabilizer sizes in the ordinary and the extended group separately gives the same totals. The raw frame count with the truth-table multipliers of the original normal form is another check:
\[
 {10\brack 3}_2\,(127\cdot126\cdot124)\, 2^{43}\,
       (357{,}740{,}893{,}440)
 =39{,}634{,}352{,}867{,}712{,}687{,}143{,}652{,}041{,}368{,}692{,}326{,}400 .
\]
Here the factors select the intrinsic three-space, its injective slope map into its seven-dimensional annihilator, three linear constant-derivative bits and 40 slice affine bits. This recovers the prior independent truth-table count; it is not itself the EA count.

Replay uses only Node.js, without packages:

    node verify-bent-ten-extremal-ea-count.js
It generates the group maps, orbit data and the displayed matrix rank and class counts from scratch. No unproved random sampling assumption is used. The enumeration is finite and specific to the stratum in Section 1; other ten-variable functions and dimensions are outside the result.
