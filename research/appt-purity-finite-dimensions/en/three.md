# Three independent upper deviations and the lowest six eigenvalues in three rows

**Yongxian Zhang** · AI-assisted proof draft. This note depends on the [two-amplitude theorem](disk.md), including its exact arithmetic certificates. The additional arguments for the third amplitude are analytic. See also the [three-row version](../three-upper.md) and [the general version](../three-upper-all.md).

**Theorem.** In all finite complex bipartite dimensions $m,n\ge3$, let $v_1,v_2,v_3$ be orthonormal and $\alpha,\beta,\gamma\ge0$. Then
$$
 Z=I+\alpha v_1 v_1^*+\beta v_2 v_2^*+\gamma v_3 v_3^*
$$
is absolutely PPT if and only if it is absolutely separable. The exact test is
$$
 \boxed{\quad \alpha^2+\beta^2+\gamma^2+\alpha\beta\gamma\le4 .\quad} \tag{1}
$$
When $m=3$ the same test works with the middle of the spectrum free, as specified in Section 6. This theorem leaves general APPT versus AS open.

## 1. A simultaneous extremum

Write $M\ge N\ge L$ for the three largest absolute values of the negative eigenvalues of a trace-one block-positive $W$, padding with zeros. We may sort $\alpha\ge\beta\ge\gamma$. A pure projector with three Schmidt coefficients $x,y,z$ has partial transpose with negative slots $-xy,-xz,-yz$. Assign these slots to the three coefficients. APPT therefore requires
$$
 K=\begin{pmatrix}
 1&-\alpha/2&-\beta/2\\
 -\alpha/2&1&-\gamma/2\\
 -\beta/2&-\gamma/2&1
 \end{pmatrix}\succeq0 .
$$
The quadratic form can only decrease upon taking coordinatewise absolute values, so testing nonnegative vectors suffices. The principal minors give exactly (1).

By rearrangement and duality it suffices to show $\nu=\alpha M+\beta N+\gamma L\le1$ under (1). Maximize jointly over $W$ and the coefficients in fixed dimensions. Both sets are compact, and the maximum is at least one by a rank-two maximally entangled vector and weights $(2,0,0)$. If one coefficient vanishes use [the disk theorem](disk.md). At a maximum with all coefficients positive we must have equality in (1), and $L>0$ since otherwise the disk bound gives $\nu<1$.

A sorted maximum also maximizes over unsorted coefficients by rearrangement. Thus even at ties ordinary Lagrange multipliers apply. The matrix $K$ has rank two since all three coefficients lie strictly between zero and two. Its unit kernel vector can be chosen strictly positive, by taking absolute values and using the kernel equations. Call the coordinates $\sqrt A,\sqrt B,\sqrt C$. The adjugate of $K$ is a positive multiple of this kernel projector. Differentiating the determinant, and evaluating the constant of proportionality on the kernel vector, gives
$$
 \begin{aligned}
 (M,N,L)&=\nu(\sqrt{AB},\sqrt{AC},\sqrt{BC}),\\
 \alpha\sqrt{AB}&=1-2C,\qquad
 \beta\sqrt{AC}=1-2B,\qquad \gamma\sqrt{BC}=1-2A . \tag{2}
 \end{aligned}
$$
The second line follows by multiplying each kernel equation by the corresponding coordinate and solving. In particular $1/2>A\ge B\ge C>0$, $A+B+C=1$.

Let $V$ have the three corresponding negative eigenvectors as columns, and set $T=V\,\mathrm{diag}(\alpha,\beta,\gamma)V^*$ and $E=VV^*$. As in [the two-column argument](disk.md#1-maximization-and-row-scaling), differentiate $-\mathrm{Tr}(YT)\le\nu\mathrm{Tr}\,Y$ at $Y=W$ under local congruences. Thus
$$
 H=\mathrm{Tr}_2 W=-\mathrm{Tr}_2(WT)/\nu. \tag{3}
$$
Let $d_i$ be the eigenvalues of $H$ in descending order, and use its eigenbasis for the rows. With $a=d_1$, the same first-row bound as in (5) of that argument, now with three columns, gives
$$
 \nu a\le \tfrac12\sqrt{a(1-a)(\alpha^2+\beta^2+\gamma^2)}\le\sqrt{a(1-a)}.
$$
Hence $a\le1/2$. Also $a\ge\sqrt{a d_2}\ge M\ge1/3$ by row scaling and $AB\ge A(1-A)/2\ge1/9$. Put
$$
 b=\max(d_2,(1-a)/2),\qquad c=1-a-b,\qquad
 P=\sqrt{ab},\quad S=\sqrt{ab}+\sqrt{ac}+\sqrt{bc},
$$
$$
 F=\frac{1-2c}{\sqrt{ab}}+\frac{1-2b}{\sqrt{ac}}+\frac{1-2a}{\sqrt{bc}}.
$$
Then $a\ge b\ge c$. Denote the corresponding values for $(A,B,C)$ by $P_0,S_0,F_0$. In particular $P\ge\nu P_0$ and $F_0=\alpha+\beta+\gamma$. We have $S_0>1/2$ since $\sqrt A+\sqrt B+\sqrt C>\sqrt2$. If $c=0$, at most two rows are occupied and the total negative magnitude is at most $1/2$, contradicting $M+N+L=\nu S_0$. Thus $c>0$.

## 2. Combining the remaining rows

When $d_2\ge(1-a)/2$ single out rows 1 and 2. Otherwise single out row 1 only, in which case $b=c$. Denote all remaining rows by $\mathcal B$. Use the diagonal local matrix $D$ with entries $d_i^{-1/2}$ on each singled-out row and $c^{-1/2}$ on $\mathcal B$. Write
$$
 W'=DWD,\qquad u=\sqrt{a/c},\qquad v=\sqrt{b/c},\qquad
 h_j=d_j/c\quad(j\in\mathcal B).
$$
We suppress the identity tensor factor. Then $\mathrm{Tr}\,W'=3$, $0\le h_j\le1$, and $W'+DHD\otimes I\succeq0$ by the row bound (3) of the disk argument. Hence
$$
 D_0=3+\mathrm{Tr}(W'E)\ge\Lambda
   =\sum_{j\in\mathcal B}(1-h_j)\mathrm{Tr}\, E_{jj}\ge0 .
$$
Set $J_i=\mathrm{Tr}(W'_{ii} E_{ii})$, $B_{ij}=-2\mathrm{Re}\,\mathrm{Tr}(W'_{ij}E_{ji})$, $B_{i\mathcal B}=\sum_{j\in\mathcal B}B_{ij}$. For any singled-out row $i$,
$$
 B_{i\mathcal B}\le\sum_{j\in\mathcal B} h_j+\Lambda . \tag{4}
$$
In fact $\|W'_{ij}\|_1\le\sqrt{h_j}$. Since $E_{ji}E_{ij}\preceq E_{jj}-E_{jj}^2$, choose the eigenvalue $s$ of $E_{jj}$ maximizing $s(1-s)$. Then $B_{ij}\le2\sqrt{h_j s(1-s)}\le h_j+(1-h_j)\mathrm{Tr}\,E_{jj}$.

Let $\Delta=(S-\nu S_0)/c$. If only row 1 was singled out then $v=1,\ u\le\sqrt2$, and expansion of the pairing gives
$$
 \Delta=D_0+(u-1)(2-B_{1\mathcal B})+(u^2-1)J_1
 \ge(2-u)\Lambda+(u^2-1)J_1\ge0 . \tag{5}
$$

With two singled-out rows, $\sum_{j\in\mathcal B}h_j=1$ and $u^2\le v^2+1$. Thus $0\le w=u-v\le\sqrt2-1$. Let $\ell$ be the least eigenvalue of $G=V_{\mathcal B}^*V_{\mathcal B}$. Then
$$
 B_{12}\le1-\ell,\qquad B_{1\mathcal B}+B_{2\mathcal B}\le2(1+\ell).
$$
For the first, $E$ compressed to the first two rows lies between zero and $(1-\ell)I$. For the second, with $\mathcal A$ the first two rows we have $\|W'_{\mathcal A\mathcal B}\|_{\rm F}^2\le2$, and
$\|E_{\mathcal B\mathcal A}\|_{\rm F}^2=\mathrm{Tr}(G-G^2)\le1/2+\ell(1-\ell)\le(1+\ell)^2/2$.
Use (4) as well to replace $\ell$ in the second bound by $e=\min(\ell,\Lambda)$. Therefore
$$
 \begin{aligned}
 \Delta={}&D_0+(uv-1)(1-B_{12})+w(1-B_{1\mathcal B})\\
 &+(v-1)(2-B_{1\mathcal B}-B_{2\mathcal B})
       +(u^2-1)J_1+(v^2-1)J_2\\
 \ge{}&(1-w)\Lambda+(u-1)(v-1)e\ge0 . \tag{6}
 \end{aligned}
$$
In both cases $S\ge\nu S_0$.

Still with two singled-out rows, the operator
$R=W'_{\mathcal B\mathcal B}+\mathrm{diag}(1-h_j)_{j\in\mathcal B}\otimes I$
is positive semidefinite. Indeed for a vector with components $\xi_j$ the off-diagonal terms are bounded in absolute sum by
$(\sum_j\sqrt{h_j}\|\xi_j\|)^2-\sum_j h_j\|\xi_j\|^2\le\sum_j(1-h_j)\|\xi_j\|^2$.
Define
$$
 \begin{aligned}
 J_*&=u^2J_1+v^2J_2+\mathrm{Tr}(R E_{\mathcal B\mathcal B})\\
 &=\Delta+\Lambda-uv(1-B_{12})-w(1-B_{1\mathcal B})
                    -v(2-B_{1\mathcal B}-B_{2\mathcal B})\\
 &\le\Delta+(1+w)\Lambda+v(2-u)e .
 \end{aligned}
$$
Comparing coefficients of $\Lambda-e,e$ with (6) now gives
$$
 J_*\le K_*\Delta,\qquad
 K_*=\max\left\{\frac2{1-w},\frac{3-w}{1-w+(u-1)(v-1)}\right\}. \tag{7}
$$

## 3. Comparison of the two triples

From $P\ge P_0$ and $S\ge S_0$ we will deduce
$$
 a\le A,\qquad F-F_0\ge k(S-S_0),\qquad
 k=\begin{cases}4.1&c\le0.17,\\4&0.17<c\le0.18,\\3&c>0.18.\end{cases} \tag{8}
$$
Both inequalities are strict if either $P>P_0$ or $S>S_0$.

For a descending triple write $x=\sqrt a,\ y=\sqrt b,\ z=\sqrt c,\ s=x+y+z,\ U=x+y$. The identities are
$$
 s^2=1+2S,\qquad P=S-sz+z^2,\qquad F+6=s(s^2-2)/(Pz).
$$
First increase $S$ at fixed $P_0$ starting at $(A,B,C)$, then increase $P$ at fixed $S$.

To justify the first path, at fixed $P$ one has $U=\sqrt{1+2P-z^2}$ and $s$ increases with $z$ up to $x=y$ at $z=\sqrt{1-2P}$. The maximum $P+2\sqrt{P(1-2P)}$ of $S$ there decreases for $1/3\le P\le1/2$. Hence the desired $S$ can be reached with $P_0$ fixed. The larger root $x$ decreases and $y$ increases. The condition $y\ge z$ is preserved, since $y^2-z^2=x^2+2P_0^2/x^2-1$. This is nonnegative if $P_0^2\ge1/8$. Otherwise the quadratic $t^2-t+2P_0^2$ is negative at $1/2$ and nonnegative at $A<1/2$, so it stays nonnegative as $t=x^2$ decreases.

On this path the numerator of $dF/dS$ over denominator $s(U-z)P_0 z^2$ is
$$
 -U^4+2U^2-4Uz^3-3z^4+2z^2.
$$
For fixed $z$ the numerator decreases and the denominator increases with $U$ on $1+z^2\le U^2\le2-2z^2$, using $P_0=(U^2+z^2-1)/2$. At the upper endpoint the ratio is positive and equals
$$
 \Phi(r)=\frac{2(1+2r^2)(3-4r-r^2)}{1-r^2},\qquad
 r=z/\sqrt{2-2z^2}\le1/2 .
$$
It decreases to $3$, since its derivative has the sign of $r^3(r^2+2r-2)-7r^2+4r-1<0$.

If $c\le0.17$, the target satisfies $S\le (1-c)/2+\sqrt{2c(1-c)}<0.947$. Along the first path $z^2<0.2$, since otherwise the triple of squares would be majorized by $(0.5,0.3,0.2)$ and its $S$ would be at least $S(0.5,0.3,0.2)>0.948$ by concavity of the square root. At $z^2=0.2$ the value of $\Phi$ exceeds $4.1$. Similarly, for $c\le0.18$ one has $S<0.9534$, while $S(0.5,0.28,0.22)>0.954$. Thus $z^2<0.22$ and $\Phi>4$ on that path.

On the second path $s$ is fixed and $P$ increases as $z$ decreases. The other roots are
$$
 x,y=\tfrac12\big(s-z\ \pm\sqrt{2-s^2+2sz-3z^2}\big).
$$
The radicand increases with $z\le s/3$, and both endpoint triples exist. As $z$ decreases, $y$ increases and $x$ decreases, since $dx/dz=(y-z)/(x-y)$ in the interior. Finally $d(Pz)/dz=S-2sz+3z^2=(x-z)(y-z)$, positive in the interior of a nontrivial path. Since $S>1/2$, $F$ strictly increases there. The two paths give (8) including strictness.

## 4. The weighted estimate for $c\ge0.16$

Take the case of two singled-out rows first. Denote the three groups of rows by $I_i$, their masses by $a_i=a,b,c$ respectively, and put $r_i=1/\sqrt{a_i}$ and $K_i=\mathrm{Tr}(W_{I_i I_i}T_{I_i I_i})$. Taking the trace of (3) within each group expresses the off-diagonal pairings $C_{ij}=-2\mathrm{Re}\,\mathrm{Tr}(W_{I_i I_j}T_{I_j I_i})$ as
$$
 C_{ij}=\nu(1-2a_k)+K_i+K_j-K_k,\qquad\{i,j,k\}=\{1,2,3\}.
$$
Since $W'+I\succeq0$, we have $F_0=\mathrm{Tr}\,T\ge-\mathrm{Tr}(W'T)$, so substitution gives
$$
 \nu F-F_0\le\sum_i(r_i-r_j)(r_i-r_k)K_i . \tag{9}
$$
The coefficient of $K_2\ge0$ is nonpositive. Moreover $K_1\le\alpha a J_1$, $K_3\le\alpha c\,\mathrm{Tr}(R E_{\mathcal B\mathcal B})$ by $T\preceq\alpha E$ and $R\succeq0,\ R\succeq W'_{\mathcal B\mathcal B}$. Put
$$
 H_*=\max\{(1-1/u)(1/v-1/u),(1-1/u)(1-1/v)\}.
$$
By $(1-2A)(1-2B)\ge0$, $\alpha=(1-2C)/P_0\le4P_0\le4P=4cuv$. Consequently (7) and (9) imply
$$
 \nu F-F_0\le\alpha H_*J_*\le4uv H_*K_*(S-\nu S_0). \tag{10}
$$

We verify $4uv H_*K_*\le k$ with the value from (8). Write
$$
 \frac{4uv H_*}{1-w}=\max(V_1,V_3),\qquad
 V_1=\frac{4(1-1/u)w}{1-w},\quad V_3=\frac{4(u-1)(v-1)}{1-w}.
$$
If $V_1$ is larger, use $K_*\le(3-w)/(1-w)$. For $w\le0.38$ use $u\le\sqrt{0.5/0.16}<1.77$. For $0.38<w\le\sqrt2-1<0.415$ use $2u\le1/w+w$, so $u<1.51$. Substitution gives $(3-w)V_1<3$ in both cases, since $w(3-w)/(1-w)$ increases here.

If $V_3$ is larger, it suffices to bound $\max(2V_3,3V_3/(1+V_3/4))$. For each lower limit $c_0$ in the table put
$$
 u_0=\sqrt{1/(2c_0)},\quad v_0=\sqrt{1/(2c_0)-1},\quad
 w_0=u_0-v_0,\quad K_0=2/c_0-2 .
$$
For $c\ge c_0$ we have $V_3\le4(u_0-1)(v_0-1)/(1-w_0)$, yielding the bounds below by squaring.

| $c_0$ | Bound on $V_3$ | Bound on $\max(2V_3,3V_3/(1+V_3/4))$ |
|---:|---:|---:|
| $0.16$ | $2.04$ | $4.1$ |
| $0.17$ | $1.66$ | $4$ |
| $0.18$ | $4/3$ | $3$ |

Indeed write $s=u+v$, so $s^2+w^2\le K_0$, $sw\le1$ and $V_3=((s-2)^2-w^2)/(1-w)$. If $0\le w\le w_0\le1/3$, use $s\le\sqrt{K_0-w^2}$. The new numerator $G(w)=K_0+4-2w^2-4\sqrt{K_0-w^2}$ is decreasing and $G(w_0)=4(u_0-1)(v_0-1)\ge8/9$. Hence $G+(1-w)G'\ge8/9-4w(1-w)\ge0$ and the bound is increasing. If $w\ge w_0$, use $s\le1/w$. This gives $(1-2w)^2/[w^2(1-w)]-w^2/(1-w)$, decreasing on this interval. The two bounds agree at $w_0$.

If only the first row was singled out, we have $b=c\ge1/4$, $u\le\sqrt2$. In (9) any split of the remaining rows into two groups gives the same result, since $r_2=r_3$ makes both of their $K_i$ coefficients zero, and the contribution to $\nu F$ depends only on the total remaining mass. Thus by (5)
$$
 \nu F-F_0\le\alpha(u-1)^2 J_1
 \le 2\frac{u-1}{u+1}\Delta\le3(S-\nu S_0).
$$
This also holds directly for $u=1$.

In both cases $\nu F-F_0\le k(S-\nu S_0)\le k(S-S_0)$. By (8) and $F>0$, we have $\nu=1$, $P=P_0$, $S=S_0$.

## 5. Small residual mass

For $c<0.16$ two rows are singled out. Since $S\le(1-c)/2+\sqrt{2c(1-c)}<0.939$, we must have $P_0>0.401$. Otherwise $C\ge1/2-2P_0^2$ by $(1-2A)(1-2B)\ge0$, so $(A,B,C)$ is majorized by $(0.5,2\cdot0.401^2,0.5-2\cdot0.401^2)$. This would give $S_0\ge0.401+1.802\sqrt{1/4-0.401^2}>0.939$.

Suppose $\nu>1$ or $a<A$. Then by (2) and $a\le A<1/2$ we have $M^2+N^2=\nu^2 A(1-A)>a(1-a)$. Put $w_*=\sqrt{a(1-a)-M^2}$. We have $N>w_*\ge\sqrt{ac}$, so $w_*/c\ge\sqrt{(1-c)/(2c)}>6/5$. We claim that projection of the first negative eigenvector to the first two rows, with normalized negative expectation denoted by $\hat M$, gives
$$
 w_*^2-ac<w_*(P-\hat M)
 \le w_*(P-M)(M+c)/(M-ac/P) . \tag{11}
$$
Here are the details of applying [Sections 2–3 of the disk proof](disk.md#2-projecting-the-first-direction) with residual mass $c$.

* Since $a\le1/2$ and $a+b=1-c$, $P\ge\sqrt{1/4-c/2}>0.412$. Thus $M-ac/P>0.401-0.08/0.412>0$, which gives the second step directly from (7) of that proof.
* Choose the unit direction in the first two negative eigenvectors' span perpendicular to the normalized projection. Its squared residual norm $k'$ is strictly below one since $N>w_*>c$. After changing basis as there, we get $w_*<N\le(1-k')(P'-\hat M+a'/\lambda)+\lambda c k'$ with the same allowed $\lambda$. Whenever $\lambda=w_*/c$ is allowed, we have $P'-P=(a-a')(a'-b)/(P'+P)\le(a-a')c/w_*$ since $a-b\le c$ and $w_*\le P$. This gives the first step.
* Otherwise $k'>0$, the largest squared Schmidt coefficient in the normalized residual is below $17/20$, and $w_*<lc$ for $l=7/4$. The Cauchy–Schwarz calculation following (9) of the disk proof requires only $ac\le w_*^2$ and $w_*>c$ here, giving $k'/(1-k')\le a/(l w_*)$. Also $a'-b\le c$ and $P>0.412$ give $P'+a'/l\le P+a/l$. Taking $\lambda=l$ yields $w_*<P-\hat M+a/l+(lc-w_*)k'/(1-k')\le P-\hat M+ac/w_*$.

But
$$
 \begin{aligned}
 (P+M)(M-ac/P)&>0.813(0.401-0.08/0.412)\\
 &>0.299\cdot0.561>\sqrt{1/4-M^2}(M+c)\ge w_*(M+c).
 \end{aligned}
$$
The function $\sqrt{1/4-M^2}(M+0.16)$ decreases for $0.401\le M\le0.5$. Thus (11) is impossible because $w_*^2-ac=P^2-M^2$, including the case $P=M$. This proves $\nu=1,\ a=A$, hence $P=P_0,\ S=S_0$ by (8). This completes the proof of (1).

For strictly positive weights, if the pairing attains one then the preceding analysis shows $(a,b,c)=(A,B,C)$ and $\Delta=0$. By (5) or (6) we have $\Lambda=0$. Using (4) and the two extra bounds above (6) in the expansions then gives $D_0=0$. Thus $-\mathrm{Tr}(W'E)=3=\mathrm{Tr}\,W'$. By the [triangular equality case](../triangular.md#3-负谱和及其取等者), $W'$ is the partial transpose of an unnormalized pure projector with three Schmidt coefficients equal to one. In particular $H$ has exactly three nonzero eigenvalues. Undoing the congruence proves that $W$ is the partial transpose of a pure projector with Schmidt coefficients $\sqrt A,\sqrt B,\sqrt C$. Conversely these coefficients realize equality on the boundary.

## 6. Three rows and a free middle spectrum

Suppose $m=3$, $n\ge3$, and the six smallest eigenvalues of a positive operator are equal to $l>0$. Divide the three largest eigenvalues by $l$ and subtract one to obtain $\alpha,\beta,\gamma$ respectively. Then (1) is still necessary and sufficient for both APPT and AS. Necessity uses the three negative and six positive slots of a pure partial transpose, allowing zero Schmidt coefficients. We prove the stronger bound
$$
 (\alpha-\gamma) M+(\beta-\gamma) N+\gamma\,\mathrm{Tr}\,W_-\le1 . \tag{12}
$$
It suffices by rearrangement, since every other positive deviation after rescaling lies between zero and $\gamma$.

Maximize (12) jointly as in Section 1. If $\gamma=0$ use the disk theorem. If $\beta=\gamma$ use $M\le\sqrt{ab}$ and $\mathrm{Tr}\,W_-\le S$ with the three eigenvalues $a,b,c$ of $H$. The second bound follows by pairing $W$ with the projection onto its full negative subspace, whose off-diagonal blocks have norm at most $1/2$. Thus $K\succeq0$ proves this case.

For $\beta>\gamma>0$ put $L=\mathrm{Tr}\,W_--M-N$. The disk theorem again gives $L>0$ at a maximizer. Though $L$ may be a sum of several magnitudes, the multiplier argument still applies. Locally only the first two coefficients can be tied, and interchanging them to sort cannot decrease the objective. The kernel equations imply $(2+\gamma)(\sqrt B-\sqrt C)=(\alpha-\beta)\sqrt A$ and $(2+\alpha)(\sqrt A-\sqrt B)=(\beta-\gamma)\sqrt C$, so (2) holds with $A>B\ge C$.

Use the full negative projection $E$ and take $T=\gamma E+(\alpha-\gamma)u_1u_1^*+(\beta-\gamma)u_2u_2^*$ with the first two negative eigenvectors $u_1,u_2$. Local variation still gives (3). With $a,b,c$ the actual ordered eigenvalues of $H$, we have $P\ge M\ge P_0$ and
$$
 \nu S_0=\mathrm{Tr}\,W_-\le S-\sum_i\mathrm{Tr}(W_{ii}E_{ii}).
$$
This proves $c>0$ and allows (8), in particular $a\le A$. For $c<0.16$ use Section 5 unchanged, since only $M,N$ enter the projection argument.

For $c\ge0.16$ let $W'=DWD$ with $D$ rescaling each individual row to trace one. Then $W'\succeq-I$ and $\mathrm{Tr}\,(W')_-\le3$ by the off-diagonal block bound. Thus $-\mathrm{Tr}(W'T)\le3\gamma+(\alpha-\gamma)+(\beta-\gamma)=F_0$, so (9) still holds. Since $0\preceq T\preceq2E$ and $a<1/2$,
$$
 \nu F-F_0\le2(1/\sqrt{0.16}-\sqrt2)^2(S-\nu S_0)
 \le 3(S-S_0).
$$
Use (8) to conclude $\nu=1$. This proves (12). A [separate stability proof](../three-rows-tail.md#4-允许最低六项分裂) allows those six eigenvalues to vary by a sufficiently small multiple of the largest eigenvalue, uniformly in $n$, assuming APPT.
