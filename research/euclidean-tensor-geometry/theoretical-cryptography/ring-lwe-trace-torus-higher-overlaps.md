# Bit-polynomial higher wrapped-Gaussian overlaps on prime-power trace tori

For several **fully supplied** centered or shifted Gaussian forward laws, an overlap is the integral of their product over the same torus. Pairwise overlaps reduce to a single heat kernel by convolution. At higher order the integral lives on a substantially larger alignment lattice, and straightforward truncation can fail badly at very unequal widths. We give a deterministic bit-polynomial log approximation at all positive widths for each fixed order on the prime-power cyclotomic codifferent and integer-ring tori. In the same-width case the order may also grow if the prime is fixed. The main ingredient is a conditional-center contraction that controls relative truncation in the full coupled alignment measure.

## 1. Statement and normalization

For \(m\ge2\) put \(H_m=\mathbf1^\perp\subset\mathbb R^m\), \(A_{m-1}=H_m\cap\mathbb Z^m\), and \(A_{m-1}^*=\Pi_m\mathbb Z^m\) with \(\Pi_m\) orthogonal projection onto \(H_m\). Let \(L\) be either lattice, with \(n=m-1\) and Euclidean covolume \(v\). Given \(k\) centers \(c_i\in H_m\) in rational coordinates and squared widths \(s_i^2>0\) given as positive rationals, define the densities on \(H_m/L\) relative to Haar probability by
\[
 p_{s_i,c_i}(x)=v s_i^{-n}\sum_{\ell\in L}e^{-\pi\|x-c_i-\ell\|^2/s_i^2}.
\]
The input lists all \(k\) factors explicitly. The positive quantity of interest is
\[
        \mathcal M=\int_{H_m/L}\prod_{i=1}^k p_{s_i,c_i}(x)\,d{\rm Haar}(x).
                                                                  \tag{1}
\]

**Theorem.** For every positive integer precision request \(P\), one can return \(\log\mathcal M\) within absolute error \(2^{-P}\), in deterministic classical time polynomial in \(m,P\) and the binary input length for each fixed \(k\). This is uniform in the widths and their ratios. Thus it is a relative, not absolute, approximation to \(\mathcal M\), even when the overlap is smaller than \(2^{-2^b}\) for an input of bit length of order \(b\). The dependence on a variable \(k\) is at most a polynomial base to the power \(O(k)\). If all widths agree, the exponent can be taken to be \(O(\min(m,k))\) instead. In particular, at fixed \(m\) in the latter case the cost is polynomial also in the explicit \(k\); this does not give a polynomial in \(\log k\) for a succinctly described order.

Let \(K=\mathbb Q(\zeta_{p^a})\) with prime \(p\) and integer \(a\ge1\). The same statements apply to the canonical tori \(K_{\mathbb R}/R^\vee\) and \(K_{\mathbb R}/R\), with arbitrary rational field-coordinate centers and positive rational squared spherical widths. At fixed order the conclusion is uniform when \(p\) grows. For fixed \(p\) in the same-width case the order may grow along with the field degree. Among other quantities, this computes the integer-order Rényi logarithmic integral relative to Haar (equal centers), and the higher mixed overlaps between declared translated laws. For fixed order it also applies when each factor is a positive mixture of an explicitly given finite list of such laws with rational weights. It does not expand an implicitly given exponential-size center mixture.

## 2. Exact alignment formula

Use \(a_i=s_i^{-2}\), \(A=\sum_i a_i\). By unfolding the first lattice sum in the Haar integral, the relative translations for the other \(k-1\) sums range independently over \(L\). For \(x_i\in L\), \(i\ge2\), write \(y_i=x_i+c_i-c_1\), and put \(y_1=0\). Completing the square in the remaining ordinary Euclidean integral gives
\[
 \mathcal M =
  v^{k-1}\left(\prod_{i=1}^k a_i^{n/2}\right) A^{-n/2}
       \sum_{x_2,\ldots,x_k\in L}\exp[-\pi E(y_2,\ldots,y_k)],
 \qquad
 E(y)=\sum_{i\ge2} a_i\|y_i\|^2
                -A^{-1}\left\|\sum_{i\ge2}a_i y_i\right\|^2.       \tag{2}
\]
All terms on the spatial side are positive. The denominator \(A\) comes from integrating the completed square, not from independently recombining wrapped outputs. For \(k=2\) the equality is the ordinary addition of variances in a heat kernel. In general \(E\) retains couplings across the factors.

Before using (2), delete any factor whose squared width exceeds
\[
       W=m\big(P+\lceil\log_2(2mk+2)\rceil+32\big).
\]
Indeed the dual lattice of either \(L\) has a basis with squared Gram matrix at least \(I/m\): for \(A_{m-1}\) use \(e_j-e_m\) and for \(A_{m-1}^*\) use \(\Pi_m e_j\) (\(j<m\)). The wrapped density differs from 1 uniformly by at most
\[
  \left(1+2\sum_{\ell\ge1}e^{-\pi s_i^2\ell^2/m}\right)^{m-1}-1
          < 2^{-P-12}/k
       \qquad(s_i^2>W).
\]
For the displayed bound one may majorize the scalar tail by the geometric series, and use \((1+x)^{m-1}\le e^{mx}\). Positivity of the other factors bounds the exact multiplicative change in (1) by the product of the \(1\pm2^{-P-12}/k\) bounds. Thus the log error from all deletions is at most \(2^{-P-10}\), even if the remaining overlap is very small. Zero or one remaining factor can be evaluated exactly. Otherwise, relabel the remaining \(k\ge2\) factors so \(a_1=\max_i a_i\) and retain the same upper bound \(W\); no lower bound on the remaining widths is needed.

## 3. The conditional-center contraction for mixed widths

Write \(d=k-1\) for the number of alignment columns. If \(L=A_{m-1}\), each \(x_i\) in (2) is the integer coordinate column \(z_i\) with sum zero. Write \(y_i=z_i-b_i\); the center \(b_i=c_1-c_i\) has sum zero. If \(L=A_{m-1}^*\), the integer representatives of \(x_i\) are unique up to adding \(\mathbf1\) times an integer. Choose the unique representative \(z_i\) whose sum \(S_i\) is in \(\{0,\ldots,m-1\}\). Now \(y_i=z_i-b_i\) with \(b_i=c_1-c_i+(S_i/m)\mathbf1\), of sum \(S_i\). We sum over the \(m^d\) choices of \(S=(S_i)\) in the dual case; the root case has just \(S=0\). There is no multiplicity in either representation. For fixed \(S\), the weight in (2) is a product of positive row weights with the \(d\) column-sum constraints \(\sum_j z_{j,i}=S_i\).

If all other columns are fixed, completing the square in column \(i\ge2\) gives an ordinary spherical Gaussian on its integer sum slice, with center and squared width
\[
 u_i=b_i+\sum_{\substack{\ell\ge2\\ \ell\ne i}}
                  \frac{a_\ell}{A-a_i}(z_\ell-b_\ell),
 \qquad \sigma_i^2=\frac1{a_i(1-a_i/A)}\le 2s_i^2\le2W .          \tag{3}
\]
The center \(u_i\) still has sum \(S_i\). Inequality (3) holds because the omitted reference precision \(a_1\) is largest, so \(a_i\le A/2\) for each remaining \(i\ge2\). The coefficient sum in the conditional shift is
\(1-a_1/(A-a_i)\le1-1/k\).
Thus, writing \(D_{\max}=\max_{i,j}|z_{j,i}-b_{j,i}|\), some maximizing entry has conditional deviation at least \(D_{\max}/k\). This frame uses the conditional mean of the *quadratic energy*, not the actual mean of a discrete Gaussian. No effective sampling or computation of conditional means is needed for this bound. It implies that a uniform tail bound on each centered sum slice, integrated over the other columns and union-bounded, controls the maximum in the entire coupled distribution despite arbitrary precision ratios.

Here is the needed scalar sum-slice bound. Let \(u\in\mathbb R^m\) have integer sum \(S\), let \(z\in\mathbb Z^m\) range over the same sum slice, and use weights \(e^{-\pi\|z-u\|^2/\sigma^2}\). Subtract \(\lfloor u_j\rfloor\) from each coordinate and write \(v_j=u_j-\lfloor u_j\rfloor\in[0,1)\); the residual sum is \(\tau=\sum v_j<m\). If a residual coordinate equals \(h\ge4m\), some other residual coordinate is at most \(-h/(2m)\). Move \(\lfloor h/(2m)\rfloor\) units from the positive coordinate to the negative one. The partner's squared distance to \(v_j\) does not increase and the original coordinate saves at least \(h^2/(4m)\). If a residual coordinate equals \(-h\), some other coordinate is at least \(h/m\); reverse the move and obtain the same bound. For fixed source coordinate, partner, sign and \(h\) the move is injective on the chosen set and preserves the sum slice. Choosing a partner deterministically and summing the comparisons gives the tail
\[
 \Pr\big(\max_j |z_j-u_j|>U+1\big)
        \le 2m^2\sum_{h\ge U}e^{-\pi h^2/(4m\sigma^2)}
             \qquad(U\text{ integral},\ U\ge4m).
                                                                  \tag{4}
\]
This comparison is to the full normalizer, independently of its size.

For instance take \(B=P+\lceil W\rceil+mk+32\), \(U=16mB\) and \(T=k(U+2)+2\). In each alignment column truncate all variables to \(|z_{j,i}-\lfloor b_{j,i}\rfloor|\le T\). The lost mass is at most \(2^{-P-12}\) **relative to the full mass** at each fixed \(S\). Indeed, omission implies \(D_{\max}>T-1\); (3) implies a conditional deviation above \(U+1\), and (4) and the union bound give, after splitting the exponent in half,
\[
 2m^2k(1+2\sqrt{mW})\,\exp[-\pi U^2/(16mW)]
             < 2^{-P-12}.
\]
The last inequality uses \(W\le B\) and the deliberately excessive choice of \(B,U\). All truncation radii here are numerically polynomial in \(m,k,P\), independent of the smallest width or of the magnitudes of the centers.

This is a general useful conditional-tail principle: in a positive quadratic array with the same column interaction matrix \(Q\) in each row, sum constraints matched by the centers, and \(\sum_{\ell\ne i}|Q_{i\ell}|/Q_{ii}\le1-\eta\), the same maximizing-coordinate argument reduces a global deviation \(D\) to a one-column conditional deviation of size \(\eta D\). It applies whenever \(1/Q_{ii}\) is bounded above. The present Schur complement gives \(\eta=1/k\) and the useful upper bound \(2W\) even at arbitrary width ratios. This statement does not require that the row-wise interactions themselves factor.

## 4. Positive finite computation and precision

Use the residual row coordinates \(w_{j,i}=z_{j,i}-\lfloor b_{j,i}\rfloor\), each in the integer interval \([-T,T]\). Their target sum in each alignment column is \(S_i-\sum_j\lfloor b_{j,i}\rfloor\), an integer in \([0,m-1]\). For fixed \(S\) compute the exact finite positive weights as a row dynamic program, keeping the partial sum vector of the \(d\) residual coordinates. Each row enumerates \((2T+1)^d\) vectors, has an exactly rational squared energy, and updates a state space of cardinality at most \((2mT+1)^d\). A feasible point with residual coordinates in \(\{0,1\}\) exists by rounding to the required column sums, so the truncated sum is positive. Sum the results over the \(m^d\) residue states in the \(A^*\) case with the exact same normalization. The lost relative mass bound is valid for their positive sum because it was uniform in \(S\).

We do not use linear-scale floating point weights. Compute in the log domain using the operation \(\max_j x_j+\log\sum_j e^{x_j-\max x}\) on finitely many logs. Empty cells are represented separately. The operation is 1-Lipschitz in maximum input error, so polynomially many additional precision bits suffice even by adding the errors from all operations. Exact rational rows, their arithmetic, and all centers have polynomial bit length. In particular to approximate \(-\pi E_j\) to a given absolute accuracy one pays also the binary length of the integral part of \(E_j\), not its magnitude. In the normalized exponential sum, very negative arguments can be dropped once their **total** mass is below the accuracy budget, since at least one term is 1. For the remaining bounded arguments, exponentiation and logarithm to the required binary accuracy are standard elementary series computations in polynomial bit time (rescale arguments by powers of 2 and use convergent power series). The exact log prefactor in (2) is a sum of computable logs of positive rationals and \(\log v\), where \(v=\sqrt m\) or \(1/\sqrt m\). Thus a fixed fraction of the \(2^{-P}\) error budget suffices for all numerical steps. As the discard and truncation bounds were relative, they give the required additive log guarantees also in arbitrarily narrow cases. For positive finite mixtures expand the product; at fixed \(k\) the number of terms is polynomial in the explicit list lengths, and the final weighted sum again uses the same positive log operation.

## 5. Interchange of the two axes in the same-width case

If all widths are \(s^2\), the energy in (2) is the squared norm after orthogonal projection off the diagonal factor, divided by \(s^2\). Specifically, let \(c_\perp=(I\otimes\Pi_k)(c_1,\ldots,c_k)\) with the ordering of tensor coordinates fixed. The alignment theta is exactly
\[
        \sum_{v\in L\otimes A_{k-1}^*}
                      e^{-\pi\|v+c_\perp\|^2/s^2}.
                                                                  \tag{5}
\]
This follows from the lattice identity \(\Pi_k\mathbb Z^k=A_{k-1}^*\); on the \(k\) copies of \(L\), projecting out the diagonal has kernel the diagonal copy of \(L\), and using the first coordinate zero chooses each quotient element once. When \(k<m\) apply the preceding method. When \(m\le k\) one may transpose the axes in (5) to obtain \(A_{k-1}^*\otimes L\). This is a direct row sum calculation with \(k\) rows and inner coordinate dimension \(h=m-1\), not exponential in \(k\) at fixed \(m\).

In detail, choose the \(e_i-e_m\) or \(\Pi_m e_i\) basis for \(L\) of rank \(h\), with squared Gram \(G\) satisfying
\[
                   I/(h+1)\preceq G\preceq(h+1)I .
\]
A point of \(A_{k-1}^*\otimes L\) is given by integer \(h\)-vectors in the \(k\) rows modulo a common vector, followed by projection off their mean. Use the unique representative whose column sums \(S\) are in \(\{0,\ldots,k-1\}^h\). In these coordinates the target center has row sum zero; after restoring the representative means \(S/k\) the column-sum targets are exactly the sums of the center columns. Thus there are \(k^h\) sum-state problems. Each has positive row weights in the fixed matrix \(G/s^2\). Even without diagonal dominance of \(G\), the common-width situation gives a simple uniform relative tail, as follows.

Let \(D=kh\), \(J=h+1\), \(B'=P+\lceil W\rceil+D+J+32\). Each slice has a feasible vector with coordinate errors no more than 1 (round its center coordinatewise to the required sums), giving mass at least \(e^{-\pi JD/s^2}\). If some coordinate deviates from the center by at least \(V=16(B')^2\), the energy is at least \(V^2/(Js^2)\). Split this lower exponent in half and discard all the sum constraints in the remaining Gaussian comparison. The ratio of lost mass to the full mass is then at most
\[
     \exp[-\pi(V^2/(2J)-JD)/s^2]\,
                   (2+\sqrt{2J}s)^{D}
        <2^{-P-12}.
\]
The one-coordinate sum bound follows from monotonicity of the Gaussian on each side of the center and its integral. The inequality uses \(s^2\le W\le B'\), \(J,D\le B'\); the displayed exponent after division by \(s^2\) is at least \(127(B')^2\), whereas the log product factor is at most \((B')^2\). Taking integer boxes about the coordinate floors with radius \(V+2\) is sufficient. This argument intentionally uses the **single** common width; it does not try to apply a one-width reference bound to an arbitrarily anisotropic array. The same positive row dynamic program as in §4 now has exponent \(O(h)\). This proves the common-width complexity claim.

## 6. Cyclotomic specialization and comparison

For prime power \(p^a\), the canonical Gram of the integer ring, counting both complex conjugates, is an orthogonal sum of \(p^{a-1}\) blocks with Gram
\[
               p^a(I-\mathbf1\mathbf1^\top/p).
\]
Indeed use power-basis exponents grouped by their residue modulo \(p^{a-1}\). The trace of the product of two powers is the Ramanujan sum of their difference; it vanishes across blocks, and within a block the diagonal and off-diagonal terms are \(p^a(1-1/p)\) and \(-p^a/p\). The basis \(\Pi_p e_i\), \(i<p\), has Gram \(I-\mathbf1\mathbf1^\top/p\). In these rational charts the integer ring is therefore \(p^{a/2}A_{p-1}^*\) on each block; the codifferent is the dual, \(p^{-a/2} A_{p-1}\). The effective squared widths after passing to a unit-scale chart are again rational. Haar probability and the given wrapped densities factor over the orthogonal blocks even at arbitrary supplied centers, so the logs of their integrals add. Using an additional \(\lceil\log_2(p^{a-1})\rceil+O(1)\) bits per block suffices. The power basis and the rational linear maps have bit complexity polynomial in the field dimension and input sizes. A single prescribed \(q\)-grid center is included by dividing its declared label by \(q\); enumeration of the grid is unnecessary.

The canonical description is standard in the [LPR Toolkit, §2.5.4 and §4](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf) and [Espitau–Wallet–Yu, ePrint 2023/1654 current §§2,7](https://opencryptology.org/2023/1654/versions/20260428T172000Z.pdf). This is the wrapped Gaussian in [PRSD Definition 2.14](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) at a known mean, not its unknown-label or distinguishing problem. Positive Gaussian completion and lattice images are standard tools; see [Genise–Micciancio–Peikert–Walter](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf) for a systematic linear-Gaussian lattice treatment. For theta evaluation more generally see [Barvinok, Computing the Theta Series](https://www.theoryofcomputing.org/articles/v022a009/), which gives randomized approximation under spectral-range conditions, not this fixed-rank exact-relative-precision specialization at all widths. The earlier [all-width trace-lattice mass result](ring-lwe-prime-power-full-gaussian-mass.md) covers individual lattice normalizers and uses a scalar sum-slice exchange; it does not handle the coupled \(k-1\)-column alignment mass. The new points here are the relative truncation via the Schur conditional contraction for arbitrary width ratios, and the transposed same-width algorithm admitting growing order at fixed cyclotomic prime.

The result is computational about explicitly given forward densities. It does not find centers, handle implicit exponential mixtures, provide a decision oracle or change the outer quantum step of a reduction. The companion tests only finite rational Gaussian energies, positive row sums and declared low-dimensional overlaps.
