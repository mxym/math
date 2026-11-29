# Bit-accurate contraction of given spherical Gaussian forward quotients

A finite weighted tree contraction does not by itself give a bit-complexity result for continuous Gaussian weights. At binary-encoded heat times the individual wrapped Gaussian values can be smaller than \(2^{-2^{L}}\), where \(L\) is the input length. Fixed absolute precision on those weights can destroy the answer. We give an all-time, logarithmic-accuracy version for a supplied forward quotient, including rational box probabilities, without any running-time dependence on the numerical size of the reciprocal heat time.

The task below evaluates a fully specified noise law or a specified box under it. It uses only a supplied algebraic quotient, independent spherical weights, and a known point or box. It does not fit a hidden model, classify observations from an unknown system, compute a secret, or supply an oracle reduction. No deployed parameters are used.

## 1. Setting and theorem

Let \(q\) be an odd prime, \(H:F_q^N\to F_q^r\) an onto matrix, and \(C=\ker H\). Let \(\nu\) be the probability law on \(\mathbb T^N\) obtained by adding an independent uniform \(C/q\) point to the product of the circular heat densities
\[
 p_{t_j}(y)=\sum_{k\in\mathbb Z}e^{-t_j k^2}e^{2\pi\mathrm{i}ky},
                       \qquad t_j>0 .
\]
Equivalently, \(\nu\) is the lift with uniform grid representatives of a known independent Gaussian pushed down to \(\mathbb R^N/(\mathbb Z^N+C/q)\); its density descends to that quotient with respect to normalized Haar. Thus at a supplied point \(y\),
\[
          F(y)=|C|^{-1}\sum_{z\in C}\prod_{j=1}^N
                         p_{t_j}(y_j-z_j/q).                       \tag{1}
\]
For a supplied product box \(I=\prod I_j\) on the coefficient torus, its probability under the **lifted** law \(\nu\) has the same formula with each scalar density replaced by its integral on the indicated shifted arc. These are boxes upstairs; their quotient images can overlap and are not automatically equivalent.

Give a subcubic tree on the \(N\) scalar coordinates, and let \(w\) be its maximum dimension \(\dim(V_E\cap V_{\bar E})\) over edge cuts, where \(V_E\) is the span of the columns of \(H\) indexed by \(E\). Given all \(t_j\) as positive binary rationals, a rational point or rational arcs, and a working precision \(P\ge1\), the natural logarithm of (1), or of the probability of the box, can be approximated to absolute error \(2^{-P}\) in deterministic bit time
\[
                      q^{3w}\operatorname{poly}(q,L,N,P),           \tag{2}
\]
where \(L\) is the input bit length. A zero-length arc has probability zero and is handled exactly. The output can itself be a binary rational approximation to the logarithm; no representation of an exponentially long fixed-point density is required. All bounds are uniform in the numerical values of \(t_j\) and the arc lengths within the stated binary input model. A large field is charged in \(q\) because the scalar tables may use all its residues.

This gives a continuous version of the [supplied discrete forward tree contraction](https://github.com/mxym/math/blob/e4e4d632cb994029e9b9c755232d2e779cfc2363/research/euclidean-tensor-geometry/theoretical-cryptography/optimal-forward-convolution-tree.md). For the known image \(C=RA\) of a dyadic public ring tuple with no common CRT zero, it applies with polynomial bit time at fixed \(q,\ell\) when the [common polynomial degree](https://github.com/mxym/math/blob/579f0e401ad79822200b65288cea39807f427051/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-common-polynomial-degree.md) is logarithmic, using its explicit position-grouped tree. The equality with the known Gaussian quotient uses orthogonality of the dyadic power basis, not independence of arbitrary embeddings after CRT. It remains an evaluation of the specified forward measure, not the standard random-coefficient search or decision problem.

## 2. Scalar point weights with arbitrary bit-encoded time

We need \(\log p_t(x)\) to \(S\) bits, with \(x,t\) supplied as rationals and \(t>0\). Reduce \(x\) to \([-1/2,1/2]\) exactly. For \(t\ge1\), the Fourier series can be truncated at \(K=O(\sqrt{S+1})\), with uniform absolute tail \(O(e^{-cK^2})\). It has denominator safely away from zero:
\[
       p_t(x)\ge 1-2\sum_{k\ge1}e^{-k^2}>1/5,
\]
for example by bounding the tail from \(k=2\) by \(e^{-4}/(1-e^{-5})\). Thus uniform additive precision suffices before taking a logarithm. Very large \(t k^2\) terms can be discarded directly.

For \(0<t\le1\), Poisson summation gives
\[
 \log p_t(x)=\tfrac12\log(\pi/t)-\pi^2 x^2/t
       +\log\!\sum_{m\in\mathbb Z}
                \exp[-\pi^2(m^2+2mx)/t].                            \tag{3}
\]
The last sum is at least one and has Gaussian tails independent of \(t\), since \(m^2+2mx\ge |m|(|m|-1)\). Two terms may tie at a boundary; both are included and the exact rational expressions in the exponent are nonnegative. Its logarithm is computable with absolute error \(2^{-S}\) in polynomial bit time using \(O(\sqrt{S+1})\) terms. Although the detached middle term may be huge, its integer-part bit length is \(O(L)\), and computing \(\pi^2\) with \(S+O(L)\) bits suffices for its required absolute accuracy. This is a log-weight computation, not an absolute approximation of the original tiny density.

The choice between the two scalar heat series follows [Kurz–Gilitschenski–Hanebeck](https://arxiv.org/abs/1405.6397); exponential scaling in the general theta problem also appears in [Deconinck et al.](https://arxiv.org/abs/nlin/0206009). The issue here is uniform logarithmic bit cost with a separately encoded wide dynamic range, in preparation for combining positive weights without cancellation.

## 3. Scalar interval weights

Let the arc have positive rational length \(a\le1\), and unwrap it as \([u,v]\subseteq[0,2]\) with length \(a\) by an integer shift. We describe the same logarithmic precision bound for its probability under \(p_t\).

For \(t\ge1\), use the average of \(p_t\) on the interval and add \(\log a\). In the Fourier expansion the mean cosines are
\(\cos(2\pi k(u+v)/2)\operatorname{sinc}(\pi k a)\), where \(\operatorname{sinc}(z)=\sin(z)/z\) with its continuous extension at zero. They are bounded by one, so the above tail estimate and positive lower bound apply to the average. Division by the positive \(a\) needs only \(O(L)\) extra working bits.

For \(0<t\le1\), let
\(\delta=\min_{m\in\mathbb Z}\operatorname{dist}(0,[u+m,v+m])\), a rational in \([0,1/2]\) found from the nearest integer endpoints or an integer inside the interval. The interval probability is
\[
 \sqrt{\pi/t}\,e^{-\pi^2\delta^2/t}
           \sum_{m\in\mathbb Z}
                     \int_{u+m}^{v+m} e^{-\pi^2(x^2-\delta^2)/t}\,dx. \tag{4}
\]
The factored sum is at least \(e^{-2\pi^2}\min(a/2,t)\): take a closest point and a one-sided interval of that length on a side which stays inside the same translated arc; if its distance is \(\delta\), a further distance \(h\le t\) increases the square by at most \(2t\). As \(a,t\) are positive binary rationals, the lower bound is at least \(2^{-O(L)}\). For \(|m|\) large the integrand has uniform tail \(e^{-c(|m|-2)^2}\), since \(x\in[u+m,v+m]\), \(\delta\le1/2\), and \(t\le1\). Thus \(O(\sqrt{L+S+1})\) shifts suffice for relative precision \(2^{-S}\) in the sum.

Split each retained interval on zero if necessary, and reverse a negative piece. For a piece \([x_0,x_0+b]\) with \(x_0\ge0\), detach its leading factor \(e^{-\pi^2(x_0^2-\delta^2)/t}\le1\). The remaining integral is
\[
        J=\int_0^b e^{-\alpha h-\gamma h^2}\,dh,
            \qquad \alpha=2\pi^2 x_0/t,\quad \gamma=\pi^2/t.         \tag{5}
\]
For a zero-length piece take zero. Otherwise choose a binary scaling \(s\) within a fixed constant factor below \(\min(b,1/\alpha,1/\sqrt\gamma)\), interpreting \(1/\alpha=+\infty\) at zero. Finding it uses only size comparisons on binary rationals up to fixed constants, since a fixed multiplicative approximation to \(\pi^2\) suffices. Change variables \(h=s z\). Now \(\alpha s,\gamma s^2\le1\). If \(b/s\) stays within the chosen fixed factor, the scaled interval already has bounded length. Otherwise one of \(\alpha s,\gamma s^2\) is bounded below by a positive absolute constant, so the scaled integrand has at least exponential decay for \(z\ge1\). Truncate the scaled interval at \(O(L+S+1)\); the omitted tail is smaller than the required absolute precision \(2^{-S-O(L)}\). On the retained interval the exponent is \(O((L+S+1)^2)\). The Taylor polynomial of \(e^{-z}\) on this nonnegative exponent range has remainder at most \(z^{M+1}/(M+1)!\), so a polynomial degree in \(L+S\) suffices. Expand it on the quadratic in (5) and integrate the polynomial exactly with rational approximations to the coefficients. The magnitude of coefficients and intermediate sums is at most \(2^{\operatorname{poly}(L+S)}\), allowing polynomial working precision despite cancellation within this scalar quadrature. Rational integration, exponential factors detached above, and \(\log(\pi/t)\) thus have polynomial bit cost. The lower bound on the factored sum converts its absolute precision into the required log precision in (4).

This argument allows very small interval lengths and arbitrarily small binary heat times simultaneously. It does not rely on a Lipschitz approximation of an interval by a density sample, which would need a separate control on the slope.

## 4. Positive contraction and error propagation

For an edge-rooted subtree with coordinates \(E\), retain a table indexed by \(s\in V_E\cap V_{\bar E}\). Its entry is the total product weight of all assignments of those coordinates with subtotal \(s=\sum_{j\in E}H_j z_j\). At a leaf this is a finite sum of the scalar weights just computed. At a binary node split into \(E_1,E_2\), add over pairs of child subtotals whose sum is \(s\) and multiply their entries. No allowed summand leaves either child interface: if \(s\in V_{\bar E}\), then \(s_1=s-s_2\in V_{\bar E}+V_{E_2}\), and similarly for the other child. At the root take subtotal zero. This gives the exact unnormalized contraction of (1) algebraically, with at most \(q^w\) states per edge and \(O(Nq^{3w})\) terms. Basis and state computations are ordinary finite-field linear algebra.

Carry out the contraction in logarithmic coordinates. A product adds logs. The log of a sum of positive terms is evaluated as
\[
                \max_i v_i+\log\sum_i e^{v_i-\max_i v_i}.
\]
The normalized sum is at least one. Terms with \(v_i-\max v\) below a threshold linear in the working precision and the log term count can be discarded, and all other exponentials have polynomial working range. This is the standard shifted [log-sum-exp evaluation](https://arxiv.org/abs/1909.03469), used here with certified arbitrary precision. It is 1-Lipschitz in the maximum norm on its input logs. Thus if each node approximates its log operation to error \(\eta\), the error of all its entries is at most the sum of child error bounds plus \(\eta\). The same holds at leaves with the scalar log-weight error included. Taking \(\eta=2^{-P}/(10N+10)\), and allowing the same precision for subtracting \(\log|C|=(N-r)\log q\), makes the final error at most \(2^{-P}\). Finite log entries have magnitude at most \(N2^{O(L)}+N\log q\) by the positive scalar bounds and the trivial assignment count, so their integer parts themselves have polynomial bit length. This proves (2).

The scope is certified evaluation of one given spherical forward point or box at freely specified precision. No complexity claim for general dense uniform public designs, nonspherical noise, conditional inference, or an application to a concrete scheme follows.
