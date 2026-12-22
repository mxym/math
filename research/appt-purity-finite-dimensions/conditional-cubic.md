# A conditional cubic estimate by two-point radial sampling

**Yongxian Zhang** · AI-assisted research draft. This gives a smaller constant in the [conditional product estimate](hyperplane-uniform.md#1-a-conditional-product-estimate). We work over finite-dimensional complex spaces.

**Lemma 1.** Let $B$ be positive semidefinite of trace one. Let $p$ be a real nonnegative polynomial of bidegree $(2,2)$, homogeneous in each of $v,\bar v$. Suppose
$$
 f_l(v)=\sum_{a,b,c} T^l_{abc}\bar v_a v_b v_c,\qquad
 \sum_l |f_l(v)|^2\le(v^*Bv)p(v).
$$
For a standard circular complex Gaussian $g$,
$$
 \sum_{l,a,b,c}\overline{T^l_{abc}}(T^l_{abc}+T^l_{acb})
 \le\frac{15}{7}\,\mathbb E p(g). \tag{1}
$$

**Proof.** The left side is twice the sum of the squared Frobenius norms of the tensors symmetrized in the last two slots. We may diagonalize $B$, with diagonal $\beta_i$, and assume the tensors are symmetric in those slots. Draw $v_i=\sqrt{X_i}\exp(\mathrm i\theta_i)$ with all variables independent, phases uniform, and $X_i$ of mean one supported on the two roots of $x^2-3x+1=0$. Then $\mathbb E X_i^j$ for $j=0,1,2,3,4$ equals $1,1,2,5,13$ respectively. In particular $\mathbb E p(v)=\mathbb E p(g)$ by phase averaging and the first two radial moments. Write $D=\sum_i\beta_i X_i>0$.

We show that $\mathbb E |f_l(v)|^2/D$, with the quotient inside expectation, is at least $7/15$ times the contribution of $T^l$ on the left of (1). Drop $l$ and group by phases. The denominator is independent of phases.

**Three distinct indices.** The contribution for a fixed $a$ and unordered pair $\{b,c\}$ of distinct other indices is $4|T_{abc}|^2\mathbb E[X_a X_b X_c/D]$. The expectation is at least $1/2$, by Cauchy–Schwarz using $\mathbb E[X_a X_b X_c]=1$ and $\mathbb E[X_a X_b X_c D]\le2$. The corresponding norm contribution in (1) is $4|T_{abc}|^2$.

**A repeated positive index.** When $a\ne b=c$, the contribution is $|T_{abb}|^2\mathbb E[X_a X_b^2/D]$, and the norm contribution is $2|T_{abb}|^2$. Write $x=X_a,\ y=X_b,\ H=(x+4y)/5$. The four possible outcomes give
$$
 \mathbb E\frac{xy^2}{H}=\frac{14}{15},\quad
 \mathbb E\frac{xy^2}{H^2}=\frac{28}{45},\quad
 \mathbb E\frac{x^2y^2}{H^2}
 =\mathbb E\frac{xy^3}{H^2}=\frac{14}{15}.
$$
For example these identities follow by substituting the two roots $a_0<b_0$ with probabilities $(b_0-1)/(b_0-a_0)$ and $(1-a_0)/(b_0-a_0)$. Independence then gives $\mathbb E[xy^2 D/H^2]\le14/15$. Cauchy–Schwarz proves $\mathbb E[xy^2/D]\ge14/15$.

**A single phase.** The remaining terms of phase $\exp(\mathrm i\theta_c)$ are $v_c\sum_i t_i X_i$ with $t_i=2T_{iic}$ if $i\ne c$ and $t_c=T_{ccc}$. Their norm contribution is $S=\sum_i k_i|t_i|^2$ with $k_c=2,\ k_i=1$ otherwise. Use the probability measure with density $X_c$ and write $\mathbb E_c$ for expectation there. Under this measure the variables are still independent, have means $k_i$ and variances one. Let
$$
 F=\sum_i t_i X_i,\qquad G=\sum_i k_i t_i(X_i-k_i) .
$$
Then $\mathbb E_c[F\bar G]=S$ and $\mathbb E_c[D|G|^2]\le2S$. Indeed each multiplier $X_j$ gives zero mixed terms between distinct centered variables. For $i\ne c$ one has $\mathbb E_c[X_j(X_i-1)^2]\le2$, including $j=i$ by the third radial moment. For $i=c$ one has $\mathbb E_c[X_j(X_c-2)^2]=1$, including $j=c$ by the fourth. Thus $\mathbb E_c[|F|^2/D]\ge S/2$ if $S>0$, and the same is immediate for $S=0$.

Summing the phase groups gives (1) by the hypothesis. $\square$

**Corollary 2.** With the hypotheses and notation of [the conditional product estimate](hyperplane-uniform.md#1-a-conditional-product-estimate),
$$
 \|E P_e\|_{\rm F}^2\le\frac{15}{7(1-m)}\,b(b_0+\delta).
$$
For $b>0$ take $B/b$ in Lemma 1, the cubics $v^*Ew_{ij}$ and the polynomial $b\sum_{i<j} w_{ij}^*Z'w_{ij}$. The tensor expression on the left of (1) is exactly the sum of the right sides of (4) of the cited argument. There it is bounded below by $(1-m)\|EP_e\|_{\rm F}^2$. The expected value of the polynomial is $b(b_0+\delta)$. For $b=0$ all cubics vanish, so the same conclusion follows from the lower bound. This replaces $2+\sqrt2$ by $15/7$ without changing the product hypotheses.
