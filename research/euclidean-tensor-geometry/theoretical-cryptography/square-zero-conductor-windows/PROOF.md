# Finite conductor windows for square-zero integral matrix preimages

Fix an irreducible monic \(f\in\mathbb Z[T]\) of degree \(m\ge1\), and a square-zero \(N\in M_n(\mathbb Z)\). Input matrices and all scalar integers are explicitly encoded in binary. Let \(r=\operatorname{rank}N\), \(s=n-2r\), and let \(d_1\mid\cdots\mid d_r\) be its positive Smith factors. Write \(q=d_r/d_1\) if \(r>0\), and \(q=1\) otherwise.

**Theorem.** Given the prime support of \(q\), there is a deterministic \(2^{O_f(n^2)}L^{O(1)}\)-time algorithm for deciding whether \(f(B)=N\) has an integer solution, where \(L\) is the total binary input size and \(f\) is fixed. This removes any maximal-order assumption at primes dividing \(q\), including at ramified places. The prime support is part of the input; nothing here computes it for a general \(q\). In particular if \(q\) is promised supported on the fixed primes dividing \(\operatorname{disc}(f)\), no prime advice is needed, as that condition can be checked by division by those fixed primes.

**Local structure theorem.** For fixed \(f,p,n,r\) with \(0\le2r\le n\), the sorted lists of nonzero Smith exponents at \(p\) that admit an integral local \(f\)-preimage of the rational type forced by the global polynomial \(f\) form an effectively semilinear set. Equivalently, they are definable by an effectively computable formula of Presburger arithmetic. Local preimages of other \(p\)-adic rational types do not count for this statement. The proof also gives the FPT algorithm above directly, without using general Presburger decision algorithms.

The standard ingredients are order lattices between a conductor and an overorder, the PID similarity form for square-zero maps, and the local-global dictionary for lattices. The useful new step is that the observable Smith exponents force all the overorder weights into a bounded window, and that a fixed normalized minor precision suffices for full profile classification. This concerns abstract integral matrix equations, not integer factorization.

## 1. Rational type and the finite exceptional places

The square-zero Smith form of \(N\) uses three blocks of ranks \(r,s,r\), with the sole nonzero block \(D=\operatorname{diag}(d_1,\ldots,d_r)\) from the last to the first block. It follows by taking Smith bases for the injection from the quotient by \(\ker N\) into the saturation of \(\operatorname{im}N\), extending across the free complement, and lifting the quotient basis. This form both exists and is determined up to similarity by the Smith factors.

If \(f(B)=N\), then \(f(B)^2=0\); over \(\mathbb Q\) the rational canonical blocks of \(B\) are either \(f\) or \(f^2\). A block for \(f^2\) contributes \(m\) to the rank of \(N\) and \(2m\) to the dimension, and a block for \(f\) contributes zero to the rank and \(m\) to the remaining dimension. Thus first test \(m\mid r\) and \(m\mid s\). If that holds, put \(\ell=r/m\), \(t=s/m\). The rational type consists of \(\ell\) copies of \(\mathbb Q[T]/f^2\) and \(t\) copies of \(\mathbb Q[T]/f\); it is unique. In the target coordinates it has a rational representative \(B_0\) satisfying \(f(B_0)=N\): multiplication by \(f\) in the displayed model is a square-zero map of rank \(r\) over \(\mathbb Q\) and hence similar to \(N\). The case \(r=0\) is settled just by \(m\mid n\), using independent companion matrices over the integers, so assume \(r>0\) below.

It suffices to test integral local preimages at all \(p\) *with that rational type after extension to \(\mathbb Q_p\)*. For precision, suppose \(B_p\) is such a preimage in the original coordinates of \(N\), and \(B_0G_p=G_p B_p\) over \(\mathbb Q_p\); polynomial evaluation implies that \(G_p\) commutes with \(N\). The lattices \(G_p\mathbb Z_p^n\) are \(B_0\)-stable, and for almost all primes the standard lattice already has this property. Glue the finitely many exceptions, using a common denominator \(a\) with \(a\mathbb Z_p^n\subseteq G_p\mathbb Z_p^n\subseteq a^{-1}\mathbb Z_p^n\); the images of \(aG_p\mathbb Z_p^n\) modulo \(a^2\) glue by elementary CRT. In the resulting free integer lattice the action of \(N\) has the same local Smith valuations and hence the same global square-zero similarity normal form as the original \(N\). Changing its integer basis obtains the desired integral matrix for \(B_0\). The converse follows by restriction. For deciding the local question one need not construct \(G_p\); the local square-zero normal form means that the Smith valuations of the observable \(N\) suffice to check that the local preimage can be put in the original coordinates.

If \(p\nmid q\), the ratios \(d_i/d_1\) are units. There is a local typed solution even if \(p\) divides the discriminant: take the integral companion module at that place with \(D=d_1I\). One model uses basis powers \(T^j\) on the lower portion of \(\mathbb Z_p[T]/f^2\) scaled by \(d_1\), and \(f(T)T^j\) on the upper portion, \(0\le j<m\). Multiplication by \(T\) stays integral, because monic polynomial reduction on the scaled lower powers spills to the upper portion with a factor \(d_1\), and multiplication by \(f\) is exactly \(d_1 I\) across the two portions. The remaining middle directions use the companion for \(f\). Diagonal unit changes of basis turn this \(D\) into the given local \(D\). Thus only places in the supplied support of \(q\) need computational tests.

At \(p\nmid\operatorname{disc}(f)\), the completed order of \(\mathbb Z[T]/f\) is finite étale, with factors of residue degrees \(f_\alpha\). The local typed criterion assigns \(\ell\) copies of a block of size \(f_\alpha\), for each factor \(\alpha\), to the buckets of the nonzero Smith exponents of \(N\), so that each bucket demand is filled exactly. Indeed in each unramified factor the action of \(f\) is square-zero and has \(\ell\) Smith weights, each giving \(f_\alpha\) identical \(p\)-exponents. Conversely one takes such a square-zero action in each factor and lets \(T=\theta+f'(\theta)^{-1}f(T)\), with \(\theta\) the field generator. The derivative is a unit here, so this is an integral local construction. The degrees and their counts follow from \(\deg\gcd(\bar f,T^{p^j}-T)\) for \(1\le j\le m\) by the usual divisor recursion, without a full finite-field factorization. A fixed-size vector of cumulative item counts gives the polynomial-bit dynamic program for packing when \(f\) is fixed. The remaining work is at the finitely many primes of the fixed discriminant, where the polynomial order need not be maximal and the derivative need not be a unit.

## 2. A nonreduced comparison order

Fix one such \(p\). In this section and the next write \(R=\mathbb Z_p\). Let \(\mathbb Q_p[T]/f=\prod_\alpha K_\alpha\) and \(O=\prod_\alpha O_\alpha\), the product of the valuation rings, with \(O_\alpha\) ramification degree \(e_\alpha\), residue degree \(f_\alpha\), and a uniformizer \(\varpi_\alpha\). Let \(\theta=T\bmod f\), regarded in \(\prod_\alpha K_\alpha\). Choose a fixed integer \(c_0\ge0\) such that \(\lambda=p^{c_0}/f'(\theta)\) lies in \(O\); separability guarantees that the denominator is invertible in the product of fields.

Consider the local order \(A=R[T]/f^2\) and the auxiliary algebra \(A'=O[\eta]/(\eta^2)\). The map
\[
 T\longmapsto \theta+\lambda\eta                                                       \tag{1}
\]
embeds \(A\) into \(A'\), and \(f(T)\) maps to \(p^{c_0}\eta\), by Taylor expansion through degree one. After extending scalars to \(\mathbb Q_p\), the map is an isomorphism: if \(g(T)\) maps to zero, then \(g(\theta)=0\) and hence \(g=f h\); its remaining value is \(p^{c_0}\eta h(\theta)\), which is zero only if \(f\mid h\). Both modules have rank \(2m\) over \(R\), so there is some fixed \(c\ge0\) with
\[
           p^c A'\ \subseteq\ A\ \subseteq\ A'.                                      \tag{2}
\]
For example, the \(p\)-adic valuation of the determinant of this full-rank embedding is a sufficient \(c\): multiply the inverse inclusion matrix by that \(p\)-power and use the adjugate identity. The coefficients of both inclusion bases, \(c_0\), and this conductor bound belong to the fixed \((f,p)\) preparation. They are not restrictions on the target Smith valuations or on a supplied modulus. The ring \(A'\) is just this specified comparison order; we do not call it a maximal order of the nonreduced algebra or assume uniqueness of any overorder.

View the prescribed rational type as a module over \((\prod K_\alpha)[\eta]/\eta^2\); at each factor its dimension is \(2\ell+t\), with \(\ell\) two-dimensional chains for \(\eta\) and \(t\) zero directions. Every genuine local solution corresponds to an \(A\)-stable full lattice \(L_0\) in this module. Enlarge it to \(L'=A'L_0\). Directly from (2),
\[
               p^c L'\ \subseteq\ L_0\ \subseteq\ L'.                               \tag{3}
\]
Conversely an \(A'\)-stable full lattice of this rational type together with any \(A\)-stable intermediate lattice in (3) gives a local preimage of the same type. It is unnecessary to require that the intermediate lattice generates \(L'\) as an \(A'\)-lattice in this direction.

Under the idempotents of \(O\), \(L'\) is the direct sum of finite free \(O_\alpha\)-modules, each carrying a square-zero map \(\eta\) of rank \(\ell\). The square-zero Smith similarity form over the DVR \(O_\alpha\) says that, up to an isomorphism as an \(A'\)-module, we can choose normalized weights \(\varpi_\alpha^{a_{\alpha,i}}\), \(1\le i\le\ell\), with \(a_{\alpha,i}\ge0\), and use \(t\) free zero directions. The unit parts of the weights are absorbed by an integral change of basis. No saturation shape over the nonmaximal order \(A\) is assumed or needed.

As a base \(R\)-linear map on \(L'\), \(N=f(T)=p^{c_0}\eta\) has, for each such weight \(a=e_\alpha h+b\), \(0\le b<e_\alpha\), the list of exponents
\[
 \underbrace{h+c_0,\ldots,h+c_0}_{f_\alpha(e_\alpha-b)},\qquad
 \underbrace{h+c_0+1,\ldots,h+c_0+1}_{f_\alpha b}.                              \tag{4}
\]
For example, this follows by looking at the successive \(p\)-layers in the quotient \(O_\alpha/(\varpi^{a+e_\alpha c_0})\). At the \(j\)-th layer its residue dimension is \(f_\alpha\max(0,\min(e_\alpha,a+e_\alpha c_0-(j-1)e_\alpha))\). As each contributing \(e_\alpha-b>0\), the lower exponent \(h+c_0\) always occurs.

## 3. An exact bounded-window algorithm

We need a coordinatewise Smith perturbation bound. Let \(V\) be a square matrix over \(R\) and let \(T\) be an integral full-rank matrix with \(p^c T^{-1}\) integral. Right multiplication by \(T\) replaces \(\operatorname{im}V\) by a sublattice between \(p^c\operatorname{im}V\) and \(\operatorname{im}V\) in the same saturated image. Under inclusion, the sorted nonzero Smith valuations of the smaller lattice relative to that saturation are at least those of the larger one, coordinate by coordinate: the cokernels have a surjection in the reverse direction, and multiplication by \(p^{j-1}\) followed by taking the next \(p\)-layer gives a surjection of residue spaces. Thus multiplication on the right shifts every nonzero Smith exponent by an amount between zero and \(c\). Left multiplication by such a \(T\) has the same bound after transposing. Left multiplication by \(T^{-1}\) has shift between \(-c\) and zero, by factoring \(p^{-c}(p^cT^{-1})\). The same statements hold for rational matrices, by scaling by an initial power of \(p\) to make them integral. Combining left and right yields
\[
            |v_i(T^{-1} V T)-v_i(V)|\ \le c \qquad(1\le i\le\operatorname{rank} V),    \tag{5}
\]
where \(v_i\) are the ordered nonzero invariant-factor valuations; zero invariant factors are omitted. This uses the positive bound on one factor and the negative bound on the other, not a sum of two unsigned error bounds.

For the inclusion \(L_0\subseteq L'\) of (3), the basis inclusion is exactly such a \(T\). Let \(u_1\le\cdots\le u_r\) be the requested valuations \(v_p(d_i)\). By (4) and (5), in any valid solution each \(h+c_0\) in a weight satisfies \(|h+c_0-u_i|\le c\) for some \(i\), because it occurs somewhere in the sorted list of \(L'\). Thus for each factor \(\alpha\) the only candidate exponents \(a\ge0\) needed have the form
\[
           a=e_\alpha(u_i+\delta-c_0)+b,\qquad
           1\le i\le r,\quad -c\le\delta\le c,\quad 0\le b<e_\alpha.               \tag{6}
\]
This is a window around the input profile entries, not enumeration of all values below a large bound.

For every choice of sorted weights from (6), build the corresponding normalized \(A'\)-module \(L'\) and its action matrices. The intermediate lattices in (3) correspond precisely to \(R/p^cR\)-submodules of \(L'/p^cL'\). Enumerate by \(n\) candidate generators, allowing duplicates and zeros. Every submodule appears, since its preimage is a full-rank free \(R\)-lattice and the reduction of a basis spans the submodule. Test stability under (1) modulo \(p^c\), which is equivalent to \(A\)-stability for a preimage lattice; \(T\) generates \(A\) over \(R\). For each surviving submodule, construct an inclusion basis matrix \(T_0\) by lifting its generators to ordinary \(n\)-tuples of integers in \([0,p^c)\), adding \(p^c I\), and using integer Hermite normal form. Then \(p^c T_0^{-1}\) is integral. Compute the Smith exponents of \(T_0^{-1}N_{L'}T_0\) modulo \(p^H\), \(H=\max_i u_i+1\). It is enough to know \(N_{L'}\) modulo \(p^{H+c}\) before this conjugation. The true rational rank is already \(r\) by construction. A Smith computation modulo \(p^H\) gives the true exponents below \(H\), and only the symbol “at least \(H\)” for the rest. Matching all \(r\) requested values (which are strictly less than \(H\)) is therefore an exact test. One can compute this by modular pivoting using the least valuation of the current nonzero entries and only invertible residues after removal of each pivot's \(p\)-power. Integer normal form with a high-precision integer lift also suffices since reduction modulo \(p^H\) preserves the truncated invariants.

The local arithmetic for this procedure does not require a variable-degree local field algorithm. For fixed \(f,p\), precompute once the integral ring of \(\mathbb Q[T]/f\), the primes over \(p\), a basis or presentations for the fixed complete fields, uniformizers realized by algebraic elements, and \(c_0,c\). All arithmetic at a precision \(p^J\) is in fixed finite-rank rings; for instance a factor ring \(O_\alpha/p^J O_\alpha\) is the quotient of the fixed number field's integral ring by the corresponding prime ideal to exponent \(e_\alpha J\). These ideals and reductions can be handled by integer multiplication and Hermite forms in fixed degree. Coefficients known to be integral at \(p\), including \(\lambda\), can be reduced there. Evaluating the powers of a uniformizer uses modular powering, and all the precisions used above have polynomial bit length in \(L\). The needed \(u_i\)'s and the prime-support promise are obtained by exact division; if the prime list is part of the input, its correctness can be checked by primality and complete removal from \(q\). No approximation over the reals enters.

For fixed \(f,p\), each list in (6) has at most \(C_f n\) values. There are at most \(2^{O_f(n)}\) choices of the nondecreasing lists of at most \(n\) weights in the fixed number of factors. There are at most \((p^c)^{n^2}=2^{O_f(n^2)}\) candidate generator tuples for each. These bounds and the polynomial arithmetic per trial prove the complexity claim. The reductions at unramified primes of arbitrary size are only the polynomial operations of §1. The procedure decides existence; it does not assert that producing a global explicit matrix in the same time has been implemented.

## 4. Effective semilinearity of the local profile

Here keep \(f,p,n,r\) fixed. The comparison-order construction of §2 applies to every such \(p\), including unramified \(p\) (where one can take \(c_0=c=0\)). We show that the finite quotient and perturbation argument yields a description of all admissible \(u\) without precision growing with the absolute profile levels. If the required ranks are not multiples of \(m\), the specified type set is empty; if \(r=0\) and \(m\mid n\), the empty list is the only list. Thus assume \(r>0\) and the ranks meet the condition.

For a variable normalized weight choose a remainder \(b\) with \(0\le b<e_\alpha\) and let \(h\in\mathbb Z_{\ge0}\) be its quotient. With \(\mu_\alpha=\varpi_\alpha^{e_\alpha}/p\in O_\alpha^\times\),
\[
 M_{\varpi_\alpha^{a}}=p^h\,M_{\mu_\alpha^h\varpi_\alpha^b},                    \tag{7}
\]
where \(M\) is a matrix of multiplication in a fixed \(R\)-basis of \(O_\alpha\). There are an effectively finite number of remainders \(b\) and intermediate submodules, so treat them separately and fix a basis inclusion \(T_0\) from §3. Stability under (1) modulo \(p^c\) depends on \(h\) only through its capped value (each exact value \(h<c\) or \(h\ge c\)) and finitely many unit residues from (7); these conditions are finite Presburger cases. For example a term \(p^h M_{\lambda\mu_\alpha^h\varpi_\alpha^b}\) is zero modulo \(p^c\) when \(h\ge c\), since \(\lambda\) is integral.

Let \(A_h=N_{L'}\) and
\[
                   W_h=(p^cT_0^{-1})A_hT_0=p^cN_{L_0}.
\]
For each \(k=1,\ldots,r\), let \(L_k(h)\) be the sum of the \(k\) smallest entries in the list obtained by taking \(h+c_0\) with multiplicity \(e_\alpha f_\alpha\) for every weight in (7). Also set \(L_0=0\). This list ignores the possible additional one in (4). It follows that the sum of the first \(k\) actual Smith exponents of \(A_h\) is between \(L_k(h)\) and \(L_k(h)+k\). The \(k\)-th determinantal divisor of \(W_h\) has valuation in
\[
                     [\,L_k(h),\ L_k(h)+2kc+k\,]                              \tag{8}
\]
by (5) and the scalar factor \(p^c\). In particular its exact offset above \(L_k(h)\) is determined by reduction at the fixed precision \(p^{2rc+r+1}\), after dividing each \(k\)-minor by \(p^{L_k(h)}\).

To see that those normalized residues are effectively finite Presburger data, expand each such minor using Cauchy--Binet twice, across the three factors defining \(W_h\). In \(A_h\) the only nonzero portion is a block diagonal list of multiplication matrices from (7) between the disjoint input and output coordinates belonging to the individual weights. Each potentially nonzero term of a minor of \(A_h\) therefore uses some \(k_i\) input and output coordinates in weight block \(i\), with \(0\le k_i\le e_\alpha f_\alpha\) for that block and \(\sum k_i=k\). In particular it is divisible by
\(p^{\sum_i k_i(h_i+c_0)}\), and all remaining coefficients in the expansion are integral. That exponent is always at least \(L_k(h)\) by definition. Hence after normalization, a term is zero modulo the fixed precision if the linear difference
\[
                  \sum_i k_i(h_i+c_0)-L_k(h)
\]
is at least \(2rc+r+1\). Otherwise check its exact (bounded nonnegative) value and use the coefficients of the multiplication matrices reduced modulo that fixed modulus. For a completely explicit period, put \(J=2rc+r+1\). The quotient \(O_\alpha/p^J O_\alpha\) has \(p^{f_\alpha e_\alpha J}\) elements, and its nonunits are exactly the maximal ideal image. Its unit group thus has size \((p^{f_\alpha}-1)p^{f_\alpha(e_\alpha J-1)}\). This integer is a computable multiple of the order of \(\mu_\alpha\), so the coefficients depend only on each \(h_i\) modulo that period. As \(J\ge c\), the same period also suffices for the stability calculation. This residue period is needed for the semilinear construction; the faster direct algorithm uses modular powering without enumerating it. Sorting the list defining \(L_k(h)\), specifying these residues, and distinguishing bounded differences from the larger cases requires only finitely many linear inequalities, equalities and congruences. On each cell one can compute all the normalised minors modulo the fixed precision. At least one has valuation strictly below the precision by (8), so the normalized determinantal-divisor valuation is a determined integer on the cell. The basis matrices \(p^c T_0^{-1},T_0\) are fixed for that finite quotient choice, so they introduce no additional precision dependence or divisors into this normalized computation.

Consequently the sums of the first \(k\) desired exponent values, equal to the \(k\)-th determinantal-divisor valuation of \(W_h\) minus \(kc\), are specified by a finite disjunction of linear formulas in \(u,h\). Intersect with nonnegative sorted weights and sorted \(u\), impose stability, take the finite union over remainders and submodules, and project away \(h\). The resulting effective Presburger set (hence semilinear by the standard Presburger characterization) is exactly the local typed profile set by §§2--3. No assertion of a small semilinear formula or a tractability result with \(n\) unparameterized is made.

## 5. A nonmaximal cubic example

Take \(f=T^3-4\) and \(p=2\). With \(\varpi=\sqrt[3]{2}\) and \(\theta=\varpi^2\), the local normalization is \(O=\mathbb Z_2[\varpi]\), a DVR of ramification degree three. The order \(\mathbb Z_2[\theta]\) is nonmaximal: its integral coefficient basis \(1,\theta,\theta^2=(2\varpi)\) does not contain \(\varpi\). In (1) one can take \(c_0=2\) and \(\lambda=\theta/3\); then \(T^i\) maps to \(\theta^i+(i/3)\theta^i\eta\) for \(i=0,\ldots,5\). Subtracting \(4T^i\) from \(T^{i+3}\) gives \(4\theta^i\eta\) for \(i=0,1,2\). These identities show \(8A'\subset A\), so \(c=3\) is valid. The bound is fixed arithmetic for this polynomial and this comparison order, not a modulus chosen from the target.

For \(r=3,s=0,D=\operatorname{diag}(1,2,4)\), the exponent list \((0,1,2)\) does not fit a single block of the maximal-order list shape with adjacent levels, yet it lifts over \(\mathbb Z\). Explicitly let
\[
 X=\begin{pmatrix}0&0&1\\2&0&0\\0&2&0\end{pmatrix},\qquad
 Z=D^{-1}XD=\begin{pmatrix}0&0&4\\1&0&0\\0&1&0\end{pmatrix},\qquad
 C=\begin{pmatrix}0&0&1\\0&0&0\\0&0&0\end{pmatrix}.
\]
Both \(X^3\) and \(Z^3\) are \(4I\), and \(X^2C+XCZ+CZ^2=D\), so the block matrix with diagonal blocks \(X,Z\) and upper block \(C\) solves \(f(B)=N\). In the overorder model with \(\eta\) having weight \(1\), the unperturbed \(p^{c_0}\eta\) has exponents \((2,2,2)\). One can realize the displayed preimage as an intermediate lattice: in the rational two-copy model with \(\varepsilon=f(T)\) carrying the lower field coordinate identically to the upper one, take
\[
 L'=4^{-1}O\oplus O,\qquad
 L_0=\left\langle (1,0),(\varpi^{-1},0),(\varpi^{-2},0),
        \ \left(j\theta^j/12,\theta^j\right)\ (j=0,1,2)\right\rangle_{\mathbb Z_2}.
\]
Here \(\eta=\varepsilon/4\) maps the lower \(O\) identically into the scaled upper \(O\) in the \(L'\) coordinates. In the displayed \(L_0\) basis, \(T=\theta+f'(\theta)^{-1}\varepsilon\) is exactly the integral preimage above: the three lower vectors are successive \(T\)-powers of \((0,1)\), and the wrap uses \(T^3=4+\varepsilon\). In \(L'\) coordinates the upper vectors are \(4,2\varpi^2,2\varpi\); the lower vectors have upper coordinates \((j/3)\theta^j\) and lower coordinates \(\theta^j\). These show \(L_0\subset L'\); also \(A'L_0=L'\) since \((0,1)\) and \(\eta(0,1)\) generate \(L'\) over \(O\). Hence (3) applies to this explicit deformation. The example checks the distinction between the actual polynomial order and its reduced normalization.
