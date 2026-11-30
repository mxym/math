# An exact density curve for a two-stage integer-factorization budget

This is a bit-complexity and distribution result for a specified arithmetic framework. It combines a bounded small-factor primitive with an older general factorization theorem. It is not a new general factoring record, not a bit-polynomial algorithm, and not a claim about inputs selected for any real-world application.

## 1. Statement

Fix a rational \(\gamma\) with \(0<\gamma<1/5\), and put
\[
 \delta=2\gamma,\qquad \mu=1-5\gamma,\qquad
 B(n)=\lfloor n^\delta\rfloor,\qquad
 L(n)=\lfloor\log_2 n\rfloor+1 .
\]
Let \(M=M_{B(n)}(n)\) be the full \(B(n)\)-smooth part of \(n\), including the full multiplicity of each prime at most \(B(n)\), and put \(R=n/M\). A unit residual is included with prime powers in the first alternative below. Define the class \(\mathcal S_\gamma\) by
\[
 \boxed{\quad
 R=1\ \text{or one prime power},\qquad\text{or}\qquad
 (L(n)+2)M\ \ge n^\mu .
 \quad} \tag{1}
\]
For small inputs with \(B(n)<2\), the smooth part is \(1\) by convention.

1. There is a uniform deterministic procedure, given only \(n\), taking \(\widetilde O(n^\gamma)\) bit operations for this fixed \(\gamma\). It certifies membership in \(\mathcal S_\gamma\) and returns the full prime factorization when the test succeeds; otherwise it reports that the budget certificate did not apply. Here \(\widetilde O\) suppresses powers of \(\log n\).
2. Let \(\rho\) be Dickman's function (\(\rho(v)=1\) on \([0,1]\), \(v\rho'(v)=-\rho(v-1)\) above \(1\)), and \(\omega\) Buchstab's function (\(\omega(u)=1/u\) on \([1,2]\), \((u\omega(u))'=\omega(u-1)\) above \(2\)). The exact natural density of the rejected class is
   \[
     F(\gamma)=\int_0^{\mu/\delta}\rho(v)
       \left[\omega\!\left(\frac1\delta-v\right)
          -\frac{1}{1/\delta-v}\right]\,dv. \tag{2}
   \]
   For every such \(\gamma\), the accepted density is strictly greater than the same-cutoff baseline that only accepts \(R=1\) or a prime power.
3. At \(\gamma=1/7\) this gives \(\widetilde O(n^{1/7})\) bit operations on a class of natural density \(0.77267028\ldots\), versus \(0.73348117\ldots\) for that baseline. Every practical integer is in \(\mathcal S_{1/7}\), and more generally every integer whose practical component is at least \(n^{2/7}\) is in \(\mathcal S_{1/7}\). The threshold \(1/7\) is sharp **for coverage of all practical integers by the specified certificate**: for each fixed \(\gamma<1/7\) there are infinitely many practical integers outside \(\mathcal S_\gamma\).

Natural density here is the limit of counts over all positive integers up to \(X\), divided by \(X\). It does not give a guarantee on every input or on a selected distribution. In terms of the binary length, \(n^\gamma\) is exponential.

## 2. Computation and the practical-number guarantee

[Bostan–Gaudry–Schost, Lemma 13](https://specfun.inria.fr/bostan/publications/BoGaSc07.pdf) returns a prime divisor at most a specified bound \(b\), or certifies there is none, in \(\widetilde O(\sqrt b)\) bit operations with logarithmic dependence on the bit length of the current integer. Applying this to the remainder with the same cutoff \(B(n)\), retaining every exponent, takes at most \(1+\lfloor\log_2 n\rfloor\) calls. If a nontrivial remainder is already at most \(B(n)\), one uses the same lemma with its value minus one (handling 2 directly); the lack of a proper divisor then certifies primality and any last prime is also in \(M\). Thus the procedure computes the factored \(M\) and the exact \(R\) in \(\widetilde O(\sqrt{B(n)})=\widetilde O(n^\gamma)\) bit operations. Fixed rational powers in (1) require only integer roots or integer comparisons after raising both sides to a fixed positive integer power. For \(R>1\), all candidate integer exponents are at most \(L(n)\); exact integer roots and deterministic primality testing determine whether \(R\) is a prime power, and, if so, its base and exponent, at bit-polynomial cost.

If this first branch does not succeed but the inequality in (1) holds, then \(R\le (L(n)+2)n^{5\gamma}\). [Harvey, Theorem 1.1](https://arxiv.org/pdf/2010.05450) gives complete deterministic factorization at \(\widetilde O(R^{1/5})\) bit cost, which is \(\widetilde O(n^\gamma)\) here. The prime factors and their multiplicities from both stages give the required full product. If neither condition holds, the procedure does not try this second bound. All these statements are upper bounds; they are not cost lower bounds for either subroutine.

An integer is called practical if every positive integer up to it is the sum of distinct divisors of it. The Stewart–Sierpiński characterization says that, if its primes are listed increasingly, every next prime \(p\) is at most \(\sigma(m)+1\), with \(m\) the product of the complete prime-power blocks before \(p\). The practical component \(g(n)\) is the longest such initial block product that itself is practical. See [Weingartner, *Integers with large practical component*, §2](https://publi.math.unideb.hu/paper/1996/download/). The necessary inequality follows already because if \(p>\sigma(m)+1\), the integer \(\sigma(m)+1\) cannot be formed from the prefix divisors (whose total is \(\sigma(m)\)) or from any larger divisor (each at least \(p\)).

If \(n\) is practical and \(R>1\), the next prime \(p\) after \(M\) satisfies
\[
 n^\delta < B(n)+1\le p\le \sigma(M)+1
       \le (L(n)+2)M. \tag{3}
\]
The last step is \(\sigma(M)/M=\sum_{d\mid M}1/d\le 1+\log M\), plus \(1\le M\). The strict inequality at the left uses the floor in \(B(n)\) and remains strict when \(n^\delta\) is an integer. At \(\gamma\ge 1/7\), \(\delta\ge \mu\), so (1) holds. More generally suppose \(g(n)\ge n^\mu\) at such a \(\gamma\). If \(g(n)\mid M\), then \(M\ge n^\mu\). Otherwise the same first prime after \(M\) occurs in \(g(n)\), and (3) applies using the criterion for that practical component. Weingartner's large-component asymptotics are a separate counting result; they are not needed for (2).

For sharpness within the certificate, fix \(0<\gamma<1/7\), and choose
\[
 \max(2\gamma,1/4)<a<\min(1-5\gamma,1/3).
\]
The interval is nonempty. Set \(D=2^k\) and \(r=1/a-2\in(1,2)\). For every sufficiently large \(k\) choose primes \(p\in(D,2D)\) and \(q\asymp D^r\) using Bertrand's theorem. Then \(p\le \sigma(D)+1=2D\) and \(q\le \sigma(Dp)+1\) for large \(k\), so \(n=Dpq\) is practical. Here \(n\asymp D^{1/a}\), \(M_{B(n)}(n)=D\), and \(R=pq\) has two distinct primes. Because \(a<\mu\), \((L(n)+2)D/n^\mu\to0\). Thus these inputs do not satisfy (1). This proves no lower bound on other procedures.

## 3. Exact density

In this section \(\log\) is natural. For counting up to \(X\) we may freeze the cutoffs at \(Y=\lfloor X^\delta\rfloor\) and \(Z=\lfloor X^\mu\rfloor\), and count failures with \(Y\)-smooth part \(m\le Z\) instead of the variable inequality in (1), up to \(o(X)\) exceptions. Here are the two comparisons.

* Discard \(n<X/\log X\), a set of size \(o(X)\). For the rest, any disagreement between the two smooth parts requires a prime divisor in an interval contained in \([X^\delta/(\log X)^C,\,X^\delta]\) for a fixed \(C\) (enlarging \(C\) absorbs floors). The number of integers up to \(X\) divisible by such a prime is at most \(X\) times their reciprocal sum, which is \(o(X)\) by the prime number theorem and partial summation. This also preserves the complementary residual on the retained inputs.
* With the smooth part now frozen, a difference between the failing tests is possible only when \(X^\mu/(\log X)^{C'}\le m\le X^\mu\), for a fixed \(C'\). Each \(n\) is uniquely \(m r\) with \(m\) \(Y\)-smooth and \(r\) \(Y\)-rough. If \(\Phi(z,Y)\) counts \(Y\)-rough integers up to \(z\), including 1, the standard estimate \(\Phi(z,Y)\ll 1+z/\log Y\) holds uniformly. Ignoring smoothness in this short logarithmic range only increases the count, which is \(O(X\log\log X/\log X+X^\mu)=o(X)\).

In the frozen count use \(Y\)-smooth \(m\le Z\). For each \(m\) the rough interval has upper endpoint \(X/m\). Subtract its rough primes, the unit, and the rough prime powers of exponent \(\ge2\) from \(\Phi(X/m,Y)\). Subtracting the unit and those higher powers costs at most
\[
 O\!\left(Z+\sqrt{XZ}\log X\right)=o(X)
\]
in total. This uses \(\sum_{m\le Z}m^{-1/2}\ll\sqrt Z\); the bound deliberately includes composite bases. Counting the removed primes by \(\pi(X/m)\) instead of \(\pi(X/m)-\pi(Y)\) costs \(O(YZ)=o(X)\), since \(\mu+\delta=1-3\gamma<1\). For the rough count use [Weingartner, Lemma 2(ii)–(iv)](https://publi.math.unideb.hu/paper/1996/download/) with \(u_m=\log(X/m)/\log Y\), whose error after summing is \(O(YZ/\log Y + X\sum_{m\le Z}1/(m(\log Y)^2))=o(X)\). The prime number theorem is uniform over all \(X/m\ge X^{1-\mu}\) here, and its errors sum to \(o(X)\) as well. It follows that the rejected count divided by \(X\) is
\[
 \frac1{\log Y}\sum_{\substack{m\le Z\\m\;Y\text{-smooth}}}
  \frac1m\left(\omega(u_m)-\frac{1}{u_m}\right)+o(1).
 \tag{4}
\]

For any fixed \(V\ge0\), the cumulative mass of the measure placing weight \(1/(m\log Y)\) at \(\log m/\log Y\) for each \(Y\)-smooth \(m\), on \([0,V]\), is
\[
 \frac{\Psi(Y^V,Y)}{Y^V\log Y}
     +\int_0^V \frac{\Psi(Y^v,Y)}{Y^v}\,dv,
\]
where \(\Psi\) counts smooth numbers. This is partial summation, including \(m=1\). By the fixed-ratio Dickman asymptotic (see [Hafner–McCurley, equation (1.2)](https://www.mccurley.org/papers/running.pdf), taking \(k=1\)), the integrand tends pointwise to \(\rho(v)\) and is bounded by 1. Dominated convergence gives convergence of the cumulative masses uniformly on bounded intervals; the endpoint term is \(O(1/\log Y)\). The advancing endpoint in (4) tends to \(\mu/\delta\), hence does not cause a boundary atom. Also \(u_m\) differs uniformly by \(o(1)\) from \(1/\delta-\log m/\log Y\), on a compact interval with limiting lower endpoint \(5/2>2\). Applying the measure limit to the continuous function in (4) yields (2).

For the same-cutoff baseline, [Hafner–McCurley, equation (1.2) with \(k=2\)](https://www.mccurley.org/papers/running.pdf) gives accepted density \(\rho_2(1/\delta)\), the limit for second largest prime (counting multiplicity) at most \(Y\). The only difference after freezing comes from rough prime powers of exponent at least two in the residual; the original integers are then divisible by \(p^2\) with \(p>Y\), a set of size \(O(X/Y)\). To see a strict gain for the new test without numerical approximations, restrict the newly accepted smooth parts to \(X^{c_1}<m<X^{c_2}\) for any fixed \(\mu<c_1<c_2<1-2\delta\). The interval exists since \(1-2\delta-\mu=\gamma>0\). For this range \(X/m>Y^2\) by a fixed exponent margin; the same calculation counts a positive limiting mass, an integral of \(\rho(v)(\omega(1/\delta-v)-1/(1/\delta-v))\) over \((c_1/\delta,c_2/\delta)\). Dickman's function is positive at every finite argument, and \(\omega(u)>1/u\) for \(u>2\) by its defining differential equation. The estimates used there still have summable errors since \(c_2+\delta<1\). The mass consists of inputs whose residual is not a prime power, so it is genuinely outside the baseline.

## 4. The \(1/7\) value and finite checks

At \(\gamma=1/7\), \(\mu/\delta=1\) and the rejection integral is \(\int_{5/2}^{7/2}(\omega(u)-1/u)\,du\). For \(u\in[2,3]\), \(u\omega(u)-1=\log(u-1)\). For \(u\in[3,7/2]\) add \(\int_2^{u-1}\log(t-1)/t\,dt\) to that expression. Write \(f(t)=\log(t-1)/t\) and
\[
 A=\int_2^{5/2} f(t)\log\!\bigl((7/2)/(t+1)\bigr)\,dt .
\]
Reversing integration order gives \(F(1/7)=\int_{5/2}^{7/2} f(t)\,dt+A\). The baseline rejection is \(1-\rho_2(7/2)=\int_2^{7/2} f(t)\,dt-2A\), by the recursion \(\rho_2'(u)=-(\rho_2(u-1)-\rho(u-1))/u\) from Hafner–McCurley and the defining equation for \(\rho\). For example, above \(u=3\) in that integral, \(\rho_2(u-1)-\rho(u-1)=\log(u-1)-2\int_2^{u-1}f(t)\,dt\).

The success fractions are enclosed by \((0.77267026,0.77267030)\) and \((0.73348114,0.73348119)\), respectively. For reproducible enclosure, composite midpoint integration with 4096 intervals uses the conservative second derivative bounds 2 for \(f\) on \([2,7/2]\) and 3 for the integrand of \(A\) on \([2,5/2]\); the midpoint error is at most that bound times the interval length cubed divided by \(24\cdot4096^2\). At rational nodes evaluate each positive logarithm using its first 24 terms \(2\sum_{j=0}^{23} z^{2j+1}/(2j+1)\) with \(z=(y-1)/(y+1)\); its remainder is between 0 and \(2z^{49}/(49(1-z^2))\), with \(z\le3/7\). This uses only elementary bounds on a compact, fixed domain.

Exact finite checks covered the logical certificate on integers 2 through 32,768 for the five budgets \(1/17,1/10,1/7,3/20,1/6\) (163,835 input-budget pairs). Independently summing frozen rough-tail counts over smooth parts passed at seven fixed endpoints from 256 to 32,768 for all five budgets (35 checks). These checks concern the stated identities and promise, not an implementation or evidence for the analytic limit.

## 5. Relation to earlier work

The bounded prime search, the general cofactor routine, the practical-number criterion, and both classical limiting functions are prior results. In particular, Hafner–McCurley analyze a size cutoff using the second-largest prime and other algorithms; their stated \(\rho_2\) count is the baseline here, not the mass-conditioned integral. Weingartner counts large practical components, not the full set defined by (1). The result here is the explicit smooth-mass/cofactor budget with its exact accepted-density curve, strict same-cutoff comparison, and the coverage threshold for a natural input class. The \(1/5\) exponent is that of the **chosen** published cofactor subroutine, not a claim about the strongest general deterministic bound. In particular, the result neither relies on nor improves the separate [Rudich–Rousseau \(n^{o(1)}\) result](https://hub.valency.io/works/W_ffm8fkzj). No novelty of the component algorithms or unrestricted factorization is asserted.
