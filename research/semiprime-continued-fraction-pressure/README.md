# Two geometric correction scales for the semiprime continued-fraction tail
Research draft. The result concerns ordinary regular continued fractions all of whose digits belong to the indicated tail alphabet. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

## 1. Results

Let $A_M=\{a\in\mathbb N:a\ge M,\ \Omega(a)=2\}$, $J_M=\{[0;a_1,a_2,\ldots]:a_i\in A_M\ \forall i\}$, and $d_M=\dim_H J_M$. For real $s>1/2$ define
$$
Z_M(s)=\sum_{a\in A_M}a^{-2s},\qquad
m_j(s)=Z_M(s)^{-1}\sum_{a\in A_M}a^{-2s-j}.
$$
Let $s_M$ solve $Z_M(s_M)=1$, and let $r_M$ solve $\log Z_M(r_M)-2r_M m_1(r_M)^2=0$. Write $L=\log M$, $u_M=(2s_M-1)L$. Both roots exist uniquely. As $M\to\infty$,
$$
\begin{split}
u_M&=\log_3 M-\log_4 M+o(1),\\
s_M-d_M&\sim\frac{u_M^2}{2M^2(\log M)^3},\\
d_M-r_M&\sim\frac{u_M^2}{8M^4(\log M)^3}.
\end{split}
\tag{1}
$$
Thus $r_M<d_M<s_M$ for large $M$, and $2(\log M)(d_M-\tfrac12)=\log_3 M-\log_4 M+o(1)$. The last two lines are differences from precisely defined implicit roots, not error terms in the first logarithmic expansion. Replacing $s_M$ by a finite log-iterated approximation is not accurate at either geometric scale.

The underlying Gauss pressure calculation, with a direct fourth-order formula, holds for every nonempty digit alphabet $A\subseteq[M,\infty)\cap\mathbb N$, whenever the applicable $Z(s)$ is finite. Set $c=2s$, and normalize the inverse-digit moments $\mu=m_1(s),\ \nu=m_2(s)$ with respect to $a^{-2s}/Z(s)$. Uniformly for real $s$ in a bounded positive interval as $M\to\infty$, the pressure is
$$
P_A(s)=\log Z(s)-c\mu^2+\frac{c(c+1)}{2}\nu^2+
c(c+1)\mu^2\nu-\frac32c^2\mu^4+O(M^{-6}).
\tag{2}
$$
This general estimate is a concrete elementary expansion, not a claim to a new thermodynamic perturbation framework.

## 2. A short proof of the transfer calculation

Write $t=M^{-1}$ and $y=1/a$, distributed according to $a^{-2s}/Z(s)$. On $I=[0,t]$ the Gauss inverse branches preserve $I$. The transfer operator divided by $Z(s)$ is
$$
Tf(x)=\mathbb E\!\left[(1+xy)^{-c} f\!\left(\frac{y}{1+xy}\right)\right].
$$
In the scaled Lipschitz norm $\|f\|_*=\|f\|_\infty+t\operatorname{Lip}(f)$, let $\Pi f=\mathbb E[f(y)]$, a constant function, and $\Delta=T-\Pi$. Then $\|\Delta\|_*=O(t^2)$ uniformly: $w(x)=(1+xy)^{-c}$ satisfies $|w(x)-1|\ll t^2$, $\operatorname{Lip}(w)\ll t$, the argument differs from $y$ by at most $t^3$, and its Lipschitz constant is at most $t^2$. Combining the sup and Lipschitz estimates gives the claimed bound. Absolute convergence is guaranteed by the probability normalization, so the same calculation applies to infinite alphabets.

Define constants $a_1=\Pi\Delta1$, $a_2=\Pi\Delta v_1$, and centered functions
$$
v_1=(I-\Pi)\Delta1,\qquad
v_2=(I-\Pi)\Delta v_1-a_1v_1.
$$
Here $I$ in the expressions $I-\Pi$ is the identity operator. The function $h=1+v_1+v_2$ is positive for large $M$, because $\|v_1\|_*=O(t^2)$ and $\|v_2\|_*=O(t^4)$. Direct expansion gives
$$
Th-(1+a_1+a_2)h=O_{\|\cdot\|_*}(t^6).
$$
Indeed $\Delta1=a_1+v_1$, $\Delta v_1=a_2+v_2+a_1v_1$, $\Pi v_i=0$; remaining terms have norm $O(t^6)$. Positivity and comparability $h\asymp1$ bound the exponential growth of $T^n1(0)$ between $1+a_1+a_2\pm O(t^6)$ before taking its logarithm. For a word of inverse branches, absolute derivative is $(q_n+xq_{n-1})^{-2}$, with positive continuants, hence the supremum is its value at $x=0$ on either $[0,1]$ or $I$. Accordingly $Z(s)^n T^n1(0)$ is the standard level-$n$ pressure sum. The order reversal in the operator iteration does not change that sum over all words.

Taylor expansion, with $x,y\le t$, now gives
$$
\begin{split}
a_1&=-c\mu^2+\tfrac12c(c+1)\nu^2+O(t^6),\\
\Delta1&=-c\mu x+O_{\|\cdot\|_*}(t^4),\\
\Delta x&=-(c+1)\nu x+O_{\|\cdot\|_*}(t^5).
\end{split}
$$
For the last line apply $T$ to the identity function, giving $\mathbb E[y(1+xy)^{-c-1}]$, and subtract $\mu$. The Lipschitz remainder bounds follow by differentiating the Taylor remainder on $[0,t]$. Therefore
$$
a_2=\Pi\Delta(\Delta1-a_1)=c(c+1)\mu^2\nu-c^2\mu^4+O(t^6).
$$
The extra $-\tfrac12 c^2\mu^4$ comes from the logarithm of $1+a_1+a_2$. This proves (2). As a sign/constant test, for a single digit $a=M$ the normalized pressure is $-c\log(1+t x_*)=-c t^2+\tfrac32c t^4+O(t^6)$, where $x_*=1/(M+x_*)$; substitution $\mu=t,\nu=t^2$ gives the same coefficient.

## 3. Moving-critical arithmetic estimates

The classical semiprime counting law is $C(z)=\#\{a\le z:\Omega(a)=2\}\sim z b(\log z)$ with $b(v)=\log v/v$. Its relative error is uniform for all $z\ge M$ as $M\to\infty$, in the usual tail sense of an asymptotic. At $z=M^-$ the endpoint differs by at most one, which is negligible for this estimate.

Set $u=(2s-1)L$. For $u\asymp\log_3 M$ and fixed nonnegative integer $j$, write $\kappa=j+u/L$. Stieltjes partial summation gives
$$
\sum_{a\in A_M}a^{-2s-j}
=-M^{-2s-j}C(M^-)+(2s+j)\int_M^\infty C(z)z^{-2s-j-1}\,dz
\sim e^{-\kappa L}\frac{b(L)}{\kappa}.
\tag{3}
$$
To check the constant, substitute $v=\log z$ in the integral and then $v=L+w/\kappa$. Since $\kappa L\ge u\to\infty$, $b(L+w/\kappa)/b(L)\to1$ for bounded $w$, uniformly in the window, and is at most 1 for $L>e$. Hence the integral is $(1+o(1))e^{-\kappa L}b(L)/\kappa$. The boundary term removes exactly one copy of $e^{-\kappa L}b(L)$; from $2s+j=1+\kappa$ the coefficient left is $1/\kappa$. The individual uncertainties remain $o(1)$ relative to the answer because $j$ is fixed and $\kappa=O(1)$. In particular for $j=0$,
$$
Z_M(s)\sim e^{-u}\frac{\log L}{u}.
\tag{4}
$$
Testing $u=\tfrac12\log_3 M$ and $u=2\log_3 M$ brackets $s_M$ by monotonicity. At the root (4) yields $u_M+\log u_M=\log_3 M+o(1)$, hence $u_M=\log_3 M-\log_4 M+o(1)$. This is not a fixed-$s$ tail estimate.

The same uniform estimates apply for $s=s_M+O(M^{-2}/L)$, where $u=u_M+O(M^{-2})$, $Z_M(s)=1+o(1)$ and, for each fixed $j\ge1$,
$$
m_j(s)\sim\frac{u_M}{j M^j L},\qquad 
\mathbb E_s[\log a]\sim L .
\tag{5}
$$
For the latter assertion, partial-sum $z^{-2s}\log z$. The boundary is $O(e^{-u}L b(L))$, smaller by $u/L$ than the main integral. In that integral the function $C(z)/z$ is asymptotic to $b(\log z)$, and the factor $2s\log z-1$ leads to $\log v$ in place of $b(v)$, up to $1+o(1)$ and a lower-order term. After $v=L+w/(u/L)$, the quotient $\log v/\log L$ tends uniformly to 1 on bounded $w$ and is dominated by $1+w$ for all $w\ge0$ and large $M$. Dominated convergence gives an integral $\sim e^{-u}(L/u)\log L$; divide by (4). Termwise differentiation of the weighted series is valid locally for every $s>1/2$.

## 4. Roots and the two correction sizes

The standard countable conformal-IFS Bowen formula identifies $d_M$ with the zero of $P_{A_M}$. Here this pressure is finite convex and thus continuous for $s>1/2$ (pass to the limit of convex logarithmic partition sums), strictly decreasing since each branch contracts by at most $M^{-2}$, and tends to $+\infty$ as $s\downarrow1/2$: the partition sums are bounded below by $(\sum_{a\in A_M}(a+1/M)^{-2s})^n$, and this sum diverges at $1/2$. At $s=1$ it is negative for $M$ large. The same contraction bounds give
$$
\log Z_M(s)-O(M^{-2})\ \le P_{A_M}(s)\le\log Z_M(s)
$$
uniformly for $1/2<s\le1$. Since $-(\log Z_M)'=2\mathbb E_s\log a\ge 2L$, this places $d_M$ within $O(M^{-2}/L)$ of $s_M$.

Write $F(s)=\log Z_M(s)-2s m_1(s)^2$. The means $m_1(s)$ are nondecreasing: $m_1'(s)=-2\operatorname{Cov}_s(a^{-1},\log a)\ge0$, because the two functions are oppositely ordered. Thus $F$ is strictly decreasing and has the stated unique zero $r_M$. The $m_1$-term is $O(M^{-2})$ for $1/2<s\le1$, giving the same bracket around $s_M$. Uniformly in this window $F'(s)\sim-2L$, since $|m_1'(s)|\le4M^{-1}\mathbb E_s\log a$ and (5) applies.

Evaluating (2) at $s=d_M$ first gives $\log Z_M(d_M)\sim 2d_M m_1(d_M)^2$; all fourth-order terms are smaller. Divide by the mean-value slope $2L(1+o(1))$ between $d_M$ and $s_M$. This proves the middle line of (1). For the last line, still at $s=d_M$, $\nu^2\sim u_M^2/(4M^4L^2)$ is the dominant term in $P-F$: the ratio of $\mu^2\nu$ to it is $O(u_M/L)$, that of $\mu^4$ is $O((u_M/L)^2)$, and $M^{-6}=o(\nu^2)$. The coefficient $c(c+1)/2$ tends to 1. Thus $F(d_M)\sim-u_M^2/(4M^4L^2)$; dividing by the mean-value slope of $F$ from $r_M$ to $d_M$ gives the last line. The pressure bounds and moment estimates also imply the simpler logarithmic dimension statement following (1).

## Direct source comparison

* Landau's classical counting law, including squares, is the only prime-counting ingredient. For a modern primary proof and stronger expansion see D. Crișan–R. Erban, “On the counting function of semiprimes,” Theorem 2.3 (and introduction), https://arxiv.org/pdf/2006.16491.
* Mauldin–Urbański, “Dimensions and Measures in Infinite Iterated Function Systems,” Proc. London Math. Soc. 73 (1996), 105–154, DOI https://doi.org/10.1112/plms/s3-73.1.105; for the exact Gauss formulation see Fishman–Simmons–Urbański Theorem 3.1, https://sites.math.unt.edu/~urbanski/papers/CF120623.pdf. These provide the pressure–dimension principle, not the semiprime constants.
* Das–Fishman–Simmons–Urbański, Selecta Math. 29, article 19 (2023), https://arxiv.org/pdf/2007.10554, already have a far more general analytic pressure perturbation framework (Theorem 4.1 and empty-alphabet Proposition 7.1(i)), and the all-integer large-digit asymptotics (Theorem 1.2; Proposition 9.3(ii) for polynomial alphabets). Their general series should be regarded as the nearest framework and can encode geometric terms; the result here is a direct elementary computation through fourth order together with the particular near-critical semiprime arithmetic scales. Do not claim general perturbation novelty or that the framework cannot derive (2).
* González Robert–Hussain–Ward–White, JMAA 563 (2026), 130827, Theorem 1.7 and §3, https://arxiv.org/pdf/2507.17167, already study tails of the almost-prime zeta sum and continued fractions with some specified large digits. Their fixed-exponent comparison is not the normalized moving regime $2s-1\asymp\log_3 M/\log M$ here, nor the all-digits-tail pressure comparison. Das–Simmons, ETDS 45 (2025), 1757–1776, https://arxiv.org/abs/2305.11829, is for exact Hausdorff/packing gauges of the prime alphabet and is a different question. Targeted searches did not find the semiprime dimension comparisons in (1), with no assertion of exhaustive priority research.
