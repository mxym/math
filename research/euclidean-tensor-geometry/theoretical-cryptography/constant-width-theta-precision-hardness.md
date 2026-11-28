# High-precision centered theta is #P-hard at constant pathwidth

## 1. Scope and theorem

For a given symmetric positive-definite integer matrix \(Q\), define the centered theta value
\[
                          Z(Q)=\sum_{v\in\mathbb Z^D}\exp(-v^{\mathsf T}Qv).
\]
The precision task here is to approximate this number within \(2^{-P}\), with a purported running time polynomial in the matrix bit size and in \(P\) itself. The problem is only about a specified forward normalizer of a known quadratic form. It is not estimation from samples or an inference procedure.

**Theorem.** This precision task is \(\#\mathrm P\)-hard under a polynomial-time one-query reduction, even on centered forms with the following simultaneous restrictions.

* The form is a sum of positive integer multiples of squares of homogeneous integer linear forms. Every row has at most three nonzero terms, with all absolute coefficients at most 2.
* The scope graph (join two variables if one row uses both) has treewidth at most 3 and pathwidth at most 4. A decomposition can be supplied.
* All the integer weights, entries of the precision matrix, and required precision \(P\) are bounded in numerical value by fixed polynomials in the source bit size. The same obstruction holds for relative error \(2^{-P}\).

The exact coefficient of a specified shell is \(\#\mathrm P\)-complete on the same structural classes, under a one-query counting reduction. The shell index in the reduction is linear in the number of source items.

This does not rule out a constant-precision algorithm or an FPRAS polynomial in \(2^P\), and it is not a hardness statement about any standard Ring-LWE distribution. It identifies a limitation of width alone for exact forward integer-Gaussian computations. In particular it does not contradict bit-polynomial methods with additional totally unimodular strong-form structure.

## 2. A centered shell for a counting problem

Take a binary-encoded \(\#\mathrm{SubsetSum}\) instance with positive integer item weights \(a_1,\ldots,a_n\) and nonnegative target \(T\); \(n\ge1\). Subsets are by labeled items. Use a phase variable \(z\in\mathbb Z\) and item variables \(x_i\in\mathbb Z\). Set
\[
            H=2n+1,\qquad K=H+1,\qquad
            Q_{\mathrm{weak}}=(n+1)z^2+\sum_i(2x_i-z)^2 .
 \tag{1}
\]
The intended strong identity is \(\sum_i a_i x_i=Tz\), but putting the large coefficients directly into one row would give both wide scope and large matrix entries. Instead compile each multiplier via its binary digits.

For the bits \(b_{i,1},\ldots,b_{i,\ell_i}\) of \(a_i\) in order from most to least significant, introduce integer variables \(u_{i,j}\) with the residual rows
\[
            u_{i,j}-2u_{i,j-1}-b_{i,j}x_i,\qquad u_{i,0}=0 .
 \tag{2}
\]
For \(s_0=0\), use integer prefix sums \(s_i\) and the residual rows \(s_i-s_{i-1}-u_{i,\ell_i}\). Likewise obtain \(r_j\) from the bits of \(T\), using \(r_j-2r_{j-1}-c_j z\) and \(r_0=0\), and include \(s_n-r_{\ell_T}\). The zero target can use one bit 0. All zero initial variables are constants, not extra coordinates. Add \(K\) times the sum of squares of all these strong residual rows to (1), and call the resulting quadratic energy \(q(v)\). This is an explicit integer quadratic form. It is positive definite: over the reals, zero weak energy forces \(z=x_i=0\), and zero strong residuals then force all other coordinates to vanish.

All the unweighted residuals in this construction are integral at integer \(v\). If \(q(v)\le H\), every strong residual must be zero since one nonzero would cost at least \(K\). For each \(x,z\), the vanishing Horner rows and accumulation rows fix the auxiliary variables uniquely; the final row vanishes exactly when \(\sum_i a_i x_i=Tz\). At energy **exactly** \(H\):
* \(|z|\ge2\) already costs \(4(n+1)>H\).
* \(z=0\) gives a multiple of 4 after the strong rows vanish, not the odd \(H\).
* \(z=\pm1\) incurs at least 1 from each item square and \(n+1\) from the phase term. Equality at \(H\) holds exactly when every \(x_i\) is \(0\) or \(z\). Dividing by the sign of \(z\) gives one subset summing to \(T\).

Thus the coefficient \(N_H:=|\{v:q(v)=H\}|\) is exactly twice the desired subset count. The sign multiplicity is unavoidable for these homogeneous centered forms and is accounted for in the reduction. Other vectors may occur at lower shells, and no claim is made that the shell used is the minimum positive one. By construction the number of variables and rows is \(O(n+\sum_i\ell_i+\ell_T)\) and every raw row has at most three entries in \(\{-2,-1,1,2\}\). The positive integer weights are \(1,n+1,K\).

For membership in \(\#\mathrm P\) of exact shell counting, coordinates of any point on the shell have polynomial bit length in the input and shell-index bit length. In general for an integer positive-definite \(D\times D\) Gram with maximum entry magnitude \(B\), the smallest eigenvalue is at least \((DB)^{-(D-1)}\), since the determinant is at least 1 and all other eigenvalues are at most \(DB\). This gives a polynomial-bit norm bound for points in a shell of binary-described energy. A nondeterministic machine guesses an unambiguous signed integer coordinate encoding and tests the equality. The factor 2 in the hardness proof is removed by exact output division; this is a counting reduction rather than a parsimonious one.

## 3. The interaction graph really has low width

Use main bags
\[
                         \{z,s_{i-1},s_i,u_{i,\ell_i}\}
\]
along a path, dropping the fixed \(s_0\). The digit bags of an item are \(\{x_i,u_{i,j-1},u_{i,j}\}\), in digit order, dropping the fixed \(u_{i,0}\); add \(z\) to its last digit bag. Attach the last digit bag to the item's main bag. The row \(2x_i-z\) is covered at this attachment's digit end. The final bag \(\{z,s_n,r_{\ell_T}\}\) attaches at the end of the main path; the target digit bags \(\{z,r_{j-1},r_j\}\) form another attached path meeting the final bag via their last digit bag. The bags of each variable are connected and each local row's scope is covered. The largest bag size is 4.

For a path decomposition, go in item order and list one item's digit bags in digit order, carrying both \(z,s_{i-1}\) through them; then emit its main bag and proceed. In the target digit bags carry \(s_n,z\) and finish with the final bag. The two auxiliary digit coordinates appear in consecutive bags, \(x_i\) appears only during its own item, the prefix state \(s_{i-1}\) runs from one main bag to the next, and \(z\) persists throughout. Thus this path is valid and no bag exceeds 5. The actual nonzero-interaction graph of the precision matrix can only be a subgraph of this scope graph. In particular, graph cancellations are not needed for either bound.

## 4. One precise value suffices to recover the chosen shell

The residual map sending \(v\) to the list of its *unweighted* linear-form values is an injective integer linear map: zero residuals force \(v=0\), as used for positive definiteness. If \(R\) is the number of rows, this gives, for the number \(N_j\) of points of energy \(j\),
\[
                         N_j\le (2\sqrt j+1)^R\le(2j+1)^R
            \quad(j\in\mathbb Z_{\ge0}).
\]
Every weight is at least 1. This bound is independent of how large the coordinates of a valid accumulator may become.

Put \(C=(2H+3)^R\) and take the positive integer
\[
                  A=8+R(1+\lceil \log_2(2H+3)\rceil).
\]
For any \(k\in\{0,\ldots,H\}\) and \(j\ge1\), \(2(k+j)+1\le(2H+3)(j+1)\). Since \(j+1\le2^j\), the higher-shell mass after rescaling to the \(k\)-th shell satisfies
\[
         \sum_{j\ge1}N_{k+j}e^{-Aj}
          \ \le\ C\frac{2^R e^{-A}}{1-2^R e^{-A}}<\frac1{128}.
 \tag{3}
\]
Indeed \(e>2\) and \(C2^{R-A}\le2^{-8}\), with the denominator \(>1/2\).

Make a single query at the integer precision matrix of \(Aq\), for
\[
                 P=2 A H+12,\qquad
                 Z(Aq)=\sum_{k\ge0}N_k e^{-Ak}.
\]
Here \(Z(Aq)\) abbreviates the theta value at the matrix representing this quadratic form. Recover \(N_0,\ldots,N_H\) successively by rounding the scaled residual
\[
          e^{Ak}\left(Z(Aq)-\sum_{\ell<k}N_\ell e^{-A\ell}\right)
       =N_k+\sum_{j\ge1}N_{k+j}e^{-Aj}.
 \tag{4}
\]
The rightmost tail is less than \(1/128\). Because \(e<4\), multiplying the oracle error by \(e^{Ak}\) gives at most \(2^{-12}\). Relative oracle error is harmless too: at \(k=0\), \(N_0=1\) and (3) gives \(Z(Aq)<2\). No uncertain base-\(e^A\) digit test is involved.

For explicit bit bounds, \(N_\ell\le C\) for \(\ell\le H\), and \(A,H,R,\log_2 C\) are polynomially bounded. Compute each exponential in the subtraction in (4) to absolute error at most
\[
           2^{-P}/\bigl(16(H+1)C\bigr)
\]
or any smaller adequately described dyadic error. The sum of errors before rescaling is at most \(2^{-P}/16\). Compute the multiplier \(e^{Ak}\) to absolute error at most \(2^{-12}/(H+2)\); the exact subtracted residual is at most \(Z(Aq)<2\), since all terms are nonnegative and nothing beyond the true lower-shell sum has been subtracted. Allowing also the oracle and intermediate rounding errors keeps the total far below \(1/4\). Computing these exponentials with these bit lengths takes deterministic polynomial time, e.g. by integer scaling and the exponential series with certified remainder at bounded argument. Exact rational arithmetic on the dyadic approximations likewise has only polynomially many bits. A single approximate value therefore gives deterministic exact recovery of the integer count \(N_H/2\).

Scaling by \(A\) does not change any graph or raw form coefficient. Its row weights and matrix entries still have polynomial numerical magnitude: a matrix entry is a sum of at most \(R\) products of two raw coefficients times one row weight. Thus all the stated input restrictions survive the precision reduction.

## 5. A contrasting sufficient condition and prior work

Width is useful when paired with a quantitative lower spectral bound. For the same known nonnegative square-factor presentation with supplied fixed-width bags, if \(Q\succeq\lambda I\) with a supplied inverse-polynomial lower bound \(\lambda\), then the \(2^{-P}\) precision task is deterministic bit polynomial. Here is a simple comparison, not a new general inference method. The mass outside \([-b,b]^D\) is at most
\[
 D\,e^{-\lambda b^2/2}
       \left(\sum_{a\in\mathbb Z}e^{-\lambda a^2/2}\right)^D
 \ \le\ D\,e^{-\lambda b^2/2}\left(1+\sqrt{2\pi/\lambda}\right)^D .
\]
Use one outlying coordinate and split its Gaussian exponent in half; the last estimate is the one-dimensional integral bound for a decreasing tail. Thus a polynomial \(b\) suffices for any \(P\) precision bits. Finite-state bag elimination over this box is polynomial for fixed width, with factors between 0 and 1. Round each factor with polynomial-bit precision accounting for at most \((2b+1)^D\) assignments and the number of factors; their product errors are bounded by the sum of factor errors, and the dyadic sums can then be evaluated exactly. One may choose a conservative integer \(b\) by replacing logarithms and square roots in the displayed sufficient bound by larger simple polynomial bounds. The positive input hypothesis does not follow from small entries or small width: even \(x_0^2+\sum_{i=1}^m(x_i-2x_{i-1})^2\) has width one and an exponentially small Rayleigh quotient on \((1,2,\ldots,2^m)\).

[Charles, *Counting lattice vectors*, §3](https://doi.org/10.1016/j.jcss.2007.03.014) proves the classical unrestricted \(\#\mathrm P\)-hardness of shell counts, with a different permanent-based construction (see the [author report](https://research.cs.wisc.edu/techreports/2004/TR1498.pdf)). Its general hardness is not the new claim. The added restrictions here are the centered, small local coefficients, polynomial numerical weights/shell, simultaneous small treewidth and pathwidth, and transfer to one certified theta-value query at polynomially many bits. For the classical parsimonious counting-subset-sum hardness, [Faliszewski–Hemaspaandra](https://arxiv.org/abs/0801.4585) use the standard \(\#\mathrm{X3C}\)-to-\(\#\mathrm{SubsetSum}\) construction in the proof of their Theorem 2.8.

[Barvinok, *Computing the Theta Series*](https://www.theoryofcomputing.org/articles/v022a009/), §§2–3, gives randomized approximation in spectral ranges with a dependence polynomial in inverse error, not in the number of precision bits. The statement here is compatible with such results. It also delimits the [companion all-scale TU elimination method](unimodular-soft-theta-extrapolation.md): the Horner \(2\)'s violate total unimodularity of the strong row system. Their causal chains can encode large numbers even though each row is small and the scopes have small width.

Run the companion Python 3 checker for generated subset examples, both decompositions, a large-binary-item instance in constant-coefficient rows, and sanity checks of the tail/digit separation. The reduction and analytic tail bound are independent of the test suite. The hardness concerns a fully given forward Gaussian normalizer; it provides no method for cryptographic inversion or for a concrete scheme.
