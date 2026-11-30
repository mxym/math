# Shared-input dyadic forward blocks: exact descent law and sharp product rarity

For several supplied public rows, a common uniform input yields a uniform law on **one joint image submodule**. It does not give independent image ideals in the rows. We give a positive evaluation certificate for this actual joint law, an exact probability for the certificate in the independent public-matrix model, and a sharp exponential rate for any nontrivial coordinate product in the ordinary tall case.

## 1. Models and results

Let \(n\ge2\) be dyadic, \(q\ge2\), \(R_n=(\mathbb Z/q)[X]/(X^n+1)\), and \(A\in R_n^{\ell\times k}\) supplied. The common input has a stipulated uniform law on \(R_n^k\), so the grid label \(AS\) is uniform on \(C=\operatorname{im}_{R_n} A\subset R_n^\ell\). Use independent supplied scalar wrapped Gaussian errors in the coefficient coordinates, with no numerical heat bound. This includes the standard spherical canonical law in the dyadic codifferent chart. All evaluations concern a given mathematical law, not a set of noisy observations.

For each dyadic divisor \(b\mid n\), put \(m=n/b\). One **aligned cell** comprises all \(\ell\) rows at coefficient indices \(j,j+m,\ldots,j+(b-1)m\). Call \(b\) admissible if \(C\) is a product over these \(m\) cells, and let \(b_*\) be the least admissible \(b\).

1. The certificate \(b_*\) and the actual within-cell submodule are computable in deterministic polynomial bit time without a supplied factorization of \(q\). If \(b_*\ell\) is bounded, the joint forward log density at a declared rational point is computable to error \(2^{-P}\) in deterministic polynomial bit time. The rows **within** each cell retain all their shared-input dependence. More generally the bound is \(2^{O((b_*\ell)^2)}(P+\log(n\ell+2))^{O(b_*\ell)}\) times a polynomial in the input and \(P\).

2. For independent uniform entries of \(A\), formula (4) below is the exact CDF of \(b_*\) for every \(q,n,k,\ell\), including ramified \(2^e\) and mixed moduli. Given the prime-power factorization of \(q\), this probability is computable in polynomial bit time even when \(k,\ell\) and the exponents grow. This is an enumeration formula; that factorization is not needed in result 1.

3. Fix \(q\), \(1\le k<\ell\), and let \(n\) grow. Uniformly over all dyadic \(b\mid n\),
\[
                       \Pr[b_*\le b]
               =\Theta_{q,k,\ell}\big(q^{-k(\ell-k)(n-b)}\big).       \tag{1}
\]
For **any** nontrivial coefficient-coordinate product, allowing blocks that are not aligned across rows, the sharp order is
\[
   \Pr[\text{some nontrivial coordinate product}]
         =\Theta_{q,k,\ell}\big(q^{-\gamma n}\big),\qquad
          \gamma=\min\{k,\ell-k,k(\ell-k)/2\}.                       \tag{2}
\]
For the scalar standard case \(k=1\), this is \(q^{-n/2}\) up to constant factors when \(\ell=2\), and \(q^{-n}\) up to constants when \(\ell\ge3\). Thus even a nontrivial exact product, let alone bounded aligned blocks, is exponentially rare for the ordinary shared-input tall design. This is not a general counting-complexity or computational lower bound.

## 2. One public mask, and what it actually preserves

Put \(B_b=(\mathbb Z/q)[Y]/(Y^b+1)\subset R_n\), via \(Y=X^m\). There is a free module decomposition \(R_n^\ell=\bigoplus_{j<m}X^jB_b^\ell\). The common cell-zero mask \(P_0\) preserves \(C\) if and only if all cell masks preserve it, by conjugating with the **simultaneous** signed coefficient shift \(X\). In that case
\[
             C=\bigoplus_{j<m}X^jD,\qquad D=C\cap B_b^\ell,          \tag{3}
\]
with \(D\) unique. The converse is immediate. This applies over the whole modulus, including even powers. It is a submodule statement, not a separately calculated row-ideal criterion.

Compute the Hermite form of the preimage lattice of \(C\) in \(\mathbb Z^{\ell n}\), using the coefficients of the columns and their \(X\)-shifts and the generators of \(q\mathbb Z^{\ell n}\). For each \(b\), test membership of the projected column generators under \(P_0\); the \(q\)-multiples are automatically preserved. There are \(O(1+\log n)\) tests, each exact and bit-polynomial. The projected generators provide a presentation of \(D\). This is the analogue of the one-mask step in [the single-row result](https://github.com/mxym/math/blob/bba350f065ffeb69b1770aae27a15f571736b5bb/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-fixed-row-factorization-free-ideal-cells.md), now applied to **all rows at once** and to the full even part, with no repeated-root independence assumption between rows.

The known uniform image law on the direct sum (3) is genuinely a product over cells. In a cell one evaluates the density of a supplied uniform affine grid subgroup, convolved with the prescribed Gaussian. This is a periodized Gaussian on the full integer preimage lattice of that subgroup, scaled by \(1/q\), times its known covolume normalization. The [declared projection theta evaluator](https://github.com/mxym/math/blob/9b03f756ca56be1108aa497c584fb574191af18b/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-declared-projection-theta-evaluation.md), formula (2) and §§2–3, gives the bound in result 1 at dimension \(b_*\ell\). Its use allows arbitrary supplied rational heats, or rational multiples of \(\pi\) with scalar guard bits as in the single-row result. Add the cell log densities with \(P+O(\log(n+1))\) bits of local accuracy. A stipulated covariance that is already block diagonal across these cells can likewise be handled by the fixed-dimensional Gaussian evaluator, without assuming independence within a cell.

Conversely, for the standard independent wrapped noise every scalar Fourier coefficient is nonzero. If the noisy law factors across a coordinate partition, cancel the product Fourier factors in its joint–marginal equalities to see that the **grid** law already factors across the same partition. This is the [canonical-coordinate-products criterion](https://github.com/mxym/math/blob/bba350f065ffeb69b1770aae27a15f571736b5bb/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-canonical-coordinate-products.md), not an assertion that factors in an arbitrary CRT chart would have independent Gaussian noise.

## 3. Exact descent probabilities at every prime power

We give the counting details so the term for a ramified tower is unambiguous. A finite chain ring \(T\) with residue size \(u\), uniformizer \(\pi\) and length \(L\) has a Smith type \(0\le d_1\le\cdots\le d_\ell\le L\) for each submodule of \(T^\ell\): the orbit of the diagonal module with entries \(\pi^{d_i}\), using \(d_i=L\) for the zero component. Write \(r=\#\{d_i<L\}\), \(m_s=\#\{d_i=s\}\), \(B(d)=\sum_{i>j}(d_i-d_j)\), and
\[
       \phi_v(u)=\prod_{i=1}^v(1-u^{-i}),\qquad
       \beta_{k,r}(u)=\prod_{j=0}^{r-1}(1-u^{j-k})
\]
with \(\beta_{k,r}=0\) for \(r>k\), empty products one. The number of submodules of this type and the probability of a **particular** one as the image of \(k\) uniform columns are respectively
\[
 \mathcal N(u,L;d)
      =u^{B(d)}\,\frac{\phi_\ell(u)}{\prod_{s=0}^L\phi_{m_s}(u)},
      \qquad
 \mathcal J(u,L;d)=u^{-k\sum_i d_i}\,\beta_{k,r}(u).
\]
For the first identity, stabilizing the diagonal module requires the matrix entry \(i,j\) to be divisible by \(\pi^{(d_i-d_j)_+}\). Under these restrictions the residue matrix is block upper triangular, so invertibility is the product of the invertibilities of the equal-depth blocks. Taking the ratio of the whole general linear group to the stabilizer yields the displayed formula. This is the familiar finite-chain Smith type count, e.g. [Byrne et al., *Density of free modules over finite chain rings*](https://doi.org/10.1016/j.laa.2022.06.013); the binary stabilizer calculation already occurs in the coordinate-products note. For the second identity, all columns land in the stipulated module with the first probability factor. Then each is uniform there and their residue images modulo \(\pi\) of that module are uniform in an \(r\)-dimensional vector space. They span there with probability \(\beta_{k,r}\); spanning modulo \(\pi\) lifts by iterating nilpotence. This establishes the exact image probability without assuming injectivity of \(A\).

For a parent factor of residue size \(u_0\) and length \(L\) with \(\kappa\) child factors of residue size \(u\) and depth multiplier \(h\), define
\[
 {\cal P}(u_0,L;u,\kappa,h)
   =\sum_{0\le d_1\le\cdots\le d_\ell\le L}
          \mathcal N(u_0,L;d)\,
          u^{-\kappa k h\sum_i d_i}\,\beta_{k,r}(u)^\kappa .
\]
A base submodule has a unique simultaneous extension of type \(h d\) in each child. Different base submodules have different extended submodules, by the coefficient-zero projection in (3) and the free extension. Thus the terms count disjoint possibilities, and independent fine CRT entries give the product of their prescribed-image probabilities.

For an odd \(p^a\parallel q\), put \(f_0=\operatorname{ord}_{2b}(p)\), \(f=\operatorname{ord}_{2n}(p)\), \(\kappa=m f_0/f\). In characteristic \(p\), each base irreducible of degree \(f_0\) under \(Y=X^m\) contains \(\kappa\) distinct fine factors of degree \(f\), by the primitive-root orders. Monic coprime lifts at \(p^a\) refine each base factor the same way. Each fine factor has length \(a\) and its uniformizer is still \(p\); use \(u_0=p^{f_0},L=a,u=p^f,h=1\). This calculation depends only on degrees, not on explicit factors.

For \(2^e\parallel q\) with \(e>0\), the fine chain ring has uniformizer \(T=X-1\), length \(en\), and residue size 2, by \(T^n=2\) times a unit. The base length is \(eb\), with uniformizer \(Y-1\). Its image \(X^m-1\) has exact fine depth \(m\) if \(m<en\), or is zero at the endpoint: for \(m<n\), expand \((1+T)^m-1\), whose top term is \(T^m\) and all lower coefficients are multiples of 2, hence deeper; for \(m=n\) it is exactly \(-2\). The embedding is free as in (3), and base units map to units. Thus use \(u_0=u=2,L=eb,\kappa=1,h=m\). In particular it is not valid to keep the base valuation indices unchanged in this primary component.

The exact answer, with the even term omitted if \(e=0\), is
\[
 \Pr[b_*\le b]
   ={\cal P}(2,eb;2,1,m)\ 
       \prod_{\substack{p^a\parallel q\\p\ {\rm odd}}}
          {\cal P}(p^{f_0},a;p^f,m f_0/f,1)^{\,b/f_0}.              \tag{4}
\]
Admissibility is monotone along the dyadic divisors, so (4) is indeed a CDF.

To evaluate it without enumerating types, let \(r_t=\#\{i:d_i<t\}\), \(1\le t\le L\), and use start \(r_0=0\), end \(r_{L+1}=\ell\). Then
\[
     B(d)=\sum_{t=1}^{L}r_t(\ell-r_t),\qquad
     \sum d_i=\sum_{t=1}^{L}(\ell-r_t),\qquad
     m_s=r_{s+1}-r_s .
\]
A positive dynamic program on the current rank \(r_t\) adds the layer as an exponent weight and attaches \(\phi_{r_t-r_{t-1}}(u_0)^{-1}\) to the transition. The final factor is \(\beta_{k,r_L}(u)^\kappa/\phi_{\ell-r_L}(u_0)\), with the constant \(\phi_\ell(u_0)\) outside. There are \(O(L\ell^2)\) arithmetic operations per factor. All exponent sizes and the numbers of CRT factors are polynomial in \(n,\ell,k,\log q\) given the prime-power list. The rational bit sizes are polynomial too: a common denominator can be formed from the finitely many fixed \(\phi_s\), their powers through \(L+1\), and powers of \(u,u_0\) with polynomial bit size; the number of summed paths has polynomial logarithm. Orders modulo \(2n\) can be checked by the successive powers of two. No factorization over an extension field is needed for (4).

## 4. Sharp rate for aligned and unaligned product events

Each summand in \({\cal P}\) has magnitude, apart from bounded factors for fixed \(q,k,\ell\),
\[
         u_0^{\,\sum_{t=1}^{L}(\ell-r_t)(r_t-mk)} .
\]
Indeed \(u^{\kappa h}=u_0^m\) for both kinds of primary factors. The exponent is maximized by \(r_t=k\) for all \(t\): \(x\mapsto(\ell-x)(x-mk)\) is increasing by at least one per integer step on \([0,k]\) when \(k<\ell\). There is one such type, a free rank-\(k\) direct summand, and its associated \(\beta_{k,k}\) is bounded away from zero. To bound the sum of the other terms, put \(D=\sum_t(k-r_t)\). Monotonicity of the rank sequence means the multiplicities of the levels \(0,\ldots,k-1\) determine it; for given deficit there are at most \((D+1)^k\) sequences. Their relative weights are bounded by a constant times \(u_0^{-D}\), a summable majorant uniformly in \(L\). Thus the local factor is of order \(u_0^{-L k(\ell-k)(m-1)}\). For fixed odd \(p\), both the number \(b/f_0\) of base factors and \(\kappa\) stay bounded by the doubling law for orders under \(2\)-power modulus. Multiplying the contributions, including the even length \(eb\), proves (1).

For (2), first fix a nontrivial whole-row cut of sizes \(a_1,a_2\) with \(a_1+a_2=\ell\). On each primary chain component a split image is the direct sum of two submodule orbits in the two row spaces. For layer ranks \(x,y\) in the sides, the exponent of its count times its prescribed-image probability, in units of the local residue logarithm, is the sum of the layer values
\[
               x(a_1-x)+y(a_2-y)-k(\ell-x-y).
\]
Each admissible increment when \(x+y<k\) increases this expression by at least one: for \(x\) the increment equals \(a_1+k-2x-1\ge1\) since \(x<a_1\) and \(x<k\); the same holds for \(y\). At \(x+y=k\), its negative is
\(\Gamma(x,y)=x(a_2-y)+y(a_1-x)\).
Write \(\Gamma_*\) for the minimum over full-rank splits. The local probability is of order \(u^{-L\Gamma_*}\). To see the upper prefactor bound, put \(H=\sum_t(k-x_t-y_t)\), paying at least \(u^{-H}\) relative to that maximum. The nondecreasing pair of rank sequences is constant from the first layer where \(x_t+y_t=k\), if any; earlier layers number at most \(H\). Their two lists have at most \((H+1)^{2k}\) multiplicity choices, times a fixed factor for terminal values, so the sum again has a uniform geometric bound. The lower bound uses a maximizing constant pair throughout, with the prescribed images counted by their two Smith orbits. Over \(q\) the resulting whole-row split probability is \(\Theta_{q,k,\ell}(q^{-n\Gamma_*})\). Among all row cuts the minimum of \(\Gamma_*\) is \(\min(k,\ell-k)\). If a side has zero rank, its size is at least one and the cross cost is at least \(k\). If both ranks are positive, the cross cost is at least the total missing dimension \(\ell-k\). Both bounds are attained by a one-row side, through zero rank or through its full rank, respectively.

For an arbitrary product, use the coordinate-atoms argument in the [canonical coordinate products note](https://github.com/mxym/math/blob/bba350f065ffeb69b1770aae27a15f571736b5bb/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-canonical-coordinate-products.md), §2. The atoms are permuted by the simultaneous shift \(X\). With more than one atom orbit, the union of an orbit is a whole-row split, since each row traverses its single orbit. With just one orbit of even size greater than one, color it by alternating parity. The split is then a coefficient parity split, possibly with a different offset in each row. Multiplying selected public rows by \(X\) is a uniformity-preserving bijection and conjugates any such offset split to the aligned split \(b=n/2\). This works even at modulus 2. Its probability is exactly (4) there and is of order \(q^{-k(\ell-k)n/2}\). Taking a union over the bounded number of row cuts and offsets gives the upper rate in (2); choosing a cut attaining the smaller of the two exponents gives its lower rate.

## 5. Scope

The input is a fully prescribed shared-input forward distribution. The result gives a useful classical positive computation when its genuine joint product certificate holds, and explains precisely why that certificate is not generic for the usual tall random design. The earlier coordinate-products result gives an exponential upper bound without this sharp exponent; the earlier small-tree criterion treats a different contraction class. Neither the chain-ring orbit formula nor the mask equivalence itself is new. Here the new deductions are simultaneous extension of specified submodule images through all CRT parents, the ramified scaling, the exact CDF with polynomial evaluation, and the fixed-modulus sharp rate. None of this handles recovery, replaces the actual generally nonproduct multirow law by separate rows, evaluates a decision oracle, generates arbitrary-ideal stock, or changes the outer quantum step in [PRSD](https://eprint.iacr.org/2017/258).
