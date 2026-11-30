# Optimal universal translation covers of quadratic images modulo odd integers

The problem is to find one retained set $U\subseteq\mathbb Z/M\mathbb Z$ such that the image of every unit-leading quadratic modulo odd $M$ can be translated into $U$. The translation may depend on the entire polynomial, and $U$ need not be a product after taking Chinese remainders. This is a finite-set problem about a universal translation model, not an integer factorization complexity bound.

Let $M=\prod_{\ell}\ell^{k_\ell}>1$ be odd. Write $s_{\ell,j}$ for the number of squares, including zero, modulo $\ell^j$, taking $s_{\ell,0}=1$. Put
$$
s_{\ell,j}=1+\frac{\ell-1}{2}
        \sum_{0\le 2h<j}\ell^{\,j-2h-1}\qquad(j\ge1),
\qquad
D_{\ell,k}=\ell^{\,k-1}-s_{\ell,k-2}\qquad(k\ge2).
$$
Write $\chi_\ell$ for the Legendre symbol over $\mathbb F_\ell$. Define
$$
F_{\ell,k}
=
\begin{cases}
(\ell-\chi_\ell(-1))/4,& k=1,\\[3pt]
\frac{\ell-1}{4}\ell^{\,k-1}+D_{\ell,k},
       & k\ge2,\quad\ell\equiv1\pmod4,\\[3pt]
\frac{\ell-3}{4}\ell^{\,k-1}+2D_{\ell,k},
       & k\ge2,\quad\ell\equiv3\pmod4 .
\end{cases}
$$

**Theorem.** The exact minimum of $|U|$ is
$$
  \prod_{\ell\mid M}\bigl(\ell^{k_\ell}-F_{\ell,k_\ell}\bigr).
$$
For a fixed odd modulus budget $M\le X$, the resulting minimum universal retained density, optimized also over $M$, is
$$
\exp\left(-(\log(4/3)+o(1))\frac{\log X}{\log\log X}\right)
\qquad (X\to\infty).
$$
Squarefree moduli attain the leading constant. Prime powers can give finite-size improvements but cannot improve this asymptotic constant in the stated model.

## 1. A translation cover can be optimized coordinatewise even when it is not a product

Use a finite direct product of additive groups $G=\prod_{i=1}^t G_i$. For each coordinate fix two nonempty subsets $A_i^+$ and $A_i^-$. For each sign vector $\varepsilon\in\{+,-\}^t$, include one arbitrarily chosen translate of its box $\prod_i A_i^{\varepsilon_i}$. Let
$$
b_i=\min_{d\in G_i}|A_i^+\cup(d+A_i^-)|.
$$
Then the minimum size of the union of all the translated boxes is exactly $\prod_i b_i$. The translations of the boxes need not have coordinatewise dependence on $\varepsilon$.

For the lower bound, group the boxes by their last sign and project each group's union onto the first $t-1$ coordinates. The projections $P_+$ and $P_-$ both contain one translate from every sign pattern in those coordinates, so induction gives $|P_+|,|P_-|\ge B=\prod_{i<t}b_i$. A fiber above a point of $P_+\cap P_-$ contains a translate of each last-coordinate set, hence has size at least $b_t$. A fiber in $P_+\setminus P_-$ or $P_-\setminus P_+$ has size at least $a_+=|A_t^+|$ or $a_-=|A_t^-|$, respectively. With $w=|P_+|$, $z=|P_-|$, and $v=|P_+\cap P_-|$, the total size is at least
$$
a_+w+a_-z+(b_t-a_+-a_-)v
\ge b_t\min(w,z)
\ge b_t B.
$$
The first inequality uses $b_t\le a_++a_-$ and $v\le\min(w,z)$. The product of optimal local unions attains the lower bound, placing each coordinate of each box using its local sign. This finishes the induction.

For the number-theoretic application, complete the square in $AX^2+BX+C$, which is valid for odd $M$ and $A$ a unit. In $\mathbb Z/\ell^k\mathbb Z$ the only possibilities up to translation are $S$, the set of squares including zero, and $gS$ for a fixed nonsquare unit $g$. Indeed every square unit modulo $\ell$ lifts to a square unit modulo $\ell^k$, and square-unit multiplication preserves $S$. The Chinese remainder theorem gives every possible sign vector as the leading class of some unit $A$. Consequently the box theorem applies to the entire universal family. It remains to compute each $b_i$.

## 2. Exact local computation at a prime power

Fix $\ell$ and $k$, set $C_+=(\mathbb Z/\ell^k\mathbb Z)\setminus S$ and $C_-=(\mathbb Z/\ell^k\mathbb Z)\setminus gS$, and let
$$
f(d)=|C_+\cap(d+C_-)| .
$$
Then $b=\ell^k-\max_d f(d)$. A nonzero square has even valuation $2h<k$ and square unit part, accounting for exactly $(\ell-1)\ell^{k-2h-1}/2$ residues for that valuation, proving the formula for $s_{\ell,k}$. For $k\ge2$ the squares divisible by $\ell$ are precisely $\ell^2$ times squares modulo $\ell^{k-2}$. Hence the number of multiples of $\ell$ in either complement is $D_{\ell,k}$. For $k=1$ that number is $0$; write $D_{\ell,1}=0$ for the next formula.

If $d$ is a unit, put $a(d)=|\{u\in\mathbb F_\ell\setminus\{0,d\}:\chi_\ell(u)=-1,\ \chi_\ell(u-d)=1\}|$. The elementary two-shift character sum gives
$$
a(d)=\frac{\ell-1+\chi_\ell(d)-\chi_\ell(-d)}4.
$$
For completeness, expand $(1-\chi_\ell(u))(1+\chi_\ell(u-d))$ on $u\ne0,d$. The single sums are $-\chi_\ell(d)$ and $-\chi_\ell(-d)$, respectively, and the product sum is $-1$: the conic $y^2=u(u-d)$ has $\ell-1$ points, by writing $(2u-d-2y)(2u-d+2y)=d^2$. This also gives the local prime formula of the prior work cited below.

Above a residue other than $0,d$, membership in both complements is decided by these two unit characters. Above $0$, the second complement includes the whole fiber exactly when $\chi_\ell(-d)=1$, and the first complement contributes $D_{\ell,k}$. Above $d$, the first complement includes the whole fiber exactly when $\chi_\ell(d)=-1$, and the second contributes $D_{\ell,k}$. Therefore
$$
f(d)=\ell^{k-1}a(d)+
D_{\ell,k}\bigl(\mathbf 1_{\chi_\ell(-d)=1}
                       +\mathbf 1_{\chi_\ell(d)=-1}\bigr)
\quad(\ell\nmid d).
$$
For nonunit $d$, any unit $u$ has $\chi_\ell(u)=\chi_\ell(u-d)$, so it cannot be in both complements. Thus $f(d)\le\ell^{k-1}$; for $k=1$ the sole nonunit shift $d=0$ gives $f(d)=0$.

If $\ell\equiv1\pmod4$, all unit choices give the same value. If $\ell\equiv3\pmod4$, square and nonsquare unit shifts give respectively $(\ell+1)\ell^{k-1}/4$ and $(\ell-3)\ell^{k-1}/4+2D_{\ell,k}$. The square choice wins at $k=1$. For $k\ge2$ the nonsquare choice wins strictly, because $D_{\ell,k}\ge (1-1/\ell)\ell^{k-1}>\ell^{k-1}/2$. For $k\ge2$ in both congruence classes, these unit maxima exceed $\ell^{k-1}$ (including at $\ell=3$), so the nonunit shifts cannot win. This proves the displayed formula. For example, modulo $3$ the maximum forbidden fraction is $1/3$, whereas modulo $9$ it is $4/9$.

## 3. Optimizing over a modulus budget and limits

The formula shows $F_{\ell,k}/\ell^k=1/4+O(1/\ell)$ uniformly in $k$. The corresponding densities are bounded away from zero uniformly: for example, each choice must contain $S$, whose size is at least $(1-1/\ell)\ell^k/2$. Thus if $\rho(M)$ is the exact minimum retained density,
$$
-\log\rho(M)
=\omega(M)\log(4/3)+O\left(\sum_{\ell\mid M}\frac1\ell\right).
$$
The error is $O(\log(1+\omega(M)))$ by ordering the distinct primes and bounding their reciprocals by a harmonic sum. Also $\omega(M)\le(1+o(1))\log X/\log\log X$ uniformly for $M\le X$, since a product of $t$ distinct primes is at least $(t+1)!$. Conversely, a product of the odd primes through $(1-\epsilon)\log X$, for any fixed $0<\epsilon<1$, fits the budget for large $X$ and has $(1-\epsilon+o(1))\log X/\log\log X$ distinct factors, by the prime number theorem. Letting $\epsilon$ decrease proves the claimed optimized density.

[Stănică, arXiv:2611.06580v1, Propositions 3.5–3.6](https://arxiv.org/abs/2611.06580v1) establishes the single-prime optimum and uses a product filter. The finite-set argument here adds an optimality statement against arbitrary global translations and a nonproduct retained set, and the local computation gives the exact prime-power refinement.

The quantifier over **every** sign vector is essential. A particular restricted set of quadratics, for example one arising from a short-vector condition, may realize only a proper subfamily of signs; this note does not assert sign-pattern surjectivity within any such restricted set. The bound also does not cover multiplying each image by a separate unit, keeping a menu of different retained sets, or using independently available restrictions on the polynomial inputs. None of the statements are bounds on global running time or on integer factoring.

Finite arithmetic checks covered all 13,801 local shifts at 31 prime powers, as well as every independent translation of three of the four sign boxes (one fixed by common translation) at moduli $15$, $21$, and $45$. The three exact minima were $8$, $10$, and $20$, respectively.
