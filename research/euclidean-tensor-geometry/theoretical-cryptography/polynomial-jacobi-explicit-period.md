# An explicit period for ordinary Jacobi symbols of polynomial values

Research note with proof. The result concerns the ordinary Jacobi symbol, including its zero value; it does not concern a symbol with selected denominator primes omitted.

## Statement

For a nonzero integer $D$, let $\operatorname{rad}_{\mathrm{odd}}(D)=\prod_{p\mid D,\ p\text{ odd}}p$. Let $F,G\in\mathbb Z[T]$ be nonzero and relatively prime in $\mathbb Q[T]$, and let $R=\operatorname{Res}(F,G)$. Suppose $G(n)>0$ for all sufficiently large positive integers $n$. Then, on the inputs with $G(n)$ odd, the function
$$
n\longmapsto \left(\frac{F(n)}{G(n)}\right)
$$
eventually has period $8\operatorname{rad}_{\mathrm{odd}}(R)$. If $R$ is odd, $4\operatorname{rad}_{\mathrm{odd}}(R)$ suffices. More precisely, congruent sufficiently large inputs have the same denominator parity and, if odd, the same symbol. One may assign a separate fixed value on even-denominator inputs. The constant-denominator case follows from the definition, including the convention $\big(\frac{a}{1}\big)=1$. If $F,G$ instead have a common nonconstant factor over $\mathbb Q$, the ordinary symbol is zero on all sufficiently large inputs with positive odd denominator.

The uniform factor $8$ cannot in general be replaced by a smaller power of two: $F=2$, $G=T$ has $R=2$, and on odd inputs the sign changes under a shift by $4$ modulo $8$. In the odd-resultant case, $F=-1$, $G=T$ shows that $4$ is necessary. An odd prime in the stated period cannot in general be dropped: $F=T$, $G=p$ gives the nonconstant Legendre symbol modulo the odd prime $p$. The bound is not a formula for the least period of an individual pair.

## Proof

**Reduction and zeros.** For nonconstant $F,G$, a resultant Bézout identity shows that every common prime divisor of $F(n)$ and $G(n)$ divides $R$. Thus, on the odd-denominator domain, zero values are determined by the residue classes modulo the odd primes dividing $R$: at least one such prime must annul both values. The same argument works if exactly one polynomial is constant, or this case can be checked directly. If there is a common nonconstant factor, its primitive integral representative divides both polynomials in $\mathbb Z[T]$ by Gauss's lemma, and its value has absolute value greater than $1$ for all sufficiently large $n$. This proves the zero assertion in that case.

Now work off the zero set. Factor $G=c\prod_i g_i^{e_i}$ with $c>0$ and with positive-leading, primitive irreducibles $g_i\in\mathbb Z[T]$. For sufficiently large $n$, each $g_i(n)$ is positive; if $G(n)$ is odd, each $g_i(n)$ and $c$ are odd. Denominator multiplicativity reduces the proof to $g_i$ and the constant $c$. Each $\operatorname{Res}(F,g_i)$ divides $R$ up to sign by resultant multiplicativity. If $F$ is nonconstant, every prime dividing $c$ also divides $R$ since $\operatorname{Res}(F,c)=c^{\deg F}$. If $F$ is constant, the symbol with denominator $c$ is constant and causes no period requirement.

**Valuation identity for a primitive irreducible.** Write $g(T)=a\prod_j(T-\theta_j)$, choose one root $\theta$, and put $K=\mathbb Q(\theta)$. For a rational prime $p$, use $v_p(p)=1$ on $\overline{\mathbb Q}_p$. Write $v$ for a finite place of $K$ over $p$ and $v_v$ for its normalized integral valuation, with residue field $k_v$ of degree $f_v$ over $\mathbb F_p$. Primitivity and multiplicativity of the $p$-adic polynomial Gauss norm give
$$
v_p(a)+\sum_j\min\{0,v_p(\theta_j)\}=0.
$$
Indeed the norm of each linear factor is $\max\{1,|\theta_j|_p\}$, whereas the norm of $g$ is $1$. For $\theta\notin\mathcal O_v$, the valuation of $n-\theta$ is the valuation of $\theta$ for every integer $n$. In the conjugate sum the contribution of a place is $f_v v_v(n-\theta)$, since the place has $e_v f_v$ embeddings and $v_v(p)=e_v$. Consequently, for $g(n)\ne0$,
$$
v_p(g(n))=\sum_{\substack{v\mid p\\\theta\in\mathcal O_v}} f_v\,v_v(n-\theta).
\tag{1}
$$
This identity applies also at primes dividing the leading coefficient: the nonintegral conjugates exactly cancel that coefficient's valuation.

**Odd places.** Put $u=F(\theta)\ne0$ and $z_n=n-\theta$, and write $(u,z_n)_v$ for the ordinary quadratic Hilbert symbol on $K_v$. Assume $\gcd(F(n),g(n))=1$. At an odd place, write $\chi_{k_v}$ for the quadratic character of its residue field.

* If $\theta\in\mathcal O_v$ and $u$ is a unit, the tame formula reads $(u,z_n)_v=\chi_{k_v}(\bar u)^{v_v(z_n)}$. A positive $v_v(z_n)$ forces $\bar\theta=\bar n$, so $\bar u$ is the reduction of $F(n)$. The character on $\mathbb F_p^\times$ is the ordinary Legendre character raised to $f_v$.
* If $\theta\in\mathcal O_v$ and $u$ is not a unit, the common residue root $\bar\theta$ of $F$ and $g$ implies $p\mid\operatorname{Res}(F,g)$. On the present inputs $z_n$ must be a unit: otherwise $p$ would divide both $F(n)$ and $g(n)$. The tame formula now reads $(u,z_n)_v=\chi_{k_v}(\bar z_n)^{v_v(u)}$, which depends only on $n\bmod p$.
* If $\theta\notin\mathcal O_v$, then $z_n/(-\theta)=1-n/\theta$ is a principal unit. In odd residue characteristic every principal unit is a square by Hensel's lemma. This contribution is independent of $n$.

By (1), at any odd $p$ the product of the first type of factors is exactly the $p$-factor of the ordinary Jacobi symbol. When $p\nmid g(n)$ this means $1$, without assigning any value to a zero Legendre symbol raised to exponent zero. The second type contributes only residue-class factors at the indicated finitely many odd primes. The third type contributes a fixed factor, and can occur only above finitely many $p$.

**Dyadic and infinite places.** When $g(n)$ is odd, (1) shows that $z_n$ is a unit at every dyadic place where $\theta$ is integral. At all other dyadic places it has negative valuation. If $n'\equiv n\pmod 8$, the ratio
$$
\frac{z_{n'}}{z_n}=1+\frac{n'-n}{z_n}
$$
is a square in every dyadic $K_v$: the correction has valuation at least $3v_v(2)>2v_v(2)$, so Hensel's lemma applies. Thus the dyadic Hilbert factors agree.

If $\operatorname{Res}(F,g)$ is odd, then $u$ is a unit wherever $\theta$ is dyadically integral, by the same residue-root argument. Congruence modulo $4$ suffices at places with nonintegral $\theta$, where the correction still has valuation strictly greater than $2v_v(2)$. At an integral place the ratio is $1+4b$ with $b\in\mathcal O_v$. The polynomial $X^2+X-b$ has separable reduction. Either a root lifts, making $1+4b$ a square, or a root generates the unramified quadratic extension, which is then $K_v(\sqrt{1+4b})$. Units are norms from an unramified extension of local fields, so in both cases $(u,1+4b)_v=1$. This gives the improved dyadic bound. At an infinite place the Hilbert factor is $1$ for $n$ above the largest real conjugate of $\theta$: at a real place $z_n>0$, and at a complex place the symbol is trivial.

**Assembly.** Apply Hilbert reciprocity in $K$ in the form $\prod_v(u,z_n)_v=1$. The product of the odd-place terms of the first type is precisely $\big(\frac{F(n)}{g(n)}\big)$; every other term is either constant or depends on one of the residues specified above. This proves the period bound for $g$, and multiplying across the irreducibles and restoring zeros proves the theorem.

## Relation to earlier work

The proof uses the classical Hilbert-symbol product formula and its tame local expression; see H. W. Lenstra Jr., [*Computing Jacobi Symbols in Algebraic Number Fields*](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1995g/art.pdf), §1, for the reciprocity framework and a separate computation theorem, and J. S. Milne, [*Class Field Theory*](https://www.jmilne.org/math/CourseNotes/CFTc.pdf), for local reciprocity and the norm interpretation. Compare Julie Desjardins, [*On the Variation of the Root Number in Families of Elliptic Curves*](https://arxiv.org/pdf/1610.07440#page=27), Appendix A and Proposition A.4, on modified symbols that omit a fixed set of primes for pairs of homogeneous polynomials. The statement above is instead a uniform modulus for ordinary Jacobi symbols of univariate values; retaining the denominator prime factors is what allows the valuations in (1) to cancel.
