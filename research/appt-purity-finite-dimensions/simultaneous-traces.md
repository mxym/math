# Simultaneous trace tests in the Schmidt basis

**Yongxian Zhang** · AI-assisted research draft. This note strengthens the [nonnegative pairing with the pure negative part](projected-marginals.md) when several one-coordinate tests are effective together. All scalars given as decimals are rational. A [short integer check](simultaneous-traces-check.py) handles six pairs of intervals.

Let $\psi=\sum_i s_i|ii\rangle$ be a unit vector in Schmidt coordinates, $s_i\ge0$, $u_i=s_i^2$, $d_\psi=\sum_i u_i^2$, $Q=\psi\psi^*$, $P=I-Q$. Zero padding allows equal local dimensions. Write
$$
 D=\sum_{i,j}s_i s_j |ij\rangle\langle ij|,\qquad M=Q^\Gamma .
$$
Let $Y=PYP$ be Hermitian and nonnegative on product vectors orthogonal to $\psi$. For the trace $t=\mathrm{Tr}\,Y$ consider the following quantities,
$$
 \ell_i=Y_{ii,ii},\qquad L_i=\sum_{j\ne i}(Y_{ij,ij}+Y_{ji,ji}),\qquad
 m_i=L_i+\ell_i/(1-u_i).
$$
For $u_i<1$ the number $t-m_i$ is the trace remaining after deleting row and column $i$ of the tensor coordinates and compressing to the hyperplane perpendicular to the remaining Schmidt vector. In fact, the uncompressed trace there is $t-L_i-\ell_i$ and the removed unit direction $(\psi-s_i|ii\rangle)/\sqrt{1-u_i}$ has expectation $u_i\ell_i/(1-u_i)$.

**Theorem 1.** Assume $d_\psi\ge0.14$ and $\max_i u_i\le0.58$. For $u_i\ge0.08$ put
$$
 \beta_i=\min\{0.2,(0.06+0.82u_i)(1-u_i)\}.
$$
For $u_i<0.08$ take any $0\le\beta_i\le1.44u_i$. Then
$$
 \boxed{\quad 2\mathrm{Tr}(Y^\Gamma M_-)=\mathrm{Tr}(YD)
      \ge\sum_i\beta_i m_i-0.2t .\quad} \tag{1}
$$
This can be combined with the unconditional lower bound zero. The $m_i$ need not have been obtained from a common choice of estimates for the individual directions.

**Proof.** Put $\alpha=0.2$ and
$$
 d_i=\alpha+u_i-\frac{\beta_i}{1-u_i},\qquad \bar d=\sum_i u_i d_i .
$$
The difference between the two sides in the inequality is the pairing of $Y$ with an operator having diagonal entries $d_i$ on $|ii\rangle$ and $\alpha+s_i s_j-\beta_i-\beta_j$ on $|ij\rangle$, $i\ne j$. We can compress that operator by $P$ without changing the pairing.

We have $0.1544\le d_i\le0.306$ and $d_i\ge0.14+0.18u_i$. For $u_i\ge0.08$, $d_i$ is the maximum of $0.14+0.18u_i$ and $u_i(1-0.2/(1-u_i))$, the latter at most $(1-\sqrt{0.2})^2<0.306$. For smaller $u_i$ use $0.2+u_i-1.44u_i/(1-u_i)\le d_i\le0.2+u_i$, testing the concave lower bound and its difference with $0.14+0.18u_i$ at the two endpoints. In particular $\bar d\ge0.14+0.18d_\psi\ge0.165$.

For $i\ne j$ put $z_{ij}=s_j|ii\rangle-s_i|jj\rangle$. A direct entrywise calculation gives
$$
 P\left(\sum_i d_i |ii\rangle\langle ii|\right)P
   =\sum_{i<j}(d_i+d_j-\bar d)\,z_{ij}z_{ij}^* .
$$
All coefficients on the right are nonnegative since $2(0.1544)>0.306$. The [phase decomposition](projected-marginals.md) makes $z_{ij}z_{ij}^*$ separable after adding the two product projectors $|ij\rangle\langle ij|,|ji\rangle\langle ji|$, each with weight $s_i s_j$. The products in this decomposition are orthogonal to $\psi$. Hence it suffices that
$$
 0.2+s_i s_j(1.165-d_i-d_j)-\beta_i-\beta_j\ge0 . \tag{2}
$$

Write $x=s_i,\ y=s_j,\ u=x^2,\ v=y^2$. For $u$ and $v$ respectively we can replace $\beta_i,\beta_j$ by the following upper bounds $b(x),b(y)$ in (2),
$$
 b(x)=\begin{cases}
 1.45x^2,&0\le x\le0.28,\\
 (0.06+0.82x^2)(1-x^2),&0.28\le x\le0.502,\\
 0.2,&0.502\le x\le0.77 .
 \end{cases}
$$
Either choice is allowed at the breakpoints. In the small overlap with $u<0.08$ the middle polynomial exceeds $1.44u$ by testing the endpoints. Increasing $\beta_i$ cannot increase the left side of (2) unless $xy>1-u$. In this last event $u>0.4$ since $y\le0.77$, and $\beta_i=0.2$ is already exact in that range up to $0.58$. The same reasoning applies to $j$.

After multiplication by $200(1-u)(1-v)$ the resulting inequality is
$$
 (40+(153-200u-200v)xy)(1-u)(1-v)
 -200 b(x)(1-u-xy)(1-v)-200 b(y)(1-v-xy)(1-u)\ge0.
$$
The [script](simultaneous-traces-check.py) applies the [integer substitution](hyperplane-uniform-check.py) on each of the six rectangles up to symmetry. Every coefficient after clearing denominators is nonnegative. Thus the compressed operator is separable, proving the inequality. The equality of traces in (1) follows from $2M_-^\Gamma=D-Q$.
