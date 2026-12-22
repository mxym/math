# Approximating block-positive operators when one marginal is diffuse

**Yongxian Zhang** · AI-assisted research draft. We improve the $10h^{1/24}$ estimate in [the earlier approximation theorem](gaussian-witness.md#1-三个结论). One second-moment inequality suffices. The construction uses only spectral calculus and a common scalar cutoff.

Work in finite complex bipartite dimensions. A decomposable Hermitian operator is a sum $A+B^\Gamma$ with $A,B\succeq0$. We use the Frobenius norm $\|\cdot\|_{\rm F}$ and the operator norm $\|\cdot\|$. Either partial transpose gives the same cone since full transposition preserves positive semidefiniteness.

**Theorem 1.** Let $W$ be block positive of trace one, and let $h$ be the operator norm of either marginal. There exist $A,B\succeq0$ with
$$
 \begin{gathered}
 \mathrm{Tr}(A+B)\le1,\qquad
 \mathrm{rank}\,A+\mathrm{rank}\,B\le4/h,\\
 \boxed{\quad\|W-A-B^\Gamma\|_{\rm F}^2\le 2\sqrt{2h}+h.\quad} \tag{1}
 \end{gathered}
$$
In particular the distance is $O(h^{1/4})$ uniformly in both dimensions.

## 1. Truncation with a shared threshold

Use the specified factor as the first one, with marginal $H=\mathrm{Tr}_B W$ and first-factor partial transpose. The partial trace of the square of a trace-one block-positive operator is dominated by its corresponding marginal. Indeed in any row basis $\|W_{ij}\|_{\rm F}^2\le H_{ii} H_{jj}$ by the [block norm estimate](en/triangular.md#1-local-marginals). Sum over $j$ for any chosen first row. Consequently
$$
 \mathrm{Tr}_B W^2\preceq H\preceq hI,\qquad
 \mathrm{Tr}_B (W^\Gamma)^2\preceq\bar H\preceq hI.
$$

Set $a=\sqrt{h/2}$. Choose the least $\tau\ge a$ for which
$$
 A=(W-\tau I)_+,\qquad B=(W^\Gamma-\tau I)_+,\qquad
 u=\mathrm{Tr}(A+B)\le1.
$$
This is possible by continuity, with $u=1$ whenever $\tau>a$. Since $\mathrm{Tr}\,W^2=\mathrm{Tr}(W^\Gamma)^2\le1$, the total number of retained eigenvalues is at most $2/a^2=4/h$. We have
$$
 \|A^\Gamma\|,\ \|B^\Gamma\|\le\kappa=\frac{h}{4\tau}\le a/2. \tag{2}
$$
Indeed $(x-\tau)_+\le x^2/(4\tau)$ bounds each marginal of interest in norm by $\kappa$. Use $\|C^\Gamma\|\le\|\mathrm{Tr}_B C\|$ for $C\succeq0$ from [the Gaussian comparison, (3)](quantitative-flat.md#1-a-second-moment-test-used-twice).

## 2. A variance inequality on the residual

Write
$$
 Z=W-A-B^\Gamma,\quad x=\|Z\|_{\rm F}^2,\quad c=\mathrm{Tr}(AB^\Gamma).
$$
Both $Z$ and $Z^\Gamma$ are bounded above by $(\tau+\kappa)I$. Since $c=\mathrm{Tr}(A^\Gamma B)$, (2) gives $2|c|\le\kappa u$. On the support of $A$, the operator $W-A$ acts as $\tau I$, and similarly for $W^\Gamma-B$ on the support of $B$. Hence
$$
 \mathrm{Tr}(WZ)=x+\tau u-2c\ge x+(\tau-\kappa)u .
$$

Apply the [Gaussian variance inequality (2)](quantitative-flat.md#1-a-second-moment-test-used-twice) to the Hermitian $Z$ and the block-positive $W$,
$$
 [\mathrm{Tr}(WZ)]^2
 \le\mathrm{Tr}(WZ^2)+\mathrm{Tr}[W^\Gamma(Z^\Gamma)^2]
                    +\mathrm{Tr}[H\,\mathrm{Tr}_B Z^2].
$$
The last term is at most $h x$. In the first term, expand $W=Z+A+B^\Gamma$. Then
$$
 \begin{aligned}
 \mathrm{Tr}(Z^3)&\le(\tau+\kappa)x,\\
 \mathrm{Tr}(A Z^2)&=\|Z A^{1/2}\|_{\rm F}^2
   =\|(\tau I-B^\Gamma)A^{1/2}\|_{\rm F}^2
   \le(\tau+\kappa)^2\mathrm{Tr}\,A,\\
 \mathrm{Tr}(B^\Gamma Z^2)&\le\kappa x .
 \end{aligned}
$$
Apply the same bounds to the second term with $A,B$ interchanged. This proves
$$
 [x+(\tau-\kappa)u]^2
 \le(2\tau+4\kappa+h)x+(\tau+\kappa)^2 u . \tag{3}
$$

If $\tau=a$, then $\kappa=a/2$. For $x>4a+h$, the cross term on the left of (3) is $a x u\ge(3a/2)^2 u$, leaving $x^2\le(4a+h)x$, a contradiction. If $\tau>a$, then $u=1$, so expansion gives
$$
 x^2\le(6\kappa+h)x+4\tau\kappa\le(3a+h)x+2a^2.
$$
This is also impossible for $x>4a+h$. As $4a=2\sqrt{2h}$, the two cases prove (1).

## 3. A restriction on possible separating witnesses

For any PPT operator $I+X$ and trace-one block-positive $W$, (1) implies
$$
 -\mathrm{Tr}[W(I+X)]\le\sqrt{2\sqrt{2h}+h}\,\|X\|_{\rm F}.
$$
Indeed the decomposable part pairs nonnegatively and $\mathrm{Tr}\,Z=1-u\ge0$. Thus for a fixed positive separation gap relative to $\|X\|_{\rm F}$, both local marginals must have an eigenvalue bounded away from zero. The bound does not exclude arbitrarily small gaps.

For the conversion to trace and rank bounds without a marginal hypothesis see the [linear comparison](linear-comparison.md).
