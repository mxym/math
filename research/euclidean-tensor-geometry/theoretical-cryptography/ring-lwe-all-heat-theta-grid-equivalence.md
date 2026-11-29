# Exact Gaussian grid equivalence at arbitrary heat via theta and Kummer geometry

The exact same-width response compatibility problem has no hidden broad-noise boundary. For the full Gaussian grid experiment on any flat torus, a Borel response kernel can implement a permutation of the prescribed locations at one positive heat if and only if an affine lattice isometry does so. For grid size at least three the kernel itself has to be this deterministic isometry, almost everywhere. Grid size two has exactly the sign-orbit ambiguity of the orthogonal lattice factors. The key point is that the posterior Fourier sectors are not just trigonometric tests: they are the complete theta coordinate system of a polarized complex torus.

This is an equality between fully specified families of forward probability measures. It is not a location estimator, a claim about approximate sample transformations, or a statistical/computational decision procedure on unknown inputs.

## 1. Statements

Let \(n\ge1\), \(q\ge2\), \(H=(\mathbb Z/q)^n\). For a positive-definite real symmetric \(Q\) write
\[
 p_Q(x)=\sum_{k\in\mathbb Z^n} e^{-k^{\mathsf T}Qk}e^{2\pi i k^{\mathsf T}x},
 \qquad \mu_h(dx)=p_Q(x-h/q)\,dx,\qquad x\in\mathbb T^n.
 \tag{1}
\]
Here \(dx\) is normalized Haar measure. This is a wrapped Gaussian, strictly positive by periodization on the real side. A spherical heat time \(t>0\) on a flat torus \(\mathbb R^n/\Lambda\), in integer coordinates for a basis of \(\Lambda\), has \(Q=tG\) where \(G\) is the dual-lattice Gram matrix. An arbitrary \(Q\) also covers a prescribed anisotropic heat covariance.

Allow a second \(Q'\succ0\) with laws \(\mu'_h\) on another copy of the torus. Let \(\psi:H\to H\) be any prescribed bijection. The following are equivalent:

1. There are Borel Markov kernels in both directions realizing the matched laws exactly: \(K_*\mu_h=\mu'_{\psi(h)}\) and \(K'_*\mu'_{\psi(h)}=\mu_h\) for every \(h\).
2. There exist \(U\in\operatorname{GL}_n(\mathbb Z)\) and \(b_0\in H\) with
\[
             UQU^{\mathsf T}=Q',\qquad
             \psi(h)=Uh+b_0\pmod q.                                 \tag{2}
\]
The deterministic map \(F(x)=Ux+b_0/q\) gives one such \(K\).

If \(Q'=Q\), a **single** kernel \(K\) suffices in item 1, since a power gives the inverse label permutation. For \(q\ge3\), every \(K\) in item 1 is the point mass at \(F(x)\) for Haar-almost every \(x\). For \(q=2\), split the target real lattice \(\mathbb Z^n\), with inner product \(Q'^{-1}\), into its finest orthogonal integral factors, and let \(\mathcal G'\) act by independent signs on those factors. Every \(K\) in item 1 is supported on \(\mathcal G'F(x)\) for Haar-almost every \(x\). Conversely at \(q=2\) such support suffices **together with** carrying the averaged input law to the averaged output law. Arbitrarily choosing a preferred member of each sign orbit need not preserve the measures.

For example no specialized numerical heat restriction is needed for a full-grid exact comparison on a nonproduct flat torus. On the other hand if the locations are only a proper subset of the grid, or if the operation must be proved only after averaging over some coefficients, the theorem need not apply. No claim is made for one-way comparison between different \(Q,Q'\) without an inverse experiment channel, or for approximate comparisons.

## 2. Statistical equality produces a projectivity

The grid average \(\overline\mu=|H|^{-1}\sum_h\mu_h\) has positive density. Under the uniform formal label prior the vector \(\eta(x)=(\eta_h(x))_h\), with components
\[
      \eta_h(x)=\frac{p_Q(x-h/q)}{|H|\,d\overline\mu/dx},
\]
is a continuous normalized likelihood vector. It is only used as a mathematical map of the given experiment. Define \(\eta'\) similarly. Write \(P_\psi\) for the permutation matrix \((P_\psi u)_{h'}=u_{\psi^{-1}(h')}\).

For the joint law \(\overline\mu(dx)K(x,dy)\), conditioning on \(y\) gives
\(\mathbb E[P_\psi\eta(x)\mid y]=\eta'(y)\). Jensen contracts its integrated squared Euclidean norm. The reverse channel gives the opposite inequality; if the two experiments are the same their norms agree immediately. Equality in conditional Jensen therefore gives
\[
                          \eta'(y)=P_\psi\eta(x)
               \quad\text{almost surely}.                          \tag{3}
\]
This is the only statistical equality step; we do not infer equality merely from finitely many pairwise distances.

Put \(e(z)=e^{2\pi i z}\) and introduce the entire functions
\[
             \vartheta_v(z)=\sum_{\substack{k\in\mathbb Z^n\\ k\equiv v\bmod q}}
                         e^{-k^{\mathsf T}Qk}\,e(k^{\mathsf T}z),
                        \qquad v\in H .                             \tag{4}
\]
They converge normally on compact complex sets. The finite Fourier transform \(\mathcal F\) using the positive characters of \(H\) gives, for real \(x\),
\[
             (\mathcal F\eta(x))_v=\vartheta_v(x)/\vartheta_0(x).
                                                                    \tag{5}
\]
Indeed \(d\overline\mu/dx=\vartheta_0(x)>0\), and averaging the grid shifts selects the congruence sector. Hence \(T=\mathcal F P_\psi\mathcal F^{-1}\) preserves the coordinate-zero normalization and sends the projective vector of the \(\vartheta_v(x)\) to its primed counterpart at \(y\). This \(T\) is unitary (orthogonal real when \(q=2\)); the scalar normalization of \(\mathcal F\) cancels.

The positive density, (3), continuity and compactness of the two real projective images give inclusion of the real images under \(T\); the reverse map yields equality. There is a corresponding equality of the *complex* images. To see this, set \(\tau=i qQ/\pi\) and
\(A_Q=\mathbb C^n/(\mathbb Z^n+\tau\mathbb Z^n)\). Each function in (4) is periodic under \(\mathbb Z^n\), and for \(m\in\mathbb Z^n\)
\[
   \vartheta_v(z+\tau m)=
   \exp(-\pi i q\,m^{\mathsf T}\tau m-2\pi i q\,m^{\mathsf T}z)
                       \vartheta_v(z).                              \tag{6}
\]
The common multiplier follows by replacing \(k\) by \(k+qm\); it is independent of \(v\). These are sections of the \(q\)-th power of the standard principal theta line bundle. They are its complete basis: the disjoint Fourier sectors give linear independence, and the dimension is \(q^n\) by the standard theta dimension formula (or by solving the Fourier coefficient recurrence in (6)). See [Beauville, §3.4 and Theorems 3.5, 3.7](https://math.univ-cotedazur.fr/u/beauvill/pubs/thetaon.pdf), and the classical theta construction in [Mumford, Part III, §12](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1967b--EqDefAVIIIcomp-GT.pdf).

Write \(\Phi_Q=[\vartheta_v]_v\) for this morphism. The real \(n\)-torus \(\mathbb R^n/\mathbb Z^n\) is Zariski dense in its image's source in the needed sense: a holomorphic section vanishing on an open set of the real lift vanishes identically, by restricting its power series in a complex chart to that real open set and continuing. Consequently any homogeneous polynomial vanishing on \(\Phi_{Q'}(A_{Q'})\) vanishes on \(T\Phi_Q(A_Q)\), by pulling back the section. The images are projective closed varieties, and the reverse comparison gives the opposite inclusion. In particular \(T\) gives an isomorphism between the complete projective images, extending (3).

## 3. Level at least three

The [Lefschetz embedding theorem](https://math.univ-cotedazur.fr/u/beauvill/pubs/thetaon.pdf) (Theorem 3.7(2), for positive line bundles and powers at least three) implies that \(\Phi_Q\) and \(\Phi_{Q'}\) are embeddings. Thus \(T\) induces a holomorphic isomorphism \(A_Q\to A_{Q'}\) mapping the real torus onto the real torus. An isomorphism of complex tori is affine: lift it to the universal covers, observe that its derivative is an entire periodic matrix, and apply boundedness on a compact fundamental region and Liouville. Restriction to the real tori is therefore \(F(x)=Ux+b\) with \(U\in\operatorname{GL}_n(\mathbb Z)\) and \(b\) real modulo the real period lattice. Indeed the map's origin is real and its derivative sends real tangent space to real tangent space; the lattice intersection with that space is exactly \(\mathbb Z^n\). The inverse has the same properties. The injectivity in (3) forces the actual kernel under consideration to equal this map almost everywhere.

Fourier coefficients now give (2), with no asymptotics. The magnitude of the output coefficient at \(k\) is \(e^{-k^{\mathsf T}UQU^{\mathsf T}k}\); comparing it to \(e^{-k^{\mathsf T}Q'k}\) for all integer \(k\) identifies the quadratic form by polarization. The phases give \(b+Uh/q=\psi(h)/q\) on the target torus, so \(b=b_0/q\) with \(b_0=\psi(0)\). Conversely (2) proves the exact forward match directly from (1). For equal heat time this is a genuine Euclidean isometry of the underlying flat lattices.

## 4. Level two: why the precise quotient matters

### 4.1. The correct polarized decomposition is real orthogonal

Write \(Y=\operatorname{Im}\tau=qQ/\pi\). The Hermitian metric of the standard principal polarization is \(Y^{-1}\); the real and imaginary pieces of the period lattice are orthogonal in its real part. The two lattices \(\mathbb Z^n\) and \(Y\mathbb Z^n\) in the real space are dual in this metric. Decompose the first into orthogonally indecomposable sublattices \(L_j\), with real spans \(E_j\). The second then decomposes in the same spans into \(L_j^*\), and each dual component is indecomposable. This is the Eichler–Kneser orthogonal decomposition; the elementary uniqueness proof uses the connected components of indecomposable lattice vectors joined when their inner product is nonzero. Such vectors generate by induction on length, and no orthogonal splitting can separate a joined pair. See also [Hemkemeier–Vallentin, Theorem 2.2](https://eccc.weizmann.ac.il/report/1998/052/download/).

As a real Euclidean lattice the full period lattice thus has the indecomposable pieces \(L_j\) and \(iL_j^*\). A product decomposition of the principally polarized complex torus gives orthogonal period factors by its Hermitian form; it must group precisely such real pieces, and the spans of its factors must be complex invariant. The latter forces \(E_j\) and \(iE_j\) to belong to the same factor. Conversely each \(L_j\oplus iL_j^*\) defines a principally polarized complex factor because the pairs are dual. Thus the finest principally polarized decomposition is
\[
             A_Q=\prod_j A_j,\qquad A_j=E_j^{\mathbb C}/(L_j+iL_j^*).
                                                                    \tag{7}
\]
In a lattice basis adapted to the real decomposition, \(Q\) becomes block diagonal as a Fourier form (change coordinates contragrediently). The theta sections and their normalized ratios in (5) are products of the factor sections and ratios.

For an indecomposable principally polarized factor, the \(|2\Theta|\) morphism embeds its quotient by inversion. Thus the image of \(\Phi_Q\) at \(q=2\) is the product of these quotients embedded by the Segre map. The result is not in general the quotient of the whole product by *simultaneous* inversion. See [Beauville, Proposition 3.9 and Remark 3.10](https://math.univ-cotedazur.fr/u/beauvill/pubs/thetaon.pdf) and [Galeotti–Perna, introduction](https://arxiv.org/pdf/1806.00267). A dimension-one factor is an elliptic curve with quotient \(\mathbb P^1\). A factor of complex dimension at least two has singular locus consisting of its order-two images: near each fixed point the model is \(\mathbb C^d/(\pm1)\), whose quadratic invariants give cotangent dimension \(d(d+1)/2>d\).

### 4.2. Lifting the large factors without assuming factor preservation

Let \(X_Q=\Phi_Q(A_Q)\). Cover it by
\[
            B_Q=\prod_{\dim A_j\ge2} A_j
                       \ \times\  \prod_{\dim A_j=1}\mathbb P^1,     \tag{8}
\]
using the inversion quotients on the large factors and the identity on the last factors. This is a finite normal cover. Over the smooth locus of \(X_Q\) it is finite étale. In a large factor with period group \(\Gamma_j\), the smooth Kummer locus has fundamental group
\(\Gamma_j\rtimes\{\pm1\}\): its universal cover is \(\mathbb C^{d_j}\setminus(\tfrac12\Gamma_j)\), simply connected for \(d_j\ge2\) because paths and spanning disks avoid the locally finite punctures in real codimension at least four. The group acts by translations and inversion. Within that semidirect product a translation has finite conjugacy class, while each inversion-coset element has infinitely many conjugates under translations (the translation part changes by \(2\gamma\)). In the product fundamental group the elements with finite conjugacy class are therefore exactly \(\prod_{d_j\ge2}\Gamma_j\). The smooth \(\mathbb P^1\) factors contribute trivial fundamental groups. This subgroup is characteristic, including under isomorphisms between the two smooth loci. It is the subgroup defining (8) over the smooth part.

Consequently the projective isomorphism \(S:X_Q\to X_{Q'}\) lifts to an isomorphism of the two covers over the smooth loci. To extend it through the missing strata, the graph of the lift is a connected component of the pullback finite étale cover on the open part. It is algebraic: connected components of a finite étale cover of a smooth complex algebraic variety agree with its analytic connected components. Its reduced closure in the full finite pullback is finite and birational over \(B_Q\), and therefore an isomorphism because \(B_Q\) is normal. Lifting the inverse or taking the inverse graph shows that the extension is an isomorphism \(B_Q\to B_{Q'}\). In particular it conjugates the deck group of independent large-factor signs to its target counterpart.

An isomorphism of a product of a complex torus and projective lines splits as an affine torus isomorphism and a projective-line product isomorphism. Indeed maps from the projective-line fibers to a torus are constant, so the torus component depends only on the source torus and the inverse proves it is invertible. On each fiber the line-product automorphism permutes the coordinate classes: its action and inverse on the nef cone with the primitive coordinate generators are nonnegative integral matrices, so they permute the generators. This forces the fiber maps to be individual Möbius maps after that permutation. The permutation is locally constant, and evaluating each individual map on three distinct inputs shows the Möbius maps depend holomorphically on the torus variable. Such a map to the affine group \(\operatorname{PGL}_2(\mathbb C)\) is constant on a compact connected complex torus. These arguments also apply if one of the factors is empty, and show the numbers of projective-line factors match.

In the large-factor component, write this affine map as \(z\mapsto Az+b\). Its derivative normalizes the independent sign group. Each large block is one distinct character space of that group's representation; conjugation must permute these spaces, so \(A\) maps entire factors to factors. Also \(2b=0\) on the large torus: conjugate the involution that is minus identity in all large factors, whose derivative is still minus identity. The map preserves the products of their real tori, since the preimage of the real Kummer image under each cover consists exactly of the real torus (all sign mates are real). Thus we have a real affine lift on the large factors, permuting blocks and preserving their sign orbits, with a real two-torsion translation.

### 4.3. The scalar factors are fixed by a positive heat invariant

After the above lifting, \(S\) acts between the dimension-one factors by independent Möbius maps and a permutation. Those abstract complex quotients alone do not identify elliptic moduli. The fact that \(T\) came from a **label permutation** supplies the missing constraint.

For each block \(j\), use the functions \(h_v=\vartheta_v/\vartheta_0\) in its real product coordinates. These factor by block. Nontrivial block ratios have mean zero under that block's averaged Gaussian law, by their Fourier sectors. The full ratios are linearly independent: multiplying by the positive \(\vartheta_0\) reduces to the disjoint Fourier sectors of (4). As a result, any linear combination of these ratios that depends only on a single source block has coefficients supported on the characters of that block: apply conditional expectation over the remaining blocks under the averaged product law and use independence of the ratio functions. For a single target scalar factor the only nontrivial ratio pulled back by \(S\) depends only on its corresponding source scalar factor. Since the row of \(T\) is orthogonal to the constant row and has norm one, the pullback is exactly the source one-bit ratio or its negative. This works for arbitrary label permutations, not only for additive maps. Changing from original to product lattice coordinates just permutes the Fourier labels separately on the two sides.

For a scalar heat \(u>0\), let \(h_u\) denote this ratio for the two labels \(0,1\) at grid shifts \(0,1/2\). Then \(\sup_x|h_u(x)|\) is **strictly decreasing** in \(u\). If \(u'>u\), convolve by the wrapped Gaussian of heat \(u'-u\). The new ratio is the conditional expectation of the old one given the convolved value, by the two-label likelihood identity. The transition density is everywhere strictly positive. The old ratio is continuous and nonconstant (it has a nonempty odd Fourier sector), and it changes sign under translation by \(1/2\). Its absolute value is therefore strictly below its supremum on an open set. The new maximum absolute value is strictly lower, by compactness and positivity of the conditional densities. Since the real images correspond and a scalar ratio pulls back to \(\pm h_u\), the source and target scalar heats must agree. The map of the scalar quotients thus lifts to \(x\mapsto x\) for the plus sign or \(x\mapsto x+1/2\) for the minus sign: the shift flips the nontrivial ratio, and the quotient map is an embedding.

Putting the large and scalar factor lifts together gives an affine bijection \(F(x)=Ux+b\) on the real tori realizing \(S\) after quotient, and carrying sign orbits to sign orbits. Each original label law at \(q=2\) is invariant under the individual factor signs: the noise factors, and grid positions are 2-torsion. Hence \(F_*\mu_h\) and \(\mu'_{\psi(h)}\) are both sign-invariant. They have the same quotient law by (3). Two sign-invariant measures with the same quotient law are equal, since one can average any continuous test over the sign group before integrating. We now apply the Fourier proof of (2) from Section 3 to \(F\), and (3) also gives the claimed support of the original \(K\).

Finally, if a \(K\) satisfies the asserted support and averaged-law condition, then for its coupled points \(x,y\) all sign mates have the same primed vector \(\eta'(y)\); the exact deterministic \(F\) gives \(\eta'(y)=P_\psi\eta(x)\). Multiplying the averaged input measure by \(|H|\eta_h(x)\) and pushing through the joint law yields \(|H|\eta'_{\psi(h)}(y)\overline\mu'(dy)=\mu'_{\psi(h)}(dy)\). This proves the sufficient condition without assuming arbitrary randomized sign choices preserve measure.

## 5. The standard cyclotomic forward compatibility consequence

In the standard dual cyclotomic model the real torus is \(K_{\mathbb R}/R^\vee\), the declared translated means are \(as/q\), and the spherical heat multiplier is \(e^{-t\|k\|^2}\) for \(k\in R\). This is the forward law in [Peikert–Regev–Stephens-Davidowitz, Definition 2.14](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). For two given additive bijections \(L:R/qR\to R/qR\) and \(M:R^\vee/qR^\vee\to R^\vee/qR^\vee\), suppose one common response kernel must carry every declared law at \(as/q\) to the law at \(L(a)M(s)/q\), at one fixed specified positive spherical heat. As proved in the [existing finite chart criterion, §2](https://github.com/mxym/math/blob/ee73793210316a6ee3eef7bba3d75f10a72ddff8/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-cyclotomic-spherical-chart-compatibility.md), \(u=L(1)\) is a unit, this forces the finite mean permutation \(D=uM\), and \(D(as)=(u^{-1}L(a))D(s)\). The present theorem replaces arbitrary kernels for this full set of means by an exact additive isometry at **every** heat time: \(D(0)=0\) fixes the translation. Its adjoint permutes the shortest vectors of \(R\), which are exactly the roots of unity by the norm AM–GM equality. The finite algebra in §2 of the cited note then gives, with no use of its broad-heat Fourier separation,
\[
        L(a)=u\,\gamma(a),\qquad M(s)=u^{-1}\epsilon\,\gamma(s),
\]
where \(\gamma\) is a cyclotomic field automorphism and \(\epsilon\) a root of unity. Conversely these furnish a common deterministic response operation at every heat time. The old finite exact bit-polynomial test by enumerating cyclotomic automorphisms and roots of unity now applies without a broad-width assumption, even when an arbitrary response kernel is allowed. There is no need to build the projective representation in that test. In degree one all the statements specialize to the ordinary grid on a circle.

The previously known [product odd-grid result](ring-lwe-single-response-transport-rigidity.md) already gave at any width exact rigidity, plus quantitative statements, for product coefficient Gaussians using Hellinger geometry. The [cyclotomic finite criterion](ring-lwe-cyclotomic-spherical-chart-compatibility.md) already gave the listed charts for additive operations at all heat times, and for arbitrary operations in an explicit broad-heat regime. What is added here is exact projective rigidity at an arbitrary positive heat for any full flat lattice, including the nonproduct and binary cases, and mutual equivalence between two given full-grid experiments. The theta embeddings, Kummer quotients and orthogonal decompositions themselves are classical. Nothing here supplies a Ring-LWE decision oracle, performs search, removes the outside quantum step of a hardness reduction, or treats a proper subset of its declared-location family as if it were the full grid.
