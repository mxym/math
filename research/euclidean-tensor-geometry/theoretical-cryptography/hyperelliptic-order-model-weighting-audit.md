# Leading coefficients and marked Weierstrass points in the hyperelliptic order bound

Sources: Lenstra, Pila and Pomerance, [*A hyperelliptic smoothness test, II*](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/2002b/art.pdf), Theorems 1.1–1.2 and Proposition 2.1; Castryck, Folsom, Hubrechts and Sutherland, [*The probability that the number of points on the Jacobian of a genus 2 curve is prime*](https://arxiv.org/pdf/1101.4792), §§2, 7 and Table 2. The first paper supplies a mathematically rigorous local input to the analysis of small prime factors: a lower bound on the number of polynomial models realizing a given Jacobian order over each prescribed field, with an explicit allowance for exceptional orders. It is not a bit-time factorization theorem for an arbitrary composite input on its own. This note audits the probability model in that local input and gives exact changes of measure for supplied finite-field curve families. It contains no arithmetic on composite targets, order-search procedure, or modified factorization method.

## 1. Scope of the order bound

Over a prime field of cardinality $p>8100$, Theorem 1.1 counts nonsingular degree-five models with **any nonzero leading coefficient**. It gives at least
\[
        c_5(p)=\frac{p^{9/2}}{24000(\log p)^2(\log\log p)^2}
\]
models per order in the stipulated central interval, except for at most $p$ orders. For any subset $S$ of that interval, the resulting uniform-model probability is bounded below by
\[
           \frac{c_5(p)(|S|-p)_+}{(p-1)(p^5-p^4)}.
\tag{1}
\]
In particular the theorem alone does not guarantee mass on an arbitrarily specified singleton, or on a specified set of only $p$ values. The same applies with ordinary Jacobians as a further condition on the event, as the authors note. The squarefree monic degree-five law has **exactly the same** probability for every isomorphism-invariant event: for leading coefficient $a\ne0$, the map $f(X)\mapsto a^4 f(X/a)$ is an isomorphism-preserving bijection from that leading-coefficient slice to the monic slice. This normalization already appears in Castryck et al., §2. A count of models rather than a probability would have to be divided by $p-1$.

Theorem 1.2 is about degree-six models, all nonzero leading coefficients, over *odd prime powers* $q$ in its stated range; its smaller interval and exception allowance $28\sqrt q$ are not assertions about quintics. In this case the analog of (1) uses $q^{11/2}/[48000(\log q)^2(\log\log q)^2]$ in the numerator and $(q-1)(q^6-q^5)$ in the denominator. What follows gives an explicit relative transfer to monic **sextics**, not a general transfer between degrees. Both probability bounds assume the order set is fixed or mathematically supplied, not recovered from an unknown input.

## 2. An exact relative bound for fixing a sextic's leading coefficient

Let $k=\mathbb F_q$ be odd. For a genus-two curve $C/k$, let $r$ count its rational Weierstrass points, and let $s,u$ count the split and nonsplit *unramified* fibers over the rational points of the hyperelliptic quotient. Each split fiber contributes two rational points, each ramified rational fiber contributes one, and each nonsplit fiber contributes zero. Hence
\[
                      r+s+u=q+1,\qquad r+2s=\#C(k).
\]
Write $A=|\operatorname{Aut}_k(C)|$ and $K=(q-1)(q^2-q)$. The curve has respectively
\[
            \frac{Kr}{A},\quad \frac{Ks}{A},\quad\frac{Ku}{A}
\tag{2}
\]
quintic, square-leading sextic, and nonsquare-leading sextic polynomial representatives.

The first count and the sum of the last two are Proposition 2.1. To split the last two, use its $k^\times\times {\rm GL}_2(k)$ action on a fixed binary sextic $F(X,Z)$ representing $C$ (the binary form is also used when the affine equation is quintic). Under a matrix whose first column is $(a,c)$ and a scalar $e\in k^\times$, the new coefficient of $X^6$ is $e^{-2}F(a,c)$. Its zero or square class depends only on the projective point $[a:c]$, since the degree is even. These cases specify ramified, split or nonsplit infinity. For every projective point there are $q-1$ choices of nonzero first column, then $q^2-q$ choices of independent second column, and $q-1$ scalar choices. Divide by the common stabilizer size $(q-1)A$ from the original proof. This proves (2) even if one of the three counts vanishes.

Let $\mu_6$ be the law of isomorphism classes under uniform squarefree sextics with all nonzero leading coefficients, and $\mu_6^m$ the monic analog. Scaling $Y$ gives an isomorphism-preserving uniform bijection for each square-leading slice to the monic one. There are precisely half as many square-leading polynomials as sextics overall because all leading-coefficient slices have the same cardinality. Thus, whenever $\mu_6(C)>0$,
\[
 \frac{\mu_6^m(C)}{\mu_6(C)}
     =\frac{2s}{q+1-r}
     =1+\frac{\#C(k)-(q+1)}{q+1-r}.
\tag{3}
\]
For $q>5$, Hasse–Weil now gives an eventwise **relative**, not just additive, bound
\[
 |\mu_6^m(E)-\mu_6(E)|
       \le \frac{4\sqrt q}{q-5}\,\mu_6(E)
\tag{4}
\]
for every isomorphism-invariant event $E$, including events involving the exact order, smoothness or specified curve attributes. In the range of Theorem 1.2, the multiplicative lower factor $1-4\sqrt q/(q-5)$ is positive. No lower bound on the rarity of $E$ is needed for (4), and this says nothing about independence of its constituent conditions.

A detail of the earlier §2 comparison in Castryck et al. is worth making explicit. Their map
\[
    (f,a,b)\longmapsto b^{-2}X^6 f(X^{-1}+a),
                 \qquad b\ne0,\ f(a)=b^2
\]
is not onto all monic sextics as printed: its constant coefficient is $b^{-2}\operatorname{lc}(f)\ne0$. It is exactly $q(q-1)$-to-one onto the squarefree monic sextics with nonzero constant term, since each $(a,b)$ admits the inverse binary form substitution, which has degree six precisely when that term is nonzero. For example, $X^6+X$ over $\mathbb F_7$ is squarefree, monic, and excluded. The omitted fraction under uniform monic sextics is $A_5/(q^6-q^5)=O(q^{-1})$, where $A_j$ counts monic squarefree degree-$j$ polynomials with nonzero constant term: $A_1=q-1$ and $A_j=q^j-q^{j-1}-A_{j-1}$ for $j\ge2$, by factoring off a single root at zero. This does not negate their stated asymptotic near-agreement. The full orbit count (2) gives the exact comparison (3)–(4) without discarding the zero-constant class.

## 3. Changing degrees really changes the law

Let $\mu_5$ be the corresponding quintic law, monic or all-leading; assume $q>5$. Proposition 2.1 and the exact monic squarefree counts $q^d-q^{d-1}$ for $d\ge2$ give
\[
                  \frac{\mu_5(C)}{\mu_6(C)}=\frac{q r}{q+1-r}.
\tag{5}
\]
This is zero at $r=0$, equals one at $r=1$, and is greater than one when $r\ge2$. The amount by which $\mu_5$ falls short of $\mu_6$ therefore comes **only** from $r=0$. Writing $I_j(q)$ for the number of monic irreducible degree-$j$ polynomials, the exact total variation is
\[
 \|\mu_5-\mu_6\|_{\rm TV}
  =\mu_6(r=0)
  =\frac{I_6+I_4 I_2+\binom{I_3}{2}+\binom{I_2}{3}}{q^6-q^5}
  =\frac{53}{144}+O(q^{-1}).
\tag{6}
\]
The four terms enumerate the rootless squarefree sextic patterns $6,\ 4+2,\ 3+3,\ 2+2+2$. The limiting rootless proportion $265/720$ itself is already in Castryck et al., Theorem 11 and Table 2. The claim here is the exact finite-field total-variation identity it gives via the change of measure. By (4) the same limiting distance holds if the sextic is instead monic. Also, selecting a uniform sextic *conditioned* on $r>0$ is not the same as selecting a uniform monic quintic: (5) weights the former by an additional factor varying with $r$. For sufficiently large $q$ the only negative stratum in this conditional comparison is $r=1$ (the ratio there is $\mu_6(r>0)<1$, while at $r=2$ it tends to $2(91/144)>1$ and it increases with $r$). Thus the distance in this conditional comparison tends to $(264/720)(265/455)=583/2730$. Castryck et al., §7, already point out the distinction and compare their parity statistics.

The laws can also differ after forgetting the curve class and retaining only the Jacobian order. The order is odd exactly when there is no nonzero fixed $2$-torsion element. In genus two such an element corresponds to a two-element subset of the six Weierstrass points. Therefore the favorable branch patterns are $6,\ 3+3,\ 5+1$, as in Castryck et al., Lemmas 4–5. The difference of the odd-order probabilities (sextic minus quintic) is exactly
\[
              \frac{I_6+\binom{I_3}{2}}{q^6-q^5}
                    \longrightarrow \frac29 .
\tag{7}
\]
Indeed a degree-five equation contributes a fixed point at infinity and the odd-order case comes only from an irreducible quintic. The degree-six $5+1$ term is $qI_5/(q^6-q^5)=I_5/(q^5-q^4)$ and cancels. The limiting individual parity probabilities are already known; (7) is included to show why (6) is not solely a distinction of unobserved markings.

**Self-check.** In the declared fields of sizes $3,5,7$, 130,896 squarefree monic quintics and sextics confirmed the squarefree and root-count formulas. Direct point counts over the fields of sizes $q$ and $q^2$ verified 15,648 Jacobian order parities for $q=3,5$. Independently, 12,672 binary-form transformations with declared inputs verified the ramified/split/nonsplit orbit counts across 4,560 resulting representatives.

**Scope.** The distinctions here are among fixed finite-field models and do not convert either order-count theorem into an algorithm on composites, a heuristic independence assertion, or a bit-cost factoring bound.
