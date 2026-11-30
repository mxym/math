# The joint integer-linear projection of the local-square table

For the square-residue tables at [7b622856](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md), the exact intersection can have a unique integer in the balanced window. This note determines what remains if one keeps only the joint integer-linear lattice of the local choices. The projection is one congruence of modulus at most 24, even with sharp integer bounds on all quotient variables. No closeness-to-a-factor promise enters this calculation.

## 1. The specific relaxation

Let \(N\) be odd. For each selected prime power \(Q_\ell=\ell^{e_\ell}\), write
\[
 R_\ell=\{r\in[0,Q_\ell-1]\cap\mathbb Z:r^2-4N
                   \text{ is a square modulo }Q_\ell\},
 \qquad r_\ell^0=(N+1)\bmod Q_\ell .
\]
The anchor is always allowed, since \((N+1)^2-4N=(N-1)^2\). Form the joint affine integer lattice
\[
 \sum_{r\in R_\ell} y_{\ell,r}=1,\qquad
 s=\sum_{r\in R_\ell}r\,y_{\ell,r}+Q_\ell t_\ell
 \quad\text{for all }\ell,\qquad y_{\ell,r},t_\ell\in\mathbb Z .
 \tag{1}
\]
This drops nonnegativity and the Boolean constraint on the selectors only. In the original model, a nonnegative integer row summing to 1 is an actual one-hot choice. Here it need not be.

Assume \(e_2\ge5\) if 2 occurs and \(e_3\ge2\) if 3 occurs. Other exponents may be any positive integers. The integer projection of (1) onto \(s\) is exactly
\[
                          s\equiv N+1\pmod g,\qquad
 g=\prod_{\ell} g_\ell,\qquad
 g_\ell=
 \begin{cases}
  4,&\ell=2,\quad N\equiv1\bmod4,\\
  8,&\ell=2,\quad N\equiv3\bmod4,\\
  3,&\ell=3,\quad N\equiv2\bmod3,\\
  1,&\text{otherwise}.
 \end{cases}                                                     \tag{2}
\]
Only selected primes occur in the product. Thus \(g\le24\).

In fact, put \(A=\lceil2\sqrt N\rceil\), \(U=\lfloor3\sqrt N\rfloor\),
and \(V_\ell=\lfloor U/Q_\ell\rfloor\). If \(V_\ell\ge Q_\ell-1\) for each selected row, adding \(A\le s\le U\) and \(0\le t_\ell\le V_\ell\) still leaves exactly the intersection of (2) with the window. This extra condition holds for all sufficiently large \(N\) for the pinned panel, since \(Q_\ell\le L^{128}\) and \(U\) grows on the scale \(2^{L/2}\). The projection then contains at least \(\lfloor(U-A+1)/24\rfloor\) integers.

## 2. Proof of the projection

For a row, the weighted sums with integer coefficients summing to 1 form
\(r_\ell^0+d_\ell\mathbb Z\), where \(d_\ell=\gcd\{r-r_\ell^0:r\in R_\ell\}\). This follows by eliminating \(y_{\ell,r_\ell^0}\) and applying the integer gcd characterization of linear combinations. The quotient term changes the projection to \(r_\ell^0+\gcd(d_\ell,Q_\ell)\mathbb Z\). The rows are independent given \(s\), their moduli are powers of distinct primes, and the same integer \(N+1\) is an anchor in every row. Thus it remains to compute the row gcds.

For any unit \(u\bmod Q_\ell\), the residue
\[
                  r=u+Nu^{-1}\bmod Q_\ell
\]
is allowed, because its discriminant is \((u-Nu^{-1})^2\). For \(\ell\ge5\), these residues are not all equal modulo \(\ell\): if their common value were \(r_*\), the polynomial \(u^2-r_*u+N\) over \(\mathbb F_\ell\) would vanish on all \(\ell-1>2\) nonzero elements. Thus \(\gcd(d_\ell,Q_\ell)=1\). This includes \(\ell\mid N\).

For \(\ell=3\) and \(N\equiv0,1\bmod3\), the two unit choices already have distinct residues modulo 3. If \(N\equiv2\bmod3\), the only possible residue is \(r\equiv0\bmod3\): \(r^2-4N\equiv r^2+1\bmod3\) is a square only in that case. Conversely both \(r=0\) and \(r=3\) lift to allowed residues at the full modulus, since their discriminants are \(1\bmod3\) and the roots lift by the elementary simple-root Hensel lemma. The exact row gcd with the modulus is therefore 3.

For \(\ell=2\), every allowed \(r\) is even: an odd \(r\) would give \(r^2-4N\equiv5\bmod8\), not a square. An integer representative \(y\) of a modular square root is then also even. Put \(u=(r+y)/2\), \(v=(r-y)/2\); these are odd because \(uv\equiv N\bmod 2^{e_2-2}\). Consequently \(r=u+Nu^{-1}\bmod 2^{e_2-2}\), which controls residues through modulus 8 by the exponent condition. For odd \(u\),
\[
                u+Nu^{-1}-(N+1)=\frac{(u-1)(u-N)}{u}.
\]
Read this identity in the 2-adic integers or modulo a power of 2. When \(N\equiv1\bmod4\) the numerator is divisible by 4, and \(u=3\) attains valuation exactly 2. When \(N\equiv3\bmod4\) the factors include one multiple of 4 and one even factor, so the numerator is divisible by 8; \(u=5\) attains valuation exactly 3. The chosen equality cases give allowed residues via the full-modulus unit formula. This establishes both exact row gcds.

These arguments also show that each \(R_\ell\) has at least two distinct representatives in the stated exponent ranges, so \(1\le d_\ell\le Q_\ell-1\). Fix \(s\) satisfying (2). The additional restriction needed to lift it is just \(Q_\ell t_\ell\equiv s-r_\ell^0\bmod d_\ell\). It is solvable and the solution set is a single residue class modulo \(d_\ell/g_\ell\), which is no larger than \(Q_\ell-1\). Hence at least one solution lies within \(0\le t_\ell\le V_\ell\) by the stated length bound. The remaining integer weighted-sum equation then has a solution as at the start of the proof. This proves the bounded variant.

## 3. What this checks about a joint lattice or Coppersmith proposal

The gcd computations and the affine equations have polynomial bit size in the explicit table encoding. However, a candidate in their projected lattice need not be a solution of the local tables. The theorem is an exact assertion about the affine closure (1), not about the shortest vector of an embedding that enforces additional constraints. In particular:
 
- If the selectors were kept integral with \(\sum_{\ell,r}y_{\ell,r}^2\) forced equal to the number of rows, each sum-one row would indeed be one-hot. Equality follows from the elementary identity that an integral vector of squared norm 1 has just one nonzero entry, which must be \(+1\) here. Computing that constrained minimum or showing a sufficient approximation gap is extra work not furnished by (1) or by uniqueness of \(s\).
- A direct **monic univariate** substitution into a small-root theorem is a different construction. For the full pinned panel, suppose a monic polynomial of degree \(d\) is required to vanish modulo \(Q_\ell\) on *every member of each row*, and the CRT product is \(M=\prod_\ell Q_\ell\). For \(\ell\ge5\), the unit parametrization above supplies at least \((\ell-1)/2\) distinct reduced roots, since each fiber satisfies a quadratic over the field. Taking a prime in \((B/2,B]\), with \(B=L^{32}\), gives \(d=\Omega(B)\). The bound \(\log M\le4\pi(B)\log B=O(B)\) then gives \(M^{1/d}=O(1)\); the usual [univariate small-root radius](https://doi.org/10.1007/3-540-68339-9_14) does not cover the entire window of width \(2^{\Theta(L)}\). This argument concerns that row-wise polynomial and the sufficient radius, not an impossibility for other polynomials, shifted intervals, multivariate lattices, or nonlinear cross-row constraints.

[Hittmeir, §5](https://arxiv.org/html/2205.10074v2#S5) retains explicit discrete choices in a multiple-choice subset-sum formulation; this affine calculation does not contradict that equivalence. A separate exact calculation for an explicit bit/selector moment relaxation is [the degree-two moment-gap note](local-square-degree-two-moment-gap.md). Neither computation claims a lower bound for general integer factorization or implements a search for factors.

**Finite checks.** Enumerating modular squares and the allowed \(r\)'s directly gives 1,980 exact row-gcd checks for odd \(N=1,3,\ldots,179\), on primes \(2,3,5,7,11,13\) with exponent ranges \(5{:}9,2{:}5,1{:}4,1{:}3,1{:}3,1{:}3\) respectively, inclusive. The measured gcd always equals (2). For the simultaneous projection no numerical lattice reduction is used: the row gcd and bounded quotient arguments are exact.
