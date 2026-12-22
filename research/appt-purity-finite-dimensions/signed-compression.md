# A partial-transpose eigenvector test for perturbations of both signs

**Yongxian Zhang** · AI-assisted research draft with a [rational interval certificate](signed-compression-check.py). The argument uses the [two Schmidt weight estimate](hyperplane-diagonal.md#3-using-the-two-largest-schmidt-weights). We work over finite-dimensional complex bipartite spaces, $m,n\ge2$, with first-factor partial transpose $\Gamma$.

For Hermitian $X$ write $X=X_+-X_-$ for its positive and negative parts, both positive semidefinite. Set
$$
 N(X)=\|X_+\|_{\rm F}+\|X_-\|_{\rm F}.
$$
Use $\|\cdot\|$ for operator norm. Consider separability of $I-X$ in the given orientation.

## 1. Statements

**Theorem 1.** Suppose $I-X$ is PPT. Let $\psi$ be a unit eigenvector of $X^\Gamma$ with eigenvalue $f$. Choose Schmidt bases with $\psi=\sum_i s_i|ii\rangle$ and $s_i\ge0$. In the corresponding conjugate basis on the transposed factor, let $b\ge0$ bound the diagonal entries of $X$ at $|ii\rangle$ for $s_i>0$. In particular one may take $b=\|X_+\|$. If
$$
 a=f-b>0,\qquad N(X)^2\le 2.17\,a^2, \tag{1}
$$
then $I-X$ is separable. Moreover, if a trace-one block-positive $W$ pairs to zero with $I-X$, then $f=1$ and $W=(\psi\psi^*)^\Gamma$.

For example when $X\preceq0$, one can take $b=0$ in Theorem 1. The next result has no eigenvector hypothesis.

**Theorem 2.** For any row of the following table, assume the first three columns. Then PPT of $I-X$ implies separability, and APPT implies AS. For every supporting trace-one block-positive $W$ at a PPT point in this family, $W^\Gamma$ is the projector onto the one-dimensional kernel of $I-X^\Gamma$.

| Sign of $X$ | Upper bound on $\|X\|$ | Upper bound $M$ on $N(X)^2$ | $\sigma$ | $r$ |
|---|---:|---:|---:|---:|
| $X\succeq0$ | $1/800$ | $2.01$ | $0.9685$ | 310 |
| $X\succeq0$ | $1/1000$ | $2.04$ | $0.9735$ | 380 |
| arbitrary | $1/2500$ | $2.04$ | $0.973$ | 510 |
| arbitrary | $1/5000$ | $2.08$ | $0.984$ | 880 |
| arbitrary | $1/10000$ | $2.12$ | $0.9905$ | 1510 |
| arbitrary | $1/30000$ | $2.14$ | $0.9955$ | 3470 |

For subtractions this improves the [previous trace-free estimate](flat-subtractions.md). A [separate criterion](bounded-subtractions.md) allows $1/400$ under a trace bound. The constants are sufficient and no optimality claim is made.

## 2. Two comparison matrices of opposite signs

Let $Q=\psi\psi^*$, $L=Q^\Gamma$, $u_i=s_i^2$, and $d=\sum_i u_i^2$. Let $h\ge k$ be the two largest $u_i$, adding zeros if necessary. The off-diagonal Schmidt pairs of $L$ have eigenvalues $\pm s_i s_j$ for $i<j$. Each sign has squared sum $(1-d)/2$ on these pairs. Thus
$$
 f=\mathrm{Tr}(LX)\le b+\sqrt{(1-d)/2}\,N(X).
$$
By (1), $h^2\le d\le1-2/2.17<0.3^2$. Put
$$
 g_i=\frac1{1-2u_i},\qquad v_i=s_i g_i,\qquad
 \widehat v=\sum_i v_i |ii\rangle,\qquad
 A=\sum_i u_i g_i=1+2\sum_i u_i^2 g_i .
$$
Define the positive semidefinite operators
$$
 R_\pm=\sum_{i<j} w_{ij}(|ij\rangle\pm|ji\rangle)
                        (\langle ij|\pm\langle ji|),\qquad
 w_{ij}=s_i v_j+v_i s_j.
$$
Their choice uses the eigenvector equation and the removal of diagonal slots. Indeed
$$
 \begin{aligned}
 \|R_\pm\|_{\rm F}^2
 &=4\sum_{i<j} w_{ij}^2
 =4\left(\sum_i(1-2u_i)v_i^2+A^2\right)=4A(1+A),\\
 R_\pm^\Gamma
 &=D\pm\left(\psi\widehat v^*+\widehat v\psi^*-2G\right),\\
 D&=\sum_{i\ne j}w_{ij}|ij\rangle\langle ij|,\qquad
 G=\sum_i u_i g_i|ii\rangle\langle ii|.
 \end{aligned} \tag{2}
$$
In the definition of $D$, use the symmetric extension of the weights. By $X^\Gamma\psi=f\psi$ and the bound on the diagonal entries,
$$
 \mathrm{Tr}(R_+X_+)+\mathrm{Tr}(R_-X_-)
 \ge \mathrm{Tr}[(R_+-R_-)X]\ge4(f-b)A=4aA .
$$

Set $\beta=\|X_+\|_{\rm F}/N(X)$ and $\alpha=a/(1+A)$. Take $R=\beta R_+-(1-\beta)R_-$. Convexity of the squared Frobenius norm gives
$$
 \begin{aligned}
 \|X-\alpha R\|_{\rm F}^2
 &\le\frac{\|X_+-\alpha\beta R_+\|_{\rm F}^2}{\beta}
 +\frac{\|X_--\alpha(1-\beta)R_-\|_{\rm F}^2}{1-\beta}\\
 &\le N(X)^2-8\alpha a A+4\alpha^2 A(1+A)\\
 &\le a^2\left(2.17-\frac{4A}{1+A}\right). \tag{3}
 \end{aligned}
$$
When either weight vanishes the corresponding summand is omitted.

## 3. What the comparison costs on the hyperplane

Set $P=I-Q$. For any trace-one block-positive $W$, let $Y=PW^\Gamma P$, $t=\mathrm{Tr}\,Y\ge0$. If $t=0$, the norm bound $\|W^\Gamma\|_{\rm F}\le1$ forces $W^\Gamma=Q$. Assume $t>0$. Put $q=\sqrt{hk}$, $c=1/(1-q)$, and let $C(h,k)$ be the positive root in $C$ of
$$
 (1-3h) C^2=1+8h^2+2(h+k)c^2+4h^2 c+
                        2\sqrt{2h(h+k)}\,c C . \tag{4}
$$
By the [hyperplane estimate (5)](hyperplane-diagonal.md#3-using-the-two-largest-schmidt-weights),
$$
 \|Y\|_{\rm F}\le t C(h,k),\qquad
 O=\sum_{i\ne j}Y_{ij,ij}\le c t .
$$
All terms in $O$ are nonnegative. Since $Y\psi=0$, (2) gives
$$
 \mathrm{Tr}(YR^\Gamma)=(2\beta-1)\mathrm{Tr}(YD)-2\mathrm{Tr}(YG)
          \le\mathrm{Tr}(YD)-2\mathrm{Tr}(YG).
$$

Apply the [phase estimate (2)](hyperplane-diagonal.md#1-a-trace-on-the-off-diagonal-entries) to $e_l-s_l s$ with weight $u_l g_l$ and sum over $l$. This bounds $-\mathrm{Tr}(YG)$ by a sum of the entries of $O$, with coefficient at $i\ne j$ equal to
$$
 \begin{aligned}
 s_i s_j\left[u_i g_i(1-u_i)+u_j g_j(1-u_j)
                  +\sum_{l\ne i,j}u_l^2 g_l\right]
 &=s_i s_j\left[u_i+u_j+(A-1)/2\right].
 \end{aligned}
$$
Write $\phi(z)=2z/(1-2z)+2z$. Adding the cost of $D$ and observing $s_i s_j\le q$ yields
$$
 \alpha\mathrm{Tr}(YR^\Gamma)
 \le a t\, q c \left(1+\frac{\phi(h)+\phi(k)}{1+A}\right). \tag{5}
$$

## 4. A rational cover

Define $A_0=1+2h^2/(1-2h)+2k^2/(1-2k)\le A$. For $0\le k\le h\le0.3$ with $2.17-4A_0/(1+A_0)\ge0$, the scalar inequality we need is
$$
 C(h,k)\sqrt{2.17-\frac{4A_0}{1+A_0}}
       +q c\left(1+\frac{\phi(h)+\phi(k)}{1+A_0}\right)<1 . \tag{6}
$$
The [certificate](signed-compression-check.py) checks this with 260 terminal boxes, with maximum depth 13. Here is a specification of the computation.

1. Start with the square $[0,0.3]^2$. For each box discard it if the lower endpoint for $k$ exceeds the upper one for $h$. Otherwise increase the lower endpoint for $h$ to at least the lower one for $k$ and decrease the upper endpoint for $k$ to at most the upper one for $h$ when computing the bound.
2. Use lower endpoints in $A_0$ and upper endpoints in $q,c,\phi$ and (4). These substitutions give upper bounds for both terms of (6) by monotonicity. If the upper bound for the radicand is strictly negative the box has no relevant points. For (4), use the quadratic formula with positive square root. The positive root increases as either right-hand coefficient increases or the left-hand coefficient decreases.
3. Use exact rational operations, replacing the square root of $x\ge0$ by $(1+\lfloor\sqrt{\lfloor10^{18}x\rfloor}\rfloor)/10^9$. If the upper bound is below one, accept. Otherwise bisect the longer original side and check both closed pieces, preferring the $h$ side at a tie. The script raises an error on failure to finish by depth 36.

Since the right side of (3) is nonnegative, (6) applies. Combining (3), (5), (6) and $A\ge A_0$ gives $\mathrm{Tr}(Y X^\Gamma)<a t$. The eigenvector equation removes the cross terms, so
$$
 \mathrm{Tr}[W(I-X)]=1-f+f t-\mathrm{Tr}(Y X^\Gamma)>1-f+(f-a)t\ge0 .
$$
For $t=0$ the pairing is $1-f\ge0$ and $W^\Gamma=Q$. This proves Theorem 1 by duality, including the equality case.

## 5. Forcing the eigenvalue condition

Take a row of Theorem 2 and let $b$ denote its operator norm bound. If $\mathrm{Tr}(WX)\ge1$ for a trace-one block-positive $W$, we claim $f=\lambda_{\max}(X^\Gamma)>\sigma$. Assume otherwise and take $s=\sigma$ in the [square root comparison](square-comparison.md). We have $\|X\|_{\rm F}^2\le N(X)^2\le M$.

For $X\succeq0$, use (1)–(3) there directly. For arbitrary signs the same argument holds with the constants
$$
 \begin{gathered}
 (2r+1)b<s,\qquad d_0=s-rb,\qquad D_0=s+(2r+1)b,\qquad p_0=rb^2/d_0,\\
 C=\sqrt M,\qquad \delta=(1+M/(2d_0^2))M/(r+1),\qquad
 e=b+p_0,\qquad j^2=(s+b)D_0 r b^2/d_0^2 .
 \end{gathered}
$$
Indeed in that proof center $X$ at zero, so each block is bounded in norm by $b$ and $\nu(JE_u)\le b$ in its notation. Use $\|J\|_{\rm F}^2\le M/2$ from the two rectangular blocks. The contraction (4) there holds without a sign restriction. The covariance matrices $L_u$ lie between $(s-(2r+1)b)I$ and $D_0 I$, and $\int L_u\,d\mu\preceq r(s+b)I$ by the bound on the partial trace of $G$. This gives the stated $j^2$ upon minimizing over the positive scale.

In both cases the [rational check](signed-compression-check.py) verifies
$$
 E=(1+C/(2s))\delta/s+Ce/(2s),\qquad
 (1-s)(1-s-E-p_0)>j^2,\qquad M\le2.17(s-b)^2 .
$$
Thus the assumption $f\le s$ gives $\mathrm{Tr}(WX)<1$, impossible. As $f>s>b$, Theorem 1 applies with this $b$. This excludes every negative pairing and classifies the equality witnesses. If $I-X^\Gamma$ has a kernel, each rank-one projector onto a unit vector in the kernel gives a supporting functional after partial transpose. Applying Theorem 1 with the same chosen $\psi$ to all of them forces nullity one. Global unitary conjugation preserves the hypotheses for the absolute version, proving Theorem 2.
