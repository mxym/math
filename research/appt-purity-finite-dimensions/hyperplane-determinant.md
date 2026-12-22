# A determinant correction for the hyperplane norm estimate

**Yongxian Zhang** · AI-assisted research draft. All spaces are finite dimensional and complex. We use the notation of [the reciprocal scale argument](hyperplane-sharp.md#1-two-reciprocal-choices-of-scale). The correction below couples two blocks of a single compression.

## 1. An inequality on the two smaller spaces

Let $e\in\mathcal X\otimes\mathcal Y$ be a unit vector of largest squared Schmidt coefficient $m$, let $D:\mathcal X\to\mathcal Y$ be linear, and let $R$ be Hermitian. Suppose $x\ge0$ and
$$
 (u\otimes v)^*R(u\otimes v)
 \ge 2x\,|e^*(u\otimes v)|\,|v^*Du|
 \qquad(u\in\mathcal X,\ v\in\mathcal Y).
$$
Then
$$
 \boxed{\quad \|R\|_{\rm F}^2+2x^2(1-m)\|D\|_{\rm F}^2
               \le(\mathrm{Tr}\,R)^2 .\quad} \tag{1}
$$

**Proof.** In Schmidt coordinates write $e=\sum_i s_i|ii\rangle$ and pad both spaces to the same dimension by zeros. For fixed $u$ let $R_u$ be the compression of $R$ by $v\mapsto u\otimes v$, and put $f=(s_i\bar u_i)_i$, $p=Du$. Then
$$
 R_u\succeq \pm x(fp^*+pf^*).
$$
On the plane spanned by $f,p$ the determinant of the operator on the right is $-x^2(\|f\|^2\|p\|^2-|f^*p|^2)$. The determinant of the compression of $R_u$ to this plane is at least the absolute value of that determinant. Indeed, after adding $\epsilon I$ to this positive compression, conjugation of the right side by its inverse square root gives a Hermitian contraction. Let $\epsilon$ decrease to zero. The dependent case has zero right side in the following estimate, which now follows by summing the nonnegative principal minors of order two in a basis extending the plane. We get
$$
 (\mathrm{Tr}\,R_u)^2-\mathrm{Tr}(R_u^2)
 \ge 2x^2(\|f\|^2\|p\|^2-|f^*p|^2). \tag{2}
$$

For a standard circular complex Gaussian $u$, the expected left side is
$$
 (\mathrm{Tr}\,R)^2-\mathrm{Tr}(R^2)
 +\|\mathrm{Tr}_{\mathcal Y}R\|_{\rm F}^2
 -\|\mathrm{Tr}_{\mathcal X}R\|_{\rm F}^2 .
$$
This follows by the two pairings of the two conjugated coordinates with the two unconjugated coordinates. The same pairings give
$$
 \mathbb E[\|f\|^2\|p\|^2-|f^*p|^2]
 =\|D\|_{\rm F}^2+\sum_{i,j}(s_j^2-s_i^2)|D_{ij}|^2
    -\sum_{i,j}s_i s_j D_{ij}\overline{D_{ji}} .
$$
Interchange the two factors, which replaces $D$ by $D^*$. On averaging the two estimates the marginal terms cancel, as do the terms with $s_j^2-s_i^2$. The last sum is at most $m\|D\|_{\rm F}^2$ by $2|D_{ij}D_{ji}|\le |D_{ij}|^2+|D_{ji}|^2$. This proves (1). $\square$

## 2. Keeping the off-diagonal block in the norm calculation

Use [the reciprocal scale test (2)](hyperplane-sharp.md#1-two-reciprocal-choices-of-scale) with $r=xe$, $x>0$, $a=\mathrm{Tr}\,A$, $b=\mathrm{Tr}\,B$, $L=a+b$. Set
$$
 q=2x\sqrt{ab},\quad c=e^*Ze,\quad b_0=\mathrm{Tr}\,Z-c,\quad
 g=b_0+c+q,\quad d=\|D\|_{\rm F}.
$$
For every $0\le\nu<1$,
$$
 \begin{aligned}
 2xd&\le g,\\
 \|E\|_{\rm F}^2&\le b(g+2xd),\qquad
 \|F\|_{\rm F}^2\le a(g+2xd),\\
 \|Z\|_{\rm F}^2&\le
 g^2-qc-\nu gq+\tfrac12\nu^2q^2+
      \frac{\nu}{1-\nu} b_0 q-2x^2(1-m)d^2 . \tag{3}
 \end{aligned}
$$

Indeed the [proof of the reciprocal scale lemma](hyperplane-sharp.md#1-two-reciprocal-choices-of-scale) gives $2xd\le g$ and
$$
 R_\theta=Z+\theta ee^*+(x^2/\theta)A\otimes B,\qquad
 R_\theta(z)\ge G(z)\ge2|c_0d_0|
$$
for every $\theta>0$, with $z=u\otimes v$, $c_0=xe^*z$, $d_0=v^*Du$ and $G(z)=Z(z)+2|c_0|\sqrt{A(u)B(v)}$. Thus (1) applies to every $R_\theta$. Using it in [the variable scale inequality](second-weight.md#1-choice-of-scale) with $\theta=q/[2(1-\nu)]$ gives the last line of (3). At $q=0$ let $\theta\downarrow0$.

For the middle line, retain $G(z)+2|c_0d_0|$ in place of $2G(z)$ in the estimate for the first harmonic. The same two reciprocal radii, subtraction and minimization give
$$
 |v^*E(u\otimes v)|^2\le B(v)\,[G(z)+2|c_0d_0|],
$$
including the zero cases by the limiting argument there. For fixed unit $u$ write $E_u v=E(u\otimes v)$. Sum the resulting bound for the absolute first power over an eigenbasis of a unitary giving the trace norm of $E_u$. By Cauchy–Schwarz, the squared trace norm is at most
$$
 b\left[\mathrm{Tr}\,(R_\theta)_u+
 2x\left\|(\langle u|\otimes I)e\right\|\|Du\|\right].
$$
Sum over an orthonormal basis of $u$, using $\|E_u\|_{\rm F}\le\|E_u\|_1$ and Cauchy–Schwarz once more. The infimum of $\mathrm{Tr}\,R_\theta$ is $g$. This proves the estimate for $E$ and interchange gives the one for $F$.

In the [hyperplane application](hyperplane-uniform.md#2-the-cross-blocks-after-separating-one-Schmidt-term), $m$ is the largest squared Schmidt coefficient after deleting the chosen term and renormalizing the remaining vector. In particular (3) requires no bound on the dimension of the remaining spaces.
