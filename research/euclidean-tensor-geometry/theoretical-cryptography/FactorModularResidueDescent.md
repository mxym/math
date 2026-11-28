# Fixed-error estimation for finite-alphabet modular pair phases

Fix a modulus \(m\), a positive integer \(L\) divisible by \(m\), and an alphabet bound \(K\). Let \(X_i\) be independent random symbols, each on at most \(K\) values with an explicit rational law. Each block has a prescribed local \(L\)-th root of unity \(\beta_i(X_i)\), and each pair of blocks has an arbitrary explicit table \(c_{ij}(X_i,X_j)\in\mathbb Z/m\). Absent pairs have table zero. The phase and a terminal label are
\[
 \Phi(X)=\prod_i \beta_i(X_i)\,
              \exp\!\left(\frac{2\pi i}{m}\sum_{i<j}c_{ij}(X_i,X_j)\right),
       \qquad H(X)=\sum_i h_i(X_i).
\]
Here each tag \(h_i(x)\) is an explicit element of a finite abelian group \(G\), given as a product of cyclic groups with binary-encoded orders. The product and sum defining the phase at \(m=1\) omit all pair terms.

For every fixed rational \(0<\varepsilon<1\), there is a **uniform deterministic polynomial-time** algorithm that returns a sparse table approximating
\[
      \mathbb E[\Phi(X)\mathbf1_{\{H(X)=b\}}]
\]
to complex absolute error at most \(\varepsilon\) simultaneously for every \(b\in G\). Omitted entries count as zero. The running time is \(N^{O_{m,L,K,\varepsilon}(1)}\) for total explicit input bit size \(N\), and its constants and exponent are computable. No bound is imposed on ordinary interaction degree, bias away from zero, or group order. The approximation is on the normalized input scale, not relative approximation of small complex numbers or phases after rare conditioning. This result does not assert an FPTAS or a general quantum circuit simulation.

The proof extends [the binary weighted Schur dichotomy](FactorWeightedSchurDichotomy.md) in two new places. A rank certificate modulo a **prime divisor** already forces cancellation in the full composite phase, using only fair two-point choices. A small residue-layer witness lets one remove a low-rank **primary component**, account for it in a finite terminal state, and recurse at modulus \(m/p\) without requiring a globally invertible pivot.

## 1. Type matrices and the search

Choose a most probable reference value \(0_i\) in each block. Absorb the reference row and column of every pair table into its two local phases and a scalar, so the new pair table is zero whenever either symbol is a reference. This uses only \(L\)-th roots. Each nonreference positive-probability symbol is a type \(u=(i,x)\) with mass \(p_u\). Encode it by its unit coordinate in \((\mathbb Z/m)^{K-1}\) for its block; reference has all zeros. Thus arbitrary tables become bilinear in the **one-hot** encodings when read across disjoint groups of blocks, without positing any algebraic structure of the original alphabets. Let \(B\) be the symmetric type matrix over \(\mathbb Z/m\) formed by the table entries on distinct blocks; within-block entries may be zero.

When \(m>1\), select a prime \(p\mid m\) and put \(q=p^a\) for its exact primary power in \(m\). Fix
\[
       \ell=\lceil\log_2(16/\varepsilon)\rceil,\qquad
       r=64m^3 K^2(\ell+1),\qquad T=16r.
\]
Search all invertible minors \(B[I,J]\bmod p\) of size \(s<r\) whose rows and columns use \(2s\) distinct blocks. For each take the Schur residual modulo \(p\) on the remaining blocks. Use an undirected type edge when either off-block orientation of that residual is nonzero. Apply the greedy packing of the binary note: the edge cap is \(p_up_v\), the vertex cap is \(p_u\), and the weight is the minimum of the edge cap and the current two unused vertex capacities. Search for packing total \(\kappa\le T^2\). Equations for the packing and pivot search are over rational weights and \(\mathbb F_p\) respectively. The empty witness is allowed. The search is polynomial in \(N\) for the fixed parameters.

## 2. Large prime-residue rank screens the full modulus

If the search fails, the same batch and random-partition proof as in Sections 1–2 of the binary note gives a witness of size \(r\) with failure probability at most \(2^{-r}\). For completeness, that part of the proof uses only the following facts: a nonzero Schur entry over \(\mathbb F_p\) gives an invertible extension by the determinant identity; sampling each type with rate \(p_u/T\), independent over types and batches, finds a residual edge with conditional probability at least \(1/4\) whenever \(\kappa>T^2\), by the second moment of the packed edge count; after \(T\) batches the failure probability is at most \(2^r(7/8)^T\). Witness rows and columns always use distinct blocks. A random block partition independently keeps each row on the left with probability \(1/2\), then each column of a basis for those kept rows independently goes right with probability \(1/2\). In particular if the smoothed cross-character conditional mean is bounded by \(\gamma^{\operatorname{rank}_p C}\) for \(0\le\gamma\le1\), its cut-averaged bound on success is \((3/4+\gamma/4)^r\).

Here is why the same smoothed experiment works for the original modulus. Write the cross-phase kernel at a fixed cut as \(g(x,y)=\zeta_m^{B(x,y)}\) for \(\zeta_m=e^{2\pi i/m}\). Two Cauchy–Schwarz applications eliminate the local and within-side phases:
\[
       |\mathbb E\Phi|^4
          \le \mathbb E g(X-X',Y-Y').
\]
Differences use independent copies and group subtraction in the one-hot ambient modules. For example the right hand side is the square mean
\(\mathbb E_{Y,Y'}|\mathbb E_Xg(X,Y-Y')|^2\), hence real nonnegative. The same inequality holds with any additional unit phases on individual symbols. Replacing each difference on each side by a sum of \(K\) independent differences gives, by two applications of Jensen to nonnegative powers of character moduli,
\[
 |\mathbb E\Phi|^{4K^2}\le
       \mathbb E\,g\!\left(\sum_{\nu=1}^K(X_\nu-X'_\nu),
                          \sum_{\nu=1}^K(Y_\nu-Y'_\nu)\right).
\tag{1}
\]
More explicitly, for a fixed right input the left \(K\)-difference character mean is the \(K\)-th power of the one-difference mean; apply Jensen over the right input, then the analogous Jensen in the other direction. This uses differences, not addition of arbitrary unsymmetrized copies over an odd modulus.

Assign each type a different **positive** copy of its own block, among the \(K\) copies in (1). That copy can supply the fair pair \(\{0,u\}\) with weight \(2p_u\), since the reference has mass at least \(p_u\). Its remaining law is nonnegative. Conditional on its fair-pair flag and all non-fair values, the positive copy contributes a fair bit times the type vector; the negative copies may be held fixed. All such flags are independent even within a block. As in the binary proof the union of trial-batch marks couples to a subset of them because each union mark has probability at most \(p_u\). With all flags and the offsets fixed, the cross-kernel is the original modulus-\(m\) character of a bilinear expression in independent fair bits, with matrix \(C\) given by the currently marked types.

We need a usable rank bound for this conditional character, not an exact Gauss evaluation. If \(v=\operatorname{rank}_{\mathbb F_p}(C\bmod p)\), select \(v\) rows and \(v\) columns giving an invertible submatrix modulo \(p\). Averaging the left fair bits first yields factors \((1+\zeta_m^t)/2\); each is at most one in magnitude and, for \(t\ne0\bmod m\), at most \(c=\cos(\pi/m)\). Keep only the selected row factors for this bound. With all other right bits fixed, the vector \(t\in(\mathbb Z/m)^v\) in those rows is an injective affine function of the selected right bits in \(\{0,1\}^v\). Indeed two different binary vectors still differ modulo the prime \(p\), and the projected minor is invertible. It is not claimed that the image is uniform on the ring. Let \(d=m^3\). By the power-mean inequality for the nonnegative values \(c^{\operatorname{wt}(t)}\), where weight counts nonzero ring coordinates,
\[
\begin{aligned}
       \mathbb E_{\rm selected}c^{\operatorname{wt}(t)}
          &\le \left[2^{-v}\sum_{t\in(\mathbb Z/m)^v}
                  c^{d\operatorname{wt}(t)}\right]^{1/d}\\
          &= \left[(1+(m-1)c^d)/2\right]^{v/d}
           \le (3/4)^{v/d}.
\end{aligned}
\tag{2}
\]
Here \(c\le1-2/m^2\), from the elementary sine lower bound on \([0,\pi/2]\), and
\((m-1)c^d\le(m-1)e^{-2m}\le1/2\). The offsets affect only the affine shift and linear character factors, so (2) holds for all offset choices. With \(\gamma=(3/4)^{1/d}\le1-1/(4d)\), the cut-average in (1) is at most
\[
   2^{-r}+(3/4+\gamma/4)^r
      \le 2\cdot2^{-r/(16m^3)}\le 2^{-4K^2\ell}.
\]
Therefore the mean is at most \(2^{-\ell}\) in modulus. Multiplying by any character of \(H(X)=\sum_i h_i(X_i)\) merely changes the local phase factors. Averaging these characters with coefficients of total absolute weight one expresses any fiber indicator in \(G\), giving the same bound at every output label. This character identity is only a proof; no group-size enumeration is used. Output the all-zero table in this branch.

## 3. Remove one residue layer

Now suppose the search finds a minor with small \(\kappa\). Condition exactly on the actual symbols of its \(2s\) pivot blocks and absorb their original incident interactions into local phases and a global phase. Their terminal labels contribute a fixed shift. The number of pivot assignments is at most \(K^{2s}\).

Work first over \(\mathbb Z/q\); the found minor has unit determinant there because it is invertible modulo \(p\). The rectangular formula lifts:
\[
       L_0(u,v)=U_u\cdot V_v
       =\big(B[u,J](B[I,J])^{-1}\big)\cdot B[I,v]
                     \pmod q.
\]
Every remaining type has a feature \(f_u=(U_u,V_u)\in(\mathbb Z/q)^{2s}\); references have the zero feature. For an unordered pair of feature values choose once its canonical ordering and use the corresponding directed evaluation of \(L_0\). This produces a symmetric pair function \(S(u,v)=S(f_u,f_v)\) over \(\mathbb Z/q\). Outside the residual graph computed modulo \(p\), *both* orientations of \(L_0\) agree with the original entry modulo \(p\). Thus \(B-S\bmod p\) is supported on a subgraph of that residual graph. Symmetrization does not claim to preserve the ordinary rank of \(L_0\).

The total \(S\)-phase is determined by the counts of feature values, taken modulo \(2q\). Indeed if \(N_a\) is the count of value \(a\) among the blocks, then
\[
          \sum_{i<j} S(f_{X_i},f_{X_j})
            =\sum_{a<b}S(a,b)N_aN_b+
                    \sum_a S(a,a)\binom{N_a}{2}\pmod q.
\]
Both terms are well-defined from the counts modulo \(2q\); adding \(2q\) changes each binomial by a multiple of \(q\). Thus include these counts as an auxiliary terminal label of at most \(D=(2q)^{q^{2s}}\) possibilities; their contributions are sums of explicit per-symbol tags. This is only a fixed-parameter overhead. If \(p\) is odd one can instead take \(S=(L_0+L_0^\top)/2\) and use the \(2s+1\) aggregate coordinates \(\sum U,\sum V,\sum U\cdot V\) modulo \(q\), with phase \(\frac12((\sum U)\cdot(\sum V)-\sum U\cdot V)\). Its auxiliary label has just \(q^{2s+1}\) possibilities.

Let \(e\in\mathbb Z/m\) be the Chinese-remainder idempotent equal to one modulo \(q\) and zero modulo \(m/q\) (take \(e=1\) if \(m=q\)). Subtract \(eS\) from the full pair table over \(\mathbb Z/m\). On pairs where its residual entry is nonzero modulo \(p\), put that entry's lifted primary component \(e[(B-eS)\bmod q]\) in \(R\); put zero into \(R\) on all other pairs. Call the resulting residual after subtracting \(R\) the matrix \(B_{\rm rem}\). This is symmetric, zero at reference symbols, and has every entry divisible by \(p\) in \(\mathbb Z/m\). The quotient \(B'=B_{\rm rem}/p\) is well defined in \(\mathbb Z/(m/p)\): a different lift changes it by a multiple of \(m/p\). Other primary components were not erased. We have the exact factorization
\[
           \Phi = \Phi_{\rm count}
                    \left(\prod_{uv\ {\rm rare}} \zeta_m^{R_{uv} I_u I_v}\right)
                    \left(\prod_i\beta_i\right)
                      \exp\left(\frac{2\pi i}{m/p}
                                  \sum_{i<j} B'_{(i,X_i),(j,X_j)}\right),
\tag{3}
\]
where \(I_u\) is the type occurrence indicator. The rare graph is a subgraph of the small-packing residual. At the next recursive call \(B'\) is an arbitrary pair table again; the one-hot reencoding is what allows this, even though removing exceptional entries would not in general respect an earlier binary-code bilinear structure.

## 4. Control the recursion and all label errors

As in the binary note, mark exhausted-capacity types as hubs and also mark types in the remaining residual graph whose weighted neighbor sum exceeds \(1/(256K)\). Their total probability mass is at most \((2+512K)T^2\). Condition on which of these hub types occur, enumerating only assignments with at most \(\lceil2\sum_{\rm hubs}p_u\rceil+\ell\) occurrences. Each retained event is a product restriction: for each block, either a particular hub type is fixed or all its hub types are excluded. The omitted probability is at most \(2^{-\ell}\) by the same exponential-moment argument. Fixed incident rare factors may be absorbed into local phases or a global scalar. In any remaining normalized branch, the rare-edge weighted sum \(\mu\) is at most \(K^2T^2\) and the maximum weighted neighbor sum is at most \(1/256\): conditioning out some types retains the reference of original mass at least \(1/K\). Rare graph degrees are otherwise unrestricted.

Expand the sparse multiplier in (3) over typed supports \(W\) exactly as in the binary note, now with factors \(1+(\zeta_m^{R_{uv}}-1)I_uI_v\). For each support its coefficient \(\gamma_W\) is computed by inclusion–exclusion over subsets of \(W\), using products of unit edge factors. The Kruskal-tree intervals bound the absolute connected coefficients as before because \(|\zeta_m^{R_{uv}}-1|\le2\) and the sums of optional factors have modulus one. In particular with the branch type masses \(p'_u\),
\[
          \sum_W2^{|W|}|\gamma_W|\prod_{u\in W}p'_u
                                  \le 2^{150\mu}.
\]
Incompatible types give zero and are skipped. Truncating to \(|W|\le\lceil150\mu\rceil+\ell\) has error at most \(2^{-\ell}\) at each label, since the rest of (3) has modulus one. This proof needs no independence of type indicators *within* a block; the probability of a compatible \(W\) is the displayed product because it concerns distinct blocks.

For each retained \(W\), fix its type values and factor out their exact probability. Recursively estimate the last two factors of (3) with modulus \(m/p\), current local \(L\)-th roots, and **augmented** group label \((H,\operatorname{count})\). Use absolute precision
\[
                \eta=2^{-\ell-\lceil150\mu\rceil}/D .
\]
Multiplying by the known count phase and summing over the auxiliary labels incurs at most \(D\eta\) error per original label. Then summing the support terms amplifies by at most \(2^{150\mu}\), giving at most another \(2^{-\ell}\). Sparse tables are merged without enumerating any missing labels; no assumption of small \(|G|\) is required. Average over all pivot and retained hub assignments with their nonnegative product weights. Including the hub tail, total error is at most \(3\cdot2^{-\ell}<\varepsilon\). The recursive call's algorithm provides the claimed estimate by induction on \(m\).

At \(m=1\) no pair terms remain. A block update translates the full terminal tag state by \(h_i(x)\) and multiplies by the local phase. Each such phase-weighted translation is an \(\ell_1\) and \(\ell_\infty\) isometry, each probability mixture a contraction. Trim the coefficient array after each step at pointwise error threshold \(\varepsilon/(n+1)\) as in the phased-fiber note. \(\ell_1\le1\) bounds the sparse support and \(\ell_\infty\) ensures additive errors do not multiply. For general fixed roots of unity, one may approximate each coefficient modulus to one eighth of the threshold, drop when the approximation is less than three quarters of it, and otherwise retain: discarded values have modulus less than the threshold and retained ones at least half it.

Every number of pivot, hub or support choices is \(N^{O_{m,K,\varepsilon}(1)}\) per level. The minimum accuracy passed down, and all count-state dimensions, depend only on \(m,K,\varepsilon\), not \(N\); at each recursive step the modulus loses a prime divisor. Products with fixed roots may be represented exactly by rational vectors of constant cyclotomic dimension. Probabilities in conditional branches are ratios of sums of original rational entries per block; along a fixed-depth recursion their denominators have polynomially bounded bit lengths, and summing polynomially many terms preserves polynomial bit size (or cancel the ratios using branch factors). The arithmetic and approximate trimming in the fixed cyclotomic field use ordinary polynomial bit complexity. Thus the algorithm is uniform for the promised fixed parameters and not an exact-real construction.

## 5. Scope and comparisons

At \(m=2\), arbitrary binary pair sign tables are also instances of the binary construction after one-hot reencoding. The separate binary note gives the much better accuracy exponent \(O_K((1+\log(1/\varepsilon))^2)\) for its construction without residue descent. The present proof keeps a computable but potentially much larger dependence on precision, especially for higher powers of two. It does not address growing moduli, unbounded alphabet size at fixed exponent, exponentially small relative precision, or arbitrary non-modular pair phases. The normalization and pairwise assumptions are part of the theorem; a generic quantum path sum need not have either.

[Lee–Lovett–Nareddy–Viola](https://eccc.weizmann.ac.il/report/2026/251/) study uniform-bit low-degree modular PRGs and Fourier growth; the [layered product transfer](FactorLayeredProductPRG.md) uses uniform modular PRGs for heterogeneous product laws and fixed-degree tests with quasipolynomial complexity. Here the search depends on the actual tables and actual bias law, rather than constructing a uniform test-fooling generator. The edge-packing, box and typed-tail core is the binary weighted Schur result; the residue rank calculation and recursive primary removal do not follow merely by assuming all nonzero entries over a composite modulus have inverses.

Run [verify_factor_modular_residue_descent.py](verify_factor_modular_residue_descent.py) in ordinary Python for finite exact CRT, lifting, count-phase, conditional character and residue recursion checks.
