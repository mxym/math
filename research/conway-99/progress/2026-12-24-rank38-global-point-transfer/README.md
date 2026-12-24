# A simultaneous pointwise shell transfer and a quartic mod-7 design on the entire rank-38 domain

Zhang, Yongxian. There is **no assumption of a missing marking**. We use the actual rank-38 discriminant space and physical shell populations of [the unshifted projection identities](../../unpublished-neighbor-sieve/shared-norm-18/two-type-residue-balance.md), with the normalization of [the four-sector calculation](https://github.com/mxym/math/commit/3542e3881037be8b1a91bf3b42c10a8f62100815). These are necessary conditions. They do not exclude all rank 38 or establish nonexistence of the graph.

### Statement in population units

Use the two 8428-point projective classes given, in the coordinate form below, by norm 1 and norm 3, modulo sign. The following columns are integer populations **per point**, not probabilities or shell coefficients of a single extension. A raw neutral pair of opposite fields contributes one line; each positive-charge field contributes once. The charged field uses its actual discriminant residue in the cited harmonic map, not the residue of an uncentered array of 99 integers.

| layer | column | physical sources | sum |
|---|---|---|---|
| norm 3 | \(A\) | raw 018 | \(G_{018}/2\) |
| norm 1 | \(S\) | raw 020 | \(G_{020}/2\) |
| norm 3 | \(U\) | raw 022 and positive-charge 333 | \(G_{022}/2+G_{333}\) |
| norm 1 | \(V\) | raw 024 and positive-charge 335 | \(G_{024}/2+G_{335}\) |
| norm 3 | \(D\) | raw 016 | \(G_{016}/2\) |
| norm 1 | \(W\) | raw 026 and positive-charge 337 | \(G_{026}/2+B\) |

All vectors below are real columns indexed by **finite** projective points. On the norm-1 class, let \(A_j\) mark distinct points with absolute finite dot \(j\in\{0,1,2,3\}\), and put
\[
 K_+=50I+2A_0+A_1-2A_2,\qquad K_-=50I-2A_0+A_1.
\]
Between norm-1 rows \(x\) and norm-3 columns \(y\) put
\[
 C_{xy}=\mathbf1_{|x\cdot y|=3}-\mathbf1_{|x\cdot y|=1}.
\]
Here absolute dot is \(\min(t\bmod7,-t\bmod7)\). On norm 3 put \(K_N=50I-2A_0+A_3\) using that layer's relations. Then the following hold **at each of 8428 real-valued entries**:
\[
\begin{aligned}
 K_+(17S-5V+W)&=0,\\
 14C(U-3D)&=K_-(3S-5V+W),\\
 14C(A-2D)&=K_-(10S+2V+W).
\end{aligned}
\tag{1}
\]
In particular (all congruences are of ordinary integer counts),
\[
 3G_{020}/2+G_{024}+2G_{335}+G_{026}/2+B\equiv0\pmod7 .
\tag{2}
\]
The stronger tensor statement below survives even on the mixed faces with 016, 026 or 337 present.

### Why all the same physical fields satisfy (1)

The six-space over \(\mathbb F_7\) is minus type and can be represented by the dot product on six coordinates: the diagonal unit determinant in dimension six has the required type since \(-1\) is a nonsquare. Fix its scale so that the projection to a maximal totally isotropic two-space \(H\)'s anisotropic quotient \(H^\perp/H\) uses the original four-sector coordinates. In that quotient the six raw norms above have coordinate norms \((6,2,5,1,3,4)\), or five times their raw norm mod 7. Thus the corresponding lift from our physical project's norm-3/norm-1 representatives into the original coordinates multiplies by \((3,3,2,1,1,2)\), respectively (each up to sign). For the paired charged shells the nonzero coefficient of a signed class is *twice* the neutral coefficient and the original variable for a positive-charge sign-pair is one half the actual count. Consequently the physical positive-charge counts enter \(U,V,W\) once as stated; all these factors are checked before any sectors are combined.

Take **any** norm-1 point \(x\), whether occupied or not. It sees 400 planes \(H\subset x^\perp\). In each, identify its quotient image with the 024 representative \((0,1)\). Average over the choices of isometry fixing its projective image, then sum the unshifted 160 harmonic equations over these actual planes. This produces a zonal linear equation about physical marks, with coefficients depending only on the projective relation to \(x\). To compute its coefficient on another nonsingular mark \(y\), use its *actual scaled* pair determinant \(\delta=\nu_x\nu_y-(x\cdot y)^2\). Parallel gives 400 planes. For independent pairs with \(\delta=0\), the perpendicular four-space has a singular line as radical; the quotient three-space has a conic of eight singular points, giving exactly eight planes. Nonzero square \(\delta\) gives a split four-space, with 16 planes in the two reguli; a nonsquare gives minus four-space with none. For the projection of a second point at a given absolute dot, average equally over exactly those of its four sectors satisfying that dot: the stabilizer of the first quotient line is transitive on the possibilities. For a nonnative singular Fano point the count is eight if perpendicular to \(x\), zero otherwise, since \(H^\perp/H\) is anisotropic. A constant/native contribution is the same scalar at every \(x\). This construction counts actual incidences, not independent layouts at each \(H\).

Apply \(K_+\) and \(K_-\) to these zonal equations. Both annihilate the constant and the singular Fano term; for the latter this is checked in both perpendicular and nonperpendicular orbits. This multiplication has a short exact certificate: for each of the 5 same-layer, 4 cross-layer and 2 singular flag orbits, count intermediaries among the 8428 norm-1 points by their two projective relations. Witt extension applies since dependence is separated from an independent tangent pair. The \(K_+\) outputs on norm-3 fields vanish; on norm-1 fields they are multiples of \(K_+\). For \(K_-\) they are multiples of \(C\) and \(K_-\) on the respective layers. Ordinary rational row reduction of the 160 coefficient lists in order \(A,S,U,V,D,W\) gives rank one on \(K_+\) and rank two on \(K_-\), with row bases exactly (1). The program reconstructs the original harmonic rows, counts the intermediaries, checks proportionality on every orbit, and compares row spaces; it takes no precomputed price file.

### An actual joint box price

One has \(K_+/392=P_+\) and \(K_-/196=P_-\), the orthogonal projectors of the norm-1 orthogonality graph onto adjacency eigenvalues \(49,-49\); \(K_N/196=P_{N,-}\) on norm 3. Further \(CC^\top=98K_-, C^\top C=98K_N\); hence \(C/(98\sqrt2)\) is an isometry between the two minus modes, zero on their orthogonal complements. These statements are checked by exact orbital multiplication and the five-orbital quotient (the entire point spectrum is \(1225,49,21,0,-49\)). Identify the two negative eigenspaces by this isometry and use subscripts for projections. All three equations of (1) now read
\[
 (17S-5V+W)_+=0,\quad
 7\sqrt2\,(\widetilde U_--3\widetilde D_-)=3S_--5V_-+W_-,\quad
 7\sqrt2\,(\widetilde A_--2\widetilde D_-)=10S_-+2V_-+W_- .
\]

For example on \(D=W=0\), let \(U_{\rm box}\) count actual boxes with two 022 axes and \(T_{\rm box}\) actual boxes with axes 020 and 024 (native and nonnative together). The [uniqueness of the actual four-corner box](https://github.com/mxym/math/commit/3745e5ba330f97948b0b09b3794baec0845578c1) gives \(2U_{\rm box}\le U^\top A_0 U\) on norm 3, \(T_{\rm box}\le S^\top A_0 V\) on norm 1. Including the charged columns only enlarges these supplies. Write \(s,u,v\) for column sums and \(p=1225/8428\). In the weighted joint price the two \(-49\) contributions are **one nonpositive square**, not two independent signed errors:
\[
\begin{split}
2U_{\rm box}+\tfrac{30}{49}T_{\rm box}\ \le\
&p\big(u^2+\tfrac{30}{49}sv\big)
+49\|U_+\|^2+102\|S_+\|^2\\
&+21\|U_{21}\|^2+\tfrac{90}{7}\langle S_{21},V_{21}\rangle
-\tfrac12\|3S_-+5V_-\|^2 .
\end{split}
\]
Indeed the negative part is \(-49\|\widetilde U_-\|^2-30\langle S_-,V_-\rangle\). This bound uses *unclipped* actual shell vectors; it is not a right to apply the harmonic identity to componentwise capped/square-root masses. Nor are any of these terms another supply to add to a prior cap. On the full domain retain \(D,W\) in (1) rather than dropping their contributions. No numerical interval exclusion from this identity alone is asserted.

### Quartic design, inventory, and small-support classification

Let \(P=3S+2V+W\) over \(\mathbb F_7\). Multiplying the second line of (1) by \(C^\top\) gives exactly
\[
 C^\top(3S-5V+W)=7K_N(U-3D).
\]
**Take the congruence only after this integer cancellation:** it says \(C^\top P=0\). On \(\mathbb F_7\), \(C(t)=t^2-2t^4\). Write \(M_j(X)=\sum_y P_y(X\cdot y)^j\) for even \(j\), with norm-1 representatives \(y\), and \(q(X)=X\cdot X\). For each norm-3 point, \(q(X)M_2(X)-6M_4(X)=0\). This is a homogeneous quartic. Evaluation of all 126 degree-four monomials on the norm-3 points has rank 126 over \(\mathbb F_7\); the short exact elimination in the verifier reaches full rank after 3963 representatives. Thus it is a polynomial identity on all six variables. Applying the formal Laplacian, using \(y^2=1\), gives \((20-72)M_2+2q\sum P_y=0\), so \(M_2=3q\sum P_y\) mod 7. Taking the trace of this quadratic form gives \(\sum P_y=18\sum P_y\), hence \(\sum P_y=0\), \(M_2=0\), \(M_4=0\). Degree four is below the characteristic, so **every** mixed fourth moment vanishes, not just pure powers. This proves (2). For any measuring vector \(x\), let \(p_j\) be the weight \(P\) on \(|x\cdot y|=j\). The zero, second, and fourth moments give \(p_1=p_2=p_3\) and \(p_0=-3p_1\) mod 7, including at singular \(x\).

The **support of the nonzero residues** \(P_y\bmod7\) (not the full physical support) can be empty. If nonempty and of size at most nine, it consists of exactly six or seven points on one tangent projective line. Indeed for any support point \(x\), partition the other at most eight points by lines through \(x\). If no class has five, they can be divided into at most four pairs/singletons, each pair in distinct classes: the needed number is the larger of the largest class size and the ceiling of half the total (e.g. pair one entry from each of the two largest classes repeatedly). Each such pair or singleton is killed by a linear form not vanishing at \(x\). Their product (pad to degree four if necessary) separates \(x\), contradicting the zero fourth moments. Thus every point is on a line of at least six support points. Two distinct such lines require at least eleven points, so all lie on the same line. A nondegenerate binary form over \(\mathbb F_7\) has at most four square-norm projective points; a zero form has none. A rank-one line with square norm is tangent, and its seven nonsingular points can be represented as \(y(t)=y_0+t r,\ t\in\mathbb F_7,\ r^2=r\cdot y_0=0,\ y_0^2=1\). On them the quartic tests include all univariate polynomials of degree at most four. Their five rows have rank five, and the orthogonal functions are \(a+bt\) since the sums of powers through degree five vanish. For support six the nonzero residues therefore comprise precisely \(1,\ldots,6\); for support seven they are one fixed nonzero weight. Sizes 1–5 or 8–9 cannot occur. This conditional small-support statement does not assert that candidate graphs have small support.

Replay: `python -I verify.py`. Only the Python standard library is used.

Independent cold replay reproduced all orbital row ranks, both spectral projector normalizations, 126-dimensional quartic evaluation and tangent-line rank checks; exit 0. No quantitative closure of any of the four entrance branches is claimed.
