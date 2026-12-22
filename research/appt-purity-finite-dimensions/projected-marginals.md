# A separable compression of the square roots of pure-state marginals

**Yongxian Zhang** · AI-assisted research draft. This gives a lossless form of the [diagonal projection estimate](en/frobenius.md#4-preserving-diagonal-terms-in-the-orthogonal-complement).

Work in finite-dimensional complex bipartite space. For a unit vector $\psi$ put
$$
 Q=\psi\psi^*,\quad P=I-Q,\quad U=\mathrm{Tr}_B Q,\quad
 V=\mathrm{Tr}_A Q,\quad D=\sqrt U\otimes\sqrt V,\quad M=Q^\Gamma ,
$$
where $\Gamma$ denotes partial transpose on the first factor. Use Schmidt coordinates $\psi=\sum_{i=1}^a s_i|ii\rangle$, $s_i>0$, and write $u_i=s_i^2$, $d=\sum_i u_i^2$.

**Theorem 1.** The compression $PDP$ is separable. In fact, for $c_\ell\ge0$ with $\sum_\ell c_\ell\le1$, set
$$
 T_c=\sum_{\ell=1}^a c_\ell|\ell\ell\rangle\langle\ell\ell|
       +\sum_{1\le i\ne j\le a}s_i s_j|ij\rangle\langle ij|.
$$
Then $PT_cP$ has a product decomposition inside $\psi^\perp$ with at least the following weight left at $|ij\rangle$ for $i\ne j$,
$$
 s_i s_j(1-b_{ij}),\qquad
 b_{ij}=c_i(1-u_i)+c_j(1-u_j)+\sum_{\ell\ne i,j}c_\ell u_\ell . \tag{1}
$$
In particular $T_u=D$ and then
$$
 1-b_{ij}\ \ge\ (u_i+u_j)(1-u_i-u_j)+u_i^2+u_j^2 . \tag{2}
$$

**Proof.** On the diagonal subspace identify $P|\ell\ell\rangle$ with the coefficient vector $v^{(\ell)}=e_\ell-s_\ell s$. For any coefficient vector $v\perp s$, write $\widehat v=\sum_i v_i|ii\rangle$. The [phase average](en/triangular.md#1-local-marginals) gives a product decomposition of
$$
 \widehat v\widehat v^*+\sum_{i\ne j}|v_i v_j|\,|ij\rangle\langle ij| .
$$
Indeed take the two factors with entries $\sqrt{|v_i|}\exp(\mathrm i\theta_i)$ and $\sqrt{|v_i|}\exp(\mathrm i\arg v_i-\mathrm i\theta_i)$, with a zero entry if $v_i=0$. Independent uniform third roots of unity suffice. Every resulting product vector is orthogonal to $\psi$.

Apply this decomposition with weights $c_\ell$ to the vectors $v^{(\ell)}$. At $|ij\rangle$ the total used is
$$
 \sum_\ell c_\ell|v_i^{(\ell)}v_j^{(\ell)}|=s_i s_j b_{ij}\le s_i s_j ,
$$
since each coefficient of $c_\ell$ in (1) lies in $[0,1]$. The unused weights give the remaining product projectors. For $c=u$ use $\sum_{\ell\ne i,j}u_\ell^2\le(1-u_i-u_j)^2$ in (1) to get (2). $\square$

**Corollary 2.** If $Y=PWP$ for a block-positive $W$, then
$$
 2\mathrm{Tr}(Y^\Gamma M_-)=2\mathrm{Tr}(Y^\Gamma M_+)
  =\mathrm{Tr}(YD)
  \ge\sum_{i\ne j}s_i s_j(1-b_{ij})\langle ij|Y|ij\rangle\ge0 \tag{3}
$$
with $c=u$ and with $M_-,M_+$ the positive semidefinite negative and positive parts. This also holds if $Y=PYP$ is only assumed nonnegative on product vectors in $\psi^\perp$.

Indeed $|M|^\Gamma=D$ in Schmidt coordinates and $\mathrm{Tr}(Y^\Gamma M)=\mathrm{Tr}(YQ)=0$. Pair the decomposition with $Y$. In particular equality at zero in (3) forces every $\langle ij|Y|ij\rangle$ with $1\le i\ne j\le a$ to vanish. The argument does not claim that a compression of an arbitrary separable operator is separable.
