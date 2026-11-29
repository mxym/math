# Sharp normalization for three-group pair phases replacing disjoint cubic phases

The gap-preserving pair-phase rewrite in [FactorWindingTrellis.md](FactorWindingTrellis.md) only gives an efficiently constructible **scaled** pair-phase average. We examine whether a pointwise replacement of the diagonal cubic phase by an ordinary bounded pair-phase average can make the scale harmless. Even allowing functions of entire pairs of groups and arbitrary correlated auxiliary variables independent of the data, the best common normalization for the phase of \(m\) disjoint CCZ gates is exponentially small. This is a statement about simulating the diagonal entries, not the weaker task of reproducing a particular circuit's acceptance probability.

## 1. Exact complex pair-product correlation

Write \(x,y,z\in\mathbb F_2^m\), with independent uniform inputs. Put
\[
 F(x,y,z)=(-1)^{\sum_{j=1}^m x_jy_jz_j},\qquad c=\cos(\pi/8).
\]
Then
\[
 \sup_{|u|,|v|,|w|\le1}
 \left|\mathbb E_{x,y,z}F(x,y,z)u(x,y)v(x,z)w(y,z)\right|=c^m. \tag{1}
\]
Here \(u,v,w\) are complex functions, with no complexity restriction or coordinatewise product assumption.

For the upper bound, let \(G(x,y)=\mathbb E_z F(x,y,z)v(x,z)w(y,z)\). Cauchy–Schwarz in \((x,y)\) bounds the squared correlation by \(\mathbb E|G|^2\). On expanding this square, fix \((z,z')\) and let \(d=z+z'\). Its summand is
\[
 \mathbb E_{x,y} (-1)^{\sum_j x_j y_j d_j} a(x)b(y),\qquad
 a(x)=v(x,z)\overline{v(x,z')},\quad b(y)=w(y,z)\overline{w(y,z')}.
\]
Average \(a,b\) separately over the inactive coordinates. The normalized Walsh kernel on the \(|d|\) active coordinates has \(L^2\)-operator norm \(2^{-|d|/2}\), because the unscaled Walsh matrix times its transpose is \(2^{|d|}I\). Both averaged functions have \(L^2\) norm at most one. The absolute value of the summand is bounded by \(2^{-|d|/2}\). Since \(d\) is uniform,
\[
 |\mathbb E Fuvw|^2\le
 \left(\frac{1+2^{-1/2}}2\right)^m=c^{2m}.
\]
No assumption about independence of the entries of \(a,b\) was needed.

For equality, take the product over coordinates of the pair phase
\[
 G_0(a,b,c_0)
  =\exp\left(\frac{i\pi}{4}
       \big[-a-b-c_0+2(ab+ac_0+bc_0)\big]\right).
\]
The summand \((-1)^{ab c_0}G_0(a,b,c_0)\) equals \(1\) at even parity and \(e^{-i\pi/4}\) at odd parity, by the integer expansion of \(a\oplus b\oplus c_0\). Hence its mean is \(\kappa=(1+e^{-i\pi/4})/2\) of magnitude \(c\). The product mean is \(\kappa^m\). Unary phases may be put in any one factor containing the bit. The witness uses eighth-root unary phases; it does not establish equality for the more restricted fourth-root unary class.

The upper bound extends without a coordinate decomposition: for \(F=(-1)^{T(x,y,z)}\) with \(T\) a trilinear form over \(\mathbb F_2\) on any three finite-dimensional binary spaces, it is
\[
 \left(\mathbb E_{d} 2^{-\operatorname{rank}(T(\cdot,\cdot,d))/2}\right)^{1/2}.
\]
For fixed \(d\), invertible row and column basis changes diagonalize the bilinear form to an identity block; the unused coordinates average away exactly as in (1). One can take the least bound over the three choices of duplicated group.

## 2. Exact and approximate pointwise replacements

Let \(t\) have an arbitrary law independent of \((x,y,z)\), with
\(P_t(x,y,z)=u_t(x,y)v_t(x,z)w_t(y,z)\), all factors of modulus at most one. If \(\mathbb E_t P_t=\lambda F\) pointwise, then \(|\lambda|\le c^m\): take correlation against \(F\), average over \(t\), and use (1). For
\[
 \mathbb E_{x,y,z}|\mathbb E_t P_t-\lambda F|\le\epsilon|\lambda|,
 \qquad 0\le\epsilon<1,
\]
the same argument yields \(|\lambda|\le c^m/(1-\epsilon)\). More generally, the right side is multiplied by \(A\) if the expectation is replaced by a signed or complex combination of total absolute weight \(A\). Fixed-data pairwise bit phases, even with all cross-block pair interactions, factor in precisely this way for each fixed value of any auxiliary bits, as long as the original groups \(x,y,z\) are kept.

The scale \(c^m\) is attainable for the **abstract mixture** class. With \(s=(x,y,z)\), take a uniform translate \(t\in\mathbb F_2^{3m}\) and let
\[
 P_t(s)=F(s)F(s+t)G_0^{\otimes m}(s+t).
\]
For each fixed \(t\), the cubic terms cancel in \(F(s)F(s+t)\), so this remains a bit-pair phase. Its expectation is exactly \(\kappa^m F(s)\). The pair coefficients may depend on \(t\). This construction is not a claim that one jointly quadratic phase in all data and auxiliary bits attains the bound.

For comparison, an exact jointly pairwise **modulo-four** implementation on one triple with two auxiliary bits is
\[
 \mathbb E_{u,v\in\{0,1\}}
 i^{ab+ac_0-au+2v(u+b+c_0)}=\tfrac12(-1)^{ab c_0}.
\]
The \(v\)-average selects \(u=b\oplus c_0\). Independent products give scale \(2^{-m}\) in this stricter syntax. With only one fair auxiliary bit, no exact nonzero constant scale exists on one triple. Write the unnormalized result \(i^{Q(a,b,c_0)}(1+i^{L(a,b,c_0)})\) for pairwise \(Q\) and affine integer \(L\bmod4\). Constant nonzero modulus forces either \(L\equiv0\), or all values of \(L\) odd. In the latter case \(L=1+2p\bmod4\) for an affine binary \(p\), and \(1+i^L=(1+i)i^{-p}\). The mod-four integer expansion of an affine binary bit is pairwise, so in either case the result has vanishing mixed third phase difference. The desired phase \((-1)^{ab c_0}\) has mixed third difference \(2\bmod4\), a contradiction. This does not assert an optimal multiblock scale within the jointly pairwise syntax.

## 3. Relationship to known bounds and the simulation question

The sign \(F\) is the three-party generalized inner product. The cylinder decomposition and Cauchy–Schwarz strategy come from the setting of [Babai, Nisan and Szegedy, Multiparty protocols, pseudorandom generators for logspace, and time-space trade-offs](https://doi.org/10.1016/0022-0000(92)90047-M) and [Viola and Wigderson, Norms, XOR Lemmas, and Lower Bounds for Polynomials and Protocols](https://doi.org/10.4086/toc.2008.v004a007). Equation (1) concerns the specific exact complex pair-function norm and its saturating phase, as needed for the pointwise compiler question; it is not an assertion of an exact Boolean protocol discrepancy.

A pointwise replacement of this type with only inverse-polynomial normalization loss cannot cover arbitrary circuits. This remains true even with many more than polynomially many auxiliary values. The result does **not** exclude an output-specific rewrite, a change of variables mixing the three groups, or an algorithm evaluating the paired path sum to accuracy relative to its quantum normalization. It neither gives a lower bound for arbitrary deterministic simulation nor settles \(P\) versus \(BQP\).

Run `python3 verify_factor_pair_phase_normalization_bound.py` in ordinary mode for exact cyclotomic checks of the witness, active Walsh kernels, translated mixtures, and the one- and two-auxiliary statements.
