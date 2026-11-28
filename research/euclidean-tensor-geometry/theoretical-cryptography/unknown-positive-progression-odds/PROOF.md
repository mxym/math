# Recognition of positive geometric progression convolution without an odds library

An explicitly tabulated law can be represented as a sum of independent finite arithmetic-progression increments with positive geometric masses, without the factor odds being given. We give an exact Las Vegas algorithm of expected polynomial bit time for checking this property and describing the complete representation fibre. An unknown odds value in any valid factorization must in fact have small algebraic degree and all its conjugates over the observation field must be positive in the given embedding. This is proved from the root-of-unity classes of the complex roots of a projection, not by factoring a polynomial of exponentially large numerical degree.

## 1. Model and statement

The input is a finite law on explicitly listed rational points of \(\mathbb R^d\), with strictly positive masses in a specified real-embedded number field \(K\). Present \(K=\mathbb Q(\alpha)\) by a monic integral minimal polynomial \(f\) for \(\alpha\) and an isolating rational interval for the chosen real root; coefficients use rational coordinates in its power basis. The rational field is included. The orientation convention is either given by a rational functional with a unique minimizing observation point or chosen by the rule below.

An admissible increment has step \(a\ne0\) positively oriented, length \(m\ge2\), and **arbitrary real** odds \(q>0\). Its strictly positive masses at \(0,a,\ldots,(m-1)a\) are proportional to \(1,q,\ldots,q^{m-1}\). One deterministic translate is allowed, and the factors are independent. One may optionally restrict lengths to an explicit list; no list of possible odds is provided or required.

**Theorem.** Recognition, construction of one exact representation, and a description of all representations by a finite integral-flow graph take expected polynomial bit time in the explicit input, uniformly in the exponents, observation dimension, number-field degree, and the optional length list. The algorithm terminates almost surely, with zero error for both yes and no. It also gives the minimum and maximum numbers of factors and decides uniqueness. Odds are output by irreducible polynomials over \(K\) and indices of their positive real roots; a joint primitive element or a splitting field for all factor odds is not needed. The graph describes the fibre without enumerating it or computing its cardinality. Exact counting is #P-complete under a single exact oracle reduction, with deterministic polynomial-bit verification of each witness. The representation is unique precisely as an oriented multiset of nontrivial factors and its deterministic shift.

The stronger structural assertion is that, in **every** representation, each odds \(q\) lies in \(\overline{\mathbb Q}\), has degree at most \(N-1\) over \(K\) for \(N\) listed points, and has only positive real conjugates over the indicated embedding of \(K\). The theorem does not assume an algebraic input guess for the unknown odds. This recognition theorem does not imply a polynomial algorithm for general sparse polynomial factorizability or for exact fibre counts.

## 2. Normalize, project, and identify the invariant

Scale the rational coordinates by a common integer denominator to work in \(\mathbb Z^d\). First choose an integer-valued generic functional \(g(x)=\sum_{i=1}^d t^{i-1}x_i\) injective on the original pair sumset, trying \(t=1,2,\ldots\) until all projected pair sums are distinct. Each distinct pair of pair sums rules out at most \(d-1\) integers, so this costs polynomial time and bits. If a rational oriented functional was specified, scale it to an integer-valued functional \(\ell_0\), and use \(\ell=M\ell_0+g\) where \(M\) is an integer strictly larger than every absolute difference of \(g\) on the original pair sumset. This preserves every strict \(\ell_0\)-comparison there and breaks all ties. If none was specified, put \(\ell=g\). The order is now injective on the original pair sumset and therefore also on the original support. Let \(c\) be the unique minimizing support point. Translate it to zero, divide all masses by its mass, and call the resulting polynomial \(P(X)=\sum_{x\in S}p_xX^x\), \(p_0=1\). Nonzero points of \(S\) have strictly positive integer projected exponents, and \(S+S\) remains projected injectively. When an orientation was provided, every possible admissible step belongs to \(S\setminus\{0\}\) as below, so the perturbation does not change the representation set. A singleton is handled directly by the empty representation.

Positivity makes \(a,(m-1)a\) points of \(S\) for every actual increment. Consequently \(m\le N=|S|\), each displacement \(ma\) belongs to \(E=(S+S)\setminus\{0\}\), and the total number of factors is at most \(N-1\). The last bound follows by taking the successive sums of maximal displacements of the factors, a strictly increasing chain of support points. A factor normalized by its constant mass satisfies
\[
\,G_{a,q,m}(X)=\sum_{j=0}^{m-1}q^jX^{ja}
                   =\frac{1-q^m X^{ma}}{1-qX^a}.
\tag{1}
\]
Here \(X^x\) means the Laurent monomial of a normalized integer-coordinate point and multiplication means addition of displacements. The graph orientation uses steps, not the original possibly negative coordinates.

A finite signed exponent vector on pairs \((b,w)\in E\times\mathbb R_{>0}\) is associated to a representation by (1): negative at a source \((a,q)\) and positive at its sink \((ma,q^m)\). If a representation exists this vector is independent of the representation. To see this, write \(s=\ell(b)>0\) and project \(X^x\longmapsto Z^{\ell(x)}\). Let \(P_\ell\in K[Z]\) be the resulting sparse polynomial, \(P_\ell(0)=1\). Its negative logarithmic derivative is
\[
  -Z\frac{P_\ell'(Z)}{P_\ell(Z)}=\sum_{(b,w)}u_{b,w} F_{s,w}(Z),
 \qquad F_{s,w}(Z)=\frac{s w Z^s}{1-wZ^s}.
\tag{2}
\]
Every finite list of distinct pairs \((s,w)\) with integer \(s>0,w>0\) gives linearly independent functions over \(\mathbb C\). In a putative nonzero relation choose a largest \(s\) appearing. For \(s\ge2\), the simple pole \(w^{-1/s}\exp(2\pi{\rm i}/s)\) cannot belong to a smaller exponent (the first positive argument of a root occurs later, or there is only the positive real root), or to a different \(w\) at the same exponent (different radius). For \(s=1\), all the poles are distinct positive real points. This contradiction proves the assertion, including \(s=2\) where the chosen point is the negative real root. Injectivity on \(E\) makes this a statement about original displacements, not just the projected ones. In addition, \(|u_{b,w}|\le N-1\).

## 3. Positive templates force Galois descent

Work in the one-dimensional projection of any genuine representation. Each \(q\) is algebraic: for a primitive \(m\)-th root \(\zeta_m\), every root \(z\) of \(z^s=\zeta_m/q\) is a root of the factor \(G_{s,q,m}\), hence a nonzero root of \(P_\ell\in K[Z]\). Then \(q=\zeta_m/z^s\) is algebraic. No irreducibility assumption on that factor is used.

Write \(\rho=q^{1/s}\) for the positive scale. Group all factors with equal scale. A group contributes
\[
    Q_\rho(\rho Z),\qquad
    Q_\rho(Y)=\prod_{(s,q,m)\,:\,q^{1/s}=\rho}
                       (1+Y^s+\cdots+Y^{(m-1)s})
                      \in\mathbb Z_{\ge0}[Y],\quad Q_\rho(0)=1.
\tag{3}
\]
Its roots all have modulus \(1/\rho\), and within it the ratio of any two roots is a root of unity. Conversely roots at different scales have different moduli, hence their ratio cannot be a root of unity. Thus the groups in (3), with their root multiplicities, are intrinsically the equivalence classes of roots of \(P_\ell\) under root ratio a root of unity. They partition the full root multiset since every factor is nonconstant and there is no cancelling factor in its polynomial product.

An automorphism \(\sigma\) of \(\overline{\mathbb Q}\) fixing \(K\) permutes the root multiset and the equivalence classes. Suppose it sends the class of \(\rho\) to that of \(\rho'\). Since the corresponding polynomials each have constant coefficient \(1\), equality of root multisets gives
\[
                 Q_\rho(\sigma(\rho) Z)=Q_{\rho'}(\rho' Z).
\tag{4}
\]
Every root in a class is a root of unity divided by its positive scale. Mapping one root from the first class to the second therefore gives \(\sigma(\rho)/\rho'\) a root of unity. Taking coefficient absolute values in (4) now gives \(Q_\rho=Q_{\rho'}\). As the nonzero coefficients are positive, (4) also forces
\[
       (\sigma(\rho)/\rho')^g=1,\qquad
       g=\gcd\{ j>0:[Y^j]Q_\rho(Y)>0\}.
\tag{5}
\]
In particular \(g\) divides every step exponent of a constituent factor because its first positive term contributes to the coefficient at that exponent, without cancellation. Thus \(\sigma(q)=(\rho')^s>0\) for each constituent with exponent \(s\). Applying all automorphisms gives at most the number of scales as possible values, at most \(N-1\) by the factor bound. In characteristic zero these are all the roots of the irreducible polynomial of \(q\) over \(K\). This proves the structural assertion and makes no claim that the real projection's scale \(\rho\) itself has small degree. For example its degree may grow with a large common divisor of step exponents. The correct descended object is \(\rho^g\).

Equations (3)–(5) give an intrinsic norm decomposition of every representable one-variable observation: per Galois orbit of scaled templates, write \(Q_\rho(Y)=\widehat Q(Y^g)\); the normalized factor from that orbit is the product of \(\widehat Q(\theta' Z^g)\) for the distinct \(K\)-conjugates \(\theta'\) of \(\theta=\rho^g\). Pairwise distinct positive scales in this orbit yield distinct \(\theta'\), and conversely two automorphisms giving the same \(\theta'\) give the same scale because the scales are positive. This is a structural description, not a command to enumerate all roots of \(P_\ell\).

Finally the signed vector of any valid observation is constant on each conjugacy orbit at a fixed original displacement. Indeed conjugate any valid representation by \(\sigma\). Every resulting odds is still positive, its location and length are unchanged, and the product is unchanged because the masses of the normalized observation are in \(K\). Apply uniqueness in (2).

## 4. Generate a polynomial set of unknown odds orbits

For each possible source \(a\in S\setminus\{0\}\) put \(s=\ell(a)\). Separating projected exponents modulo \(s\), write \(P_\ell(Z)=\sum_{r=0}^{s-1}Z^r P_r(Z^s)\), storing only the at most \(N\) nonempty lists. In use it is enough to compute
\[
                  P_0(T)=\sum_{\substack{x\in S\\s\mid\ell(x)}}
                                      p_xT^{\ell(x)/s},
\tag{6}
\]
which is nonzero since \(p_0=1\). A genuine factor of length \(m\) at \(a\) implies \(Z^s-c\) divides \(P_\ell(Z)\) over \(\overline{\mathbb Q}\), for \(c=\zeta_m/q\). Reduction modulo \(Z^s-c\) gives \(\sum_r Z^r P_r(c)=0\) as a degree-\(<s\) polynomial, so \(P_0(c)=0\). This argument does not need to allocate \(s\) positions.

The minimum polynomial \(M(T)\) of \(c\) over \(K\) has degree at most \((N-1)\varphi(m)\le N(N-1)\) by (5). Apply Lenstra's bounded-degree sparse factorization theorem [L] to the sparsely encoded \(P_0\) with this degree bound \(N(N-1)\), listing all irreducible factors up to that bound. Its cost is polynomial in the sparse bit size and in the bound itself, not in the numerical degree of \(P_0\), and it is uniform in \(K\). The number and bit size of the listed factors are polynomial as part of that assertion. No factor \(M\) so obtained has a zero root since \(P_0(0)=1\).

For each possible \(m\in[2,N]\) satisfying the length restriction and \((m-1)a\in S\), and each listed \(M\), form the nonzero, polynomial-degree dense polynomial
\[
                 R_{M,m}(Y)=\operatorname{Res}_T(M(T),\Phi_m(YT)).
\tag{7}
\]
It has degree at most \(\deg M\,\varphi(m)\); the resultant is a product of nonzero polynomials \(\Phi_m(Yc')\) over the roots \(c'\) of \(M\). Cyclotomic polynomials here have \(m\le N\); e.g. compute them by the successive exact monic factorizations of \(T^j-1\), \(j\le N\), using the already computed lower-index divisors. All these polynomials have polynomial bit heights (they are monic and their roots have modulus one). Dense resultants of the stated degrees have polynomial bit complexity, for example by evaluating the resultant at polynomially many small integers via standard determinant computation and interpolating. Factor (7) over \(K\) using dense factorization [L,D]. True \(q\) appears because \(qc=\zeta_m\). Keep the monic irreducible factors \(m_q(Y)\) of degree at most \(N-1\) with all roots positive real under the chosen embedding; duplicates are discarded separately for each \((a,m)\).

This last test is the exact Sturm count on \((0,\infty)\) equaling the degree; irreducible polynomials in characteristic zero are separable. Polynomial sign computations use signed subresultants with exact \(K\)-arithmetic and sign of \(K\)-elements at the chosen \(\alpha\). For example a nonzero numerator in \(\alpha\) can be separated from zero by a polynomial-bit root separation bound for its product with \(f\), and the chosen isolating interval can then be refined sufficiently. Equivalently use the signed subresultant root-counting method [S]. Galois orbits can be labelled by \(m_q\) and the index of a positive root in increasing order, so no compositum is formed.

Make an arc for each retained \((a,m,m_q)\) from the node \((a,m_q)\) to \((ma,m_{q^m})\), where
\[
                  m_{q^m}(Y)=\operatorname{Res}_T(m_q(T),Y-T^m).
\tag{8}
\]
Its roots are the positive \(m\)-th powers of the conjugates of \(q\). Since positive real powers are injective and all conjugates of \(q\) are positive, this resultant has no repeats, is monic and is irreducible over \(K\) (the powers are a single Galois orbit). Each arc of the orbit graph goes to a strictly larger projected step exponent. The same pair (positive step, monic polynomial) denotes one vertex across all arcs. The graph includes all true factors and may have extra candidates; this does not yet accept the observation. If \(N>1\) and the graph is empty, reject.

## 5. Sparse bounded linear recovery on the orbit graph

At vertex \(i=(b,m_w)\), put \(s_i=\ell(b)\), \(d_i=\deg m_w\), and define
\[
  D_i(Z)=Z^{d_i s_i}m_w(Z^{-s_i})
           =\prod_{w':m_w(w')=0}(1-w'Z^{s_i}),\qquad
  F_i(Z)=-Z D_i'(Z)/D_i(Z).
\tag{9}
\]
These are in \(K[Z]\) and \(K(Z)\), respectively. The denominator has at most \(d_i+1\) terms, with all nonconstant powers multiples of \(s_i\) (the numerical degree may be huge). The functions \(F_i\) are independent because they sum the individual functions (2) over disjoint sets of distinct \((s,w')\). The disjointness uses both the injective projected positions of \(E\) and the fact that distinct monic irreducibles over \(K\) share no roots. By Galois invariance, a valid observation satisfies the rational linear system
\[
            -ZP_\ell'(Z)/P_\ell(Z)=\sum_i u_i F_i(Z),\quad
            u_i\in\mathbb Z,\quad |u_i|\le N-1.
\tag{10}
\]
Here \(u_i\) is the common signed multiplicity of **one** member of the orbit, not the sum of all its members.

The following exact modular evaluation explains the expected time; it is not necessary to expand either side of (10). Write \(\widetilde D_i=C_iD_i\in\mathbb Z[\alpha][Z]\) for a positive integer denominator-clearing scalar, with \(\widetilde D_i(0)=C_i\). Clear the row denominators by setting \(H_i=-Z\widetilde D_i'\prod_{k\ne i}\widetilde D_k\). If \(h\) is the number of vertices, the polynomial
\[
                  \Delta(Z_1,\ldots,Z_h)=\det(H_i(Z_j))_{j,i=1}^h
\tag{11}
\]
is nonzero. In fact, evaluation row vectors of the independent \(F_i\)'s at field points away from the finitely many poles span \(K^h\); otherwise some nonzero combination of the \(F_i\)'s would vanish identically. Clearing denominators preserves an invertible evaluation. Write \(b_0=\sum_i\deg D_i\) as an integer in binary. The total degree of (11) is at most \(h b_0\).

There is a polynomial-bit absolute bound on the norms of its coefficients. Let \(d_0=[K:\mathbb Q]\) and let \(R_f\) be one plus the largest coefficient magnitude of \(f\). For a coefficient of \(\widetilde D_i\) with power-basis coordinates of absolute values at most \(H\), all its conjugates are bounded by \(d_0 H R_f^{\,d_0-1}\) by the elementary root bound for \(f\). Sum such bounds within each sparse \(\widetilde D_i\) to obtain a conjugate-uniform coefficient \(\ell^1\) bound \(L_i\ge1\). A common bound for the \(\ell^1\) norm of each conjugated \(H_i\) is \(L=b_0\prod_i L_i\). Thus for every coefficient \(\gamma\) of (11),
\[
                  |\operatorname{Norm}_{K/\mathbb Q}(\gamma)|
                       \le (h!L^h)^{d_0}.
\tag{12}
\]
The number of sparse denominator terms, denominators' bit heights, and the bit lengths of all degree exponents are polynomial. Multiplying over \(h\) and taking \(h\)-th powers raises bit lengths at most polynomially; (12) is usable without listing any coefficients of (11).

Choose a prime \(p\) strictly larger than (12), the denominators of normalized input and \(C_i\)'s, \(2N\), and \(4d_0h(2b_0+\deg P_\ell+1)\). Its bit length is polynomial, and uniform sampling in a large dyadic interval above these bounds finds one in expected polynomial time by prime density and deterministic primality testing [AKS]. Work over the finite algebra \(\mathcal A=\mathbb F_p[T]/(\bar f(T))\), where the bar means reduction of integral coefficients. A nonzero coefficient of (11) has nonzero integer norm bounded by (12); its multiplication matrix on the integral power basis remains invertible modulo \(p\), so it is a unit of \(\mathcal A\). Consequently (11) is a nonzero polynomial in every residue field of this algebra, even if \(\bar f\) is not squarefree. The same holds for row denominators and \(P_\ell\) by their nonzero constant coefficients.

Choose \(h\) independent uniform points in the base \(\mathbb F_p\) and evaluate. There are at most \(d_0\) distinct residue fields, each containing the base field. The probability that (11), a row denominator, or a value of \(P_\ell\) vanishes in any of them is at most
\[
               d_0 h(2b_0+\deg P_\ell)/p < 1/4
\]
by the polynomial root bound on a Cartesian product [SZ] and a union bound. Indeed (11) has degree at most \(h b_0\), and the other row values add at most \(h b_0+h\deg P_\ell\). Thus every needed denominator and determinant is a unit on a constant fraction of trials. Test units and invert denominator values by polynomial gcd with \(\bar f\), without factoring it. Solve the matrix equation over \(\mathcal A\) by ordinary linear algebra over the base field on the \(h d_0\)-dimensional space \(\mathcal A^h\). This works even when no individual matrix entry is a unit. Binary modular exponentiation evaluates the few terms in (9) and the derivative expressions in polynomial time. Resample if the denominator/matrix tests fail.

After an invertible trial the solution must lie entrywise in the embedded *base* field and be representable by integers in \([-(N-1),N-1]\), or reject. The representative there is unique since \(p>2N\). If the input is valid this vector is exactly the invariant \(u\) by (10), reduced mod \(p\). If not, a spurious bounded vector is possible; the next step checks it exactly and is essential. The good-event probability is independent of validity, so this does not lead to an endless retry on a false input.

## 6. Lift the graph without a field compositum; verify exactly

The literal graph has a vertex \((b,w)\) for each root \(w\) of the orbit polynomial at \((b,m_w)\). Each orbit edge from \((a,m_q)\) to \((ma,m_{q^m})\) lifts to one edge per positive root, with destination \(q^m\). Equation (8) shows that the endpoints have equal degree, and the map between the sets of roots is order preserving because \(q>0\). Thus it sends the \(j\)-th positive root of the source to the \(j\)-th positive root of the destination. In each weakly connected component of the orbit graph the degree \(k\) is constant; the literal graph is exactly \(k\) independent labelled copies of that component, with the identical divergence requirement \(u_i\) at each label. No monodromy or choice of joint embedding is left unresolved. In particular averaging a possibly nonsymmetric integer solution is unnecessary; all components admit a symmetric solution whenever they admit any solution. In terms of (1), outflow is negative and inflow is positive.

Solve integral flow feasibility in each orbit component. Choose one feasible flow, if any, and use the same flow in every copy of a component. If the resulting literal factor count exceeds \(N-1\), reject. On a representable input all feasible flows have the same product by (1), and therefore cannot violate this size bound. On a false input rejection is harmless. Costs and capacities have polynomial bit size: in a DAG every feasible arc value is at most the total negative supply, because its flow can be decomposed into paths from source to sink. Use integral max flow and standard linear-cost flow optimization for feasibility and extrema.

To verify, instead of multiplying factors over unrelated fields use the orbit-block polynomial
\[
 B_{a,m,m_q}(U)
   =\prod_{q':m_q(q')=0}(1+q'U+\cdots+(q'U)^{m-1})
   =\operatorname{Res}_T\left(m_q(T),\sum_{j=0}^{m-1}(TU)^j\right)
                          \ \in K[U].
\tag{13}
\]
Its degree is at most \(\deg m_q (m-1)\le N^2\), its coefficients are positive in the indicated embedding and its constant coefficient is \(1\). Its dense coefficients have polynomial bit size via the resultant bound or a determinant of multiplication matrices of dimension \(\deg m_q\). Substitute \(U=X^a\) in (13) and multiply the chosen blocks over the **original vector support**, applying the chosen flow multiplicities. Stop and reject if an intermediate support size exceeds \(N\); positive factors with constant coefficient \(1\) make this impossible for a valid input. Otherwise compare the final sparse polynomial with \(P\) exactly in \(K\). This rejects false input regardless of the modular sample, even if the projected polynomial alone would admit more factors. Conversely a true input produces its true signed atoms by (10); any feasible literal flow with those atoms has the same formal binomial ratio (1) in the original Laurent variables, hence verification accepts. Output the original shift \(c\) and the root-labelled flow corresponding to one representative, with factor masses normalized from their geometric weights.

All exact arithmetic has polynomial bit complexity. For a polynomial number of products of polynomial-bit elements in the power basis, the common rational denominator is a product of common denominators; with the fixed integral multiplication table, the logarithm of a coefficient numerator bound increases by at most the sum of the corresponding operand bounds plus a polynomial bit cost per operation. When multiplying several blocks, bound the \(\ell^1\) sum of the numerator-coordinate norms of coefficients by the product of block bounds times the corresponding power of a multiplication-table constant. This avoids assuming small coefficients after cancellations. The determinant computations above can be performed fraction-free or by rational linear algebra with determinant height bounds. With positive factors one never allocates an array of length equal to a projected exponent.

Finally, the literal graph with given divergences is the entire fibre: every actual factor gives one of its arcs by §4 and the root-labelled signed vector is unique by §2. Conversely each feasible flow gives the same verified product in the original coordinates. To find minimum and maximum numbers of factors, minimize and maximize the linear sum of arc values in each orbit component and multiply by its degree \(k\). To test uniqueness, check whether at least one arc has a distinct integral minimum and maximum in its component. Although a symmetric flow suffices for verification, the graph preserves every nonsymmetric flow independently in its labelled copies. This distinguishes the algorithm from just finding decompositions compatible with the field's automorphism group.

## 7. Exact counting is #P-complete although recognition is efficient

No randomized computation is needed to verify a particular root-labelled flow. Run only the deterministic candidate generation in §4, sort the graph's vertex and arc labels canonically, and expand its polynomially many root-index copies. Use a fixed-width unsigned integer on each literal arc to describe its multiplicity, rejecting if the total exceeds \(N-1\). A fixed width \(\lceil\log_2 N\rceil\) suffices for \(N\ge2\); use the unique empty witness for the singleton. Each represented multiset yields one canonical witness, and every such multiset has a witness at this size.

For a guessed flow compute the signed divergence on every labelled copy. If the divergences at some orbit vertex differ across root labels, reject, since a genuine representation has the conjugacy invariance of §3. Otherwise replicate the first labelled copy's arc values to all copies in each component. This symmetric replacement has exactly the same signed vector on all literal nodes as the original guess, and hence exactly the same Laurent product by (1). Reject if the replacement exceeds \(N-1\) factors; this cannot occur if the guess represented the observation, because it gives the same positive product. Now verify that product by the base-field computation (13), without solving the modular system (10). This verification is deterministic polynomial bit time, using only polynomially many norm blocks and early saturation at \(N\) support points. The original (possibly nonsymmetric) witnesses still count individually and unambiguously; the symmetric replacement is used solely for verification.

It follows that the full unrestricted-odds counting function belongs to #P. The unweighted exact-count reduction in [Counts] transfers: all projected roots in an unweighted hard instance have modulus one. Every alternative positive progression factor's roots are roots of the same projection, so each scale, and hence each odds, is necessarily one. Thus the old hard instances have precisely the same fibres when odds are unrestricted. The unrestricted-odds counting function is #P-complete under the inherited one-call exact reduction (with an explicitly computable integer multiplier); this statement does not require a parsimonious reduction for the plain total count.

## 8. Scope

This is an algorithm for an explicit positive probability law of geometric progression factors, not arbitrary lacunary polynomial factorization. The degree bounds come from positivity and torsion classes, not from treating numerical exponents as small. The modular stage is Las Vegas with exact end validation; no unconditional deterministic polynomial-time result or bit bound on dense outputs is claimed. A previous structural signed-divisor identity alone or a common-tilt routine is not enough to generate the unknown individual odds. Polynomial feasibility and uniqueness do not imply polynomial exact counting, as shown by §7.
