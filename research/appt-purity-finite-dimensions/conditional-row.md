# A conditional trace estimate after deleting a Schmidt direction

**Yongxian Zhang** · AI-assisted research draft. We strengthen the [one-direction estimate](five-row.md) when no single term in any of the inner Schmidt vectors is too large. A [short script](conditional-row-check.py) verifies the polynomials in this argument.

Use decreasing squared Schmidt coefficients $u_i$ and the setting of the [simultaneous trace tests](simultaneous-traces.md) with $Y$ a positive multiple of a compression of a block-positive operator, normalized to trace one. Suppose
$$
 d_\psi\ge0.14,\qquad 1.94\le y=\|Y\|_{\rm F}\le2.07,\qquad
 \frac{u_1}{1-u_2}\le0.34 .
$$
For a set $S$ of $n$ indices write $s=\sum_{i\in S}u_i$ and $d_S=\sum_{i\in S}u_i^2$.

**Theorem 1.** For $w=2\mathrm{Tr}(Y^\Gamma M_-)$ one has
$$
 w\ge-0.2-0.0305 n+[0.5905+0.1225(y^2-4)]s-0.66d_S . \tag{1}
$$

## 1. Two additional estimates in the row calculation

Fix an index with $h=u_i\ge0.04$. The largest weight of the inner normalized Schmidt vector after deleting this index is at most $m_0=0.34$. In fact $u_2/(1-u_1)\le u_1/(1-u_2)$ since $u_1+u_2\le1$. The second weight ratio of the inner vector is at most $0.34/0.66<0.52$. Hence the [two-weight theorem](second-weight.md) permits $L_e=4.71>2.17^2$ as the squared norm factor on the inner hyperplane.

Use [the notation of the one-direction estimate](five-row.md#1-deleting-an-arbitrary-schmidt-direction), in particular $M=m_i$, $L=L_i$, $x=\sqrt{(1-h)/h}$, $X=x^2$, $H=1+X$, $b_0=1-M$, $c=H(M-L)$, $q=xr$, $g=b_0+c+q$. Here $0\le r\le L$, $b_0,g\ge0$ and $M\ge-1/X$. Put
$$
 H_0=1-h,\qquad f=1/5,\qquad j=1-fH_0,\qquad
 C=\frac{15}{7(1-m_0)} .
$$
Choose $\delta=0.3$ for $1.39\le x\le2.015$ and $\delta=0.5$ for $2.015\le x\le4.9$.

Take the [inner hyperplane estimate](schmidt-purity.md#1-keeping-the-norm-on-the-inner-hyperplane) with weight $f$ and the original bound with weight $1-f$, using the reciprocal scale $\nu=1/4$ on both branches. For the cross blocks use the [conditional estimate](second-weight.md#2-scalar-comparison) with weight $\delta$ and the bound $4Lg$ with weight $1-\delta$. Thus
$$
 \begin{aligned}
 y^2\le{}&L^2-r^2/2+(j+1/(2X))g^2-jqc-(j-h^2)c^2\\
 &+j(-gq/4+q^2/32+b_0q/3)+(1-j)L_e b_0^2\\
 &+4(1-H_0\delta)Lg+2H_0\delta C b_0 L
   +4H_0\delta C m_0 b_0\sqrt{L^2-r^2}. \tag{2}
 \end{aligned}
$$
Indeed in the conditional estimate the imbalance multiplied by $L$ is $\sqrt{L^2-r^2}$.

Excluding the last term, the derivative in $q$ at fixed $M,L$ is
$$
 (1/X+3j/4)g+(13j/16-1/X)q+4jb_0/3+4(1-H_0\delta)L .
$$
As $j\ge0.8$ and $x\ge1.39$, this is at least $4jb_0/3$ up to $q=xL$. Use
$$
 \sqrt{L^2-r^2}\le\theta L+(L-r)/(2\theta),
 \qquad \theta=\frac{3H_0\delta C m_0}{2xj}.
$$
The second term costs exactly $(4xjb_0/3)(L-r)$ after multiplication by the coefficient in (2). Therefore a valid upper bound is obtained by taking $r=L$ in the first three lines of (2) and replacing the final square-root term by
$$
 \frac{6(H_0\delta C m_0)^2}{xj}b_0L .
$$

## 2. Verification

This is a quadratic in $M,L$. As in the [unconditional row calculation](five-row.md#2-scalar-test), the coefficient of $L^2$ is negative. Complete the square to upper bound $y^2$ by $a+dM+bM^2$ with $b>0$ and $Xd>2b$. The [script](conditional-row-check.py) uses the scaling factor $HXJ$, $J=H-fX$, so $j=J/H$ and there are no variable denominators before completing the square.

For the same $\beta_i$ and the same intervals for its formulas as in that calculation, put
$$
 p=-0.0305+[0.5905+0.1225(y^2-4)]h-0.66h^2 .
$$
The script checks the preceding signs and
$$
 (y^2-a)\beta_i^2-d\beta_i p-bp^2>0 .
$$
The left side is concave in $y^2$, so the two endpoints suffice. Thus $\beta_i M>p$ by monotonicity for $M\ge-1/X$. For $h<0.04$ one has $p<0$ so $\beta_i=0$ suffices. The contributions outside $S$ can be made nonnegative as in the unconditional argument. Summing in the simultaneous trace test proves (1).
