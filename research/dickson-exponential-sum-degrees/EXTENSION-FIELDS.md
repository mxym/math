# Exact Dickson trace-sum degrees in selected extension fields

This note supplements the [prime-field theorem](https://github.com/mxym/math/blob/ba9c45a51d0d9e0c870a132b7fff73a6b83049a3/research/dickson-exponential-sum-degrees/README.md) ([archived version](https://doi.org/10.5281/zenodo.24718287)). It does not classify arbitrary extension-field Dickson sums.

Let $p$ be odd, let $m\ge1$, set $q=p^m$, and write $\psi_q(u)=\zeta_p^{\operatorname{Tr}_{\mathbb F_q/\mathbb F_p}(u)}$. Use the convention $D_0=2$, $D_1=x$, $D_j=xD_{j-1}-bD_{j-2}$ and put
\[
S_m(b,d)=\sum_{x\in\mathbb F_q}\psi_q(D_d(x,b)).
\]

**Cubic theorem.** For every $p\ge7$, every $m\ge1$, and every $b\in\mathbb F_p^\times$, $S_m(b,3)$ generates $\mathbb Q(\zeta_p)^+$ and has degree $(p-1)/2$. In characteristic $5$, for $b\in\mathbb F_5^\times$, the degree is given by the table:
 
| $b$ | Condition for degree $1$ | Otherwise |
|---|---|---|
| $1,4$ | $2\mid m$ | degree $2$ |
| $2,3$ | $10\mid m$ | degree $2$ |

**Even-index results.** Here $b$ may lie anywhere in $\mathbb F_q$. If $d$ is even and $\operatorname{Tr}(2(-b)^{d/2})\ne0$, the degree is $p-1$. If $\gcd(d,q^2-1)=2$, put $a=\operatorname{Tr}(-2b^{d/2})$. The degree is $p-1$ for $a\ne0$, degree $2$ for $a=0$ and odd $m$, and degree $1$ for $a=0$ and even $m$.

## 1. A coefficient comparison and the cubic recurrence

For any length-$p$ rational coefficient vector $(c_y)_{y\in\mathbb F_p}$, $\sum_y c_y\zeta_p^y=0$ if and only if the entries are all equal, by the minimal polynomial $\Phi_p$. Thus the multiplier $t\in\mathbb F_p^\times$ fixes a trace sum if and only if it preserves its trace histogram: the difference of the two histograms has total zero. We also use this comparison when the total is not zero.

For the cubic fix $b\in\mathbb F_p^\times$ and write $f(x)=x^3-3bx$. For this section only set $S_j=S_j(b,3)$. For $p>3$ the standard degree-two additive $L$-function gives
\[
\exp\!\left(\sum_{j\ge1}S_j\,\frac{T^j}{j}\right)
  =(1-\alpha T)(1-\beta T),\qquad S_j=-(\alpha^j+\beta^j).
\]
The product $\alpha\beta=p$ can be seen directly. Fix a nonsquare $c\in\mathbb F_p^\times$. In $S_2$ use $x=u+v\sqrt c$, and in $S_1^2$ use the ordered pair $(u+v,u-v)$. The two inner sums over $v\in\mathbb F_p$ have the same common phase $2(u^3-3bu)$, with quadratic coefficients $6cu$ and $6u$ respectively. They cancel for $u\ne0$ by quadratic Gauss scaling, and each contributes $p$ at $u=0$. Therefore $S_2+S_1^2=2p$, which is $2\alpha\beta$.

Since $f$ is odd, every $S_j$ is real. Let $K=\mathbb Q(\zeta_p)^+$. The prime-field theorem gives $\mathbb Q(S_1)=K$ for every $p\ge5$ here, since $\gcd(3,p^2-1)=3$.

## 2. Distinct slopes for $p\ge7$

We work throughout in a single fixed embedding into $\overline{\mathbb Q}_p$, with $v_p(p)=1$, and let $K_p$ be the completion of $K$. Set $\pi=\zeta_p-1$ and
\[
L=\begin{cases}(p-1)/3,&p\equiv1\pmod3,\\
(p+1)/3,&p\equiv2\pmod3.\end{cases}
\]
The moments $M_j=\sum_{x\in\mathbb F_p}f(x)^j$ in $\mathbb F_p$ vanish for $0\le j<L$. Indeed, $M_0=p=0$ and the positive powers in the expansion of $f(x)^j$ have exponents at most $3j<p-1$. At $j=L$, $M_L=-1$ in the first case from the leading term. In the second case the coefficient of $x^{p-1}$ is $-3bL$, and $M_L=3bL\ne0$. In both cases $3L<2(p-1)$, so there are no other positive exponents divisible by $p-1$.

For each $x$ lift $f(x)$ to $[0,p-1]$ as an integer $\widetilde f(x)$. Expand
\[
S_1=\sum_{j=0}^{p-1}\pi^j\sum_x\binom{\widetilde f(x)}j.
\]
At $j<L$ the integer coefficient is divisible by $p$ since the reduction of the binomial coefficient is a polynomial of degree $j$. At $j=L$ the coefficient is $M_L/L!$ modulo $p$ and is nonzero. Because $L<p-1$ and $v_p(\pi)=1/(p-1)$, the term $j=L$ has unique minimum valuation. Hence
\[
v_p(S_1)=\frac{L}{p-1}<\frac12.
\]
The strict inequality uses $p\ge7$; in the second residue class it is equivalent to $p>5$.

The quadratic $X^2+S_1X+p$ splits over $K_p$: factor its discriminant as $S_1^2(1-4p/S_1^2)$, and lift the square root of the second factor congruent to 1 by Hensel's lemma. Label $\alpha$ the root of valuation $v_p(S_1)$, obtained using that square root with the plus sign in $-S_1(1+\sqrt{1-4p/S_1^2})/2$. Then $\beta=p/\alpha$ has strictly larger valuation. This labels the roots at the chosen embedding, not independently at different conjugates.

## 3. No new cubic stabilizer for $p\ge7$

Take $\sigma\in\operatorname{Gal}(K/\mathbb Q)$ fixing $S_m$. The cyclotomic extension at $p$ is totally ramified, so $K$ has a unique prime above $p$ and $\sigma$ acts isometrically on $K_p$. It permutes $\alpha^m,\beta^m$, the roots with sum $-S_m$ and product $p^m$. Distinct valuations force it to fix $\alpha^m$, so
\[
\sigma(\alpha)=\eta\alpha,\qquad \eta^m=1,\qquad \eta\in K_p.
\]
Every root of unity of $K_p$ is in $\mathbb Q_p$: prime-to-$p$ roots inject on reduction into $\mathbb F_p^\times$, and its $(p-1)$-st roots lift uniquely in $\mathbb Q_p$. No primitive $p$-th root can lie in $K_p$, whose degree over $\mathbb Q_p$ is $(p-1)/2$. Thus $\sigma$ fixes $\eta$, and for every $j\ge0$,
\[
\sigma^j(S_1)=-(\eta^j\alpha+\eta^{-j}\beta).
\]
Write $h=\operatorname{ord}(\eta)$. If $h=1$, $\sigma$ fixes $S_1$, so is the identity.

Suppose $h>2$. Summing the squares for $0\le j<h$ eliminates $\eta^{2j}$ and $\eta^{-2j}$, so
\[
\sum_{j=0}^{h-1}\sigma^j(S_1)^2=2hp.
\]
Let $n_y$ be the prime-field fiber size of $f$ over $y$. The coefficient vector for $S_1^2$ counts ordered input pairs by their summed output, and its zero entry is $\sum_y n_y n_{-y}=\sum_y n_y^2$ by oddness of $f$. Each conjugate permutes its coefficients and preserves that zero entry. The combined vector in the last display has total $hp^2$; subtract $2hp$ at the zero entry. The result vanishes at $\zeta_p$, so all its entries equal $h(p-2)$. At zero this forces
\[
\sum_y n_y^2=3p-2. \tag{1}
\]

But $f(x)=f(y)$ means either $x=y$ or $x^2+xy+y^2=3b$. The latter equation has $p-1$ solutions when $p\equiv1\pmod3$ and $p+1$ otherwise. Indeed, writing it as $(x-\omega y)(x-\omega^2y)=3b$ with a primitive cube root $\omega$, in the split case this is a product equation, and in the nonsplit case it is a nonzero norm fiber from $\mathbb F_{p^2}^\times$. Hence there are at most $2p+1$ ordered equal-output pairs, contradicting (1).

If $h=2$, then $\sigma(S_1)=-S_1$ and $\sigma^2(S_1)=S_1$, so $\sigma$ has order two. Thus $4\mid p-1$ and, in this range, $p\ge13$. The equality with a negative sum and the coefficient comparison imply $n_y+n_{t y}=2$ for all $y$ for the relevant multiplier $t$ (or its inverse). In particular there could be no size-three fiber. Yet the conic count gives at least $p-3$ off-diagonal equal-output pairs, since only solutions with $x^2=b$ can lie on the diagonal. A size-two fiber of a cubic must contain a repeated root: after two distinct linear factors, the remaining factor is necessarily linear over $\mathbb F_p$. The derivative $3(x^2-b)$ has at most two roots, so there are at most two size-two fibers. With no size-three fiber this would give at most four off-diagonal pairs, a contradiction. This proves the cubic theorem for $p\ge7$.

## 4. The four prime-field parameters in characteristic five

Directly summing at $m=1$ gives $-\sqrt5$, $(5+\sqrt5)/2$, $(5-\sqrt5)/2$, and $\sqrt5$ in order $b=1,2,3,4$. Use the positive complex $\sqrt5$ to normalize the two roots. Their product is 1 and their sum is $-S_1/\sqrt5$, so they are $e^{\pm i\theta_b}$ with
\[
(\theta_1,\theta_2,\theta_3,\theta_4)=(\pi/3,4\pi/5,3\pi/5,2\pi/3).
\]
Consequently $S_m(b,3)=-2\,5^{m/2}\cos(m\theta_b)$. This expression is a polynomial in $S_1$ with rational coefficients for each fixed $m$, by the power-sum recurrence with product 5. Therefore the nontrivial automorphism of $\mathbb Q(\sqrt5)$ swaps the values for $1,4$ and for $2,3$. The two cosines in the first pair agree exactly when $2\mid m$; in the second pair their equality is equivalent to $m(4\pm3)\equiv0\pmod{10}$ for at least one of the two signs, hence to $10\mid m$. For example $b=1$ gives $-\sqrt5$ at $m=1$ and $5$ at $m=2$.

## 5. Even index

When $d$ is even, pair $x$ with $-x$. Their contributions agree and the only unpaired input in odd characteristic is $x=0$. Therefore the unique odd entry of the trace histogram is at the value $\operatorname{Tr}(D_d(0,b))=\operatorname{Tr}(2(-b)^{d/2})$. If this value is nonzero then a preserving multiplier must be 1, proving the first even-index result.

For $\gcd(d,q^2-1)=2$, set $e=d/2$; since $q$ is odd, $e$ is odd and coprime to $q^2-1$. The Dickson permutation criterion gives that $D_e(x,b)$ permutes $\mathbb F_q$ (for $b=0$ use $x^e$ directly). One proof for nonzero $b$ writes $x=u+b/u$ over $\mathbb F_{q^2}$; equality of two values of $D_e$ makes the unordered powered pairs equal, and raising to $e$ is injective on $\mathbb F_{q^2}^\times$. The same substitution gives $D_{2e}(x,b)=D_e(x,b)^2-2b^e$. It follows that $S_m(b,d)=\zeta_p^a G_q$ for $G_q=\sum_{x\in\mathbb F_q}\psi_q(x^2)$ and $a=\operatorname{Tr}(-2b^e)$.

This is a nonzero quadratic Gauss sum. Under $\zeta_p\mapsto\zeta_p^t$ it scales by $\chi_q(t)=\chi_p(t)^m$, where $\chi$ denotes the quadratic character in the indicated field. If $a\ne0$, the equality $\zeta_p^{(t-1)a}\chi_p(t)^m=1$ forces $t=1$, since a $p$-th root of unity cannot be $-1$. For $a=0$ the stabilizer is all multipliers if $m$ is even and the squares if $m$ is odd. For example, in $\mathbb F_{25}=\mathbb F_5(\theta)$ with $\theta^2=2$, the choices $b=\theta,d=2$ have zero shift. The two quadratic Gauss sums from $\operatorname{Tr}((u+v\theta)^2)=2u^2+4v^2$ multiply to $-5$, so the degree is one.

## Comparison and checks

- [Wan's survey, §§7.3.1–7.3.2](https://www.math.uci.edu/~dwan/expsum.pdf#page=38) separates prime-field questions from extension-field degree questions. The cubic statement here retains $b\in\mathbb F_p^\times$ and the even-index statement either assumes a nonzero distinguished trace or the specified gcd.
- [Haessig–Rojas-León, introduction and Remark 2.2](https://personal.us.es/arojas/files/airy.pdf) give the standard degree-$d-1$ Airy fiber $L$-function and discuss moment criteria for fiber Newton slopes. They also record the prior finite-monodromy phenomenon in characteristic five. [Katz–Rojas-León–Tiep, Theorem 32.8](https://personal.us.es/arojas/files/krlt_spor.pdf#page=132) determine finite geometric and arithmetic monodromy of a broader normalized characteristic-five cubic family. The small-characteristic table above uses the four explicit fiber traces; the distinct-slope argument for $p\ge7$ instead concerns the algebraic degree of each individual extension trace, not monodromy of the family.
- Internal checks separate from the proof: exact cyclotomic power-sum recurrence and multiplier comparisons verified 19,968 cases for $7\le p\le59$ and $m\le48$ with every nonzero prime-field parameter, plus 480 cases for $p=5$ and $m\le120$. For the 416 nonzero parameters in the first range, direct histogram counts also matched the ordered-pair count, including the required size-three fibers when $p\ge13$.
