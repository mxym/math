# A centered composite-only test with three positive shifts

Use the notation $I,L,S,U_N,w,G_w$ of the [finite ratio reduction](CompositeRatios.md). Write $T_n=\log n/L$ and set
$$
 M_w=U_N\int w(x)^2\,dx,\quad
 v_c(t)=\frac{1-e^{-ct}}c,\quad
 Z_c(n)=\prod_{p\mid n}(1-p^{-c/L}),\quad R_c(n)=Z_c(n)/c.
$$
For real $a\ge2,\ 0<b\le1$, define a single weight from the three shifts $a,2a,b$:
$$
 D_{a,b}(n)=2a
   \det\begin{pmatrix}
       1&1&1\\
       v_a(T_n)&v_{2a}(T_n)&v_b(T_n)\\
       R_a(n)&R_{2a}(n)&R_b(n)
   \end{pmatrix}.                                                  \tag{1}
$$
It vanishes **exactly** at every prime, because the last two rows then agree. No prime indicator enters (1). It need not vanish at proper prime powers. Let
$$
 B_{a,b}(\chi)=\sum_n w(n/N)\chi(n)D_{a,b}(n),
 \qquad
 \mathcal E_{a,b}(N)=\frac1{\phi(N)}
          \sum_{\substack{\chi\bmod N\\\chi\ne\chi_0}}
                          \chi(-1)|B_{a,b}(\chi)|^2 .
$$

**Theorem 29 (unconditional).** For every fixed $0<\eta<1/2$, uniformly in the sense of a bound on the limsup for any fixed choice of $a,b$,
$$
 \limsup_{\substack{N\to\infty\\2\mid N}}
 \frac{\big|\mathcal E_{a,b}(N)-(1-e^{-a})^4(G_w(N)-M_w)\big|}{U_N}
                   \ll_{w,\eta} e^{-\eta a}+(1+a)b.                 \tag{2}
$$
The same estimate holds with the principal character included. In fact $B_{a,b}(\chi_0)=o_{a,b,w}(N/L)$. There are absolute choices of the three shifts (once $w$ is fixed) for which a sufficiently large even $N$ missing all central unit prime pairs must satisfy
$$
 \boxed{\quad \mathcal E_{a,b}(N)\le-\tfrac34 M_w .\quad}              \tag{3}
$$
More generally the fraction $3/4$ may be replaced by any fixed number below 1. The shifts do not have to move with $N$. This time the main value removed in the formula is the **full** $M_w$, including the local product and the archimedean integral. By comparison, merely deleting the principal character in an uncentered formula subtracts a quantity proportional to $N^2(\int w)^2/(\phi(N)L^2)$, which is different.

For any such fixed choice of shifts, under the zero-free assumption of [Proposition 28](CompositeRatios.md#4-uniform-size-of-every-nonprincipal-term-and-a-spread-consequence) only characters of conductor $>N/\exp(4(\log L)^2/\log\log L)$ need be kept in (3), at a cost $o(M_w)$. Indeed (1) is a finite linear combination of the coefficients $n^{-d/L} Z_c(n)$ with $d\ge0,\ c>0$, so the same proof gives $B_{a,b}(\chi)\ll_{a,b,w}\sqrt N$ for every nonprincipal character.

The missing assertion is an upper bound on the **odd minus nonprincipal even** energy strictly below the threshold in (3) (or an equivalent one-sided estimate). We have not proved this. Treating the individual character bound as a bound for the signed sum would lose a factor of order $L^2/S$.

## 1. An absolute estimate with soft prime restrictions

For $A\ge1$ put
$$
                J_A(n)=\prod_{p\mid n}\min(1,A\log p/L).
$$
In particular $Z_A\le J_A$. Use $\langle F,G\rangle$ for the unweighted central unit reflection sum. If $S_k(n)=\sum_{d\mid n}\mu(d) k(T_d)$, and $k$ has bounded sup norm and the uniform derivative bounds of [Theorem 20](BothComposite.md) on $[0,1]$ (no flatness or cutoff required), then
$$
    \langle J_A,J_B\rangle\ll AB\, U_N,\qquad
    \langle |S_k|,J_B\rangle\ll_k B\, U_N.                            \tag{4}
$$
The constants are independent of $A,B\ge1$. We give the proof because dropping the soft weight on the other side entirely can lose a log factor.

First work in the situation of the sieve in [section 3 of Theorem 20](BothComposite.md#3-uniform-sieve-after-fixing-some-factors), with assigned modulus $d$, sieve primes $p\le z$ outside $d$ and $D=L/\log z$. A hard restriction on one form excludes its bad residue at every such prime. To upper bound $J_B$ on a form, independently at each prime exclude its residue with probability $1-\min(1,B\log p/L)$. If two forms have soft restrictions take independent choices even at a common root. Survival probability dominates the desired weight since all factors above $z$ and at primes of $d$ have been omitted.

For a realization of these choices the same Selberg proof works with the actual number of excluded roots at each prime in place of $\nu_p$, omitting primes with zero roots. The denominator estimate used only the upper bound on the number of roots, and the same level and counting errors work. In the expected main product, at a prime the increase from the hard survival density $1-\nu_p/p$ is at most the sum of the soft retention probabilities divided by $p$. For a common root, failing to exclude it requires that every corresponding exclusion be absent, so the same upper bound holds. Relative to the hard product, one soft slot therefore costs at most
$$
   \exp\left(\sum_{p\le z}
     \frac{\min(1,B\log p/L)}{p}+O(1)\right)\ll B .
$$
Indeed $1/(p-\nu_p)=1/p+O(1/p^2)$, and splitting at $N^{1/B}$ gives an exponent at most $\log B+O(1)$ by Mertens, including when $N^{1/B}<2$. Independence between primes allows this product of expected factors. When $z<2$ the old trivial bound suffices. This proves the first estimate with $d=1$ and a fixed sufficiently large $D$.

For the second estimate, apply the one-side rank calculation in [sections 4–5 of Theorem 20](BothComposite.md#4-exposing-the-small-primes-on-both-sides). Classify **only** the $S_k$ side by its rank $R$ and prescribe its $s$ small primes and $m=\lfloor(1-1/\log(4R))(R-s)\rfloor$ selected large primes. Sieve the other side with the soft condition just proved. The progression bound in (5) there now costs the extra factor $O(B)$, independent of $R$. The only harmonic sums left are (7) and (8) on the classified side, giving $B U_N(C\log\log(10R)/R)^R$. Summation proves (4). The same proofs with a fixed bounded weight on each slot cost at most the product of their sup norms.

## 2. Centering the three rows

Write $[F,G]=\langle w(\cdot/N)F,w(\cdot/N)G\rangle$, $V(n)={\bf1}_{n\ {\rm prime}}$, and freeze the coefficients of the last row of (1) at $T_n=1$. In terms of the unnormalized $Z_a,Z_{2a}$ and normalized $R_b$ this gives
$$
 \begin{split}
   H&=A Z_a+B Z_{2a},\qquad
   A=2(v_b(1)-v_{2a}(1)),\qquad B=v_a(1)-v_b(1),\\
   \kappa&=(1-e^{-a})^2,\qquad
            aA+2aB=\kappa,\qquad 2a(v_{2a}(1)-v_a(1))=-\kappa .
 \end{split}                                                        \tag{5}
$$
Both $A,B$ are absolutely bounded. For $n\in I$, $T_n=1+O(1/L)$. The coefficient derivatives in (1) in this notation are bounded by $O(1+a)$ there. Also $R_b(n)\le J_1(n)$ for $n>1$ up to $N$ and $b\le1$. Hence by (4) replacing $D_{a,b}$ by $H-\kappa R_b$ in both slots of its bracket costs $o_{a,b,w}(U_N)$. The principal moment formula (6) of [Theorem 27](CompositeRatios.md#3-the-principal-character) applied directly to (1) gives
$$
 B_{a,b}(\chi_0)=(aA+2aB-\kappa)hN/L+o_{a,b,w}(N/L)=o_{a,b,w}(N/L).
$$
As $N/\phi(N)\ll S$ by the convergent normalized product over primes not dividing $N$, the principal term is $o(U_N)$.

On integers with at least two distinct prime factors, $0\le R_b\le bJ_1$. On primes $R_b=T_n+O(b)$, and the number of proper prime powers is $O(\sqrt N L)$ with all weights uniformly bounded here. On primes of $I$ we also have $1\le2J_1$ for large $N$. Thus (4) gives
$$
 \mathcal E_{a,b}(N)=[H,H]-2\kappa[H,V]+\kappa^2 G_w(N)
                 +O_w((1+a)b\,U_N)+o_{a,b,w}(U_N).                  \tag{6}
$$
This uses the exact character orthogonality from Theorem 27. It remains to evaluate just the two brackets containing $H$.

## 3. Exponentially accurate treatment of the large shifts

Fix $\eta<\eta'<\gamma<\theta<1/2$ and take $f$ as in Theorem 20 with plateau to $\gamma$ and cutoff $\theta$. Define
$$
     P_c(n)=\sum_{d\mid n}\mu(d)e^{-cT_d} f(T_d), \qquad
     P=A P_a+B P_{2a}.
$$
For $c\ge2$ the kernels $e^{\eta'c} e^{-ct}(1-f(t))$ satisfy the derivative bounds in (4) uniformly. On the region $t\ge\gamma$ this follows from
$c^j e^{-(\gamma-\eta')c}\le j!(\gamma-\eta')^{-j}$
and the product rule. On the other region the kernels vanish. Thus $E=H-P$ is $e^{-\eta'a}$ times a score with uniform derivative bounds. Applying (4) to $[E,H]$ and $[E,V]$, and the two-score absolute bound of Theorem 20 to $[E,E]$, gives
$$
 \big|[H,H]-[P,P]\big|+\big|[H,V]-[P,V]\big|
        \ll_{w,\eta} (1+a)e^{-\eta'a}U_N\ll_{w,\eta}e^{-\eta a}U_N . \tag{7}
$$
The successive limits in (2) are important. In particular these estimates do not require a Bombieri–Vinogradov remainder uniform in an arbitrarily growing shift.

For fixed $c$ and even $Q\le N^2$, the two harmonic sums of the short coefficients of $P_c$ are
$$
 \sum_{(d,Q)=1}\frac{\mu(d)e^{-cT_d} f(T_d)}d
       =\frac{c+o_c(1)}{L}\frac Q{\phi(Q)},\qquad
 \sum_{(d,Q)=1}\frac{\mu(d)e^{-cT_d} f(T_d)}{\phi(d)}
       =\frac{c+o_c(1)}{L}\mathfrak S(Q).                             \tag{8}
$$
The relative errors can be taken $O_c((1+\log L)/L)$. Indeed the cutoff can be removed with arbitrary log precision by the correction convolution of [Theorem 20, section 2](BothComposite.md#2-cancellation-of-the-three-unrestricted-moments), using partial summation beyond $N^\gamma$ including the decreasing factor $d^{-c/L}$. The uncut series are the product of $1/\zeta(1+c/L)$ with their respective correction functions. The latter at zero shift equal $Q/\phi(Q)$ and $\mathfrak S(Q)$. Their logarithms change by $O_c((1+\log L)/L)$ since $\sum_{p\mid Q}(\log p)/(p-1)\ll1+\log L$ by splitting at $L^2$, while the extra local correction for $p\nmid Q$ in the second series has summable logarithmic derivative $O((\log p)/p^2)$ for $p>2$. This proves (8).

By (5), the leading coefficient in (8) for $P$ is $\kappa$. Maximal Bombieri–Vinogradov for the opposite prime with moduli $\le N^\theta$ and partial summation as in Theorem 20 now give
$$
                       [P,V]=\kappa M_w+o_{a,b,w}(U_N).              \tag{9}
$$
The integral for the prime indicator has factor $1/\log r=(1+O(1/L))/L$ on $I$. Excluding a possible prime divisor $N/2$ costs $N^{o(1)}$.

To evaluate $[P,P]$, open its two divisor sums. Compatible unit divisors $d,e$ must be coprime to $N$ and to each other. The weighted CRT main density is $\phi(N)/(Nde)$ with total rounding cost $N^{2\theta+o(1)}$. For clarity, the first estimate of (8) with $Q=Nd$ **cannot simply be summed with its relative error against absolute values** of all the outer coefficients at precision $L^{-2}$. We give the simultaneous product argument.

For one pair of fixed shifts $c,c'\in\{a,2a\}$ the main density sum is
$$
 \frac{\phi(N)}N \sum_{(de,N)=(d,e)=1}
 \frac{\mu(d)\mu(e) f(T_d) f(T_e)}{d^{1+c/L}e^{1+c'/L}} .
$$
Remove one cutoff at a time. The tail of the first harmonic sum with the other divisor fixed and $\le N^\theta$ costs an arbitrary log saving by the argument for (8). To remove the second cutoff, first restrict the now uncut first index to $d\le N^{K_0\log L}$, where $K_0$ can be chosen arbitrarily large depending on the required precision. Its absolute harmonic tail is $\ll_c L^{1-cK_0}$. The harmonic Möbius estimate on the second index remains uniform for $Q=Nd$ in this range. Indeed the correcting harmonic mass is polylogarithmic and the half moment is $\exp(O(\sqrt{L\log L}))$ by the same proof. The remaining absolute sum costs $O_c(L)$. This justifies using the uncut double product to any fixed log precision.

At $s=c/L,t=c'/L$ the uncut density sum is
$$
 \frac1{\zeta(1+s)\zeta(1+t)}
 \prod_{p\mid N}\frac{1-1/p}{(1-p^{-1-s})(1-p^{-1-t})}
 \prod_{p\nmid N}
 \frac{1-p^{-1-s}-p^{-1-t}}{(1-p^{-1-s})(1-p^{-1-t})}.
$$
At $(s,t)=(0,0)$ the two correction products give exactly $S$ together. Their logarithmic derivatives are bounded as for (8), so the expression is $(cc'+o_{c,c'}(1))S/L^2$. Summing the four products and integrating the symmetric window gives
$$
                        [P,P]=\kappa^2 M_w+o_{a,b,w}(U_N).           \tag{10}
$$
Inserting (7), (9), (10) into (6) proves (2). Finally take $a$ sufficiently large and then $b$ sufficiently small but positive, using $\int w^2>0$ and $\kappa\to1$. This proves (3) with fixed shifts.
