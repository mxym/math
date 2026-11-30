# Symmetric polynomial images in a full-enumeration hyperbolic sieve

**Scope.** This is a limitation of one explicit enumeration model, not a lower bound for finding a factor of an integer. It does not address early stopping, implicit selection from a CRT product, or applying a nonlinear map to an already compressed index.

[Hittmeir, *Integer Factorization as Subset-Sum Problem*, arXiv:2205.10074v2, Remark 3.8](https://arxiv.org/html/2205.10074v2#S3) proposes applying a symmetric polynomial to the two divisor coordinates. The local image may shrink, but the remark also points out the expanded integer range. Here the tradeoff is quantified for a full CRT list and a full interval scan. The argument works even if the polynomial is chosen after seeing the input integer and the auxiliary modulus contains arbitrary prime powers.

## 1. Model and statement

For a positive integer \(N\) and \(m\ge1\) coprime to \(N\), let
\[
  L_{N,m}=\{x+Nx^{-1}\pmod m:\ x\in(\mathbb Z/m\mathbb Z)^\times\}.
\]
For \(m=1\) use the singleton residue set. If \(N=uv\) in positive integers, then \(u+v\bmod m\) belongs to \(L_{N,m}\). A symmetric \(f(X,Y)\) over the integers can be written as \(F(X+Y,XY)\) with integer coefficients. Thus the new observable on the exact hyperbola is \(g(S)=F(S,N)\), where \(S=u+v\), and its allowed modular image is
\[
  A_{g,N,m}=g(L_{N,m})\subseteq\mathbb Z/m\mathbb Z .
\]
The degree below is the **actual degree of \(g\)** after specialization. We also allow arbitrary integer polynomials \(g\) chosen as a function of \(N\).

Suppose \(S\) is known to lie in \(I=[A,A+W]\cap\mathbb Z\), with \(A,W\) integers and \(W\ge0\). Define \(J_g=[\min_{I}g,\max_{I}g]\cap\mathbb Z\), of size \(X_g=\max_{I}g-\min_{I}g+1\); a larger enclosing interval can only increase the roster. The explicit model emits every class of \(A_{g,N,m}\) and visits each integer in \(J_g\) belonging to one of those classes. Give the model both the interval endpoints and the modulus factorization for free. Its two list sizes have maximum
\[
   C(g,N,m,I)=\max\bigl\{\lvert A_{g,N,m}\rvert,\ \lvert\{y\in J_g:y\bmod m\in A_{g,N,m}\}\rvert\bigr\}.
\]
Thus any such **complete** enumeration takes at least \(C\) item visits, and at least that many bit operations in a sequential model. This remains a statement about the full roster if the actual algorithm streams it.

**Theorem.** For each fixed \(d\ge2\), uniformly over \(A,N,m\) and \(g\in\mathbb Z[T]\) of degree \(d\), with \(\gcd(m,N)=1\), as \(W\to\infty\),
\[
 C(g,N,m,I)\ \ge\ W^d\exp\!\left(-O_d\!\left(\frac{\log W}{\log\log W}\right)\right).
\]
The exponent \(d\) is sharp in this model: \(g(T)=(T-A)^d\), \(m=1\) gives \(C=W^d+1\). In the original coordinate \(S\), the full scan with \(m=1\) visits only \(W+1\) integers. In particular, a fixed-degree nonlinear change of observable cannot reduce the exponent of the full explicit scan by comparing only the densities of its modular images.

## 2. Width and content

Let \(c>0\) be the gcd of the nonconstant coefficients of \(g\), and take \(h=(g-g(0))/c\). The nonconstant coefficients of \(h\) have gcd one. Write \(m_1=m/\gcd(c,m)\). Reduction maps \(L_{N,m}\) onto \(L_{N,m_1}\): every unit modulo a divisor of \(m\) lifts to a unit modulo \(m\), by prime-power reduction and the Chinese remainder theorem. Moreover \(cz\equiv cz'\pmod m\) if and only if \(z\equiv z'\pmod{m_1}\). Consequently
\[
   |A_{g,N,m}|=|A_{h,N,m_1}|,\qquad
   X_g=c(X_h-1)+1\ge (c/2)X_h
\]
when \(X_h\ge2\). Since \(c\ge\gcd(c,m)\), it follows that \(X_g/m\ge X_h/(2m_1)\). This accounts for every prime power absorbed by content, not only primes in a squarefree modulus.

Put \(H=\lfloor W/d\rfloor\), and let \(b_d\ne0\) be the leading coefficient of \(h\). Its \(d\)-th forward difference with step \(H\) equals \(d!b_dH^d\). In the difference at \(A\), the sum of positive binomial weights and the absolute sum of negative weights both equal \(2^{d-1}\). All evaluation points belong to \(I\). Therefore
\[
  X_h-1\ge d! H^d/2^{d-1}\ \gg_d\ W^d
\]
for \(W\ge 2d\), regardless of shifts or cancellation among lower coefficients.

## 3. Local images including small primes

We prove that for some constant \(K_d\) depending only on \(d\),
\[
  |A_{h,N,b}|\ \ge\ \frac{b}{K_d(4d)^{\omega(b)}}\qquad
   (b\ge1,\ \gcd(N,b)=1),
\tag{1}
\]
where \(\omega(b)\) is the number of distinct prime factors. CRT gives a product of local image sizes, so we first consider \(b=\ell^a\).

**Large primes.** For an odd prime \(\ell\nmid N\), the map \(x\mapsto x+N/x\) on nonzero residues has fibers given by the involution \(x\mapsto N/x\). Thus \(|L_{N,\ell}|\ge(\ell-1)/2\). Exclude the at most two \(s\) with \(s^2-4N=0\) and the at most \(d-1\) roots of \(h'\). If \(\ell>4d+16\), the derivative is a nonzero polynomial because some nonconstant coefficient is an \(\ell\)-adic unit and \(d<\ell\). At least \(\ell/4\) good \(s\)'s remain. For each, every lift of \(s\) in \(\mathbb Z_\ell\) is in the local trace set: the simple unit root of \(x^2-sx+N\) lifts by Hensel's lemma. Since \(h'(s)\) is a unit, \(h\) maps that ball onto the whole residue ball with value \(h(s)\bmod\ell\), again by Hensel. There are at least \(\ell/(4d)\) different good output residues, by the degree bound on fibers of \(h\bmod\ell\). Each contributes \(\ell^{a-1}\) outputs modulo \(\ell^a\). Thus \(|A_{h,N,\ell^a}|\ge\ell^a/(4d)\).

**Small primes.** We give a bound uniform in \(a,N\) and in the coefficients. Pick an integer unit \(x_0\) with \(v_\ell(x_0^2-N)\le3\). For \(\ell=2\) use one of \(1,3\), whose squares differ by \(8\); for odd \(\ell\) use one of \(1,2\), whose squares differ by \(3\). Set \(\sigma=x_0+N/x_0\in\mathbb Z_\ell\), and let \(s_0\) be any integer congruent to \(\sigma\) modulo \(\ell^7\). For \(s\in s_0+\ell^7\mathbb Z_\ell\), the quadratic \(x^2-sx+N\) at \(x_0\) has value of valuation at least \(7\), and derivative of valuation at most \(3\). The strong Hensel criterion gives a root still congruent to \(x_0\bmod\ell\). Hence the entire ball \(s_0+\ell^7\mathbb Z_\ell\) is contained in the local trace set.

At least one coefficient of \(h'\) has valuation at most \(L=\lfloor\log_\ell d\rfloor\), by choosing a unit coefficient \(a_j\) of \(h\) for \(j\ge1\) and using \(v_\ell(ja_j)\le L\). Write \(P(U)=h'(s_0+\ell^7 U)\) of degree at most \(d-1\). At least one coefficient of \(P\) has valuation at most \(L+7(d-1)\); otherwise substituting \(U=(T-s_0)/\ell^7\) contradicts the bound for \(h'\). In the expansion
\[
  P(U)=\sum_{j=0}^{d-1}\Delta^jP(0)\binom{U}{j},
\]
all denominators in the power coefficients of the binomial polynomials divide \((d-1)!\). Thus at least one value \(P(t)\), \(0\le t\le d-1\), has valuation at most
\[
   B_{\ell,d}= L+7(d-1)+v_\ell((d-1)!).
\]
Indeed, if all these values had larger valuation then so would their finite differences, making every power coefficient of \(P\) divisible by \(\ell^{L+7(d-1)+1}\).

Take \(s_1=s_0+\ell^7 t\), \(v=v_\ell(h'(s_1))\le B_{\ell,d}\), and \(r=\max(7,B_{\ell,d}+1)\). The polynomial
\[
  \frac{h(s_1+\ell^r Z)-h(s_1)}{\ell^{r+v}}
\]
has unit linear coefficient and all higher coefficients divisible by \(\ell\); this follows by binomial expansion and \(r>v\). It is onto \(\mathbb Z_\ell\): modulo \(\ell\) it is a linear bijection, and each root for a prescribed target lifts because its derivative is a unit. The trace ball therefore supplies an entire output ball modulo \(\ell^{r+v}\). For every \(a\), this gives
\[
 |A_{h,N,\ell^a}|\ \ge\ \ell^{\max(0,a-r-v)}
                  \ \ge\ \ell^a/\ell^{r+B_{\ell,d}}.
\]
Multiplying the large-prime bound and the finitely many small-prime constants for \(\ell\le4d+16\) proves (1).

## 4. Full enumeration cost

Each residue class modulo \(m\) occurs at least \(\lfloor X_g/m\rfloor\) times in \(J_g\). Taking the maximum with the full class-list length gives
\[
 C(g,N,m,I)\ \ge\ \tfrac14 |A_{h,N,m_1}|\max(1,X_h/m_1).
\tag{2}
\]
Use \(\omega(b)=O(\log b/\log\log b)\) for large \(b\): a product of \(t\) distinct primes is at least \((t+1)!\), and a lower bound from the last half of the factors suffices. If \(m_1\le X_h^2\), (1)–(2) therefore give a lower bound \(X_h\exp(-O_d(\log X_h/\log\log X_h))\), uniformly including bounded \(m_1\). If \(m_1>X_h^2\), the class list alone is \(\gg_d m_1^{3/4}>X_h^{3/2}\) for sufficiently large \(X_h\), again from (1). Substitution of the width lower bound proves the theorem; \(x\exp(-C\log x/\log\log x)\) is eventually increasing for any fixed \(C\).

## 5. What this does not say

- Running a full explicit list is the hypothesis. Neither the success rank of a witness in a particular visitation order nor the cost of obtaining a single witness implicitly is estimated. Walking only values already known to lie in \(g(I)\), while exploiting their dependence on \(S\), is a different model; one cannot charge those algorithms for the intervening integers.
- The result does not restrict all nonlinear sieve ideas in Remark 3.8. In particular, [Stănică, arXiv:2611.06580v1, §3](https://arxiv.org/html/2611.06580v1#S3) uses a quadratic image of an already scaled, residue-constrained index in a collision method, rather than scanning the full range of a polynomial in the ordinary sum \(S\). No inference is made about that result.
- The proof is elementary and uniform over the specified \(N\)-dependent integer coefficients, but takes \(d\) fixed. It does not analyze rational observables with variable denominators, combined observations, unknown effective degree, or the overall complexity of integer factorization.

Independent arithmetic sanity checks of the formulas used only small synthetic inputs: 330 finite-difference comparisons, 432 prime-power content comparisons, 160 nonsingular local-image lower bounds, and 150 derivative-ball valuation comparisons. These checks are not part of the proof. No integer-factorization implementation is included.
