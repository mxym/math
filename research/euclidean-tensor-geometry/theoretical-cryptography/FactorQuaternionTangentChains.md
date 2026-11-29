# The second-order obstruction at a flat quaternion echo baseline

The [polarized four-coordinate compiler](FactorPolarizedQuaternionEcho.md) uses a unit monomial baseline $A$ and a weak perpendicular signal $sB\mathbf j$. It is natural to try to cancel its quadratic norm defect by adding terms of size $s^2$ without changing the useful first-order signal. For this particular baseline, the first-order directions that admit such a cancellation have an exact classification. Nonconstant real echo signals fail it; a quantitative version bounds how much a correction of this type can improve. The result is conditional on this ansatz, not a disproof of another compiler or of $P=BQP$.

## 1. Dephase the baseline

By independent orthogonal changes of input coordinates, it suffices to take $A(v)=\prod_i(a_i+\mathbf i b_i)$. On the product unit circles put $g_i=a_i+\mathbf i b_i=e^{i\theta_i}$ and $z_i=\bar g_i/g_i=e^{-2i\theta_i}$. Dephase any real four-coordinate multilinear tensor as
\[
                         F(v)=A(v)(P(z)+Q(z)\mathbf j).
\]
Both $P,Q$ are complex **analytic multiaffine** polynomials in the $z_i$, because each real-linear scalar in $(a_i,b_i)$ is a linear combination of $g_i,\bar g_i$; conversely every such pair gives a real multilinear tensor. The norm square on the torus is $|P|^2+|Q|^2$.

One may allow a general first-order deformation
\[
             P_s=1+sP_1+O(s^2),\qquad Q_s=sQ_1+O(s^2)
\]
in uniform norm on the torus. If its squared-norm defect is $o(s^2)$, then $\Re P_1=0$ on the torus, so $P_1$ is an imaginary constant by Fourier uniqueness. Such a constant phase can be absorbed into the leading factor. With or without this absorption, the mixed Fourier coefficients at degree $s^2$ can come only from $|Q_1|^2$. To see this without assuming a second derivative, the linear cross term from $P_s-1$ has only all-nonnegative or all-nonpositive frequencies; the square $|P_s-1|^2=s^2|P_1|^2+O(s^3)$ has constant second-order coefficient. Hence every **mixed** coefficient, with at least one positive and at least one negative exponent, of $|Q_1|^2$ must vanish.

## 2. The integrable transverse directions are exactly chains

Write $Q_1=\sum_{S\subseteq[n]}c_S z^S$. It has no mixed frequencies in its squared modulus if and only if its support is a chain under set inclusion.

The only-if direction uses an extremal pair. If there are incomparable supported sets $S,T$, choose such a pair maximizing $|S\mathbin\triangle T|$. Its difference exponent is positive on $S\setminus T$ and negative on $T\setminus S$, both nonempty. Any other pair producing this exact exponent has the same two difference sets and differs only in its common part, say $R'$ instead of $S\cap T$. If $R'$ is different, combine the first set of the original pair with the second set of that other pair. They are still incomparable and now differ additionally on the nonempty symmetric difference of the two common parts, a contradiction. The selected mixed coefficient is therefore the single nonzero number $c_S\overline{c_T}$. Conversely a chain clearly has no mixed differences.

Every chain direction is actually the derivative of an **exactly normed** word. Choose a variable order so the chain sits inside the full suffix chain. At the flat word all axes are $\mathbf i$. Change axis $j$ to
\[
        U_j(s)=\frac{\mathbf i+s h_j\mathbf j}
                          {\sqrt{1+s^2|h_j|^2}},\qquad h_j\in\mathbb C .
\]
The perpendicular derivative of the dephased word from this site is
\[
                   \frac{h_j}{2i}(1-z_j)\prod_{i>j}z_i.
\]
Indeed $\mathbf j g_i=\bar g_i\mathbf j$, and $b_j/g_j=(1-z_j)/(2i)$. A leading unit perturbation with derivative $h_0\mathbf j$ supplies $h_0\prod_i z_i$. The displayed differences and final monomial span all $n+1$ suffix monomials. Set unused chain coefficients to zero, and combine with an optional leading imaginary constant derivative in the first component. Thus the criterion characterizes the possible first-order derivatives of exact words at the flat monomial, not only necessity for $o(s^2)$ defect.

For completeness one can also produce a simpler second-order completion for a chain: choose analytic multiaffine $P_2$ with $2\Re P_2=-|Q_1|^2$, taking the nonnegative Fourier frequencies and half the constant term. Then $(1+s^2P_2,sQ_1)$ has squared-norm defect exactly $s^4|P_2|^2$ before an optional leading phase.

## 3. A real polarized echo does not have this tangent direction

In the polarized compiler the transverse signal is $B$ real before dephasing, so $Q_1=B/A$ satisfies $Q_1(z)=z^{[n]}\overline{Q_1(z)}$ on the torus. Its support is invariant under set complement. A chain invariant this way has no proper nonempty set, because such a set and its complement are incomparable. Therefore any integrable real signal has the special form
\[
                      B(v)=c_{\varnothing} A(v)
                              +\overline{c_{\varnothing}}\overline{A(v)} .
\]
It is constant on any fixed level of $A$, in particular on the echo diagonal $v=w$, where $A=1$. A source Pauli expectation varying on that diagonal cannot be made $o(s^2)$ uniformly normed by a correction preserving the same baseline and first-order response.

For a fixed non-chain $Q_1$, let $\gamma$ be the magnitude of any one nonzero mixed coefficient of $|Q_1|^2$. If $P_s=1+O(s^2)$ and $Q_s=sQ_1+O(s^2)$ uniformly, its squared-norm defect is at least $\gamma s^2-O(s^3)$; the argument bounds that Fourier coefficient directly. An explicit echo on one source qubit already has this obstruction: take initial $|+\rangle$, a $Z$ rotation on each side of the polarized matrix element, and output $X$. Then $B(v,w)=\cos(\theta_v+\theta_w)$, $A=e^{i(\theta_v-\theta_w)}$, and $Q_1=(z_1+z_2)/2$ with $z_1=e^{-2i\theta_v},z_2=e^{2i\theta_w}$. Its mixed coefficient has magnitude $1/4$.

## 4. A uniform circuit-size version in the flat ansatz

One can avoid a potentially tiny individual mixed coefficient by using the [cubic stability theorem](FactorQuaternionCubicStability.md). Suppose $B$ is real, $|B|\le1$ on the torus, and its oscillation on some fixed level of $A$ is at least $g>0$. Assume $P_s=1+O(s^2)$ and $Q_s=sB/A+O(s^2)$ with uniform absolute constants. If $s$ is sufficiently small compared with $g/n^{5/2}$, the squared-norm defect obeys
\[
                            \epsilon\ \ge\ c\,g^2s^2/(n+1)^7.     \tag{1}
\]

Indeed the cubic theorem approximates $F_s$ by its reconstructed exact word within $O(n^3\sqrt\epsilon)$. Its leading unit and anchor axes differ from those of the flat word by $O(s)$: the normalized empty and singleton entries used by the evaluator already have this bound. This holds regardless of the recovered order. Expand the exact word to first order in these actual differences. The terms of total order at least two in the differences have norm $O(n^2 s^2)$ by the binomial estimate for the product of unit factors with small perturbations. The dephased perpendicular first-order part, divided by $s$, is a chain polynomial by the same suffix calculation. Consequently there exists a chain polynomial $R$ with
\[
              \|B/A-R\|_\infty
                   \le C\bigl(n^3\sqrt\epsilon/s+n^2s\bigr).
\]
Set the right-hand upper bound to $\eta$. Because the coefficients of $B/A$ are complement-paired, each intermediate support index of the chain has a partner absent from the chain. The $\ell_2$ norm of the corresponding actual coefficients is at most $\eta$ by Parseval on the absent partners. The chain coefficient errors also have $\ell_2$ norm at most $\eta$. Therefore its own intermediate coefficients have $\ell_2$ norm at most $2\eta$, and hence $\ell_1$ norm $O(\sqrt{n+1}\eta)$. On any fixed $A$ level the two endpoint monomials are constant since $z^{[n]}=A^{-2}$. The oscillation of $B$ is thus at most $C\sqrt{n+1}\eta$. Combining these bounds gives (1) for the stated small $s$.

If needed for separated repeated blocks, the lower bound also applies, up to constants, to the **range width** of each squared norm rather than its defect around one. Scale each block's squared norm midpoint to one; the scale change is $1+O(s^2)$ in the flat ansatz, and preserves the first-order response. On completely independent blocks the logarithmic norm ranges add exactly. Thus applying only such per-block corrections does not turn the weak product with $s\asymp 1/r$ into the $N^{-6}$ accuracy of the cubic receiver by letting the independent repetition count $r$ grow at fixed positive $g$ in the small-$s$ range. Indeed the resulting range is at least a constant times $1/(rn^7)$, whereas $N=rn$. A higher-accuracy compiler must alter more than this monomial baseline with a fixed first-order real echo and separate local square corrections.

For broader unitary polynomial synthesis context see [Haah on univariate product decomposition](https://arxiv.org/abs/1806.10236) and [Rossi–Chuang on multivariable signal processing](https://arxiv.org/abs/2205.06261). The result here concerns the tangent through a flat monomial in the genuinely multiaffine four-real-coordinate model. It does not exclude non-flat baselines, nonlocal accuracy corrections, or circuit-aware readout.

Run `python3 verify_factor_quaternion_tangent_chains.py` for exact support, Fourier and word-derivative replays.
