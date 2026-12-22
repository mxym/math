# A two-coordinate comparison for small perturbations of either sign

**Yongxian Zhang** · AI-assisted research draft with a [rational verification](joint-compression-check.py). This argument uses the [row selection estimate](subtraction-rows.md) and the [hyperplane inequality](hyperplane-pairs.md). It improves several [earlier sufficient conditions](signed-compression.md) without a trace bound.

Work in finite complex bipartite dimensions at least two. For a Hermitian $X=X_+-X_-$ in its positive and negative parts, put
$$
 N(X)=\|X_+\|_{\rm F}+\|X_-\|_{\rm F}.
$$
Write $\Gamma$ for first-factor partial transpose.

**Theorem 1.** Suppose $I-X$ is PPT, $\ell I\preceq X\preceq bI$ and $N(X)^2\le M$ for any row below. Then $I-X$ is separable. In particular APPT implies AS in these ranges. The last two columns are proof parameters.

| $\ell$ | $b$ | $M$ | $s$ | $n$ |
|---|---:|---:|---:|---:|
| $0$ | $1/55$ | $2.02$ | $0.889$ | 27 |
| $0$ | $1/60$ | $2.04$ | $0.897$ | 29 |
| $0$ | $1/80$ | $2.12$ | $0.918$ | 37 |
| $0$ | $1/120$ | $2.20$ | $0.940$ | 52 |
| $0$ | $1/200$ | $2.28$ | $0.960$ | 78 |
| $0$ | $1/1200$ | $2.40$ | $0.989$ | 334 |
| $-b$ | $1/100$ | $2.04$ | $0.891$ | 24 |
| $-b$ | $1/130$ | $2.10$ | $0.911$ | 30 |
| $-b$ | $1/200$ | $2.20$ | $0.936$ | 44 |
| $-b$ | $1/400$ | $2.30$ | $0.962$ | 78 |
| $-b$ | $1/1200$ | $2.38$ | $0.983$ | 187 |

**Theorem 2.** Suppose $\ell\in\{0,-b\}$, $b>0$ and $\ell I\preceq X\preceq bI$. Let $f$ be an eigenvalue of $X^\Gamma$. With $r=(b-\ell)/2$ and $d=b+r$, assume
$$
 f>d,\qquad N(X)^2\le2.44(f-d)^2 .
$$
Then PPT of $I-X$ implies separability.

In both results a trace-one block-positive $W$ with $\mathrm{Tr}[W(I-X)]=0$ must have $W^\Gamma$ equal to the pure projector onto the kernel of $I-X^\Gamma$. In particular the nullity is at most one. For a different tradeoff involving the trace see the [alternating product estimate](alternating-compression.md).

## 1. The first two Schmidt coordinates

Put $T=X^\Gamma$. For Theorem 1, Section 4 below proves that $\mathrm{Tr}(WX)\ge1$ for a trace-one block-positive $W$ forces $f=\lambda_{\max}(T)>s$. For Theorem 2 use the assumed eigenvalue and set $M=N(X)^2$. In either case $d<f\le1$.

Take a corresponding unit eigenvector $\psi$ and use Schmidt coordinates $\psi=\sum_i s_i|ii\rangle$ with $s_i\ge0$ nonincreasing. For $X$ use the conjugate basis on the first side. Pad with zeros to equal dimensions if needed. On the diagonal subspace write
$$
 B_{ij}=T_{ii,jj}=X_{ji,ij},\quad u=(s_i)_i,\quad
 h=s_1^2,\quad k=s_2^2,\quad H=h+k,\quad q=\sqrt{hk}.
$$
Let $D$ denote the first two indices. Each entry of $X-(b+\ell)I/2$ is bounded in modulus by $r$. Thus $\lambda_{\max}(B_{DD})\le d$. The off-diagonal part of $B$ has squared Frobenius norm at most $M/2$. Indeed for each of $X_+,X_-$ the diagonal squares on the ordered pairs $|ij\rangle$ with $i\ne j$ cover the squares of the entries at $(ji,ij)$ by the two-by-two minors. Now use the triangle inequality. Consequently $\|B_{D,D^c}\|_{\rm F}^2\le M/4$. From $Bu=fu$ we get
$$
 (f-d)^2 H\le (M/4)(1-H),\qquad H<0.41 . \tag{1}
$$
The numerical conclusion uses $M<4(s-d)^2(0.41/0.59)$ for the table and $2.44<4(0.41/0.59)$ for Theorem 2.

Write $u_D$ also for its extension by zeros. Set
$$
 z=u_D-Hu,\qquad \tau=H/(1-H),\qquad
 \gamma=(f-d)/(1-H)^2,\qquad L=fuu^*-\gamma zz^* .
$$
The correction on the first two coordinates is shared across both of them. Since $z^*u=0$, $\|z\|^2=H(1-H)$ and $z^*Bz\le-(f-d)H^2$,
$$
 \mathrm{Tr}(LB)\ge\|L\|_{\rm F}^2=f^2+(f-d)^2\tau^2,\qquad
 \mathrm{Tr}\,L=f-(f-d)\tau . \tag{2}
$$
Every diagonal entry of $L$ is nonnegative. Its multiplier on $s_i^2$ is $d$ inside $D$ and $f-(f-d)\tau^2$ outside.

## 2. A signed Frobenius estimate

Let $\beta=\|X_+\|_{\rm F}/N(X)$. Define a Hermitian $R$ on the full space. On $|ii\rangle$ put $L_{ii}$. On the ordered basis $|ij\rangle,|ji\rangle$ for $i<j$ put
$$
 R_{[ij]}=\begin{pmatrix}
 (2\beta-1)|L_{ij}| & L_{ij}\\
 L_{ij} & (2\beta-1)|L_{ij}|
 \end{pmatrix}.
$$
Here $L$ is real. All other entries vanish. We claim
$$
 \begin{aligned}
 \|X-R\|_{\rm F}^2
 &\le M-4\mathrm{Tr}(LB)+2\|L\|_{\rm F}^2+
       2\sum_i L_{ii}B_{ii}-\sum_i L_{ii}^2\\
 &\le M-2f(f-b)-2(f-d)\tau[(f-d)\tau+b]=:\mathcal R(f). \tag{3}
 \end{aligned}
$$

For the first line, remove just the scalar entries at $(ii,ii)$, writing a prime for this deletion. On the pairs use two positive semidefinite matrices $R_\pm$ with both diagonal entries $|L_{ij}|$ and off-diagonal entries $\pm L_{ij}$, zero elsewhere. Then $R'=\beta R_+-(1-\beta)R_-$. By convexity of squared norm,
$$
 \|(X-R)'\|_{\rm F}^2\le
 \frac{\|X_+'-\beta R_+\|_{\rm F}^2}{\beta}
 +\frac{\|X_-'-(1-\beta)R_-\|_{\rm F}^2}{1-\beta},
$$
omitting a summand of zero weight. The two cross pairings before multiplication by $-2$ sum to at least $\mathrm{Tr}[(R_+-R_-)X]=2\sum_{i\ne j}L_{ij}B_{ji}$ by positivity. Both comparison matrices have squared norm $2\sum_{i\ne j}L_{ij}^2$. On each deleted scalar slot use $B_{ii}^2\le (X_+)_{ii,ii}^2/\beta+(X_-)_{ii,ii}^2/(1-\beta)$ and retain the exact linear and constant terms of the square. This yields the first line with $N(X)^2\le M$. Apply (2) and $B_{ii}\le b$ for the second.

## 3. Finishing at a prescribed eigenvalue

Assume now $\mathrm{Tr}(WX)\ge1$. Put $Q=\psi\psi^*$, $P=I-Q$, $Y=PW^\Gamma P$, $t=\mathrm{Tr}\,Y$. By $\|W^\Gamma\|_{\rm F}\le1$, $t\ge0$ and $t=0$ forces $W^\Gamma=Q$. Suppose $t>0$. Set $y=\|Y\|_{\rm F}/t$ and $c=1/(1-q)$. We have
$$
 (1-t)^2+t^2 y^2\le1,\qquad O:=\sum_{i\ne j}Y_{ij,ij}\le ct .
$$
The second bound is the [pair estimate](hyperplane-pairs.md). Each summand in $O$ is nonnegative. On these scalar entries use $T$ itself at cost $bO$. On the remaining entries apply Cauchy–Schwarz to $(X-R)^\Gamma$ by (3). The remaining part of $R^\Gamma$ is $L$ on the diagonal subspace. Its first term pairs to zero. The [phase estimate](hyperplane-diagonal.md#1-a-trace-on-the-off-diagonal-entries) on $z\perp u$ bounds the contribution of the second term by $\gamma\max_{i\ne j}|z_i z_j|O\le(f-d)qO$, since $H<1/2$. Therefore
$$
 f+(1-f)(1+y^2)/2\le \frac{1-f(1-t)}t
 \le [b+(f-d)q]c+y\sqrt{\mathcal R(f)} . \tag{4}
$$
We used $T\psi=f\psi$ to remove cross terms.

For Theorem 2 use $bc\le d$ by (1), discard the nonnegative term $(1-f)(1+y^2)/2$, and divide by $f-d$. This would give
$$
 1\le qc+y\sqrt{0.44-2\tau^2}.
$$
For Theorem 1 it suffices to test (4) at $f=s$. Indeed by the [uniform estimate](hyperplane-uniform.md) we have $y\le5/2$. While $\mathcal R(f)>0$ the derivative in $f$ of the left side of (4) minus the last expression is bounded below by
$$
 (1-y^2)/2-qc+(2s-b)y/\sqrt{M-2s(s-b)}>0 .
$$
Use $q\le0.205$, $2s-b>1.7$, $\sqrt{M-2s(s-b)}<0.75$ and concavity in $y$, then continuity at a zero of the radicand.

Here is the [finite check](joint-compression-check.py) excluding both scalar inequalities. For Theorem 2 use the formal parameters $s=1$, $b=d=0$, $M=2.44$. The [pair estimate with triples](hyperplane-pairs.md#4-an-improvement-from-triples-of-edges) gives, with $v=(1-q)O/t\in[0,1]$,
$$
 (1-2h)y^2\le1+2Hc^2v^2+4hkcv+
   2\sqrt{(4H/3)c^3 v^3(1-v)} .
$$
Bound the last term by $0.22v^2+[(4H/3)c^3/0.22]v(1-v)$ and maximize the quadratic on $[0,1]$. Intersect the resulting bound on $y$ with $[0,5/2]$. On a rectangle for $h,k$ use upper endpoints in this bound, upper $q$ in the first cost of (4), and lower $H$ in $\mathcal R(s)$. Discard a negative upper radicand. Maximize $y\sqrt{\mathcal R(s)}-(1-s)y^2/2$ on the resulting interval for $y$. The script starts on $[0,0.41]^2$, tightens by $k\le h$ and $h+k\le0.41$, and bisects the longer original side whenever the strict comparison is undecided. Square roots are rounded outwards on a grid of step $10^{-8}$. All tests finish by depth 15.

Thus $t=0$ and necessarily $f=1$. Cone duality proves separability. Applying the conclusion for a fixed $\psi$ to all kernel projectors after partial transpose gives the nullity assertion. The hypotheses of Theorem 1 are preserved in every global orientation.

## 4. Selecting rows with either sign

It remains to show $f>s$ in Theorem 1. Suppose $T\preceq sI$ and $\mathrm{Tr}(WX)\ge1$. We use [the adaptive subtraction argument](subtraction-rows.md) and specify the changes for both signs. Set $t_0=(b+\ell)/2$. After $j$ choices use the same split into blocks $G,J,F$, with $L=J(sI-G)^{-1}J^*$, $Z=F+L$. In this section $L$ denotes the Schur correction. Set
$$
 d_j=s-t_0-jr,\quad p_j=jr^2/d_j,\quad e_j=b+p_j,\quad
 q_j^2=(s-\ell)(s-t_0+(2j-1)r)jr^2/d_j^2 .
$$
For $0\le j<n$ the [square root comparison](square-comparison.md#3-completing-the-comparison) gives (1) of the row argument with these $p_j,e_j,q_j$ and $C$ an upper bound on $\sqrt M$. Indeed center the blocks at $t_0 I$ so each has norm at most $r$ after centering, $\|G-t_0 I\|\le jr$, and the horizontal norm for $J(sI-G)^{-1}E_u$ is bounded by $r/d_j$. The covariance in that proof is between $(s-t_0\pm(2j-1)r)I$ for $j\ge1$, by counting the $j-1$ other diagonal blocks and $-j$ times the current one after centering. Its integral is bounded by $j(s-\ell)I$. This gives $q_j^2$. The Frobenius contraction is unchanged. At $j=0$ use $T$ itself. The next diagonal block is between $\ell I$ and $e_j I$. In the local square root estimate the same upper bounds hold for a negative mean since $\sqrt{1-u/a}$ is then larger.

For completeness, for $x=j/n$ set $a=s+(1-s)\max(10,u_0+u_1 x+u_2 x^2)/10000$, where the integer triples in the script are in table order. Round $\sqrt{1-s/a},\sqrt{1-e_j/a}$ down to multiples of $10^{-8}$, obtaining $z,R_0$, and put $w=(1-z)/(1+z)$. Use $C$ rounded up on the same grid. Equations (2)–(3) in the row argument give the following lower bound on the sum of $0.4\|D_i\|_{\rm F}^2+\|B_i\|_{\rm F}^2$ over the $n$ pivots and their outgoing rectangles,
$$
 \sum_{j=0}^{n-1}
 \left(1-a-p_j-\frac{q_j^2}{1-s}-\frac{(1+2w)e_j C}{4a}\right)
 \frac{a R_0(R_0+z)^2}{1+wC/(4a)} . \tag{5}
$$
If a complement runs out of dimensions before the $n$ choices, the zero-trace case of the comparison already contradicts the assumed pairing.

Use $G,J,F$ for the final split, and put
$$
 \begin{gathered}
 c_0=t_0+nr,\quad p_*=(n-1)r^2/(s-c_0),\quad v=(n-1)r/(s-b),\\
 g=1/2+v/3+v^2/[4(1-v)],\\
 A=(s-\ell+2b+p_*)(s-\ell)g/(s-b)^2,\qquad B=(s-\ell)/(s-c_0).
 \end{gathered}
$$
The cumulative upper bound from [Section 3 of the row argument](subtraction-rows.md#3-the-cumulative-cost) is now $A\|G\|_{\rm F}^2+B\|J\|_{\rm F}^2$. In (4) there, $s-\ell$ replaces $s$ in front of the trace sum since $D_i\succeq\ell I$. In the log determinant lower bound the inverse dominates $I/(s-\ell)$ along every segment. The off-diagonal blocks have norm at most $r$, and $A>0.4$ covers the diagonal cost.

Finally let $g_0,u$ be the Frobenius norms of the two diagonal compressions of $|X|$ in the conjugate split. Set $x=\|J\|_{\rm F}^2$. Then
$$
 \|G\|_{\rm F}\le g_0,\quad \|F\|_{\rm F}\le u,\quad
 g_0^2+2x+u^2\le M,\qquad x\le g_0u .
$$
For the first two inequalities use the nonnegative inner product of the compressions of $X_+,X_-$. For the third apply the Frobenius triangle inequality to $X_+$ plus $X_-$ conjugated by the sign flip on the second group. The diagonal blocks sum and the rectangles subtract. Partial transpose preserves the corresponding rectangular norms. For the last inequality factor $X=|X|^{1/2}S|X|^{1/2}$ with $S$ a unitary sign. Writing $A_0,A_1$ for the two block rows of $|X|^{1/2}$ gives $x=\mathrm{Tr}(A_0^*A_0 S A_1^*A_1 S)\le g_0u$.

As in [the final compression estimate](subtraction-rows.md#4-accounting-for-the-last-compression), centering at $t_0 I$ gives $u\ge1-x/(1-c_0)$. We obtain $u>U=0.42$. Otherwise $x\ge x_0=(1-U)(1-c_0)$ and $x_0^2\le u^2(M-2x_0-u^2)\le U^2(M-2x_0-U^2)<x_0^2$ by the checked comparisons. Also $x\le M/4$. The [script](joint-compression-check.py) checks that (5) strictly exceeds $A(M-U^2)+(B-2A)_+ M/4$ in every row. This proves the required contradiction. $\square$
