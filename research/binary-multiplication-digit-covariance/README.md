# Exact digit covariance and typical joint digit paths for odd multiplication

Let \(k\ge1\), let \(N\) be a positive odd integer, and take \(X\) uniformly from \(0,\ldots,2^k-1\). Put \(Y=NX\bmod 2^k\), as its least nonnegative representative. For a \(k\)-bit word \(x\), write
\[
H_k(x)=\frac{k-2s_2(x)}{\sqrt{k}},
\]
where \(s_2\) is the number of one bits, including leading zero positions in the length convention. Both \(H_k(X)\) and \(H_k(Y)\) have mean zero and variance one. Here \(N\) is supplied in full. The questions are about the probability law over \(X\) at this fixed multiplier.

## Results

1. **Exact individual inputs.** With \(0\le j<k\), let
   \[
   b_j(N)=2^{-j}\sum_{r=0}^{2^j-1}(-1)^{\lfloor Nr/2^j\rfloor}.
   \]
   The centered sign of digit \(i\) of \(X\) and that of digit \(j\) of \(Y\) are independent if \(i\ne j\); at \(i=j\) their covariance is \(b_j(N)\). In particular \(\rho_k(N)=\operatorname{Cov}(H_k(X),H_k(Y))=k^{-1}\sum_{j<k}b_j(N)\). The full covariance profile is exactly computable by deterministic bit operations polynomial in \(k+\log(2N)\). For example, setting \(k\) equal to the bit length of \(N\) needs only the one binary input \(N\).
2. **Uniform growing multipliers.** Uniformly in odd \(N\) and \(k\),
   \[
   \left|\rho_k(N)-\frac1N\right|
   \le \frac{\min\{k,\log_2 N\}+O(1)}{k}.
   \tag{1}
   \]
   For \(1\le m\le k\), the choices \(N=2^m\pm1\) give
   \[
   k\rho_k(N) = \pm m+\frac{k-m}{N}+O(1),
   \tag{2}
   \]
   so the leading logarithmic error in (1) is attained on both sides. At every fixed pair of real frequencies \(a,b\), the characteristic function of \((H_k(X),H_k(Y))\) is within
   \[
   O_{a,b}\!\left(k^{-1}+\sqrt{\frac{1+\log_2 N}{k}}\right)
   \tag{3}
   \]
   of that of the centered bivariate Gaussian with unit variances and correlation \(\rho_k(N)\). Thus for any sequence of odd \(N=N_k\to\infty\) with \(\log N_k=o(k)\), the limiting coordinates are independent Gaussians. One cannot guarantee independence throughout any growth range containing the two families (2) with \(m/k\) bounded away from zero.
3. **Typical full-length multipliers.** Let \(k\ge2\) and \(0<\epsilon\le1\). Except for a fraction at most \(4\exp(-\epsilon^2 k/16)\) of the odd integers in \([2^{k-1},2^k)\), the characteristic function at fixed \(a,b\) is within
   \[
   O_{a,b}\!\left(k^{-1}+\epsilon+\exp(-\epsilon^2 k/16)\right)
   \tag{4}
   \]
   of the independent standard Gaussian. The exceptional set can be chosen independently of the frequencies. Moreover, taking any \(\epsilon_k\to0\) with \(k\epsilon_k^2\to\infty\), every sequence of multipliers outside those exceptional sets has a joint **path** limit of independent standard Brownian motions. This is a limit over the uniform input \(X\) for each chosen multiplier, not just a claim after averaging over multipliers. The paths use low-to-high digit order and linear interpolation.

These are distribution and exact covariance statements about a specified arithmetic map. There is no local limit theorem claimed here.

## 1. Exact digit identities and the sharp covariance envelope

Write \(X=\sum_{j<k}X_j2^j\), with independent fair digits \(X_j\), and similarly define \(Y_j\). Set
\[
r_j=X\bmod 2^j,\quad \xi_j=(-1)^{X_j},\quad
\nu_j=(-1)^{\lfloor Nr_j/2^j\rfloor}.
\]
Oddness gives \((-1)^{Y_j}=\xi_j\nu_j\). In particular, the output sign at digit \(j\) is fair even conditional on all input bits below \(j\). It is also a function of the input bits through \(j\) only. These facts give independence for \(i<j\) and \(i>j\), respectively. At \(i=j\), the sign product is \(\nu_j\), whose mean is exactly \(b_j(N)\).

For exact evaluation of the integer numerator of \(b_j(N)\), put \(D=2^j\) and define \(F(n;m,a,b)=\sum_{0\le i<n}\lfloor(ai+b)/m\rfloor\). Parity gives the formula
\[
D b_j(N)=D-2F(D;D,N,0)+4F(D;2D,N,0).
\]
The Euclidean floor-sum recurrence suffices. First reduce \(a,b\) modulo \(m\), adding their quotient contributions \(q_a n(n-1)/2+q_b n\). Now suppose \(0<a<m\) and \(0\le b<m\); the cases \(a=0\) or \(n=0\) in the reduced sum are zero. Put \(y=\lfloor(a(n-1)+b)/m\rfloor\). Count points \(0\le i<n,\ 1\le j\le y\) with \(mj\le ai+b\) by their \(j\)-coordinate. For each \(j\) the least allowed \(i\) is \(\lceil(mj-b)/a\rceil\). Thus
\[
F(n;m,a,b)=ny-F(y;a,m,m-b+a-1).
\]
The moduli decrease as in the Euclidean algorithm, and intermediate bit lengths are polynomial in the input lengths. This proves the exact bit bound.

The integral of \(f_N(u)=(-1)^{\lfloor Nu\rfloor}\) on \([0,1)\) is \(1/N\), since \(N\) is odd. The left Riemann sum with mesh \(2^{-j}\) differs from the integral by at most \(2(N-1)2^{-j}\), by counting the jumps of \(f_N\) inside mesh cells. Also \(|b_j(N)-1/N|\le1+1/N\) trivially. Splitting the sum at \(\lceil\log_2 N\rceil\) proves (1): the tail of the geometric error is \(O(1)\), and the extra low-digit contribution \(\lceil\log_2 N\rceil/N\) is bounded. For \(N=1\), everything agrees identically.

For \(j<m\), \(2^m+1\equiv1\pmod{2^{j+1}}\), hence \(b_j(2^m+1)=1\). Also \(2^m-1\equiv-1\pmod{2^{j+1}}\). The summand for the negative representative is \(-1\) except at \(r=0\), where it is \(1\), so \(b_j(2^m-1)=-1+2^{1-j}\). From \(j=m\) on, the same geometric estimate gives total error \(O(1)\) relative to \((k-m)/N\). This proves (2). Nonzero limiting correlations in these examples rule out convergence to independent Gaussians: each marginal is a normalized Rademacher sum with fourth moment at most \(3\), so the products are uniformly integrable.

## 2. Control for a prescribed multiplier with small logarithmic size

For \(i<j\) put \(d=j-i\). The normalized prefix \(r_j/2^j\) lies in the dyadic cell of length \(2^{-d}\) determined by input bits \(i,\ldots,j-1\). Replacing \(\nu_j=f_N(r_j/2^j)\) by \(f_N\) at the left endpoint of that cell gives a variable independent of \(\nu_i\). It differs from \(\nu_j\) only if the cell contains an interior jump of \(f_N\); this has probability at most \(\min(1,N2^{-d})\), because these newer \(d\) bits are uniform. Thus
\[
|\operatorname{Cov}(\nu_i,\nu_j)|\le 4\min(1,N2^{-(j-i)}),\qquad
\operatorname{Var}\!\left(\sum_{j<k}\nu_j\right)\ll k(1+\log_2 N).
\tag{5}
\]

Here is a characteristic-function comparison that also works for paths. Let \(a_j,b_j'\) be deterministic real coefficients bounded in absolute value by a fixed \(A\), and define
\[
Z_j=k^{-1/2}\xi_j(a_j+b_j'\nu_j),\qquad
V_m=k^{-1}\sum_{j<m}(a_j+b_j'\nu_j)^2.
\]
Condition on the input bits below \(j\); \(\nu_j\) is then known and \(\xi_j\) is a fair fresh sign. Define
\[
R_m=\exp\!\left(i\sum_{j<m}Z_j+V_m/2\right).
\]
The conditional expected multiplier of \(R_m\) at the next step is \(e^{u^2/2}\cos u\), where \(u=(a_m+b_m'\nu_m)/\sqrt{k}\). Uniformly it differs from 1 by \(O_A(k^{-2})\), and \(|R_m|\) is bounded by a constant depending only on \(A\). Summing conditional differences gives \(|\mathbb E R_k-1|=O_A(k^{-1})\). For any deterministic \(v\ge0\), the derivative bound for \(x\mapsto e^{-x/2}\) on \(x\ge0\) now gives
\[
\left|\mathbb E e^{i\sum_{j<k}Z_j}-e^{-v/2}\right|
\ll_A k^{-1}+\mathbb E|V_k-v|.
\tag{6}
\]
For constant \(a_j=a,\ b_j'=b\), take \(v=a^2+b^2+2ab\rho_k(N)\), and apply (5) and Cauchy–Schwarz to the predictable cross term. This is (3). The approximation is to the Gaussian having the **exact finite-\(k\) covariance**, not to a Gaussian using \(1/N\) without qualification.

## 3. Typical multipliers: exponential control of bad conditional paths

First let \(N\) be uniform over all odd residues modulo \(2^k\), independently of \(X\). Fix \(X\). If \(X\ne0\), let \(t=v_2(X)\). Then
\[
Y/2^t=N(X/2^t)\bmod 2^{k-t}
\]
is uniform over odd residues modulo \(2^{k-t}\), because the multiplication on these odd residues is a permutation. Thus the signs \(\nu_j=(-1)^{X_j+Y_j}\) start with \(t+1\) deterministic plus signs and are independent fair signs afterwards, conditional on \(X\) in this calculation. If \(X=0\) all signs are plus. Put \(s=\min(k,t+1)\), taking \(t=k\) when \(X=0\). The distribution of this initial length satisfies \(\mathbb P(s>r)\le 2^{-\lfloor r\rfloor}\) for \(0\le r<k\).

For \(S_m=\sum_{j<m}\nu_j\), split at \(s>\epsilon k/2\). Otherwise, a maximum \(\max_m|S_m|>\epsilon k\) requires an absolute displacement greater than \(\epsilon k/2\) in the subsequent fair-sign walk. For \(L\le k\) independent fair signs, the exponential supermartingale and the bound \(\cosh\lambda\le e^{\lambda^2/2}\) give
\[
\mathbb P\!\left(\max_{0\le l\le L}|W_l|>\epsilon k/2\right)
\le 2e^{-\epsilon^2 k/8}.
\]
Consequently
\[
\mathbb P_{N,X}\!\left(\max_{0\le m\le k}|S_m|>\epsilon k\right)
\le 4e^{-\epsilon^2 k/8}.
\tag{7}
\]
By Markov's inequality, except for at most a fraction \(2e^{-\epsilon^2 k/16}\) of all odd residues, the conditional probability over \(X\) in (7) is at most \(2e^{-\epsilon^2 k/16}\). Restricting to the top-half residues, namely odd \(k\)-bit multipliers, at most doubles the exceptional fraction. On the resulting good set,
\[
\mathbb E_X\frac{\max_m|S_m|}{k}\le\epsilon+2e^{-\epsilon^2 k/16}.
\tag{8}
\]
This exceptional set was chosen without the frequencies or even the path observation times. Taking \(v=a^2+b^2\) in (6) and using (8) proves (4).

For the path statement, at a grid point \(m/k\) use \(k^{-1/2}\sum_{j<m}(\xi_j,\xi_j\nu_j)\), and linearly interpolate. A fixed finite-dimensional linear combination of grid observations corresponds to \(a_j,b_j'\) that are piecewise constant over a fixed number of successive blocks of digits. Its predictable cross term is bounded by a constant times \(\max_m|S_m|/k\), because the sum on each block is a difference of two prefix sums. Take \(v=k^{-1}\sum_{j<k}(a_j^2+(b_j')^2)\) in (6); its limit is the variance of the same linear combination for two independent Brownian motions. Interpolation at nongrid times changes the linear combination by \(O(k^{-1/2})\), so (8) gives finite-dimensional convergence. Each marginal path is exactly an interpolated symmetric walk, since both \(X\) and \(Y\) are uniform \(k\)-bit words. Marginal tightness, hence joint tightness, gives convergence in \(C([0,1];\mathbb R^2)\). In particular \(\epsilon_k\) of order \(\sqrt{\log k/k}\) yields polynomially small exceptional fractions of any fixed prescribed exponent by increasing the constant.

## Prior work and finite checks

- Fixed-multiplier binary digit-sum limits are classical. [Johannes Schmid, *The joint distribution of the binary digits of integer multiples*](https://doi.org/10.4064/aa-43-4-391-415), Theorems 1.1 and 1.3, obtains local and global results for fixed positive odd multipliers, crediting W. M. Schmidt's earlier global law. [Drmota and Krattenthaler](https://arxiv.org/abs/1803.02178) give a joint digit-sum CLT more generally, with the fixed-multiplier covariance. At fixed \(N\), discarding the extra leading bits of \(NX\) changes a digit sum by \(O_N(1)\), so no new fixed-multiplier limiting law is claimed.
- [Steiner, *On the joint distribution of \(q\)-additive functions on polynomial sequences*](https://www.irif.fr/~steiner/joint.pdf) and [Drmota, Fuchs and Manstavičius, *Functional limit theorems for digital expansions*](https://www.dmg.tuwien.ac.at/drmota/funcdig4.pdf) are related fixed-polynomial and functional precedents. The distinctions here are the exact finite dyadic profile, the quantitative bit-length-uniform comparison and worst-case scale, and the exceptional fraction for conditional path laws at multipliers of full bit length.
- Internal finite checks covered all 511 pairs \((k,N)\) with \(1\le k\le9\) and odd \(1\le N<2^k\), comparing 33,789 digit-position pairs with exhaustive enumeration. Separate checks compared 4,000 floor sums, the conditional sign law for 1,022 fixed \(X\)-words over all odd multipliers at their lengths, and 2,178 covariance endpoint cases. These checks are separate from the proof; this note is not externally refereed.
