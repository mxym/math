# Finite Gaussian heat channels: exact nonembedding and sharp narrow-width distance

A given discrete Gaussian wrapped modulo an integer need not be a time slice of any continuous-time Markov chain on its finite residue space. This is not just the failure of a selected nearest-neighbor diffusion model. For every modulus at least four, arbitrary non-symmetric rates and arbitrary interactions between identically distributed coordinates cannot reproduce the channel. We give a two-frequency obstruction stable under every tensor power, an exact signed formula for the logarithmic increments, and the sharp small-width total-variation cost of replacing the channel by any homogeneous Markov endpoint. All noise laws and coordinates are supplied; this is a forward statistical comparison, not a secret-inference or scheme-specific statement.

## 1. A tensor-stable two-frequency obstruction

Use row-stochastic matrices; a rate matrix has nonnegative off-diagonal entries and zero row sums. An embeddable matrix is \(e^Q\) for a real rate matrix \(Q\) on the *same* finite state space. Absorb a positive running time into \(Q\). No reversibility or translation assumptions are made about \(Q\).

**General criterion.** Let \(q\ge4\) and let \(P\) be a symmetric circulant matrix with row sums one and positive Fourier eigenvalues
\[
 1=\lambda_0>\lambda_1>\lambda_2>\cdots>\lambda_{\lfloor q/2\rfloor}>0,
 \qquad \lambda_{-k}=\lambda_k.
\]
If
\[
 -\log\lambda_2>4\cos^2(\pi/q)(-\log\lambda_1),                      \tag{1}
\]
then no tensor power \(P^{\otimes D}\), \(D\ge1\), is embeddable. The matrix in this statement need not even be entrywise nonnegative; if it has negative entries the conclusion of course already follows at \(D=1\). The spectral argument below does not require that shortcut.

Suppose \(e^Q=P^{\otimes D}\) and denote this endpoint by \(M\). Since \(Q\) commutes with \(M\), it preserves each real eigenspace \(E_\lambda\) of \(M\). Taking determinants of the exponential on that space gives
\[
 \operatorname{tr}(Q|_{E_\lambda})=\dim(E_\lambda)\log\lambda.        \tag{2}
\]
There is no chosen matrix logarithm in (2). Average \(Q\) by conjugation over translations of \((\mathbb Z/q)^D\), independent coordinate reversals, and coordinate permutations. These all commute with \(M\). The average is a rate matrix \(B\) and still satisfies (2) on each eigenspace. Its exponential need not equal \(M\); only the trace identities will be used. Translation invariance and coordinate reversal give its Fourier eigenvalue at \(k\):
\[
 b(k)=\sum_{v\ne0}r(v)
          \left[\prod_{j=1}^D\cos(2\pi k_j v_j/q)-1\right],
 \qquad r(v)\ge0.                                                  \tag{3}
\]
Here \(r(v)\) is the row's jump rate by \(v\); (3) uses the invariance of \(r\) under sign changes.

The eigenspace of \(M\) with eigenvalue \(\lambda_1\) consists exactly of the modes \(\pm e_j\): products of two nontrivial factors are less than \(\lambda_1\), and all other single-coordinate values are smaller. They have a common \(B\)-eigenvalue by permutation and reflection symmetry. Equation (2) therefore gives \(b(e_j)=\log\lambda_1\). For \(z\in\mathbb Z/q\),
\[
 1-\cos(4\pi z/q)\le 4\cos^2(\pi/q)\,[1-\cos(2\pi z/q)] .
\]
For \(z\ne0\) this is the double-angle identity and \(|\cos(\pi z/q)|\le\cos(\pi/q)\); for \(z=0\) both sides vanish. Equation (3) implies
\[
 b(2e_j)\ge 4\cos^2(\pi/q)\log\lambda_1>\log\lambda_2.               \tag{4}
\]
The eigenspace for \(\lambda_2\) may be larger than the pure modes \(\pm2e_j\). The only other possibilities have \(s\) nonzero entries all in \(\{\pm1\}\), with \(\lambda_1^s=\lambda_2\); a factor at or below \(\lambda_2\) times another nontrivial factor would be too small. For any \(x_i\in[-1,1]\), \(1-\prod_i x_i\le\sum_i(1-x_i)\), by induction from \(1-xy=(1-x)+(1-y)-(1-x)(1-y)\). Thus (3) implies for these other modes \(b(k)\ge s\log\lambda_1=\log\lambda_2\). Consequently the trace on \(E_{\lambda_2}\) is strictly larger than required by (2), since this space contains pure second modes. Using the complex Fourier basis to count that trace gives the same real dimension (conjugate pairs give two modes, and self-conjugate modes one). This proves the criterion, including exact collisions \(\lambda_2=\lambda_1^s\), and covers correlated, noncirculant generators acting on the entire product space.

## 2. All widths, all increments, and the signed logarithm

Use \(0<a<1\) for the Gaussian nome: \(\mu_{q,a}(x)\) is obtained by reducing modulo \(q\) an integer \(n\) of weight \(a^{n^2}\) and then normalizing. Denote its convolution matrix by \(P_a\), and set \(P_0=I\). A higher nome means a broader integer Gaussian. For \(0\le a<b<1\) define the translation-invariant increment matrix \(M_{a,b}=P_a^{-1}P_b\). The inverse exists, and the increment need not be a stochastic matrix. The question in this section is whether it is \(e^Q\) for some rate matrix, not simply whether it is nonnegative.

The Jacobi triple product, with \(\theta=2\pi k/q\), gives
\[
 \widehat\mu_{q,a}(k)
 =\prod_{j\ge1}
     \frac{(1+a^{2j-1}e^{i\theta})(1+a^{2j-1}e^{-i\theta})}
          {(1+a^{2j-1})^2}
 =\prod_{j\ge1}[1-\tau_j(a) x_k],
 \quad x_k=\sin^2(\pi k/q),\quad
 \tau_j(a)=\frac{4a^{2j-1}}{(1+a^{2j-1})^2}.                         \tag{5}
\]
An eigenvalue of \(M_{a,b}\) is the ratio at \(b,a\). Its negative logarithm as a function of \(x=x_k\) is
\[
 \Psi(x)=\sum_{j\ge1}\sum_{n\ge1}
                 \frac{\tau_j(b)^n-\tau_j(a)^n}{n}x^n.             \tag{6}
\]
Each coefficient is positive: \(4t/(1+t)^2\) is strictly increasing on \([0,1)\). The expansion converges absolutely for \(0\le x\le1\). Therefore \(\Psi\) and \(\Psi(x)/x\) (for \(x>0\)) are strictly increasing. For \(q\ge4\), \(0<x_1<x_2\le1\) and \(x_2/x_1=4\cos^2(\pi/q)\); (6) proves the strict criterion (1).

We conclude that for **every** \(0\le a<b<1\) and every \(D\ge1\), \(M_{a,b}^{\otimes D}\) is not an embeddable Markov endpoint on \((\mathbb Z/q)^D\) when \(q\ge4\). In particular this holds for all widths of the original Gaussian channel, by \(a=0\). For \(q=2,3\) there is only one nontrivial Fourier level, equal to some \(0<\lambda<1\) for the increment. If \(J_q\) is the all-\(1/q\) matrix, then the increment is
\[
 J_q+\lambda(I-J_q)=\exp\big((-\log\lambda)(J_q-I)\big).
\]
Summing independent-coordinate rate matrices gives exact embeddings of every tensor power in these two moduli.

There is also an exact sign description of the scalar principal logarithm, even though we did not assume that a possible generator must be this logarithm. Define
\[
 \beta_n=\frac{b^n}{n(1-b^{2n})}-\frac{a^n}{n(1-a^{2n})}
       =\sum_{\substack{l\ge1\\ l\text{ odd}}}
                  \int_{-\log b}^{-\log a} l\,e^{-lnu}\,du,\quad n\ge1,       \tag{7}
\]
where \(-\log0=+\infty\). Taking logarithms of the two factors in (5) gives the absolutely convergent Fourier series
\[
 \log\lambda(k)=2\sum_{n\ge1}(-1)^{n-1}\beta_n
                              (\cos(2\pi nk/q)-1).                  \tag{8}
\]
For a nonzero displacement \(x\in\mathbb Z/q\) let \(d=\min(x,q-x)\), using the representative \(0\le x<q\). The \(x\)-jump entry of the principal logarithm has strict sign \((-1)^{d-1}\). If \(q\) is even, all \(n\equiv\pm x\bmod q\) have the same parity, so aliasing (8) cannot change that sign; for \(x=q/2\) both congruences contribute. If \(q\) is odd, after factoring out \((-1)^{d-1}\), the alias sum is
\[
 \sum_{t\ge0}(-1)^t(\beta_{d+tq}-\beta_{q-d+tq}).
\]
For each exponential \(e^{-nv}\) in the positive mixture (7), this sum equals
\((e^{-dv}-e^{-(q-d)v})/(1+e^{-qv})>0\). Termwise summation is justified by absolute convergence before cancellation, since \(b<1\). This proves the sign at all widths and all increments.

For fixed \(0<a<1\) and \(q\ge4\), this also separates stochasticity from embeddability for the width increment. For \(b>a\) sufficiently close, the negative distance-two derivative makes the increment itself nonstochastic. For \(b\) sufficiently close to one it is strictly positive and row-stochastic: each nontrivial eigenvalue of \(P_b\) tends to zero by (5), so \(M_{a,b}\to J_q\). Indeed any prescribed number of initial factors at nonzero \(k\) tends to \((1-x_k)\) to that power, with all remaining factors at most one. The positive increments are still not embeddable, even after any tensor power.

The same strict signs hold for the off-diagonal entries of \(P_b^{-1}\,dP_b/db\) at \(0<b<1\), replacing \(\beta_n\) by its derivative in \(b\). That derivative is the positive exponential mixture \(\sum_{l\ \mathrm{odd}}(l/b)b^{ln}\). Hence no time-inhomogeneous finite Markov evolution can follow the **entire prescribed differentiable Gaussian curve** as its forward transition matrix on a nontrivial open interval, for \(q\ge4\) and any tensor power. The generator would necessarily equal \(M(b)^{-1}M'(b)\) for \(M(b)=P_b^{\otimes D}\) where the Markov equation holds; this logarithmic derivative is a sum of lifted scalar generators, each with a negative distance-two entry. This is not a claim about the end-to-end possibilities of arbitrary time-dependent paths not required to follow the prescribed curve.

## 3. Sharp narrow-width approximation by arbitrary homogeneous endpoints

Fix \(q\ge4,D\ge1\), and define
\[
  \operatorname{dist}(P,M)=\max_x \tfrac12\sum_y |P(x,y)-M(x,y)|.
\]
Then as \(a\downarrow0\),
\[
 \inf_{Q\ {\rm rate}}\operatorname{dist}(P_a^{\otimes D},e^Q)
     =D a^2+O_{q,D}(a^3).                                         \tag{9}
\]
In particular a plain nearest-neighbor heat model has the best possible leading error, even among arbitrarily correlated generators.

Let \(S\) be one-coordinate translation by 1 and \(L_1=S+S^{-1}-2I\). The Gaussian residue has \(p_0=1-2a+4a^2+O(a^3)\) and \(p_{\pm1}=a-2a^2+O(a^3)\); outside these residues the mass is \(O(a^4)\). This follows by summing the integers of sizes 0 and 1 and bounding the Gaussian remainder; it includes the order-four alias at distance two. Compare with \(e^{aL_1}\), whose expansion is \(I+aL_1+a^2L_1^2/2+O(a^3)\). The mass at distance two totals \(a^2+O(a^3)\), the nearest-neighbor masses match through second order, and the excess at zero of \(P_a\) is \(a^2+O(a^3)\). For \(P_a^{\otimes D}\) compare with \(e^{aL}\), where \(L=\sum_{j=1}^D L_1^{(j)}\). The \(a^2\) cross-coordinate terms in their expansions match, since their first-order factors agree. There is an excess \(D a^2\) at the zero displacement and deficits summing to \(D a^2\) at the single-axis distance-two displacements, up to \(O_{q,D}(a^3)\) in row norm. This proves the upper bound in (9).

For the lower bound it suffices to consider endpoints \(e^Q\) at distance at most \((D+1)a^2\), since a larger distance already proves the required bound. Thus \(e^Q=I+aL+O_{q,D}(a^2)\) in absolute row-sum norm. The rate condition makes the whole generator small even if a nonprincipal matrix logarithm was intended:
\[
 \|Q\|_\infty=2\max_x(-Q_{xx})
 \le -2\operatorname{tr}Q
 =-2\log\det(e^Q)=O_{q,D}(a).
\]
The dimension is fixed and the final estimate uses the displayed expansion of the endpoint. Consequently \(Q=aL+O_{q,D}(a^2)\) and expansion of its exponential to second order is uniform over these candidate generators. For a single-axis distance-two displacement \(y-x\), with \(y\ne x\),
\[
 (e^Q)_{xy}=Q_{xy}+\tfrac12 a^2(L^2)_{xy}+O_{q,D}(a^3)
            \ge\tfrac12 a^2(L^2)_{xy}+O_{q,D}(a^3).
\]
At \(q=4\) the two equal-displacement paths \(+1,+1\) and \(-1,-1\) both count; at larger \(q\) they go to distinct residues. For each row, \(\sum_y(L^2)_{xy}=2D\) when summed over just these distance-two displacements. The Gaussian endpoint assigns \(O_{q,D}(a^4)\) mass to this event. Row TV is at least the absolute error of its probability, proving the lower bound. No uniform error remainder in growing \(q,D\) is asserted.

## Sources and scope

- [Baake–Sumner, Notes on Markov embedding, §5](https://arxiv.org/abs/1903.08736) treats circulant chains in detail; [Ardiyansyah–Kosta–Kubjas, symmetric group-based models](https://arxiv.org/abs/2005.07171) gives a Fourier logarithm test for embedding within those reversible group models. The point here is the strict Gaussian two-mode ratio and the trace argument through spectral collisions of tensor powers, allowing **any** generator on the full finite product.
- The triple product in (5) is standard [DLMF 20.5.9](https://dlmf.nist.gov/20.5.E9). The phase wrap here concerns the weight \(a^{n^2}\) on the integer lattice before reduction, not a continuous Brownian Gaussian on the circle, and (9) concerns row total variation, not spectral or KL error.
- Tensor powers use a common scalar channel on every coordinate. The theorem does not classify arbitrary differing widths/moduli or the use of additional hidden states. The tests verify finite algebraic and numerical subidentities only; the theorem's sign, trace and asymptotic statements follow from the proofs above.
