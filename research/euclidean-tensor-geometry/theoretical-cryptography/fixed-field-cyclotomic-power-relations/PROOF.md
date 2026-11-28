# Exact power relations over a fixed number field and its cyclotomic layers

Fix an embedded number field \(K\subset\overline{\mathbb Q}\), not necessarily real or normal. Write \(C=K\mathbb Q(\mu_\infty)\), where \(\mathbb Q(\mu_\infty)\) is the full cyclotomic extension of \(\mathbb Q\). Arithmetic for \(K\) uses explicit rational coordinates in a fixed integral basis. The number of input elements is part of the input.

**Theorem A (in the fixed field).** In polynomial bit time one can produce an explicit free and torsion coordinate system of a saturated finitely generated subgroup of \(K^\times\) containing the input elements. For arbitrary binary \(m\), this computes the exact joint relations in \(K^\times/(K^\times)^m\) and returns compact in-field roots of represented elements when they exist. Exact roots of fractional ideals, or their nonexistence, can also be computed without factoring variable norms.

**Theorem B (full cyclotomic compositum).** Given any list \(a_1,\ldots,a_s\in K^\times\), one can compute an integer matrix \(D\), with \(s\) columns and of polynomial bit size, deterministically in polynomial bit time, such that for every \(m\ge1\) and every \(x\in\mathbb Z^s\),
\[
          \prod_{j=1}^s a_j^{x_j}\in (C^\times)^m
            \quad\Longleftrightarrow\quad Dx\in m\mathbb Z^{\operatorname{rows}(D)}.        \tag{1}
\]
This is one matrix for all \(m\); neither \(m\) nor a prime factorization of a variable integer or ideal is needed in its construction. Field-dependent preprocessing is fixed with \(K\). More explicitly, if \(d_1,\ldots,d_h\) are the nonzero Smith invariant factors of \(D\), then
\[
        [C(a_1^{1/m},\ldots,a_s^{1/m}):C]
                 =\prod_{i=1}^{h}\frac{m}{\gcd(m,d_i)}.                                   \tag{2}
\]
The Galois group is abstractly a product of cyclic groups of these orders. Binary \(m\) suffices to compute the relation lattice, group and degree in polynomial bit time. Arbitrary individual binary exponents \(m_j\) also are permitted: use \(m=\operatorname{lcm}(m_1,\ldots,m_s)\) and apply the same conclusions to \(D\operatorname{diag}(m/m_j)\). In particular this substitution need not expand any input power. There is no independence or nontorsion hypothesis on the \(a_j\).

**Theorem C (finite layers).** For arbitrary positive binary \(M,m\) with \(m\mid M\), and \(C_M=K\mathbb Q(\mu_M)\), one can deterministically compute the integral lattice
\[
       \{x\in\mathbb Z^s : \textstyle\prod_j a_j^{x_j}\in(C_M^\times)^m\}
\]
in polynomial bit time, without prime factorization of any variable integer or ideal, and without constructing the variable-degree cyclotomic or radical extension fields. Therefore one obtains the relative degree and the abstract Galois group of adjoining all the \(m\)-th roots to \(C_M\). Unequal exponents \(m_j\mid M\) are allowed. The corresponding absolute degree over \(\mathbb Q\) is polynomial-time Turing equivalent to evaluating \(\varphi(M)\), with fixed \(K\).

Theorems B and C use the same algebraic host. The finite-layer computation additionally requires an exact *joint* action on the finite abelian carrier and on a torsion root, and cannot be obtained by applying (1) alone. [The square-descent appendix](SQUARE-DESCENT.md) gives the independent rational-certificate and finite relative-defect statements. Structural and finite-case algorithms for these Kummer degrees are classical; the increment is the factorization-free polynomial bit bound in the variable list of input elements and binary exponents, together with the complete presentation of the relation lattice. Precomputation is allowed for fixed \(K\); no uniform bound in the degree or discriminant of a changing field is asserted.

## 1. A Galois-invariant saturated host without ideal factorization

Let \(L\) be a fixed normal closure of \(K/\mathbb Q\), \(P=\operatorname{Gal}(L/\mathbb Q)\), \(P_K=\operatorname{Gal}(L/K)\), and \(w=|\mu(L)|\). Choose a primitive \(w\)-th root \(\zeta\) in \(L\). These are fixed data. We will compute a finitely generated subgroup
\[
             H=\langle \zeta,g_1,\ldots,g_r\rangle
                 \simeq \mathbb Z/w\mathbb Z\ \oplus\ \mathbb Z^r                     \tag{3}
\]
of \(L^\times\), stable under \(P\), containing the whole labelled list \((\sigma(a_j))_{\sigma\in P,\ j\le s}\). It will be saturated in \(L^\times\): if \(y^k\in H\), \(y\in L^\times\) and \(k\ge1\), then \(y\in H\). We need explicit \(g_i\), exact coordinates of the input elements, and the exact action of \(P\) on (3).

All fixed-degree ideal operations, including passing to sums, products, quotients and inverses of fractional ideals in the fixed maximal order, use exact lattice arithmetic and Hermite normal form. For instance a sum uses the combined lattice bases, a product uses all basis products, and an inverse imposes that multiplication by each ideal basis element lies in the order. A few details explain the two nontrivial ideal subroutines.

* For an integral ideal \(I\), apply LLL in the fixed integral coordinate lattice and select a nonzero \(\xi\in I\) of Euclidean length \(O_L(\mathrm N(I)^{1/[L:\mathbb Q]})\). The fixed homogeneous norm form gives \(|\mathrm N_{L/\mathbb Q}\xi|\le C_L\mathrm N(I)\). Thus \(J=(\xi)I^{-1}\) is integral of norm at most \(C_L\). Tabulate all such \(J\) with their ideal classes and, for principal \(J\), a generator. The table is finite and fixed. It both recognizes the class \([I]=-[J]\) and gives a polynomial-height generator for principal \(I\). Clear denominators for a fractional ideal.
* For an integral nonunit \(I\), an exact ideal \(k\)-th root, if it exists, is integral and \(k\le\log_2\mathrm N(I)\). For such \(k\), try the fixed representatives \(R\) of all ideal classes. Whenever \(IR^k=(b)\), test each unit-coset representative \(u\in\mathcal O_L^\times/(\mathcal O_L^\times)^k\) for an exact root \(c^k=ub\) in \(L\), using polynomial factorization of \(X^k-ub\) over the fixed field. The \(O_L(k^{\operatorname{rank}\mathcal O_L^\times})\) representatives use the fixed unit basis and the fixed torsion group. A genuine root \(I=J^k\) is found using the representative in class \(-[J]\), when \(JR\) is principal; conversely the algorithm returns \((c)R^{-1}\) only when its \(k\)-th power is \(I\). The norm bound keeps all degrees, counts and heights polynomial. The unit ideal has itself as unique ideal root. Thus one can strip the largest exact power of any nonunit integral ideal, leaving a primitive ideal, one whose nonzero valuations have gcd one. No prime-ideal valuations at unknown primes are computed in this procedure.

Precompute a finite \(P\)-stable set \(S\) of prime ideals containing the supports of fixed integral representatives of all ideal classes; take the union of those supports and all their conjugates. Precompute a free basis of the fixed \(S\)-unit group alongside \(\zeta\). For all labelled input elements remove their \(S\)-parts from their principal fractional ideals, using ordinary divisibility at the known fixed primes. Work with integral numerators and denominators outside \(S\), and refine them to powers of pairwise coprime integral atoms. One elementary refinement takes two distinct atoms with a common divisor, replaces them by their sum ideal (the valuation gcd) and the two exact quotients, and merges equal atoms. At each nontrivial split the total number of factors, counted with multiplicities over the maintained expressions for all original integral ideals, strictly increases; this is at most the sum of their binary log norms. All ideal sizes stay bounded by the original norms. Strip the largest exact power from each resulting atom and multiply its row of exponents accordingly. This leaves pairwise coprime primitive atoms \(I_\ell\) with signed exponent rows \(e_\ell\) indexed by the labelled fractional ideals. Discard any zero row, which contributes to none of the fractional ideals.

A canonical merge makes the construction exactly equivariant. Set \(t_\ell=\gcd |e_{\ell,j}|>0\) (over all labels) and \(\delta_\ell=e_\ell/t_\ell\), keeping signs, and group equal signed \(\delta_\ell\). For each distinct \(\delta\), set
\[
     t_\delta=\gcd_{\ell:\,\delta_\ell=\delta}t_\ell,\qquad
     I_\delta=\prod_{\ell:\,\delta_\ell=\delta}
                  I_\ell^{t_\ell/t_\delta}.                                             \tag{4}
\]
Every \(I_\delta\) is primitive by disjoint support and the gcd in (4), with new exponent row \(t_\delta\delta\). More intrinsically, a prime ideal \(\mathfrak p\notin S\) with nonzero valuation vector has a signed normalized signature \(\delta\); let \(t_{\mathfrak p}\) be the gcd of the absolute entries before normalization. The fibre of this signature is exactly the support of \(I_\delta\), with weights \(t_{\mathfrak p}/\gcd_{\delta(\mathfrak q)=\delta} t_{\mathfrak q}\). This agrees with (4) and is independent of how the original refinement split. The action of \(\sigma\in P\) permutes the labelled conjugates and therefore permutes these actual ideals. Merging by unsigned signatures would need an extra convention, so we specifically use signed ones; each prime belongs to just one fibre.

Select an integral \(S\)-supported representative of the inverse class of each \(I_\delta\) and, by the first subroutine, a generator \(g_\delta\) of its product with that representative. Complete the free generators with the previously fixed \(S\)-unit basis. Each \(g_\delta\) has outside-\(S\) principal ideal \(I_\delta\), and \(H\) has presentation (3) by the pairwise disjoint supports. It contains all labelled inputs, and is \(P\)-stable: \(\sigma(g_\delta)/g_{\sigma\delta}\) is an \(S\)-unit, and the same holds for the images of \(S\)-units themselves. It is saturated. In fact, if \(y^k=u\prod_\delta g_\delta^{e_\delta}\) with \(u\) an \(S\)-unit, then at the primes of \(I_\delta\) all the valuations \(e_\delta v_{\mathfrak p}(I_\delta)\) are divisible by \(k\). Primitivity forces \(k\mid e_\delta\), so \(y/\prod_\delta g_\delta^{e_\delta/k}\) has zero valuation everywhere outside \(S\), hence is an \(S\)-unit.

The outside-\(S\) coordinates of each explicit input element are computed by the ideal expressions. Their magnitudes are bounded by log norms; removing the \(g_\delta\) factors leaves a polynomial-height \(S\)-unit. The same holds when computing the \(P\)-action using the already known permutations and the explicit corresponding ratios. Exact coordinates in the fixed \(S\)-unit group can, for example, be read from the polynomial-time relation algorithm of Ge applied to the fixed basis and the explicit unit: the relation lattice has a vector whose coefficient of the input unit is one, and the gcd and Bézout combination of its last coordinates finds one. Reduce the torsion coordinate mod \(w\). Thus all outputs above have polynomial size and polynomial computation time. Nothing here requires factoring a variable norm; all factorizations in the ideal-root subroutine are of polynomials of bounded-by-input degree over a fixed field.

This also proves Theorem A. Apply the same construction over \(K\) itself, with a trivial action, omitting the conjugate list. Saturation identifies power relations in \(K^\times\) with those in the explicit coordinate group: all free entries must be divisible by \(m\), and the torsion entry modulo \(|\mu(K)|\) must be divisible by \(\gcd(m,|\mu(K)|)\). Division and a linear torsion congruence produce a root as a power product in the returned basis. For a fractional ideal, first clear its rational denominator and write it as a quotient of integral ideals; divide both sides by their ideal gcd to make them coprime. A root exists precisely when both coprime ideals have exact roots, and then their quotient is the root by uniqueness of fractional ideal powers. This avoids large numeric \(m\) in the ideal tests, since the nonunit inputs already bound admissible \(m\) by their log norms. These arguments need no Galois hypothesis on \(K\).

## 2. A finite radical extension represented by its monomials

Let \(\rho_0^w=\zeta\) and \(\rho_i^w=g_i\) for \(1\le i\le r\). The root \(\rho_0\) is primitive of order \(w^2\) (its \(w\)-th power has order \(w\)). Put \(F=L(\rho_0,\ldots,\rho_r)\). We never construct a basis of this field. Saturation makes \(H/H^w\) inject into \(L^\times/(L^\times)^w\), so Kummer theory gives
\[
 [F:L]=w^{r+1},\qquad B:=\operatorname{Gal}(F/L)
      =\{b_t:\rho_j\mapsto\zeta^{t_j}\rho_j,\ \ t\in(\mathbb Z/w\mathbb Z)^{r+1}\}.        \tag{5}
\]
The monomial group generated by the chosen roots is itself
\[
       M=(\mathbb Z/w^2\mathbb Z)\oplus\mathbb Z^r,\qquad
       (e_0,e)\longleftrightarrow \rho_0^{e_0}\prod_{j=1}^r \rho_j^{e_j}.                  \tag{6}
\]
Indeed a vanishing monomial raised to its \(w\)-th power has every free exponent zero, and \(\rho_0\) then accounts exactly for the torsion.

For \(\sigma\in P\), write the \(H\)-action as
\[
    \sigma(\zeta)=\zeta^{c_\sigma},\qquad
    \sigma(g_j)=\zeta^{u_{\sigma,j}}\prod_i g_i^{A_{\sigma,ij}},
\]
using the least residues for \(c_\sigma,u_{\sigma,j}\) modulo \(w\). The \(A_\sigma\) are unimodular and form the exact action on \(H/\mu(L)\). Choose
\[
    s_\sigma(\rho_0)=\rho_0^{c_\sigma},\qquad
    s_\sigma(\rho_j)=\rho_0^{u_{\sigma,j}}\prod_i \rho_i^{A_{\sigma,ij}}.                  \tag{7}
\]
This extends \(\sigma\) to an automorphism of \(F\). One proof uses the \(L\)-algebra defined by the \(r+1\) separate monic equations for the \(\rho_j\). Its degree as an \(L\)-vector space is \(w^{r+1}\); by (5) its evaluation onto \(F\) is an isomorphism. The assignments satisfy the conjugate equations, hence induce the required injective field map with finite-dimensional image of the same degree. Thus \(F/\mathbb Q\) is Galois and there is an exact sequence
\[
            1\longrightarrow B\longrightarrow G:=\operatorname{Gal}(F/\mathbb Q)
                                      \longrightarrow P\longrightarrow1.              \tag{8}
\]
Every element of \(G\) can be operated on as the pair of its \(P\)-tag and its action on (6). The tag is retained: an automorphism need not be identifiable by the monomial action alone. The action is a triangular block matrix \(\left(\begin{smallmatrix}c&u\\0&A_\sigma\end{smallmatrix}\right)\), with top row modulo \(w^2\), and \(c\) a unit there. Lifts (7) and the \(r+1\) elementary \(b_t\) generate \(G\). The top row for \(b_t\) is \((1+w t_0,w t_1,\ldots,w t_r)\). Multiplication is composition on \(M\), with free blocks supplied directly by the product of tags in the fixed group; inverses have free block \(A_{\sigma^{-1}}\) and are computed by the triangular formula. These operations are polynomial size and need no expansion of the root monomials.

## 3. The correct commutator intersection

Let \(G'=[G,G]\). By Kronecker–Weber, \(F\cap \mathbb Q(\mu_\infty)=F^{G'}\). Since \(F/\mathbb Q\) is finite Galois, restriction identifies the Galois group of \(F\mathbb Q(\mu_\infty)/\mathbb Q(\mu_\infty)\) with \(G'\). Intersecting with the automorphisms fixing \(K\subset L\) gives
\[
                      F\cap C=F^{J},\qquad
          J=G'\cap \operatorname{Gal}(F/K).                                               \tag{9}
\]
For the first restriction assertion one may also start with the absolute Galois group of \(\mathbb Q\): the image of its closed derived subgroup under a finite quotient is the derived group of that quotient. As \(K\) is already in \(F\), imposing that the restrictions fix \(K\) simply intersects with \(\operatorname{Gal}(F/K)\). The intersection in (9) is not in general the derived subgroup of \(\operatorname{Gal}(F/K)\).

Here is a direct polynomial-size computation of generators for \(J\). Take a symmetric generating list of \(G\) consisting of the kernel basis and lifts, and let \(U\) be all pairwise commutators of that list. They normally generate \(G'\). For each \(u\in U\) and \(\sigma\in P\) include \(v=s_\sigma u s_\sigma^{-1}\) in a new list, along with \([b_i,v]\) for each elementary kernel generator \(b_i\). This suffices to generate the normal closure. Every conjugator has the form \(b s_\sigma\); for \(b\in B\), one has \(bvb^{-1}=[b,v]v\), and \(b\mapsto[b,v]=b(vb^{-1}v^{-1})\) is a homomorphism into the abelian \(B\). Thus every conjugate is in the generated subgroup, and every listed element belongs to \(G'\). Add inverses to this polynomial-size list \(U'\).

The image \(P'\) of \(G'\) has fixed size. Perform breadth-first search in its Cayley graph with the projected \(U'\), retaining for each \(q\in P'\) a short lift \(r_q\in G'\), with \(r_1=1\). For \(v\in U'\), write \(\bar v\) for its tag, and include
\[
                         r_q v r_{q\bar v}^{-1}.                                          \tag{10}
\]
These generate \(G'\cap B\): a word with total tag one is the product of successive factors (10) after telescoping. Finally add \(r_q\) for each \(q\in P'\cap P_K\). The resulting list generates \(J\), as any element with such tag differs from the chosen lift by an element in \(G'\cap B\). All word evaluations in this construction use the compact matrices, not enumeration of \(B\) or the full \(G\).

## 4. One integer matrix for all exponents

Let \(Q\in\mathbb Z^{r\times s}\) consist of the free \(H\)-coordinates of the input elements. Thus for \(a(x)=\prod_j a_j^{x_j}\), we can write
\[
                       a(x)=\zeta^{e(x)}\prod_i g_i^{q_i},\qquad q=Qx.
\]
For each generator \(\gamma\) of \(J\), use an integer representative of its free-to-torsion row \(u_\gamma\) in (6), and stack these rows as \(R\). Every \(\gamma\in J\) fixes \(a_j\) and every root of unity in \(F\). Consequently, for each column \(q_j\) of \(Q\), the free block fixes \(q_j\) and the \(w\)-th power of \(\prod_i \rho_i^{(q_j)_i}\) is fixed. The quotient of image to original is \(\rho_0^{u_\gamma q_j}\); its \(w\)-th power is one, so \(w\mid u_\gamma q_j\). In particular \(RQ/w\) is an integer matrix.

To see why no larger denominator is needed, suppose \(a(x)\) has an \(m\)-th root in \(C\). The splitting field of \(X^m-a(x)\) over \(L\) is contained in \(L\mathbb Q(\mu_\infty)\), and is abelian over \(L\). Schinzel's theorem on abelian binomials gives a \(b\in L^\times\) with \(a(x)^{\gcd(w,m)}=b^m\). By saturation \(b\in H\), and therefore \(m\mid w q_i\) for all \(i\). This step is only necessary; abelianity over \(L\) alone would not prove cyclotomicity over \(K\).

Whenever \(m\mid wQx\), set \(d=wQx/m\in\mathbb Z^r\). The element \(y=\prod_i\rho_i^{d_i}\in F\) has \(m\)-th power \(a(x)/\zeta^{e(x)}\). All \(m\)-th roots of \(\zeta^{e(x)}\) and the quotients between two roots are in \(\mu_\infty\). Thus \(a(x)\) has an \(m\)-th root in \(C\) if and only if \(y\in C\), equivalently by (9) if and only if \(J\) fixes \(y\). Its free blocks fix \(d\) since they fix \(Qx\). The remaining condition is \(Rd=0\bmod w^2\), exactly
\[
                m\ \big|\ (RQ/w)x .
\]
It follows that the promised matrix is
\[
                   \boxed{\displaystyle D=\begin{pmatrix} wQ\\ RQ/w\end{pmatrix}.}       \tag{11}
\]
Changing a representative of \(R\) adds integer combinations of the first block to the second and changes no congruence. The matrix can be computed without knowing the query exponents. With the field fixed, the group generator, commutator, normal-closure and Schreier lists have sizes \(O_L(r+1)\), \(O_L((r+1)^2)\), \(O_L((r+1)^3)\) and \(O_L((r+1)^3)\), respectively. All group calculations use polynomially many fixed-modulus operations on polynomial-size arrays, and the free blocks have polynomial-size entries. Equations (1), (2) follow, including \(m=1\) and the all-torsion case, by Smith normal form and Kummer duality over \(C\), which contains \(\mu_m\). Kernel and image computations, and arithmetic on \(m/\gcd(m,d_i)\), take time polynomial in the size of the matrix and the binary exponent data.

There is a corresponding saturated-coordinate statement. The group \(C^\times/\mu_\infty\) is torsion-free: if a power of an element is a root of unity, then the element is itself a root of unity. In its rationalization consider the rational span of the images of the \(a_j\). The homomorphism sending a rational linear combination \(z\in\mathbb Q^s\) to \(Dz\) identifies this span with \(\operatorname{im}_{\mathbb Q}D\), since \(\ker_{\mathbb Q}D=\ker_{\mathbb Q}Q\) and the latter consists precisely of rational relations modulo roots of unity. The elements of the span that already come from \(C^\times/\mu_\infty\) correspond exactly to
\[
                         \operatorname{im}_{\mathbb Q}D\cap \mathbb Z^{\operatorname{rows}(D)}.
\]
Indeed write \(z=x/m\) and use (1); a root modulo torsion is an exact root after multiplying by a suitable root of unity. Lattice saturation and rational linear algebra give this coordinate lattice and preimages of a basis. For any represented root class the proof gives a compact root monomial in the \(\rho_i\) (and for an exact representative a root of unity). It does not produce the conductor of that monomial or an expanded description of \(F\).

## 5. Finite layers: the exact joint action

Let \(M\ge1\) and \(m\mid M\) be positive integers given in binary, and \(C_M=K\mathbb Q(\mu_M)\). The goal is now to compute the full relation lattice
\[
           \Lambda_{M,m}=\{x\in\mathbb Z^s:a(x)\in(C_M^\times)^m\}.
\]
The construction of \(L,H,F,G\) and \(G'\) in Sections 1–3 is unchanged. In particular no field of variable degree is constructed. Write \(F_0=F^{G'}\), which is the maximal abelian subfield of \(F/\mathbb Q\).

The compact additional datum records the action on a torsion root **jointly** with its action on \(F_0\). Let \(\mathcal A=\widehat{\mathbb Z}^{\,\times}=\operatorname{Gal}(\mathbb Q(\mu_\infty)/\mathbb Q)\), with \(b\in\mathcal A\) acting on roots of unity by the power \(b\). Let \(\mathcal A_M\) be its kernel modulo \(M\). Write \(T_m\) for the kernel of reduction from \((\mathbb Z/(mw))^\times\) to \((\mathbb Z/m)^\times\). Its elements are represented by \(t=(b-1)/m\bmod w\) and the operation is
\[
                         t\star t'=t+t'+mtt'\pmod w .
\]
Only the \(t\) for which \(1+mt\) is a unit mod \(mw\) are used. Thus the group and its arithmetic have fixed size at most \(w\).

We compute generators for the following image:
\[
   V_{M,m}=\{(b|_{F_0},(b-1)/m\bmod w): b\in\mathcal A_M\}
                    \ \subseteq\ (G/G')\times T_m .                                    \tag{12}
\]
Elements of its first factor will be represented by arbitrary lifts in \(G\). Let \(W_{M,m}\) be the preimage of \(V_{M,m}\) in \(G\times T_m\). It is generated by any lifts of the generators of (12), together with \(G'\times\{0\}\). In this group compute
\[
             W_{M,m,K}=W_{M,m}\cap\bigl(\operatorname{Gal}(F/K)\times T_m\bigr).           \tag{13}
\]
This is another fixed-quotient Schreier computation: project to the \(P\)-tag, use the recipe (10) on the fixed-size tag image, and add precisely the representatives having tags in \(P_K\). The kernel need not be abelian for this step; telescoping (10) works for every subgroup and every chosen lifted transversal.

To verify the interpretation of (13), the restrictions to \(F\) and to \(\mathbb Q(\mu_\infty)\) of a common automorphism are exactly the pairs agreeing on \(F_0\), since both fields are Galois over \(\mathbb Q\) and their intersection is \(F_0\). This can also be checked one finite subextension at a time and passed to the inverse limit. The pair is the restriction of an absolute automorphism fixing \(C_M\) exactly when the first restriction fixes \(K\) and the second is in \(\mathcal A_M\). Thus (13) describes the action of this absolute subgroup on \(F\) and on \(\mu_{mw}\). Correlation between the two components cannot be dropped.

## 6. Generating the image without factoring \(M\) or the radicands

Under the cyclotomic action \(\mathcal A=\prod_p\mathbb Z_p^\times\), write \(\mathcal A_{p,M}\) for the local factor congruent to one modulo \(p^{v_p(M)}\). By convention there is no constraint when \(v_p(M)=0\). The image in (12) is generated by the local images; only finitely many can contribute. We compute them in two different ways. All references to local reciprocities use the action on \(p\)-power roots of unity as the convention, rather than the sign convention of a local Artin symbol.

### 6.1. Variable, tame primes can be grouped by ideal gcd

Let \(\mathcal S_*\) be the fixed finite set of rational primes dividing \(w\operatorname{disc}(L)\) or lying below some prime of \(S\). For \(p\notin\mathcal S_*\), the completion of \(L\) at any prime \(\mathfrak p\mid p\) is unramified over \(\mathbb Q_p\), and the \(w\)-Kummer extension is tame. The inertia subgroup at \(\mathfrak p\) is a subgroup of \(B\) from (5) and is generated by the vector of valuations
\[
                            (0,v_{\mathfrak p}(g_1),\ldots,v_{\mathfrak p}(g_r))
                                 \pmod w .                                             \tag{14}
\]
For example, over the maximal unramified base local units are \(w\)-divisible by Hensel lifting and algebraic closure of the residue field. A tame inertia generator acts on a \(w\)-th root of a uniformizer by a primitive \(w\)-th root, so its restriction to the chosen radicals gives (14) up to a common unit mod \(w\). This description is still correct when the resulting cyclic image has smaller order. Its image in \(G/G'\) is independent of the chosen prime over \(p\), because the inertia groups at the different primes of \(F\) over \(p\) are conjugate.

The image of the whole factor \(\mathbb Z_p^\times\) on \(F_0\) is precisely its inertia at \(p\), by local cyclotomic reciprocity (the unit subgroup acts on the totally ramified factor and fixes the maximal unramified factor). If \(p\mid M\), the restricted units are pro-\(p\) and their image on this tame subgroup is trivial. If \(p\nmid M\), the whole inertia image is retained. The \(T_m\) component is zero at all these primes because \(p\nmid w\).

By Section 1, at a prime outside \(S\) there is at most one variable ideal atom \(I_\delta\) in whose support it lies. Only the coordinate for \(g_\delta\) can be nonzero in (14). To compute the union of contributions for an atom, remove its known prime ideals over \(\mathcal S_*\) and all its support above the primes dividing \(M\). Here is the latter step without rational or prime-ideal factoring. For a nonunit residual integral ideal \(I\), use \(T=\lceil\log_2 \mathrm N(I)\rceil\) and form
\[
                             I_{\rm left}=I/\bigl(I+(M)^T\bigr).
\]
At every prime ideal dividing \((M)\), the valuation of \((M)^T\) is at least \(T\) and hence at least that of \(I\); elsewhere its valuation is zero. This deletes just the required prime-ideal support. If \(I_{\rm left}\) is nonunit, let \(k\) be its maximal perfect ideal power, as in Section 1. Its valuation gcd is \(k\), so the retained inertia vectors on this coordinate generate the same group as the single \(B\)-element with digit \(k\bmod w\) on that coordinate. Their images in \(G/G'\) generate the same image. If \(I_{\rm left}\) is the unit ideal there is no generator. All numerical norms and lattice sizes in this step have bit length polynomial in the original input and \(\log M\), including the representation of \((M)^T\).

### 6.2. Fixed bad primes need only fixed precision

For each \(p\in\mathcal S_*\), fix a prime \(\mathfrak p\mid p\) of \(L\), an embedding into \(\overline{\mathbb Q}_p\), and write \(L_p=L_{\mathfrak p}\). The multiplicative quotient \(L_p^\times/(L_p^\times)^w\) is finite. One direct description uses valuations mod \(w\) and residues of units modulo a fixed power of the maximal ideal: Hensel's lemma gives \(1+\mathfrak p^A\subseteq(L_p^\times)^w\) once \(A>2v_{\mathfrak p}(w)\). Fix representatives of all these power classes and let \(U_p\) be the extension of \(L_p\) adjoining a \(w\)-th root of each one. Since the classes form the entire quotient, this finite field is Galois over \(\mathbb Q_p\). It contains a simultaneous embedding of the global \(F\) determined by those choices and local \(w\)-th roots of units. The field, its Galois group, its integral residue arithmetic at any chosen constant precision, and the action of every Galois element at that precision are all fixed data. They may be found during field-dependent local preprocessing; the variable-input algorithm only uses the resulting finite tables.

The maximal abelian subfield of \(U_p/\mathbb Q_p\) is contained in a finite compositum of an unramified field with \(\mathbb Q_p(\mu_{p^{c_p}})\) for some constant \(c_p\), by local Kronecker–Weber. For each local unit residue modulo \(p^{c_p}\) precompute its cyclotomic action on this abelian subfield (trivial on the unramified part), and choose any lift \(\widetilde b_p\) to \(\operatorname{Gal}(U_p/\mathbb Q_p)\). The identity at \(c_p=0\) is interpreted as a one-entry table. The restriction of this lift to the image of \(F\) gives a definite element of \(G\), hence a lift of the desired class in \(G/G'\). It preserves the image of \(F\) because \(F\) is normal over \(\mathbb Q\). Indeed the global factor \(\mathbb Z_p^\times\) acts on prime-to-\(p\) roots of unity trivially and on \(p\)-power roots by the specified power; after completion its action on the completion of \(F_0\) is therefore that exact local abelian action. The completion of \(F_0\) is abelian over \(\mathbb Q_p\) and is contained in the local abelian subfield. Two lifts differ by a local commutator, whose image lies in \(G'\), and changing the embedding conjugates the resulting restriction in \(G\). Neither ambiguity alters its abelian class.

For clarity, the restriction can be computed in polynomial bit time in the compact representation, without representing the global radical field. Fix a uniformizer of \(L_p\) chosen in \(L\). For each explicit \(g_i\), use its valuation and the normalized-unit residue to read the power class. This gives an expression for a chosen local image of \(\rho_i\) as a fixed radical representative, an integer power of the uniformizer of \(L_p\), and a \(w\)-th root of a unit in \(L_p\). Such a unit root exists by the power class choice. At any fixed desired precision it can be computed by trying the constant-size residues at a sufficiently larger fixed precision and applying Hensel's lemma at a residue whose residual valuation is greater than twice the derivative valuation and exceeds the desired precision plus the derivative valuation. This follows also by reducing a true root modulo that larger precision. In this computation coefficients are needed only after normalizing units, so poles or a large valuation do not raise the residue precision. Valuations of the explicit \(g_i\) are bounded by their bit heights; reduction of rational coordinates and known prime-ideal divisibility are polynomial-time operations. Normalize the local images as
\[
                              \rho_i=\varpi^{V_i}u_i
\]
where \(\varpi\) is a fixed uniformizer of \(U_p\), \(V_i=v_{U_p}(g_i)/w\) is integral, and only the unit \(u_i\) modulo a fixed precision is retained. The normalization can be computed with the fixed representative data and modular powering of the normalized uniformizer factors. Use one fixed local choice for \(\rho_0\), a \(w\)-th root of the fixed primitive \(\zeta\). These choices do define a single embedding of \(F\), by the binomial algebra of Section 2.

Read the \(P\)-tag \(\sigma\) of the restriction from the fixed action on \(L_p\), and use its known free block \(A_\sigma\). The quotient
\[
                   \widetilde b_p(\rho_j)\big/\prod_i\rho_i^{A_{\sigma,ij}}
\]
has \(w\)-th power equal to \(\zeta^{u_{\sigma,j}}\), and is thus in \(\mu_{w^2}\). Its valuation is zero. Its residue can be computed as
\[
      (\widetilde b_p(\varpi)/\varpi)^{V_j}
              \widetilde b_p(u_j)\big/\prod_i u_i^{A_{\sigma,ij}} .
\]
Here \(\sum_i A_{\sigma,ij}V_i=V_j\) exactly, by the fixed local valuation of \(\sigma(g_j)\). All terms are units; both positive and negative exponents are handled by modular powering. Choose a fixed precision distinguishing the finitely many \(\mu_{w^2}\); this recovers the top-row entry modulo \(w^2\). The top entry for \(\rho_0\) is read from its fixed local action. This proves the requisite compact bit bound, including at the wild primes, without an approximation of an exponentially large algebraic number field.

### 6.3. Correlating the local action with the torsion-coordinate action

For a fixed bad prime \(p\), set \(a_p=v_p(m)\), \(h_p=v_p(w)\), \(b_p=v_p(M)\), and \(C_p=\max(c_p,a_p+h_p)\). Its local image in (12) is obtained by taking all units modulo \(p^{C_p}\) congruent to one modulo \(p^{\min(C_p,b_p)}\). There are only a fixed number: \(b_p\ge a_p\), so \(C_p-b_p\le\max(c_p,h_p)\) whenever positive. The case \(C_p=0\) has one residue and no nontrivial action. The constant tables and the restriction calculation in Section 6.2 determine the first component from the residue modulo \(p^{c_p}\). When \(h_p>0\), the second component has local coordinate
\[
  t_p=\frac{b-1}{p^{a_p}}\left(m/p^{a_p}\right)^{-1}\pmod {p^{h_p}},
\]
where \(b\) is the local unit residue and the inverse is valid because the denominator is a \(p\)-adic unit. Its other prime-power coordinates modulo \(w\) are zero because all the other components of the chosen element of \(\mathcal A\) are one. This formula precisely computes \((b-1)/m\bmod w\) for a \(p\)-supported cyclotomic element; it does not assume the operation on these coordinates is additive. If \(h_p=0\), the second component is zero. No factorization of \(m\) or \(M\) is used, only valuations at the fixed primes of \(\mathcal S_*\) and ordinary modular arithmetic. Since every prime divisor of \(w\) is in this fixed set, the listed pairs, together with the tame generators, give all of (12).

## 7. Multiplicative relations, modular torsion and exact degree

For any \(x\in\Lambda_{M,m}\) we necessarily have \(m\mid wQx\), by the same Schinzel argument as in Section 4: \(C_M\subseteq C\). On this necessary lattice set \(d=wQx/m\) and choose any \(\lambda\in\mu_{mw}\) with \(\lambda^m=\zeta\). There is no algorithmic primitive-root selection or factorization here; the formula below is valid for every such \(\lambda\). A particular \(m\)-th root of \(a(x)\) is
\[
                           \beta=\lambda^{e(x)}\prod_i\rho_i^{d_i}.
\]
Since \(m\mid M\), all \(m\)-th roots of unity are in \(C_M\), so \(a(x)\in (C_M^\times)^m\) if and only if \(\beta\in C_M\). If \((\gamma,t)\in W_{M,m,K}\), its free block fixes \(Qx\), hence fixes \(d\). Its multiplier on the free-root product is \(\rho_0^{u_\gamma d}\), whereas its multiplier on \(\lambda^{e(x)}\) is exactly
\[
                          \lambda^{mte(x)}=\zeta^{te(x)}
                            =\rho_0^{wte(x)}.
\]
The occurrence of \(w^2\) is because \(\rho_0\) really has order \(w^2\). It is not assumed that the arbitrary \(\lambda\) has order \(mw\). Therefore the exact necessary and sufficient constraints, one per generator of (13), are
\[
               wQx=0\bmod m,\qquad
               u_\gamma\,(wQx/m)+wte(x)=0\bmod w^2.                                   \tag{15}
\]
The integer representative of \(e(x)\) is immaterial modulo \(w\). The list includes the derived contributions and both coordinates of the joint local contributions. It suffices to use the displayed generators, since the equations express that a subgroup fixes an actual element, not just that its possibly nonadditive labels vanish.

Compute a basis for the full-rank sublattice \(m\mid wQx\) by integer normal forms, substitute that basis into the second constraints in (15), and take the resulting kernel lattice, also by integer normal forms. This produces \(\Lambda_{M,m}\) in polynomial bit time. That lattice contains \(m\mathbb Z^s\), directly from its equality with the true power relations. Kummer duality over \(C_M\), which contains all \(\mu_m\), gives the Galois group as the dual of \(\mathbb Z^s/\Lambda_{M,m}\), and its degree as the index of the lattice. To allow varying \(m_i\mid M\), replace \(m\) by their least common multiple and multiply the free and torsion columns \(j\) by \(m/m_j\); neither this arithmetic nor the proof expands the corresponding powers.

There is a separate absolute-degree boundary. With \(K_0=K\cap\mathbb Q(\mu_\infty)\) and fixed \(N\) such that \(K_0\subseteq\mathbb Q(\mu_N)\), the degree \(f_M=[K\cap\mathbb Q(\mu_M):\mathbb Q]\) can be read from a fixed table indexed by \(\gcd(M,N)\), since two rational cyclotomic fields intersect at the gcd of their moduli. Thus
\[
       [C_M(a_j^{1/m_j}:j\le s):\mathbb Q]
          =[K:\mathbb Q]\cdot\frac{\varphi(M)}{f_M}
                    \cdot [C_M(a_j^{1/m_j}:j\le s):C_M].
\]
The absolute degree is polynomial-time Turing equivalent to evaluating \(\varphi(M)\) in this fixed-field model, taking trivial radicands for the reverse reduction. The factorization-free claim is the relative degree and its complete relation lattice, not evaluation of the totient.

## 8. Two worked fields

The real quadratic example \(K=L=\mathbb Q(\sqrt2)\) has \(w=2\). Let \(p=\sqrt2\) and \(v=1+\sqrt2\). The classes of \(-1,p,v\) are independent mod squares in \(L\): \(p\) has odd prime-ideal valuation above 2; \(v\) and \(-v\) have norm \(-1\); and \(-1\) is not a square in a real field. Hence it suffices to use these three generators for the finite extension of Section 2 in this example. The nontrivial quadratic automorphism acts by \(p\mapsto-p\), \(v\mapsto-v^{-1}\), so its lift can fix \(i=\rho_0\) and send \((\rho_p,\rho_v)\) to \((i\rho_p,i/\rho_v)\). Commuting this lift with the sign changes from (5) gives the single extra sign change simultaneous on \(\rho_p,\rho_v\); the remaining kernel commutes and the quotient is cyclic of order two. Thus \(G'=J\) has order two, whereas \(\operatorname{Gal}(F/K)=B\) has trivial derived group. Here (11) can use the rows \((2,0),(0,2),(1,1)\), whose Smith invariants are \(1,2\). Neither \(p\) nor \(v\) is a square in \(C\), but their product is: \(\sqrt{pv}=2\cos(\pi/8)\). The degree for these two classes is \(m^2/\gcd(m,2)\).

The nonnormal cubic example \(K=\mathbb Q(\theta)\), \(\theta=\sqrt[3]2\), has \(L=\mathbb Q(\theta,\zeta_3)\) with group \(S_3\). Its maximal abelian subfield is \(\mathbb Q(\zeta_3)\), so \(w=6\). With \(\zeta=\zeta_6\), the two classes \(\zeta,\theta\) are independent modulo sixth powers: at the prime over 2 in \(\mathbb Q(\zeta_3)\), \(X^3-2\) is Eisenstein, and the corresponding valuation in \(L\) of \(\theta\) is one; the primitive sixth root supplies the torsion class. The resulting finite radical field is
\[
                  F=\mathbb Q(\zeta_{36},\omega),\qquad \omega=2^{1/18}.
\]
By the degree in (5), its group consists of all \(216\) pairs \((u,v)\) with \(u\in(\mathbb Z/36)^\times\), \(v\in\mathbb Z/18\), acting by \(\zeta_{36}\mapsto\zeta_{36}^{u}\) and \(\omega\mapsto\zeta_{18}^{v}\omega\). The commutator is \(u=1\) with \(v\) even: the action multiplies the translation by \(u\), the differences \(u-1\) are always even, and \(u=5,7\) give gcd two. Fixing \(\theta=\omega^6\) requires \(3\mid v\), so \(J\) consists of the translations by multiples of six. Its generator has torsion row \(12\) modulo \(36\) on the free generator \(\omega\). In (11), the two rows are \(6,2\), giving Smith invariant 2 and degree \(m/\gcd(m,2)\). In particular \(\theta^{1/2}=\sqrt2/\theta\) lies in \(C\), but \(\theta^{1/3}\) does not, even though \(3\mid w\). These independent checks distinguish the actual intersection test from a mere root-order bound.

### Finite-layer consequences and replays

In the quadratic example above, put \(t=\sqrt{pv}=2\cos(\pi/8)\). The field \(F_0\) is \(\mathbb Q(\mu_{16})\): it has degree eight and contains both \(i\) and \(t\), and \(t\) generates the real quartic subfield. Neither \(p\) nor \(v\) is a square throughout \(C=K\mathbb Q(\mu_\infty)\). At \(m=2\) the square root \(t\) of the product is in \(K\mathbb Q(\mu_M)\) exactly if \(16\mid M\), by the cyclotomic intersection formula and \(K\subset\mathbb Q(\mu_8)\). But the joint action in (15) can cancel between the free and torsion roots. For \(m=M=8\), the element \(-(pv)^4\) has eighth root
\[
                         t\zeta_{16}=1+\zeta_8 ,
\]
even though neither \(t\) nor \(\zeta_{16}\) is in \(K\mathbb Q(\mu_8)=\mathbb Q(\mu_8)\). Thus treating the two actions as independent would give an incorrect answer in an actual field. A smaller rational analogue is \(\sqrt{-3}=\sqrt3\,i\) at \(M=6,m=2\).

In the cubic nonnormal example, \(F_0=\mathbb Q(\mu_{72})\): it contains \(\zeta_{36}\) and \(\omega^9=\sqrt2\), and these generate a field of degree 24, as the conductor 8 for \(\sqrt2\) does not divide 36. This is precisely the fixed field of the order-nine derived subgroup. For the single radicand \(\theta\), the relative degree is \(m/\gcd(m,2)\) if \(8\mid M\), and \(m\) otherwise. Indeed the full cyclotomic degree admits only the extra square root \(\theta^{1/2}=\sqrt2/\theta\) modulo roots in \(K\). The degree of \(K\mathbb Q(\mu_M)\) over \(\mathbb Q(\mu_M)\) is three, since a root of \(X^3-2\) cannot belong to an abelian field over \(\mathbb Q\). Therefore \(\sqrt 2\) belongs to the compositum only if it already belongs to \(\mathbb Q(\mu_M)\), precisely when \(8\mid M\).

The finite-layer checkers verify the joint image formula from exact finite Galois groups of these two examples, including the independent cyclotomic action tables, over many integer levels. Other replays test merged ideal supports, tame generator aggregation and mixed-radix lattice orders. These are component and example checks; they are not a claim to have implemented a general \(p\)-adic or number-field arithmetic package.
