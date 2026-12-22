# A quantitative PPT theorem for subtractions and an explicit two-level cutoff

These are AI-assisted research drafts. No claim of priority, peer review or formal certification is made. The arguments use the [Gaussian comparison](quantitative-flat.md) and [hyperplane ball](hyperplane-ball.md) from the same directory. All finite decimals are rational constants. A [standard-library checker](flat-subtractions-check.py) verifies the numerical comparisons.

## 1. Statement

**Theorem 1.** In arbitrary finite bipartite complex dimensions let
$$
 X\succeq0,\qquad \|X\|_\infty\le1/20000,\qquad
 \|X\|_{\rm F}^2\le 2.0005 .
$$
Then $I-X$ is separable if and only if it is PPT. Consequently $I-X$ is absolutely separable if and only if it is APPT. At any PPT point of this family having a trace-one block-positive supporting functional $W$ with $\mathrm{Tr}[W(I-X)]=0$, one has
$$
 W=(\psi\psi^*)^\Gamma,\qquad (I-X^\Gamma)\psi=0
$$
for a unit vector $\psi$, and the kernel of $I-X^\Gamma$ has dimension one.

**Theorem 2.** A positive operator with exactly two spectral levels, of multiplicities $k$ at the higher level and $l$ at the lower one, is absolutely separable if and only if it is APPT whenever
$$
 k\ge 1035,\qquad l\ge 799980000 . \tag{1}
$$
These are sufficient cutoffs. The sharper case distinction in Section 4 requires only the cutoff at the relevant end. In particular it yields exact results for some ordered eigenvalues and Ky Fan norms in arbitrary dimension. The argument also gives sharp positive spectral sums of block-positive operators for every sufficiently large truncation.

## 2. A nearly singular direction

Use partial transpose on the first factor. Assume $I-X$ is PPT, and suppose a trace-one block-positive $W$ satisfies $\mathrm{Tr}(WX)\ge1$. We claim
$$
 f=\lambda_{\max}(X^\Gamma)>0.993. \tag{2}
$$
Indeed, suppose $f\le0.993$. Use [the comparison proof, (4)–(8)](quantitative-flat.md#2-finitely-many-rows-and-a-schur-complement) with
$$
 s=0.993,\quad M=2.01,\quad b=1/20000,\quad r=2700.
$$
Those formulas only require $(2r+1)b<s$, $\|X\|_\infty\le b$, $\|X\|_{\rm F}^2\le M$ and $f\le s$. The numerical specialization in Theorem 1 of that note uses a different $b$. Here the bounds are
$$
 \begin{aligned}
 d_0&=s-rb\ge0.855,\qquad D_0=s+(2r+1)b,\\
 C^2&=M(1+M/(2d_0^2))<2.185^2,\qquad
 \delta=C^2/(r+1),\quad e=b+rb^2/d_0,\\
 E&=\delta/(4s)+\big((2+C/s)\delta+(e+\delta/(4s))C\big)/(2s),\\
 E+rb^2/d_0&<0.0048,\qquad D_0 b\sqrt r/d_0<0.00384 .
 \end{aligned}
$$
Thus for some $a,t\ge0$ with $a+t=1$, the two estimates (4) and (8) there give
$$
 \mathrm{Tr}(WX)\le s+0.0048t+2(0.00384)\sqrt{at}<s+0.007=1,
$$
using $0.007(0.007-0.0048)>0.00384^2$. This proves (2).

## 3. Pairing the residual inside the hyperplane

Take a unit eigenvector $\psi$ for $f$, let $Q=\psi\psi^*$, $P=I-Q$, $M_0=Q^\Gamma$ and write $d=\sum_i s_i^4$ for the purity of the Schmidt weights of $\psi$, whose Schmidt coefficients are $s_i\ge0$. In a corresponding Schmidt basis the diagonal product vectors $|ii\rangle$ contribute $s_i^2$ to the positive part of $M_0$. Their total pairing with $X$ is at most $1/20000$. The remaining positive eigenvalues are the $s_i s_j$ for $i<j$, with squared sum $(1-d)/2$. By positivity and Cauchy–Schwarz,
$$
 0.993<f=\mathrm{Tr}(M_0 X)
 \le 1/20000+\sqrt{(1-d)(1+0.0005/2)}.
$$
This gives $d<0.12^2$. Also $\|2(M_0)_+\|_{\rm F}^2=2(1+d)$ and $\mathrm{Tr}[(M_0)_+ X]\ge f$, hence
$$
 \|X-2(M_0)_+\|_{\rm F}^2
 \le2.0005+2(1+d)-4f<0.24^2 .
$$
Now $2(M_0)_+=M_0+|M_0|$, and $|M_0|^\Gamma$ is the tensor product of the two square roots of the marginals of $Q$. In the Schmidt basis this is diagonal with entries $s_i s_j$. Its compression by $P$ still has large Frobenius norm in general. We therefore need to control its pairing separately.

Write $D=|M_0|^\Gamma$, $Z=W^\Gamma$, $Y=P Z P$, $t=\mathrm{Tr}\,Y$. The [compression estimate for the hyperplane](hyperplane-ball.md#3-a-second-order-estimate-at-a-pure-state) gives $t\ge0$ and $\|Y\|_{\rm F}\le (11/4)t$. The two marginals of $Y$ satisfy $A+tU,B+tV\succeq0$ by (4) there, with $U,V$ the marginals of $Q$. Set $h=\max s_i^2\le\sqrt d$. Every diagonal entry of $Y$ on $|ij\rangle$ for $i\ne j$ is nonnegative, by block positivity of $Z$ and orthogonality to $\psi$. At $i=j$ we have equality in $s_i s_j\le(s_i^2+s_j^2)/2$. Padding with zero coefficients if needed, we get
$$
 \mathrm{Tr}(Y D)\le \tfrac12(\mathrm{Tr}(U A)+\mathrm{Tr}(V B))
 \le 2h t \le0.24t .
$$
For the second inequality, $A+tU$ and $B+tV$ have trace $2t$. Since $X^\Gamma$ has no cross terms between $Q$ and $P$, the Frobenius estimate above yields
$$
 \begin{aligned}
 \mathrm{Tr}[W(I-X)]
 &=1-f+ft-\mathrm{Tr}(Y X^\Gamma)\\
 &\ge1-f+t\big[f-0.24-(11/4)\cdot0.24\big]
 \ge1-f+0.093t .
 \end{aligned}
$$
By PPT, $f\le1$. Thus a nonpositive pairing forces $f=1$ and $t=0$, which gives $Z=Q$ by $\|Z\|_{\rm F}\le1$. No two orthogonal choices of $\psi$ can satisfy this conclusion with the same $Z$. If $I-X^\Gamma$ has a kernel, the partial transpose of the projector onto any unit kernel vector supplies such a $W$. This proves the assertion about support. Cone duality gives separability and applying the result after every global conjugation proves the absolute version.

## 4. Two levels and the positive eigenvalues of witnesses

Let $2\le m\le n$, $N=mn$, $K_j=j(j-1)/2$, $J_j=j(j+1)/2$. Use the [exact two-level APPT test](two-level-exact.md#1-只需三阶矩阵的公式).

* If $k<K_m$, it suffices that $k\ge1035$, by the [rank-restricted Schatten radii](trace-radius.md) at exponent $\infty$.
* If $K_m\le k\le N-J_m$, there is no extra restriction by the [joint bound](joint-bound.md).
* If $l=N-k<J_m$, it suffices that $l\ge J_{39999}=799980000$.

To prove the last assertion write $l=J_r+s$, $0\le s\le r$, and divide by the higher spectral value to get $I-bP_l$ for an orthogonal projector of rank $l$. For APPT the sharp condition is $b\le2/L_+(r,s)$ in the notation of the two-level test, so in particular $b\le2/(r+1)$. Since $r\ge39999$,
$$
 b\le1/20000,\qquad
 b^2l\le2r(r+3)/(r+1)^2
       =2+2(r-1)/(r+1)^2<2.0005 .
$$
Apply Theorem 1. The reverse implication always holds. This proves Theorem 2 and improves the uniform sufficient cutoff in the [earlier two-level argument](two-level.md).

For $J_{39999}\le l<J_m$ the sum of the largest $l$ eigenvalues of any trace-one block-positive $W$ is therefore at most $L_+(r,s)/2$, with equality attained by a partial transpose of a pure projector. This follows by testing $I-2P_l/L_+(r,s)$ on the leading subspace of $W$, and taking the optimizing Schmidt vector in the two-level formula for attainment. In fact every equality witness has this pure partial transpose form by Theorem 1. The cutoff is on the number of selected eigenvalues, independent of both local dimensions.
