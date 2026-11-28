# Polynomial-time relative approximation of broad Gaussian mass in supplied modular cosets

A forward distribution is given by independent integer-Gaussian residues and a supplied modular projection. We give a deterministic relative approximation scheme for the mass of a supplied coset, even when the modulus is binary encoded, composite, or much larger than the rest of the input. A local **weighted neighborhood** condition on the check graph suffices; the usual number of neighbors need not be bounded. The same integer cost that proves zero-freeness permits enumeration without paying an alphabet-size or a maximum-degree exponent. This is a counting theorem for known data and a specified coset, not an inference algorithm.

## 1. Statement

Let \(q\ge2\) be an integer, \(H\) a supplied integer matrix with \(n\ge1\) columns, and let
\[
 C=\{u\in(\mathbb Z/q)^n:Hu=0\bmod q\},\qquad
 C^\perp=\{x:x\cdot u=0\bmod q\ \forall u\in C\}.
\]
The check graph \(G\) on \([n]\) joins two columns if they are both nonzero modulo \(q\) in some row of \(H\). No assumption of field structure, freeness, bounded graph treewidth, or a prime-factor representation of \(q\) is made. Let \(X_i\) be independent residues of centered integer Gaussians with rational input heat parameters \(t_i>0\); this means Fourier coefficients
\[
 \widehat p_i(k)=
 \frac{\sum_{a\in\mathbb Z}e^{-t_i(k+qa)^2}}
      {\sum_{a\in\mathbb Z}e^{-t_iq^2a^2}}.
\tag{1}
\]
Equivalently the unwrapped Gaussian masses are proportional to \(e^{-\pi j^2/s_i^2}\) where \(s_i^2=q^2t_i/\pi\). The model includes a fully specified affine forward projection whose dual constraint module is declared by these checks. The coset is supplied by any representative \(v\in(\mathbb Z/q)^n\). We want
\[
 P=\Pr[(X_1,\ldots,X_n)\in v+C^\perp].
\tag{2}
\]

**Theorem.** Put \(\ell_i=\lfloor t_i/2\rfloor\), \(b_i=2^{-\ell_i}\). If
\[
 \max_{i\in[n]}\ \sum_{j\in N[i]} b_j\le 2^{-10},
\tag{3}
\]
where \(N[i]\) includes \(i\), then for any rational \(0<\epsilon<1\) there is a deterministic algorithm returning a rational \(\widetilde P\) with \(|\widetilde P/P-1|\le\epsilon\) in time polynomial in the input bit length and \(1/\epsilon\). The polynomial exponent is absolute; neither \(q\) nor the maximum degree of \(G\) is a fixed parameter. The algorithm does not factor \(q\).

For example, if the maximum degree is \(\Delta\), a sufficient uniform width is \(t_i\ge2\lceil 10+\log_2(\Delta+1)\rceil\). Condition (3) can also permit comparatively narrow sites adjacent to many sufficiently wide sites, or high-degree components where all local sums remain bounded. It is a promise; the algorithm below only computes binary exponents, not the expanded denominators of all \(b_i\). In particular a huge input \(t_i\) does not force a correspondingly huge intermediate coefficient.

The proof applies more generally to supplied one-coordinate laws whose Fourier weights can be evaluated in polynomial bit time to a requested absolute precision and satisfy \(|\widehat p_i(k)|\le3e^{-t_i |k|_q^2}\) off zero, with \(\widehat p_i(0)=1\) and positive mass in (2). Here \(|k|_q\) is the magnitude of a shortest integer representative, using one fixed representative at an even-modulus tie.

## 2. Entire polynomial with a weighted zero-free disk

Fourier orthogonality gives \(P=Z_{[n]}(1)/|C|\), where
\[
 Z_U(z)=\!\!\sum_{\substack{u\in C\\\operatorname{supp}u\subseteq U}}\!
     z^{E(u)}\prod_{i:u_i\ne0}a_i(u_i),\qquad
 E(u)=\sum_i\ell_i|u_i|_q^2,\qquad
 a_i(k)=e^{-2\pi i kv_i/q}\widehat p_i(k).
\tag{4}
\]
Use the Fourier transform with the positive sign for the expectation; the minus sign in the phase corresponds to testing the specified coset. We always extend assignments by zero outside \(U\). For (1), when \(k\ne0\) and \(t_i\ge1\),
\[
 |a_i(k)|\le 3e^{-t_i |k|_q^2}.
\tag{5}
\]
Indeed both half-line strands of the residue class are bounded term by term by magnitudes \(|k|_q+qa\) for \(a\ge0\), and \(2\sum_{a\ge0}e^{-t_iq^2a^2}<3\). The normalizing denominator is at least one. From (3) each \(\ell_i\ge10\). For \(|z|\le2\),
\[
 \sum_{k\ne0}|a_i(k)z^{\ell_i|k|_q^2}|
 \le 6\sum_{m\ge1}2^{-\ell_i m^2}
 \le 7b_i=:A_i.
\tag{6}
\]
Here \(t_i\ge2\ell_i\) and \(e^{-2\ell_i}\,2^{\ell_i}\le2^{-\ell_i}\). The estimate charges a constant cost for summing all \(q-1\) nonzero characters. Let \(A_*=\max_i\sum_{j\in N[i]}A_j\le7/1024<1/32\).

Any nonzero assignment satisfying all checks splits into independent connected components of its support in \(G\). Indeed a row's nonzero coordinates in the support form a clique; if they are nonempty they all belong to one component. Thus each component with zeros elsewhere satisfies the checks, and a collection of disjoint pairwise nonadjacent components can be combined. For a nonempty connected set \(\gamma\), let \(w(\gamma)\) be the sum of the terms of (4) with support exactly \(\gamma\). By (6),
\(|w(\gamma)|\le\prod_{j\in\gamma}A_j\) throughout the disk. These weights are unchanged when the allowed set \(U\) shrinks as long as it still contains \(\gamma\).

We show by induction on allowed sets that every \(Z_U\) is nonzero on this disk, and for \(i\in U\)
\[
 \left|\frac{Z_U}{Z_{U\setminus\{i\}}}-1\right|\le4A_i.
\tag{7}
\]
The exact component-deletion recurrence is
\[
 Z_U=Z_{U\setminus\{i\}}+
 \sum_{\substack{\gamma\subseteq U\ {\rm connected}\\ i\in\gamma}}
       w(\gamma)Z_{U\setminus N[\gamma]}.
\]
Here \(N[\gamma]\) is the union of closed neighborhoods. By deleting vertices successively and using induction, the absolute value of the ratio of the last polynomial to \(Z_{U\setminus\{i\}}\) is at most \(\prod_{j\in N[\gamma]\setminus\{i\}}(1-4A_j)^{-1}\). Its logarithm is bounded by \((32/7)\sum_{j\in N[\gamma]}A_j\le|\gamma|/7\), since \(4A_j\le1/8\). The ratio is therefore bounded by \(2^{|\gamma|}\).

For connected sets of size \(r\) containing \(i\),
\[
 \sum_{\gamma} \prod_{j\in\gamma}A_j
       \le A_i\, 4^{r-1} A_*^{r-1}.
\tag{8}
\]
Each set has a rooted ordered spanning tree. There are at most \(4^{r-1}\) shapes with \(r\) vertices. For each shape, allow even repeated graph vertices, assign root \(i\), and sum the product of vertex weights; recursive summation from the leaves gives at most \(A_i A_*^{r-1}\). Counting repeated assignments only enlarges the sum. Thus (7) follows from
\(\sum_{r\ge1}2^rA_i(4A_*)^{r-1}\le2 A_i/(1-8A_*)<4A_i\).
The base is \(Z_\varnothing=1\), and \(4A_i<1\) proves nonvanishing as well.

Consequently the analytic log branch vanishing at zero satisfies
\(\sup_{|z|\le2}|\log Z_U(z)|\le\sum_{i\in U}-\log(1-4A_i)\le n\).
Indeed telescope ratios (7) along vertex deletions and use their absolutely convergent log series. Cauchy's bound now gives
\[
 \left|\log Z_{[n]}(1)-\sum_{k=1}^L[z^k]\log Z_{[n]}(z)\right|
      \le n\,2^{-L}.
\tag{9}
\]
All coefficients of \(Z_U\) are real by pairing \(u\) with \(-u\); the tie on an even modulus does not change the cost. Along the real segment the log branch is real because \(Z_U(0)=1\) and there are no zeros. For (1), (2) is positive directly because every coordinate law has full support.

## 3. Computing the needed coefficients in bit-polynomial time

Use the cutoff \(L=\lceil\log_2(8n/\epsilon)\rceil\) (computed using binary integers). For each vertex set \(W\), let
\[
 B_W(z)=\sum_{S\subseteq W}(-1)^{|W\setminus S|}\log Z_S(z).
\tag{10}
\]
Summing these gives \(\log Z_{[n]}\) by Boolean inversion. Two cancellations make this useful. First \(B_W=0\) when \(W\) is disconnected, since \(Z_S\) factors over the components of \(W\) and the alternating sum of each individual component logarithm is zero. Second \(B_W\) has no term of degree below \(\sum_{i\in W}\ell_i\). To see this, expand the formal log of \(1+(Z_S-1)\). Every resulting product has a union of supports \(J\subseteq S\), and alternating over \(S\) kills it unless \(J=W\). Its total degree then charges at least \(\ell_i\) for each vertex of \(W\). The analytic and formal log have the same coefficients near zero.

We can enumerate the connected \(W\) with \(\sum_{i\in W}\ell_i\le L\) in \(n^{O(1)}2^{O(L)}\) bit operations, even if degrees are large. Enumerate rooted ordered tree shapes of at most \(L\) nodes (at most \(4^L\) up to a harmless constant), assign graph vertices along a rooted prefix, allow repeats for this enumeration, and stop a prefix when its cost exceeds \(L\). Keep the distinct vertex sets from completed embedding trees with no repetitions. Every desired connected \(W\) has such a spanning tree. For any given shape or a rooted prefix, the sum of the weights \(\prod_j b_j\) over all embeddings with any root is at most \(n\): assign a root, then use \(\sum_{u\in N(i)} b_u\le2^{-10}\) for each child as in (8). Each prefix of cost at most \(L\) has weight at least \(2^{-L}\), hence there are at most \(n2^L\) such prefixes per shape/prefix length. Trying all graph neighbors at each step incurs only another polynomial factor. Integer costs and their comparisons use binary \(\ell_i\), including when \(\ell_i\gg L\).

For every retained \(W\), sum the at most \(2^L\) subsets in (10). For a subset \(S\), enumerate partial assignments of cost at most \(L\) using shortest integer representatives. The total number of complete assignments, and likewise of each prefix length, is at most
\[
 2^L\prod_{i\in S}\sum_{k\in\mathbb Z}2^{-\ell_i k^2}
 \le 2^{O(L)},
\tag{11}
\]
by multiplying the weights \(2^{-E}\); for a prefix simply use its own shorter product. Each next integer is between \(-\sqrt L\) and \(\sqrt L\), with canonical representatives enforced. Check \(Hu=0\bmod q\) by ordinary sparse arithmetic. This yields \(Z_S\) through degree \(L\), including constant coefficient 1. Compute its truncated logarithm formally, and add the signed contributions. We do not compute the degree of the full polynomial, the entire code, or any exponentially long list of \(q\)-characters.

For explicit bit control, approximate every used scalar \(a_i(k)\) by a complex dyadic rational to \(B\) bits of absolute accuracy. In (1) a requested \(B\)-bit accuracy needs only \(O(\sqrt{B+1})\) shortest terms in each strand because \(t_i\ge1\); the small tails are geometric after truncation. Rational exponents of huge size can be discarded if the exponential is below the target precision. The phase root of unity is computed by reduction mod \(q\) followed by standard high-precision evaluation of the exponential. These operations are polynomial in \(B+\log q\) and the supplied rational lengths. Only a polynomial number of them are needed. For any \(S\), there are at most \(2^{O(L)}\) terms per truncated coefficient, each a product of at most \(L\) factors of absolute value at most 1. Expanding the formal log as \(\sum_{j=1}^L(-1)^{j+1}(Z_S-1)^j/j\) shows a crude \(2^{O(L^2+L\log(L+1))}\) coefficient and error-amplification bound. This follows by expanding products with at most \(L\) coefficients, allowing at most \((L+1)^L\) index choices, and using the product-difference inequality on that many factors. Computing these truncated series need not enumerate the expansion; it uses \(O(L^3)\) operations per subset. Since the number of subsets being summed is \(n^{O(1)}2^{O(L)}\), choosing \(B\) a sufficiently large constant times \(L^2+L\log(L+1)+\log(n/\epsilon)\) yields total log-evaluation error at most \(\epsilon/8\). Intermediate dyadic lengths are polynomial (the divisions are by integers at most \(L\)); retaining exact rational arithmetic after the scalar approximations is one option. Take the real part at the end.

Finally \(|C|\) is computed with integer Smith normal form of \(H\), for example by [Kannan–Bachem](https://epubs.siam.org/doi/abs/10.1137/0208040). For its \(r\) nonzero integer invariant factors \(d_j\), \(|C|=q^{n-r}\prod_{j=1}^r\gcd(q,d_j)\); this is valid modulo composite \(q\) because the unimodular operations remain invertible. Exponentiate the approximated real log and divide by \(|C|\), to one more \(\epsilon/4\) of relative accuracy. The bound \(|\log Z_{[n]}(1)|\le n\) and \(\log|C|\le n\log q\) ensure polynomial output length. Equation (9) then proves the relative error. Because \(L=O(\log(n/\epsilon))\), every displayed enumeration bound is polynomial in input length and \(1/\epsilon\), with no factor \(q^{\Omega(1)}\) or \(\Delta^{\Omega(\log(n/\epsilon))}\).

## 4. Scope and prior comparison

This is a zero-free approximation argument in the established style of [Barvinok](https://arxiv.org/abs/1503.07463), [Patel–Regts](https://arxiv.org/abs/1607.01167), and [Helmuth–Perkins–Regts](https://arxiv.org/abs/1806.11548). The closest specific predecessor is [Barvinok–Regts, *Weighted counting of solutions to sparse systems of equations*, Thm. 1.6, §2.4 and §5](https://sites.lsa.umich.edu/barvinok/wp-content/uploads/sites/1434/2025/05/linear.pdf), which already treats composite cyclic congruences with complex **one-weight-per-nonzero-coordinate** factors and sparse check matrices. Its stated smallness and runtime have modulus/cardinality dependence, and it is not claimed here that its degree dependence is worse in that plain setting. The change here is the Gaussian-type spectral energy grading, with a local weighted neighborhood test that controls both the analytic zero-free disk and the actual low-energy enumeration. It handles binary-encoded \(q\), character-dependent coefficients and phases, variable widths, and possibly growing degrees in one polynomial bit bound. Compare also [Barvinok's external-field zero-free theorem](https://arxiv.org/abs/2608.03687) for soft Lipschitz interactions on a biased Boolean cube; it is not a hard modular-check theorem with a binary-encoded alphabet. No zero-free formalism, Fourier identity, or connected-subset inversion is claimed as new.

For a simple comparison with exact interfaces, take \(H\) to be consecutive difference checks, so \(C=\{(a,\ldots,a):a\bmod q\}\) and the check graph is a path. Then (2) is the distribution of a given modular sum. The universal exact tensor of the sum relation has interface dimension \(q\) across any nontrivial cut, whereas the above forward approximation, for broad supplied Gaussian laws, needs only a polynomial in \(\log q\). This is a comparison at a given numerical law, not an exact tensor-rank improvement or a claim about the difficulty of every particular instance.

No arbitrary widths, unknown inputs, search or reconstruction task, or deployed parameters are addressed. The cutoff and checker are only for fully specified forward-law probabilities.
