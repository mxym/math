# All-width averaging of supplied dyadic Ring-LWE laws at mixed moduli

A given dyadic forward law can have both ramified and unramified residue constraints. Its scalar Gaussian weights live on the **full** coefficient grid; one cannot multiply separately averaged primary-component densities. Nevertheless, for a broad class of moduli there is an exact small-state calculation of the public-design mean. The odd primary constraints organize into fixed-length coefficient cells. The first levels of the binary repeated-root recursion stay inside these same cells, so that only a one-bit table per cell crosses from the local fixed-dimensional theta sums to the remaining recursion.

## 1. The result

Let \(n\) be a power of two, \(q\ge 2\), and \(R_q=(\mathbb Z/q)[X]/(X^n+1)\). The public \(\ell\times k\) array \(A\) is drawn with independent uniform entries in \(R_q\). The entire input prior of \(S\in R_q^k\) is supplied: its scalar coefficients are independent, each either uniform modulo \(q\), or the reduction modulo \(q\) of an integer Gaussian of mass proportional to \(e^{-\pi j^2/\sigma_i^2}\) for a given positive rational \(\sigma_i^2\). The whole conditional forward measure at a fixed design is \(AS/q+E\bmod1\) in the coefficient chart. Its scalar noises are independent, with wrapped Gaussian densities \(f_{t_i}(y)=\sum_{h\in\mathbb Z}e^{-t_i h^2}e^{2\pi i h y}\) of supplied positive rational heats. The heats need not be equal. Fix any supplied set of retained coefficient observations, with density \(F_A\) on those coordinates, and a supplied rational point \(y\) of its torus.

**Theorem.** Fix a finite set of primes \(\mathscr P\). If every prime factor of \(q\) belongs to \(\mathscr P\), then \(\log\mathbb E_A F_A(y)\) is deterministically computable to absolute error \(2^{-P}\) in time polynomial in \(n,k,\ell,P,\log q\) and the binary lengths of the scalar data. The polynomial can depend on \(\mathscr P\). Exponents of the permitted primes are arbitrary. No bound is required on any heat, its reciprocal, the Gaussian coefficient widths or their ratios. Neither \(q^\text{constant}\) enumeration nor prior-grid truncation is used.

There is also a version for **growing primes**, when the input prior is precisely uniform. Supply the prime factorization of \(q\) and fix an upper bound on the number of its distinct odd primes. Suppose there is a bounded dyadic \(d\mid n\) such that
\[
             \operatorname{ord}_{2n}(p)
                   =(n/d)\operatorname{ord}_{2d}(p)
               \quad\text{for every odd }p\mid q .                 \tag{1}
\]
The same deterministic bit bound holds if the distinct irreducible factorizations of \(Y^d+1\bmod p\) are supplied. These base factorizations are directly checkable in bit-polynomial time. With only \(q\)'s prime factorization supplied, they can instead be computed in expected polynomial time by [Cantor–Zassenhaus finite-field factorization](https://doi.org/10.1090/S0025-5718-1981-0606517-5). This version with (1) is not an assertion for an arbitrary growing prime; for instance a completely split growing prime generally forces \(d=n\).

When \(q\) is supported on fixed \(\mathscr P\), both restrictions in the second version automatically hold with a bounded \(d\), and the base factorizations can be precomputed or found by constant-size enumeration. In particular mixed moduli such as \(2^a3^b5^c\) are included for all exponents, not just the pure \(2^a\) case. The algorithms evaluate the declared **mean density**, not \(\mathbb E_A\log F_A(y)\) or the conditional density for a supplied fixed \(A\).

## 2. Odd primary components are constant-dimensional cells

Write \(q=2^a\prod_{p\ {\rm odd}}p^{e_p}\), allowing \(a=0\). For the fixed-prime theorem, choose a power of two \(d_*\) at least \(2^{v_2(p^2-1)-1}\) for each permitted odd \(p\), and put \(d=\min(d_*,n)\). When there are no odd primes one can take \(d=1\). For \(n>d\), (1) follows from the doubling of the order modulo \(2^j\) once \(j\ge v_2(p^2-1)\). To see the doubling, for positive \(u\ge1\), \(v_2(p^{2^u}-1)=v_2(p^2-1)+u-1\) by factoring one extra square and using \(p^{2^u}\equiv1\pmod8\). At the initial \(j=v_2(p^2-1)\) the order is two, since \(v_2(p-1)<v_2(p^2-1)\). Any order modulo a power of two is a power of two, so the formula gives each subsequent order. For \(n=d\), (1) is trivial.

Set \(m=n/d\). Each irreducible factor \(\bar F(Y)\) of \(Y^d+1\bmod p\) becomes an irreducible factor \(\bar F(X^m)\) of \(X^n+1\bmod p\). Indeed all roots of \(X^n+1\) have order \(2n\), so every irreducible factor has degree \(\operatorname{ord}_{2n}(p)\); the substituted factor has exactly that degree by (1). The base factors are pairwise coprime. Their monic Hensel lifts \(F(Y)\) give an exact product \(Y^d+1\bmod p^{e_p}\). Substituting \(Y=X^m\) into that product gives the unique corresponding lift factorization of \(X^n+1\), since the factors remain pairwise coprime modulo \(p\).

For each resulting prime slot \(\nu=(p,F)\), the local ring \((\mathbb Z/p^{e_p})[X]/F(X^m)\) has exactly the ideals \(p^b\) for \(0\le b\le e_p\). An element with maximal coefficientwise divisibility \(p^b\) is \(p^b\) times a unit when nonzero, since reducing the divided element modulo \(p\) gives a nonzero element of the residue field. This shows the ideal assertion directly. Its base slot is \(B_\nu=(\mathbb Z/p^{e_p})[Y]/F(Y)\). Every ring element is uniquely
\[
                           x=\sum_{j=0}^{m-1}X^j x_j(X^m),
                  \qquad \deg x_j<d.                            \tag{2}
\]
In each slot this is a free \(B_\nu\)-module expression: the monic relation \(X^m-Y\) gives the basis \(1,X,\ldots,X^{m-1}\). Therefore a depth condition \(x\in p^b\) in that slot is exactly the same condition \(x_j\in p^b B_\nu\) in **every** cell \(j\). This proves the cell property for every ideal and every exponent, not merely modulo \(p\). Under (2), cell \(j\) holds the original coordinates \(j,j+m,\ldots,j+(d-1)m\). All odd slots use the same cells even for different \(p\).

For \(a>0\), the 2-primary ring is the chain ring with uniformizer \(T=X-1\), \(T^n=2u\) with \(u\) a unit. Indeed
\[
             (1+T)^n+1=2+
                       \sum_{i=1}^{n-1}\binom ni T^i+T^n
\]
is Eisenstein at 2; in the finite quotient \(T\) is nilpotent (already \(T^n=0\bmod2\)), so the constant odd term in \(u\) is a unit. Reduction modulo \(T\) gives \(\mathbb F_2\). The filtration by \((T^b)\) has \(an\) one-dimensional binary steps: it terminates at \(T^{an}=0\), and each step has size at most two, so its total size \(2^{an}\) forces every step to have size exactly two. Choosing an element of least \(T\)-depth in an ideal then proves it is a power of \(T\). At depth \(b=un+r<an\), \(0\le r<n\), the coefficient condition is
\[
        x_j\equiv2^u\eta_j\pmod{2^{u+1}},\qquad
        \eta\in C_{n,r}=(X+1)^r\mathbb F_2[X]/(X^n+1).
                                                                    \tag{3}
\]
Here the index \(j\) in (3) ranges over all \(n\) original scalar coordinates, not the cells. This follows from \((T^b)=2^u(T^r)\) and \((T^r)\supseteq (2)\); the top ideal is the zero grid modulo \(2^a\). For **exact** depth \(b<an\), use the same coordinate congruences but replace \(C_{n,r}\) by
\[
                              (X+1)^r+C_{n,r+1}.                  \tag{4}
\]
The case \(r=n-1\) uses the length-\(n\) zero code \(C_{n,n}\). Equation (4) subtracts no close probabilities.

## 3. The joint contraction of the even and odd constraints

Consider first a membership requirement in any supplied ideal of \(R_q\), and a product of supplied scalar weights \(w_i(x_i)\) on the **full** modulus. We use either wrapped densities at given points, probability mass functions from the given source prior, or weights identically one. For each proposed binary word \(\eta\) in (3), the odd slot constraints and the even scalar congruences together restrict each cell to a known affine subgroup \(v+H\) of \((\mathbb Z/q)^d\). This is CRT of the *linear support constraints only*. Within a cell, the sum of the actual \(q\)-grid weights over that affine subgroup is computed without splitting the weights into primary parts. Normal-form arithmetic gives generators, an affine offset and its cardinality directly from the linear congruences; there is no grid enumeration. The choice of \(\eta\) fixes only the indicated even bits, and full higher residues remain included.

Here is the local numerical primitive. For a uniform translate of \(H\) followed by independent wrapped Gaussian noises, the average of the product of scalar heat weights is the value of a periodized **fixed-dimensional** Gaussian on the lattice \(q^{-1}(q\mathbb Z^d+\widetilde H)\) at a specified translate. The [fixed-dimensional theta evaluation theorem](https://github.com/mxym/math/blob/9b03f756ca56be1108aa497c584fb574191af18b/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-declared-projection-theta-evaluation.md), formula (2) and §§2–3, computes its logarithm in bit-polynomial time, uniformly in the widths. Multiplying by the exact \(|H|\) gives the unnormalized sum. For constant weights, simply project \(H\) onto the nonconstant coordinates before computing its normalized average; uniform measure pushes to uniform measure. A prescribed integer Gaussian coefficient law also fits the primitive:
\[
 \Pr[J\bmod q=b]
    =\frac{f_{\pi\sigma^2/q^2}(b/q)}{q f_{\pi\sigma^2}(0)}
        \quad\text{for }\Pr[J=j]\propto e^{-\pi j^2/\sigma^2}.       \tag{5}
\]
Formula (5) is scalar Poisson summation. A prescribed uniform prior coordinate contributes \(1/q\) instead. All changes to normalization are explicit.

The local evaluator is stated for rational heats; the multiples of \(\pi\) in (5) pose no precision restriction. Uniformly over scalar \(z\), for \(t>0\) one has \(|\partial_t\log f_t(z)|\le C(1+t^{-2})\). For \(t\le1\), use the positive real-space representation with \(z\) reduced to \(v\in[-1/2,1/2]\). After dividing by a nearest Gaussian term, tails have weights at most \(e^{-\pi^2(k^2-|k|)}\); the normalized second moment of \(v+k\) is bounded by a universal constant. Differentiating gives the bound, including the \(1/(2t)\) normalizing derivative. For \(t\ge1\), \(f_t\) is bounded below by \(\min f_1>0\) by its convolution semigroup, and the differentiated Fourier series is uniformly bounded. Rational interval approximations to \(\pi\) can thus give any required error in the logarithm of a product or its positive sum with polynomially many guard bits, including when \(t\) itself is extremely small.

Write the resulting local tables as \(W_j:\mathbb F_2^d\to\mathbb R_{>0}\), with entries the unnormalized positive cell sums. The full weighted count is
\[
                       \sum_{\eta\in C_{n,r}}
                          \prod_{j=0}^{m-1}
                          W_j(\eta_j,\eta_{j+m},\ldots,
                                         \eta_{j+(d-1)m}).         \tag{6}
\]
For (4), precompose each local table with addition of the fixed indicated shift. When \(a=0\) or the 2-primary ideal is zero, there are no variable bits and just multiply the local sums.

To evaluate (6), write a bit word at length \(N=2h\) as \(u+X^h v=(u+v)+(X+1)^h v\). If \(r\ge h\), then \(u=v\), \(v\in C_{h,r-h}\). If \(r<h\), then \(c=u+v\) lies in \(C_{h,r}\) and each \(u\in\mathbb F_2^h\) is unrestricted. As long as the current cell size \(d'\ge2\), the two half words for each cell occupy its lower and upper \(d'/2\) positions. Therefore a current cell table reduces locally to
\[
 \begin{cases}
                    W_j(c,c), & r\ge h,\\[2mm]
             \displaystyle\sum_{u\in\mathbb F_2^{d'/2}}
                            W_j(u,u+c), & r<h .
 \end{cases}                                                     \tag{7}
\]
Here \(u,c\) are the shorter bit vectors in that cell, and \(W_j\) takes the two cell halves as its input. This is an **unnormalized** recursion. It need not and does not create independent bit weights within a cell. After \(\log_2d\) layers, the cell size is one and there are \(m\) scalar two-entry tables remaining. The same recurrence now pairs separate tables from the two length halves, multiplying two entries before the sum. Include \(C_{N,N}=\{0\}\) and the length-one terminal directly. The entire contraction is polynomial at fixed \(d\), even if the order of each primary group is huge. In a uniform ideal average, divide the final weighted count by the exact ideal size. An arbitrary retained subset uses \(w_i=1\) on omitted coordinates.

## 4. Positive exact depths and the design mean

For each source component \(S_i\), we need membership or exact-depth constraints simultaneously in finitely many slots, with depths allowed to differ by slot. A membership condition in an odd slot has already been handled. For a prescribed exact odd depth \(b<e_p\) choose the **first cell** \(j\) whose component in \(B_\nu\) has depth exactly \(b\). Earlier cells have depth at least \(b+1\) and later cells have depth at least \(b\). In the selected cell prescribe the nonzero class of the component divided by \(p^b\) modulo \(p\), i.e. one of \(p^{\deg \bar F}-1\) nonzero residues in \(\mathbb F_p[Y]/\bar F\). For every choice this is an affine subgroup condition, expressed as \(x_j\bmod F=p^b v\bmod p^{b+1}\) in the base slot for the specified \(v\). All the choices are disjoint. Since the number of odd slots and these residue alphabets are fixed in the fixed-prime theorem, enumerating these first cells and their nonzero residues over all exact odd slots gives polynomially many positive terms of (6). Exact top depth \(e_p\) simply means zero in that slot. The 2-primary exact constraints use (4). This avoids exponentially small differences of nearly equal weighted masses.

For any given \(S=s\), each independent uniform public row maps it uniformly onto the ideal \(I=\sum_i R_q s_i\). Denote the local depth of that ideal in each slot by \(b_\nu\), with largest possible depth \(E_\nu=e_p\) in an odd slot and \(E_2=an\) when the even slot exists. The total number of candidate depth vectors \(\boldsymbol b\) is
\[
                            \prod_\nu(E_\nu+1),                  \tag{8}
\]
polynomial in \(n,\log q\) at a fixed number of slots. Set \(\alpha_{\boldsymbol b}=\Pr[\text{generated ideal has depths }\boldsymbol b]\). For each slot with \(b_\nu<E_\nu\), choose the first source component attaining that minimum depth. It has exact depth \(b_\nu\), earlier source components have depth \(\ge b_\nu+1\), and later components have depth \(\ge b_\nu\). Slots with \(b_\nu=E_\nu\) simply require depth \(E_\nu\) for all components. For a tuple of such first-source choices the probability is a product over source components of their **simultaneous** event probabilities; those are the positive calculations just described. Sum the products over the tuples, at most \(k^{\#\text{slots}}\) of them. A choice that yields no admissible cell element contributes zero, exact by normal forms. In this model the source laws are positive at every coefficient residue, so admissibility is the only zero issue.

When the whole prior is uniform, instead use the primary product law for the **latent grid labels** to compute \(\alpha_{\boldsymbol b}\) directly. The distribution of the minimum in slot \(\nu\) has
\[
 \Pr[\min\ge b]=Q_\nu^{-kb},\quad
 \Pr[\min=b]=
   \begin{cases}
     Q_\nu^{-kb}(1-Q_\nu^{-k}),& b<E_\nu,\\
     Q_\nu^{-kE_\nu},& b=E_\nu ,
   \end{cases}
\]
with \(Q_2=2\), and \(Q_\nu=p^{m\deg\bar F}\) in an odd slot. Multiply these exact rational numbers across slots. This is why the growing-prime uniform version never enumerates an affine alphabet of nonzero field residues. It does not assert a growing-prime product-Gaussian prior algorithm.

Finally the wanted quantity before taking logarithms is exactly
\[
               \mathbb E_A F_A(y)
                 =\sum_{\boldsymbol b}\alpha_{\boldsymbol b}\,
                   \prod_{j=1}^{\ell}
                  \mathbb E_{x\sim U(I_{\boldsymbol b})}
                      \prod_{i\ {\rm retained\ in\ row}\ j}
                                f_{t_i}(y_i-x_i/q).                \tag{9}
\]
Each expectation is (6) divided by the known order of the ideal. For rows with no retained coordinates it is one. Equation (9) uses no independence of noise or nonuniform prior labels across the rational prime decomposition. The only cross-slot independence used is the exact uniform **input** label fact in the separate uniform-prior formula.

On log scale, positive addition is log-sum-exp, which is 1-Lipschitz in the sup norm of input log errors, and products add their log errors. Within (6), any single configuration uses one entry per cell; then the positive recursion simply sums such terms. The total sensitivity to original cell errors is at most the number of cells per row or source, times the number of rows or sources in an individual product in (9). The intermediate operation count is polynomial. Polynomially many guard bits therefore suffice, and the bit size for a possibly large-magnitude log is polynomial by the fixed-dimensional positive evaluator. Exact orders and uniform-prior probabilities have polynomial binary length; arithmetic for affine congruences and (2) uses polynomial-order normal forms and Hensel lifts. This proves the complete numerical claim.

One consequence is an all-width evaluation of the averaged uniform-error certificate \(\log(1+\mathbb E_A\|F_A-1\|_\infty)\). For each fixed \(A\), the Fourier weights of the supplied prior are nonnegative (by the scalar Poisson sum for centered discrete Gaussians, and directly for uniform coordinates). Linear pushforward, projection and the continuous Gaussian convolution preserve this nonnegativity. Thus the Fourier triangle inequality is attained at zero, giving \(\|F_A-1\|_\infty=F_A(0)-1\); the computed quantity is just \(\log\mathbb E_A F_A(0)\). This is a certificate averaged over the known design distribution, not a uniform estimate for every design.

## 5. What this uses and does not change

The pure \(2^a\) case and its positive binary exact-depth recursion are in the earlier [ramified forward averaging note](https://github.com/mxym/math/blob/9b03f756ca56be1108aa497c584fb574191af18b/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-ramified-forward-average.md). The binary repeated-root algebra has classical antecedents in [Castagnoli, Massey, Schoeller, and von Seemann](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI433.pdf), and composition/factorization of cyclotomic polynomials over finite fields is standard; compare [Graner, Theorem 27](https://arxiv.org/abs/2306.11183). The fixed-dimensional theta computation is a prior ingredient, not a new general theta algorithm. The added step is the shared cell layout making (7) compatible with **joint** mixed-primary weights, including the nonuniform exact local-depth sums. The earlier [growing-prime design-average two-term approximation](https://github.com/mxym/math/blob/9b03f756ca56be1108aa497c584fb574191af18b/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-growing-prime-design-average-shape.md) instead treats a particular asymptotic heat window and broader splitting patterns. Neither claim subsumes the other. The previously supplied [mixed-characteristic radix algorithm](https://github.com/mxym/math/blob/9b03f756ca56be1108aa497c584fb574191af18b/research/euclidean-tensor-geometry/theoretical-cryptography/mixed-characteristic-radix-width.md) concerns explicit coefficient tables over one primary modulus and has a cost that grows with the prime-power exponent. It does not give the bounded-cell joint averaging or the binary-bit accuracy guarantee here.

With a stipulated uniform prior and common spherical noise, the forward law is the torus law used in [Peikert, Regev, and Stephens-Davidowitz, Definitions 2.14–2.15](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), after conditioning on a public design and then taking the stated mean over it. The response-by-itself averaged law is not the joint law of the public array and response. In particular (9) is not an evaluation for a fixed public array, a solver, a search-to-decision step, or a change to the known classical or quantum reductions. No supplied model is inferred from observations.

The companion verifier uses only small synthetic rings and integer weights. It checks the Hensel cell identities, the unnormalized recursion with joint cell tables, positive exact-depth decompositions, and direct design averaging against the conditional-ideal calculation. It is not a numerical implementation of the theta evaluator.
