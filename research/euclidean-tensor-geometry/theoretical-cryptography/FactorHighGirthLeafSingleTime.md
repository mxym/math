# A single-time reduction for ordinary high-girth quantum return at a leaf

**Theorem.** Fix an integer $a\geq 1$. The following promised problem is PromiseBQP-complete under deterministic polynomial-time **many-one reductions**. The input is an unweighted graph given by a Boolean neighbor circuit, a specified leaf, one nonnegative rational time bounded by a unary budget, and two rational probability thresholds separated by at least the reciprocal of a unary precision parameter. The graph is promised simple, connected and bipartite, of maximum degree three and girth at least $(\log_2 D)^a$, where $D$ is its order. Decide whether the ordinary probability of returning to the marked leaf at the one supplied time is at least the upper threshold or at most the lower threshold.

Only one graph, one leaf and **one time** are queried. No reference state or controlled evolution is required in the measurement. The precision in the reduction is inverse polynomial, not a fixed constant. This strengthens the reduction type in the [earlier leaf-return result](./FactorHighGirthLeafReturn.md), which used an explicit combination of many time queries. Neither 3-regularity of the full graph nor a constant separation of the final thresholds is asserted. As usual, a deterministic solver for the promise problem would imply P=BQP on total languages; no unconditional separation is proved.

## 1. Why a scalar calculation can choose the only query

Two established constructions are used:
- The [unweighted cubic clock](./FactorConstantGapCubicVertexReturn.md) encodes an amplified circuit with acceptance $p\leq1/3$ or $p\geq2/3$. Its old marked vertex $v$ is the initial singleton at work label $x_0$, sheet zero, copy zero. Put $q=(1+p)/2$. In the notation of that construction its return amplitude at time $t$ is $(\bar c(t)+\bar a(t)+\sigma\bar b(t)q)/2$. Its deterministic scalar grid search supplies a rational polynomially bounded $t$ with $|\bar b(t)|\geq1/40$, before choosing the middle sign $\sigma\in\{+1,-1\}$.
- Use the same unweighted subdivision, paired dimer-tree teeth and actual twin leaf as the [high-girth construction](./FactorHighGirthLeafReturn.md). Mark the proximal tooth of one particular old edge $v-w$: the first identity edge of the source barrier, with the same work label, sheet and copy at $w$. Its endpoint old vertices are therefore at clock positions 0 and 1. The even twin sector is denoted $H$, its symmetric leaf $b$, and its low spectral projection $P_{\rm low}$. The old graph adjacency is $A$. The physical probability is
$$
  \mathcal P(\tau)=\left(\frac{1+u_b(\tau)}2\right)^2,
  \qquad u_b(\tau)=\langle b,e^{-i\tau H}b\rangle\in[-1,1].
$$
The earlier quantitative estimate, with the same parameters independently of the central signs, is
$$
  \big|2\mu\langle b,P_{\rm low}e^{-i\mu t H}b\rangle
         -\langle v,e^{-itA}v\rangle\big|\leq 10^{-3}.
$$
Here $\mu=1+3(L/2+m_0-1/2)$ is polynomially bounded, $L$ is the number of subdivision interior sites per old edge and $m_0$ a prescribed full binary tree size. Time, girth and the uniform error requirements are met by exactly the same parameter choices as in that result.

A filter is still used in the **proof**, but it is not performed at the oracle or in the quantum return experiment. For these specially generated circuit graphs, the full marked-leaf amplitude at **every** candidate time, including all high-frequency modes, has the form
$$
  u_b(\tau)=\alpha(\tau)+\sigma\beta(\tau)q .
$$
The real functions $\alpha,\beta$ can be evaluated classically to inverse-polynomial accuracy, from the circuit description without knowing $p$. Since the earlier filtered readout distinguishes the two endpoints of this affine family, at least one candidate time has a large enough $|\beta|$. Choose that time without any return query.

## 2. The two-port clock moments are affine

We first show this for the three old moment sequences $(A^j)_{v,v}, (A^j)_{v,w}, (A^j)_{w,w}$, for every integer $j\geq0$. The square-root clock weights in this argument are only in analytically compressed sectors, not in the input graph.

In each of the nine completion-character sectors, the projections of $v,w$ have the same character phase and normalized weights at copy zero. The sheet splitting likewise contributes the same relative phases at sheet zero. Both vertices are barrier singletons, as the split into two rails starts *after* the first identity edge. Thus the symmetric-rail restriction is valid for these two vectors. In the signed mirror unfold and the accumulated-gate basis, their normalized representatives, for $i=0,1$, are
$$
   \frac{|i\rangle\otimes |x_0\rangle
    + |2k-i\rangle\otimes (P^{\mathsf T}V_\sigma P)|x_0\rangle}{\sqrt2}.
$$
Indeed the first edge is identity, and so is the last reflected edge, so the accumulated work maps do not distinguish 0 from 1 or $2k$ from $2k-1$. The pendant leaves in this character sector are carried along by the same accumulated gate as their attachment. Thus the resulting scalar decorated path $J_\chi$ is invariant under reflection, as in the marked-source calculation. For real polynomials $f$, symmetry and reflection yield the signed moment matrix element
$$
  (f(J_\chi))_{i,j}+\sigma q(f(J_\chi))_{i,2k-j},
  \qquad i,j\in\{0,1\}.
$$
The two cross terms coincide: $f(J_\chi)$ is symmetric, and reflection exchanges the two path copies.

The unsigned sector uses the same simultaneous X-basis diagonalization as the old source proof. Both marked vectors have work label $x_0$, hence the same basis coefficients. A first missing Hadamard edge is strictly after position 1, so the prefix contains both vertices. In that case take the two-port moment on the scalar prefix with its attached leaves. In the no-missing case take the folded scalar moment, equal to near-to-near plus near-to-far as above, with sign $+1$ and the bulk weights changed from $\sqrt2$ to $2$. Summing the polynomially many first-missing possibilities with their dyadic probabilities provides $c_{ij}(f)$, independent of $\sigma,p$. Averaging over the nine characters and two sheets proves that each old moment is affine in $\sigma q$ with computable coefficients. For $f(x)=x^j$ the coefficients can be found exactly in bit-polynomial time in $j$ and the circuit description, by repeated multiplication of the small scalar matrices followed by dyadic/integer averaging. This argument does not require explicitly enumerating the work basis or unsigned sectors.

For a useful comparison use two actual reference graphs obtained by replacing the end-test sign $D(x)$ by the constant $+1$ and $-1$, respectively, with fixed middle choice $\sigma=+1$. The readout wire is still in the $+1$ eigenstate of its flip, so these have $q=+1$ and $-1$. The clock, unsigned blocks, graph order, regularity, connectedness and marked pair are unchanged (the negative Hadamard 4-cycles before lifting are unchanged). The polynomial coefficient formulas coincide with their physical moments at these two values. The references are used symbolically, not submitted as return queries.

## 3. Exact full-spectrum moment propagation

Let $\widetilde H$ be the **physical** expanded adjacency and $b_0$ its marked real leaf. In the vertex split into old vertices and new interiors write
$$
 \widetilde H=\begin{pmatrix}0&E\\ E^{\mathsf T}&F\end{pmatrix}.
$$
The new-interior block $F$ is the direct sum of identical, reflection-symmetric, unweighted edge gadgets; call one gadget $F_e$. All matrices in this section are formal power series in $z$ about zero. For $R=(I-zF)^{-1}$, the constant term of every relevant inverse is the identity. Old degree three and symmetry of the gadget give
$$
 E R E^{\mathsf T}=3r_d(z)I+r_o(z)A,
$$
where $r_d,r_o$ are the end diagonal and cross entries of $(I-zF_e)^{-1}$. On the chosen edge write
$$
 E R e_{b_0}=h_L(z)e_v+h_R(z)e_w,
 \qquad d_b(z)=e_{b_0}^{\mathsf T}R e_{b_0}.
$$
These terms use only the one explicit polynomial-size interior gadget. The Schur identity for the marked diagonal is
$$
 \begin{split}
 \langle b_0,(I-z\widetilde H)^{-1}b_0\rangle
   &=d_b+z^2 s^{\mathsf T}(\gamma I-\delta A)^{-1}s,\\
 s&=h_L e_v+h_R e_w,\qquad
 \gamma=1-3z^2 r_d,\quad\delta=z^2r_o,\\
 (\gamma I-\delta A)^{-1}
   &=\gamma^{-1}\sum_{j\geq0}(\delta/\gamma)^j A^j .
 \end{split}
$$
The identities hold formally, including when physical spectra have repeated eigenvalues or eigenvalues at poles of an end resolvent. No separation of the high eigenvalues or analytic continuation at a pole is needed. The constant coefficient of $\gamma$ is one and that of $\delta$ is zero. Up to order $M$ the formula therefore uses only the old two-port moments of degree at most $M$. Inserting their affine formulas proves the asserted affine dependence of the physical moments, and then of the even moments by
$$
  \langle b,H^j b\rangle
     =2\langle b_0,\widetilde H^j b_0\rangle-\mathbf1_{j=0}.
$$

Here are explicit complexity details. Calculate gadget coefficients to order $M$ by iterating the integer adjacency, and the truncated series by formal convolution and inversion with constant term one. Exact clock calculations are in the fixed field $\mathbb Q(\sqrt2,\sqrt3)$. The original signed and unsigned clock matrices have norm $O(1)$, even after taking any field conjugate, by the absolute row-sum bound. Thus each numerator coordinate in this field for their $j$-th moment needs $O(j)$ bits before the final weights, by expanding in the four embeddings; the weight denominators divide $18\cdot 2^n$ if there are $n$ work wires. There are only polynomially many entries in the scalar models. For the integer formal series, every coefficient through order $M$ still has polynomial bit length: the gadget coefficients are bounded by $3^M$, and compositions of positive degrees through $M$ use at most $M$ factors of this size and exponentially many in $O(M)$ indexed compositions. Multiplication and addition only combine a polynomial number of such truncated series with the clock moments and their common denominator. This coarse polynomial bound suffices for exact bit complexity; $\widetilde H$ itself is never constructed.

The coefficient sequences for $\alpha,\beta$ are the half-sum and half-difference of the even moment sequences at the two references. Both reference even adjacencies have norm at most three, hence each such moment coefficient is bounded by $3^j$ in absolute value and the time responses have Lipschitz bound three. At a rational time $\tau$, take the exponential Taylor series through $M=C(1+|\tau|+\log(1/\eta))$ for a sufficiently large absolute $C$. For $j>M$, $(3|\tau|)^j/j!\leq(3e|\tau|/j)^j$, so the tail for either coefficient is at most $\eta$. The retained terms can be summed in the fixed field; powers of the rational time and factorials have bit lengths polynomial in $M$ and the input time's bit length. Round their real values to the reserved error. Even powers suffice for the diagonal of a bipartite adjacency. This yields deterministic bit-polynomial estimates of $\alpha,\beta$ at all polynomially bounded times and inverse-polynomial accuracies.

## 4. Extracting one time and explicit promised thresholds

Use $\sigma=+1$ for the reference pair, and put
$$
  \beta_{\rm low}(\mu t)=\tfrac12\left(
   \langle b,P_{\rm low}^{(+)}e^{-i\mu tH^{(+)}} b\rangle
  -\langle b,P_{\rm low}^{(-)}e^{-i\mu tH^{(-)}} b\rangle\right).
$$
The uniform old-to-low-band estimate for the two actual reference graphs implies
$$
  \left|2\mu\beta_{\rm low}(\mu t)-\bar b(t)/2\right|\leq10^{-3}.
$$
Use the same period-16 trapezoid as the earlier filter, equal to one up to $4/\mu$ and zero from $8/\mu$ onwards, with coefficients $c_j$. It is the convolution of two intervals rescaled by $\mu/4$, so $c_0=3/(4\mu)$ and $|c_j|\leq\min(3/(4\mu),4\mu/(\pi^2 j^2))$ for $j\ne0$. Split at $\lfloor\mu\rfloor$ to get $\sum_j |c_j|\leq6$ for $\mu\geq2$ (use $\lfloor\mu\rfloor\geq\mu/2$). At $K=\lceil 10^6\mu^2\rceil$, the tail, after scaling by $2\mu$, is at most $16\mu^2/K\leq10^{-3}$. Both reference spectra are filtered by this same trapezoid. Consequently,
$$
  \left|2\mu\sum_{|j|\leq K} c_j\beta\big(|\mu t-\pi j/8|\big)\right|
       \geq 1/80-2/1000 > 1/100.
$$
There is therefore at least one candidate with $|\beta|\geq1/(1200\mu)$. This deduction uses no measurement.

Approximate all candidate times by nonnegative rationals within $1/(10^5\mu)$, and their $\beta$ values to $1/(2\cdot10^4\mu)$ by the preceding calculation. Choose the largest estimated magnitude. Rounding time loses at most $3/(10^5\mu)$ in the true coefficient, and picking by estimates loses at most $1/(10^4\mu)$. Thus at the selected $\tau_*$ the true magnitude is at least $1/(2000\mu)$, and its sign is known. Set the real query graph's middle sign to make $\sigma\beta(\tau_*)>0$. All quantities searched are polynomially bounded, with polynomial-size rational discretizations.

For $q\in[-1,1]$, affine interpolation between the two references shows the physical unsquared amplitude $r(q)=(1+\alpha+\sigma\beta q)/2$ lies in $[0,1]$. It is strictly increasing. Take $q_0=2/3,q_1=5/6$; as $r(q_1)-r(q_0)=|\beta|/12$, the corresponding two probabilities differ by at least $|\beta|^2/144\geq 1/(576000000\mu^2)$. Compute a rational upper rounding of $r(q_0)^2$ and a rational lower rounding of $r(q_1)^2$, each within $1/(10^{10}\mu^2)$, using the same scalar evaluation with a sufficient error reserve. This leaves separation greater than $1/(10^9\mu^2)$. The unary precision parameter can be $\lceil 10^9\mu^2\rceil$; time has the usual polynomial unary bound. Supply just the marked physical leaf and the selected time on the one circuit graph. Its succinct encoding, degree, connectedness, bipartiteness and arbitrarily large fixed-power logarithmic girth follow unchanged from the [physical expansion](./FactorHighGirthLeafReturn.md).

Membership is by sparse-Hamiltonian simulation to inverse-unary-precision error and sampling the ordinary return of the vertex state. The reduction proves the promised many-one completeness. The inverse-polynomial probability gap is not replaced by a constant through any of the arguments above.

## Replay and context

Run `python3 verify_factor_high_girth_leaf_single_time.py` without `-O` in this directory. The replay uses the adjacent earlier checkers to construct small actual cubic clocks and edge gadgets, but computes the two-port moments and propagated series anew, checking against direct integer walk counts on the physical expanded graphs. The asymptotic one-time choice and the error bounds are analytical.

The roles of [Childs' unweighted scattering construction](https://arxiv.org/abs/0806.1972), [Janzing–Wocjan's path-count and diffusion contrasts](https://arxiv.org/abs/quant-ph/0610235) and the broader [sparse time-evolution entry problem](https://arxiv.org/html/2410.13937v2) are as described in the earlier clock notes. The [2026 Wocjan related preprint](https://arxiv.org/abs/2605.11228) treats identifying hidden base graphs via an oracle; its small spectral blocks concern that oracle setting. Here the clock ports and the new gadget resolvent make the **unfiltered affine coefficients** computable on explicitly specified succinct circuit graphs, which is what permits the stronger many-one readout rather than invoking extra measurements. These comparisons do not establish publication priority.
