# A lower bound for the trace contribution of each Schmidt direction

**Yongxian Zhang** · AI-assisted research draft. This is a companion to the [simultaneous trace tests](simultaneous-traces.md). The only polynomial tests are in one variable, with an [integer verification](five-row-check.py).

Use the notation there, with $t=1$ and $Y$ a positive multiple of a hyperplane compression of a block-positive operator. Assume $1.8\le y=\|Y\|_{\rm F}\le2.21$, $d_\psi\ge0.14$, and $\max_i u_i\le0.58$. For a set $S$ of $n$ indices write
$$
 s=\sum_{i\in S}u_i,\qquad d_S=\sum_{i\in S}u_i^2,\qquad
 B(y)=0.165+0.0875y^2 .
$$

**Theorem 1.** One has
$$
 \boxed{\qquad w=\mathrm{Tr}(YD)\ge-0.2-0.026 n+B(y)s-\tfrac12 d_S .\qquad} \tag{1}
$$

## 1. Deleting an arbitrary Schmidt direction

Fix $i$ with $h=u_i\ge0.04$ and denote by $M=m_i$ its trace contribution as defined in the [simultaneous trace tests](simultaneous-traces.md). Write $x=\sqrt{(1-h)/h}$, $X=x^2,\ H=1+X$. We have $0.85\le x\le4.9$. We may use [the reciprocal scale calculation](hyperplane-sharp.md#2-compression-to-the-hyperplane) with this direction first. The product tests in that calculation do not require it to be a largest Schmidt direction. With $L=L_i$, $0\le r\le L$, $q=xr$, the remaining quantities satisfy
$$
 b_0=1-M,\qquad c=H(M-L),\qquad g=b_0+c+q\ge0 .
$$
In particular $g\le1+XM-(H-x)L$, so $M\ge-1/X$. Use [the variable scale bound (1)](second-weight.md#1-choice-of-scale) with $\nu=1/4$ for the $Z$ block and the original scale for the off-diagonal blocks. We get
$$
 y^2\le L^2-r^2/2+(1+1/(2X))g^2-qc-(1-h^2)c^2
         +4Lg-gq/4+q^2/32+b_0q/3 . \tag{2}
$$
At fixed $M,L$ the derivative of this upper bound in $q$ is
$$
 (1/X+3/4)g+(13/16-1/X)q+4b_0/3+4L.
$$
It is nonnegative up to $q=xL$ since $q/X\le L/x$, $g$ increases and $b_0\ge0$. Thus set $r=L$ in (2).

## 2. Scalar test

Let $Q(M,L)$ denote the resulting right side. Its coefficient of $L^2$ is strictly negative. Complete the square in $L$ to give
$$
 y^2\le \max_{L\in\mathbb R} Q(M,L)=a+dM+bM^2 .
$$
Use $\hat b=0.2$ on $[0.85,0.95]$ and $\hat b=b$ above that interval. As verified below, $\hat b\ge\max(0,b)$ and $d-2\hat b/X>0$ on the respective intervals. Thus $a+dM+\hat b M^2$ increases for $M\ge-1/X$. For $h\ge0.08$ one also has $a<1.8^2$, so $M>0$.

For $h\ge0.08$ use the prescribed $\beta_i$ in the simultaneous tests. At $0.04\le h<0.08$ in $S$ take $\beta_i=1.44h$. Set
$$
 p=-0.026+B(y)h-h^2/2 .
$$
We claim
$$
 a\beta_i^2+d\beta_i p+\hat b p^2<y^2\beta_i^2 . \tag{3}
$$
The left side is convex in $y^2$ and the right side affine, so we need only $y=1.8,2.21$. If $M\le p/\beta_i$, monotonicity and (3) would contradict (2). Hence $\beta_i M>p$.

For $h<0.04$ take $\beta_i=0$ since $p<0$. Outside $S$ set $\beta_i=0$ whenever permitted. All remaining contributions outside $S$ are nonnegative by $M>0$ for $h\ge0.08$. Summing the lower bounds in the simultaneous test proves (1).

**Verification.** The [script](five-row-check.py) expands $96X Q(M,L)$ using $g=1+XM-(H-x)L$. For a coefficient $c_2<0$ of $L^2$ in this scaled polynomial it writes the completed bound with denominator $-4c_2\cdot96X$. All sign tests are made on numerators, using $H^2\beta_i$ and $H^2p$ in (3). The ranges for $\beta_i=0.2$, $(0.06+0.82h)(1-h)$ and $1.44h$ are covered by $[0.85,1.72]$, $[1.70,3.40]$ and $[3.39,4.90]$ in $x$ respectively. On overlaps we test each expression on its full stated interval. On $[0.85,0.95]$ the change to $\hat b=0.2$ is tested separately. The [integer substitution](hyperplane-uniform-check.py) verifies positivity by coefficients after clearing denominators, with bisection if needed.
