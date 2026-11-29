# Bernstein tails and an explicit precision bound for fermionic occupation marginals

**Theorem.** Let \(H\) be a count of specified occupation violations after arbitrary active fermionic Gaussian evolution, on a product of parity-commuting local states of width at most \(b\), as in [the occupation-marginal theorem](FactorOccupationMarginalConcentration.md). Write \(\mu=\langle H\rangle\). There are constants \(C_b,c_b>0\) such that for every \(t\ge0\),
\[
   \Pr(|H-\mu|\ge t)\le C_b
      \exp\!\left[-c_b\min\left\{\frac{t^2}{1+\mu},\,t\right\}\right].
\tag{1}
\]
In particular the probability of zero violations is at most \(C'_b e^{-c'_b\mu}\). Independent Bernoulli occupations, already at width one for mixed local states, show the order of the exponent in \(\mu\) cannot be uniformly improved. Even pure width-two products of \(\sqrt{1-p}|00\rangle+\sqrt p|11\rangle\) with one queried mode per block give the same example.

For fixed width \(b\) and fixed nonnegative tolerated count \(\ell\), additive accuracy \(0<\eta<1\) is achieved by an explicit deterministic bit algorithm in time
\[
    (\text{input size}+2)^{\,O_{b,\ell}(1+\log(1/\eta))}
    \operatorname{poly}(1+\log(1/\eta)).
\tag{2}
\]
In particular inverse-polynomial accuracy is quasipolynomial time, and fixed accuracy remains polynomial. The result concerns arbitrary specified subsets of modes and value choices, but not relative accuracy, sampling the entire distribution, or general P versus BQP.

The two changes from the preceding theorem are a square-root bound on two-defect **creation** (rather than a linear predecessor count) and an integer-spectrum polynomial with exact zeros for the first \(O(\log(1/\eta))\) rejected counts.

## 1. Square-root growth for a fermion pair creation

In fermionic Fock space let \(B^\dagger_\omega\) be exterior multiplication by a two-form \(\omega\) (our normalized coefficients are on increasing pairs of orthonormal modes). On the \(m\)-particle sector,
\[
      \|B^\dagger_\omega\|\le \sqrt{(m+2)/2}\,\|\omega\|_2 .
\tag{3}
\]
For completeness choose a one-particle unitary basis in which the complex skew array of \(\omega\) is a sum of independent pairs with nonnegative singular weights \(\lambda_j\), so \(\omega=\sum_j\lambda_j e_{2j-1}\wedge e_{2j}\). This unitary congruence form follows inductively: for a skew matrix \(A^T=-A\) use the antilinear map \(T x=A\overline x\). Then \(T^2=-AA^\dagger\). At a positive eigenvalue \(\lambda^2\) of \(AA^\dagger\), a unit eigenvector \(x\) is orthogonal to \(Tx/\lambda\) by skewness, this pair is orthonormal, and \(T\) preserves their span and its orthogonal complement. Recur on the complement; zero eigenvalues are the kernel. Equivalently this is the usual skew unitary-congruence normal form.

For an output occupation configuration with \(m+2\) particles, at most \((m+2)/2\) complete canonical pairs can be deleted to produce predecessor configurations. Cauchy–Schwarz over these predecessors, followed by summing over destination configurations, bounds its full squared norm by \((m+2)\sum_j\lambda_j^2/2\) times the input squared norm. Indeed for any fixed pair, adding it when unoccupied maps each configuration to at most one destination. This proves (3) and is invariant under the one-particle basis change. Orthogonal compressions, in particular allowing at most one defect at each site in such a space, cannot increase this bound.

## 2. Apply the pair bound to occupation-count transfers

We use the normalized local covariance frame of the occupation-marginal proof. For a pure definite-parity product, its one-particle occupation is \(P=\operatorname{diag}(p_a)\) with \(0\le p_a\le1/2\), and its anomalous one-particle means vanish. Let \(d=Aa+B a^\dagger\) be the pulled-back queried modes, \(H=\sum d^\dagger d\), and \(H=cI+d\Gamma(h)+L\) with \(L\) the pairing Majorana quadratic. Denote its real skew coefficient by \(\kappa\). Equation (6) of the occupation-marginal proof gives
\[
 \|hP^{1/2}\|_F^2+\|\kappa\|_F^2\le C\mu,\qquad
 \|h\|_{\rm op}+\|\kappa\|_{\rm op}\le C .
\tag{4}
\]
For the second active bound write the creation array as the skew part of \(A^\dagger B\), of operator norm at most 2, and substitute \(a=(c_{\rm first}+i c_{\rm second})/2\) and its adjoint. The resulting pair array is a sum of constant-many transposes/conjugations and compositions with fixed-norm real-to-complex coordinate maps, so its operator norm is bounded by a constant. The same coordinate observation gives the Frobenius bound already used there. These constants are independent of the number of queried modes.

Let \(E_{\le m}\) be the projection onto product-reference sectors with at most \(m\) excited blocks, where each local excitation is the complement of its reference ray. The strengthened transfer estimate is
\[
   \|(H-\mu)E_{\le m}\|
      \le C_b\big( \sqrt{(m+1)\mu}+m+1\big).
\tag{5}
\]
Here are the details, in particular which parts use which norm. Use the relative parity convention of the occupation-marginal proof, so an odd defect is a local excitation of the parity opposite to its own reference. Physical prefix signs of odd reference factors become a fixed diagonal sign gauge in the one-particle coefficient arrays; this leaves (4) unchanged.

For the transfer creating **two** excited sites, fix the set of spectator even-relative defects and represent all odd defects in the fermionic exterior space of the direct sum of the local odd defect spaces. The subspace with at most one odd defect in each site is the physical support subspace; prefix signs are the usual exterior signs. Only reference-to-odd components on two **distinct previously unexcited** sites contribute. Thus the transfer is the compression of an exterior pair creation to that hard-core subspace. For the number-preserving \(a_i^\dagger a_j\) terms its ordered creation array is \(U_+ h_{\rm off} U_-^T\), with onsite/spectator entries omitted; the local vector maps have columns \(a_a^\dagger\psi_j\) and \(a_a\psi_j\). Since \(U_+\) is a contraction and the local Gram of \(U_-\) is the real diagonal array \(P\),
\[
   \|U_+h_{\rm off}U_-^T\|_F\le\|h_{\rm off}P^{1/2}\|_F .
\]
Antisymmetrizing into increasing-pair coefficients costs only a constant. For an active Majorana term the corresponding array is, up to fixed factors, \(W\kappa_{\rm off}W^T\) with \(W\) local columns \(c_a\psi_j\) and \(\|W\|_{\rm op}\le\sqrt{2b}\). Its Frobenius norm is \(O_b(\|\kappa\|_F)\). In both cases the compression removes attempts to create either odd defect on an already occupied site. The even spectator sectors are orthogonal and so the bounds combine by maximum over them. Apply (3) at odd-defect count at most \(m\), and (4): the \(+2\) norm is \(O_b(\sqrt{(m+1)\mu})\). This improves the earlier predecessor count for an arbitrary two-defect array by using the exterior algebra.

The transfer creating **one** excited site from an onsite term has square sum on a fixed support bounded by \(O_b(\|hP^{1/2}\|_F^2+\|\kappa\|_F^2)\), by the preceding paper's annihilation-weighted onsite estimate and the block-size bound for active onsite coefficients. At most \(m+1\) predecessor supports gives \(O_b(\sqrt{(m+1)\mu})\). The offsite \(+1\) term with an old site staying excited instead uses the **operator** norm of the coefficient array. On each fixed starting support form the array of vectors obtained by projecting a local creation/annihilation operator or Majorana at an old site back onto that support. The square sum over at most \(2bm\) indices is \(O_b(m)\) times the input squared norm. Group by the target new site; its whole-site prefix parity is a common norm-one operator, and the local target map has norm at most 1 for a creation/annihilation array or \(\sqrt{2b}\) for a Majorana array. The Hilbert-space-valued multiplication by \(h\), its transpose, or the active array \(\kappa\) therefore bounds the output square sum by \(O_b(m)(\|h\|_{\rm op}+\|\kappa\|_{\rm op})^2\). This is the same single-array argument for the passive part as before, now also applied to the active part. The predecessor factor \(\sqrt{m+1}\) and (4) give \(O_b(m+1)\), with no factor \(\sqrt\mu\).

For fixed support, all means on unexcited sites cancel; restriction of the quadratic to at most \(bm\) modes has norm \(O_b(m)(\|h\|_{\rm op}+\|\kappa\|_{\rm op})\) by the one-particle normal form. The corresponding subtracted means obey the same bound. Remaining size-preserving swaps of relative-odd defects are compressed number-preserving second quantizations with one-particle coefficient \(U_+h_{\rm off}U_+^\dagger-U_-h_{\rm off}^TU_-^\dagger\) or \(iW\kappa_{\rm off}W^\dagger\); the same CAR sign argument as in the preceding paper applies, and their norm is \(O_b(m)\) by (4). Negative shifts are adjoints. A fixed shift maps different input size sectors to orthogonal output size sectors, so summing the five shift norms gives (5).

It follows by iteration from the product reference \(\psi\) in zero excitation sector that for each integer \(s\ge1\)
\[
   \|(H-\mu)^s\psi\|\le
           [C_b'(\sqrt{s\mu}+s)]^s .
\tag{6}
\]
Each step can increase the sector count by at most two; bound each of the \(s\) factors by their largest scale in (5). Its square is the \(2s\)-th spectral moment. Markov's inequality with \(s\) of order \(\min\{t^2/(1+\mu),t\}\) yields (1): choose a sufficiently small multiple, so the moment-root bound in (6) is at most \(t/2\). If this multiple is below 1, the asserted bound holds by increasing the prefactor. For mixed parity-commuting local states, use the local same-parity purification of the preceding proof, of width at most \(2b+1\); the count distribution is unchanged. The bounds depend only on that width.

More generally the transfer proof applies to any quadratic in a product's diagonal covariance frame, taking \(\mu\) in the square-root term of (5) to be a constant times \(\|hP^{1/2}\|_F^2+\|\kappa\|_F^2\), and restoring \(\|h\|_{\rm op}+\|\kappa\|_{\rm op}\) in the linear term. The connection of these two resources to the **same** mean comes from the positive occupation-count representation and is special to the current readout.

## 3. Precision-explicit polynomial on the integer count spectrum

Let \(\eta\) be the specified error and \(m\ge\ell+1\) be an integer of order \(1+\log(1/\eta)\), with a fixed sufficiently large additive constant. Compute \(\mu\) in the original coordinates and reject to zero if \(\mu>K_0 m\), where \(K_0\) is a sufficiently large fixed constant depending on \(b,\ell\). This follows from (1) with \(t=\mu-\ell\): for \(\mu\ge2\ell+2\) the exponent is at least a constant times \(\mu\). The remaining cases have \(\mu\le K_0m\). There is a fixed \(a>0\) such that there
\[
     \mathbb E e^{aH}\le e^{2a(\mu+1)}+C_b''
          \le C_b'''\exp(C_0m).
\tag{7}
\]
Indeed for \(x\ge2(\mu+1)\), (1) gives \(\Pr[H\ge x]\le C_b e^{-c_b x/2}\), so integrate the tail with \(0<a<c_b/2\), bounding the lower portion by \(e^{2a(\mu+1)}\).

Set \(s_0=\ell+m+1\) and \(R=K s_0\) for a fixed large integer \(K\) to be chosen below. For each \(q=0,\dots,\ell\) let
\[
 \mathcal L_q(x)=\prod_{\substack{0\le j\le\ell\\ j\ne q}}
               \frac{x-j}{q-j},\qquad
 \mathcal Z_q(x)=\prod_{j=1}^m
               \frac{x-(\ell+j)}{q-(\ell+j)}.
\]
Use a Chebyshev polynomial \(T_d\) with \(d\) chosen as a fixed constant times \(m\), and define
\[
 f_q(x)=\mathcal L_q(x)\mathcal Z_q(x)
     \frac{T_d\big((R+s_0-2x)/(R-s_0)\big)}
          {T_d\big((R+s_0-2q)/(R-s_0)\big)},\qquad
 f_*(x)=\sum_{q=0}^{\ell} f_q(x).
\tag{8}
\]
On integers \(x=0,\dots,\ell\), \(f_*(x)=1\) by Lagrange interpolation and normalization. On the next \(m\) positive rejected integers it vanishes **exactly**. These first \(m\) zeros are important for the degree bound.

Here are explicit bounds enabling a choice \(m,d,R=O_{b,\ell}(1+\log(1/\eta))\). On \([s_0,R]\), \(|\mathcal Z_q(x)|\le(eR/m)^m\), using the denominator product at least \(m!\). Also \(|\mathcal L_q(x)|\le C_\ell(1+R)^\ell\), and the Chebyshev numerator is at most 1 in modulus. At \(q\), its argument is at least \(1+1/K\), since \(s_0-q\ge m+1\) and \(s_0\le2m\). Hence the denominator is at least \(\tfrac12 e^{c d/\sqrt K}\), using \(T_d(y)=\cosh(d\operatorname{arcosh}y)\) for \(y\ge1\). Take
\[
      d=\lceil B_\ell\sqrt K(1+\log K)\,m\rceil
\]
with sufficiently large fixed \(B_\ell\). The logarithms of the two polynomial prefactors on that interval are at most \(O_\ell((1+\log K)m)\); this also absorbs \(\log m\) from the fixed-degree Lagrange factor. Thus \(|f_q(x)|\le e^{-5m}\) there, enlarging \(B_\ell\) as necessary.

For \(x\ge R\), drop the denominator, which is at least 1, and use
\[
 |\mathcal Z_q(x)|\le(ex/m)^m,\quad
 |\mathcal L_q(x)|\le C_\ell(1+x)^\ell,\quad
 \big|T_d((R+s_0-2x)/(R-s_0))\big|\le(9x/R)^d .
\]
The last inequality follows from \(|T_d(y)|\le(2|y|+1)^d\) for \(|y|\ge1\) and \(R\ge2s_0\). At \(x=R\) the logarithm of this upper bound is \(O_\ell(\sqrt K(1+\log K)m)\), and the additional growth is at most \((m+d+\ell)\log(x/R)\) for \(x\ge R\), with a fixed constant absorbed into the \(x=R\) bound. As \(\sqrt K(1+\log K)/K\to0\), choose \(K\) so large that the prefactor logarithm and \(m+d+\ell\) are each at most \(aR/4\) for all \(m\ge\ell+1\). Then \(\log(x/R)\le x/R\) gives \(|f_q(x)|\le e^{a x/2}\) on the tail. Increase this same fixed \(K\), if necessary, so that (7) makes the tail expectation
\[
    \mathbb E\big[|f_q(H)|\,1_{H>R}\big]\le
       e^{-aR/2}\mathbb E e^{aH}\le e^{-5m}.
\]
These choices are compatible: all constants from the interval estimate change at most as the displayed \(\sqrt K(1+\log K)\), sublinear in \(K\). The total error of \(\langle f_*(H)\rangle\) for the accepted-count probability is therefore at most \(2(\ell+1)e^{-5m}\). This proves the claimed precision control, with any additional fixed numerical margin.

The polynomial (8) has exact rational coefficients of bit size polynomial in \(m\), by the ordinary Chebyshev recurrence with rational affine argument and its rational evaluation at \(q\). Its degree is \(O_{b,\ell}(m)\). Expanding the needed powers of the same Majorana quadratic in the original coordinates costs \((\text{input size}+2)^{O_{b,\ell}(m)}\) terms; every word's expectation is a product of fixed-dimensional local traces. Exact rational input can use common denominators, or ordinary exact arithmetic with polynomial bit lengths per word and within the displayed total bound. With computable gate and local state entries, termwise errors can be controlled by increasing the requested precision by \(O(m\log(\text{input size}+2))+\operatorname{poly}(m)+\log(1/\eta)\) bits: powers and coefficients have at most the corresponding polynomial bit magnitudes. Use slack near the initial mean cutoff so a small estimation uncertainty cannot make a false early reject. This proves (2). For fixed accuracy, all the exponents are constants.

## Scope and checks

Fermionic full counting statistics in Gaussian states can be evaluated by determinant/Pfaffian formulas; see [Klich, arXiv:1403.7824](https://arxiv.org/abs/1403.7824). That setting does not require this bounded-*non-Gaussian*-block argument. [Heo et al., arXiv:2609.40187v1](https://arxiv.org/html/2609.40187v1), Theorem 7 give a randomized inverse-error-polynomial estimator in the four-mode pure block setting, not the deterministic precision bound above. The square-root pair bound is a fixed-sector exterior statement; it does not imply a norm bound on all of Fock space. The integer-spectrum approximation depends on asking for zero or a fixed tolerated violation count, not for high thresholds moving with the system size. No literature-priority claim is made for the congruence form or Chebyshev method.

Run `python3 verify_factor_occupation_bernstein.py` in normal Python, not with -O. The tests verify exact pair-creation bounds and the normalized integer-spectrum polynomial on rational examples; the dimension-independent asymptotic reasoning is proved above.
