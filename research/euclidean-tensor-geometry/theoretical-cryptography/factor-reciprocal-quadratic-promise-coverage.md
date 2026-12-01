# How sparse are reciprocal monic quadratic promises?

**Author-checked pure arithmetic note, 2026-12-01.** This is a coverage theorem for a specified reciprocal divisibility promise. It is not an integer-factorization lower bound, a positive prime-values theorem, or a claim about all semiprimes.

## 1. Statement and scope

Fix \(A,B,C\in\mathbb Z\), put \(H=\max(1,|A|,|B|,|C|)\), \(U=10H+10\), \(T=H+2\), and \(K=T^2+HT+H+T+3H+5\). Let \(P(X)\) count **ordered** pairs of positive integers \(x,y>U\) with \(\gcd(x,y)=1\), \(xy\le X\), and
\[
y\mid F(x),\qquad x\mid G(y),\qquad F(z)=z^2+Az+C,\quad G(z)=z^2+Bz+C.
\tag{1}
\]
The lower cutoff discards cases where a factor is small in terms of the stated coefficient magnitudes. It is not needed for the original product-identification theorem.

For every fixed integer \(J\ge1\),
\[
P(X)=a_2X^{1/2}+a_4 X^{1/4}
+\sum_{j=1}^{J} b_j X^{1/(2j+1)}
+O_{A,B,C,J}\!\left(X^{1/(2J+3)}\right).
\tag{2}
\]
All displayed coefficients are nonnegative and explicit below. In particular the first split is into \(\sqrt X,\ X^{1/3},\ X^{1/4}\), with a remainder \(O_{A,B,C}(X^{1/5})\). At most one of \(a_2,a_4\) is positive. If \(b_1=0\) then the whole high-quotient part is empty; in this case the error after the two \(a\)-terms is \(O_{A,B,C}(\log(2X))\).

For **different products**, the positive leading power of \(X\), if any, is the same as in (2) up to constant factors. Equation (2) and its constants count pairs, not products and not prime pairs. There is a sharper separate restriction for two prime factors: the high-quotient portion has only the first layer, and even that is absent unless one quadratic splits over \(\mathbb Q\) and the other is irreducible. In the surviving orientations, the two factors range over an explicit linear and irreducible quadratic pair; no simultaneous-primality assertion is made.

## 2. The bounded-quotient part

For a coprime pair in (1),
\[
 k=\frac{x^2+y^2+Ax+By+C}{xy}\in\mathbb Z.
\]
Conversely the conic equation \(x^2+y^2+Ax+By+C=kxy\) implies both divisibilities. On any such conic \(\gcd(x,y)\mid C\). The Vieta operations are \(R_x(x,y)=(ky-A-x,y)\) and \(R_y(x,y)=(x,kx-B-y)\), equivalent respectively to replacing \(x\) by \(G(y)/x\) or \(y\) by \(F(x)/y\). They preserve the conic and are involutions. Intermediate pairs need not be coprime.

For \(x,y>U\), the error \(|A/y+B/x+C/(xy)|\) is less than \(1/4\), so \(k\ge2\). If \(k\ge3\), then \(\max(x,y)>2\min(x,y)\), because for a ratio \(r\in[1,2]\), \(r+r^{-1}\le5/2\). In this case reflecting the larger coordinate gives a positive integer smaller than the retained coordinate: for \(y>2x\), for instance, \(0<F(x)<2x^2<xy\). Descent for \(3\le k\le K\) therefore arrives at a first pair with one coordinate at most \(U\). If it is \(x\) and \(F(x)\ne 0\), then \(y\le |F(x)|\le U^2+HU+H\); if \(F(x)=0\), then \(y=kx-B\le KU+H\). The exchanged orientation satisfies the same bounds. Thus all these exit pairs are in a box of polynomial size in \(H\). A reversed path alternates, since immediately repeating an involution would undo a strict descent. For fixed \(k\) and exit pair there are at most two such paths. At every step with both coordinates above the cutoff along such a path, the reverse jump replaces the smaller of two coordinates by at least \(k\max(x,y)-\frac12\max(x,y)-H>2\max(x,y)\). This uses the ratio just proved; alternatively, the preceding forward reflection is known to have reversed their order. The number of possible visits with product at most \(X\) is \(O(\log(2X))\) per path. Counting \(k\) and exit pairs thus gives \(H^{O(1)}\log(2X)\), or \(O_{A,B,C}(\log(2X))\) for fixed coefficients.

For \(k=2\), set \(d=y-x\). The equation is
\[
 (A+B)x+d^2+Bd+C=0.
\tag{3}
\]
If \(A+B=0\), let \(\mathcal D\) be the set of distinct nonzero integer roots of \(d^2+Bd+C=0\). The zero root has no eligible coprime pair, and for a nonzero \(d\) the restriction is exactly \(\gcd(x,d)=1\). Since \(x(x+d)\le X\) has an upper endpoint \(\sqrt X+O_{A,B,C}(1)\), this gives
\[
 a_2=\sum_{d\in\mathcal D}\frac{\varphi(|d|)}{|d|}.
\]
In this case \(a_4=0\). If \(A+B>0\), the quadratic in \(d\) on the right of (3) can have the sign required for \(x>0\) only for bounded \(d\); both coefficients are zero.

If \(A+B<0\), put \(h=-(A+B)>0\). Then \(x=(d^2+Bd+C)/h\) and \(y=x+d=(d^2-Ad+C)/h\). For \(C\ne0\), let \(M=|C|\) and \(\mathcal E\) be the residues \(d\bmod hM\) for which \(h\mid d^2+Bd+C\) and \(\gcd(x,y,M)=1\), interpreting \(x,y\) modulo \(M\) via the displayed formulas. These are well-defined residue conditions: changing \(d\) by \(hM\) changes each numerator by a multiple of \(hM\). The gcd condition is equivalent to coprimality on the conic. Both coordinates are eventually positive and greater than \(U\) as \(|d|\to\infty\). On each sign the bound is \(|d|\le\sqrt h\,X^{1/4}+O_{A,B,C}(1)\) in the sense of an inclusion sandwich between two such endpoints. This follows from \(xy=d^4/h^2+O_{A,B,C}(|d|^3)\). The coefficient is
\[
 a_4=\frac{2\sqrt h\,|\mathcal E|}{hM},\qquad a_2=0.
\]
If instead \(C=0\), take \(g=\gcd(d,h)\) for \(d\ne0\). Integrality forces \(h/g\mid d+B\), so \(x=(d/g)(d+B)/(h/g)\) and \(y=x+d\) share the integer divisor \(d/g\). Coprimality requires \(|d|\le h\). The value \(d=0\) gives \(x=0\), so here both coefficients vanish. All counts in the \(k=2\) part have error \(O_{A,B,C}(1)\).

## 3. Root rays and their contribution at every fixed depth

All positive pairs with \(k>K\) are on one of the root rays classified in the [companion product-identification theorem](https://github.com/mxym/math/blob/84eefd64735c46cf680150f2eaa9e1c4584c4e63/research/euclidean-tensor-geometry/theoretical-cryptography/factor-reciprocal-monic-quadratic-promises.md). For completeness, if both coordinates exceed \(T\), then \(k>K\) excludes a gap smaller than \(T\): otherwise their ratio is less than \(2\) and \(k<3+3H\). Reflecting the larger then gives a strictly smaller positive coordinate, by \(0<F(x)<y^2\) if \(y-x\ge T\), or its exchanged version. The descent ends with one coordinate at most \(T\). If it is \(x\) and \(F(x)\ne0\), then \(y\le T^2+HT+H\) and \(k\le x+y+3H\le K\), a contradiction. Thus \(F(x)=0\), and the other coordinate is \(kx-B\). Every positive integral root is at most \(T\). The exchange uses a root of \(G\).

Choose an **oriented** positive root \(r\) of \(F\); the other root is \(r'=-A-r\), possibly zero or negative, and \(rr'=C\). Start at \((r,kr-B)\) and set
\[
 u_0=r,\quad u_1=kr-B,\qquad
 u_{i+1}=ku_i-u_{i-1}-\gamma_i,\qquad
 \gamma_i=\begin{cases} A&i\ {\rm odd},\\ B&i\ {\rm even}.\end{cases}
\tag{4}
\]
The reverse descent cannot begin by replacing \(kr-B\) with zero, and subsequently must alternate. Accordingly the level \(j\) pair is \((u_j,u_{j+1})\) with its alternating orientation (\((u_{j+1},u_j)\) for odd \(j\) in the displayed \(F\) orientation). An oriented root of \(G\) exchanges \(A,B\) and \(x,y\). The sequence is strictly positive and growing: \(u_1>\max(r,U)\), and \(u_{i+1}\ge(k-1)u_i-H\ge (k/2)u_i>2u_i\) for \(i\ge1\). Since \(u_1\ge k/2\), all levels \(j\ge1\) have both coordinates \(>U\) and product at least \((k/2)^{2j+1}\); level zero is excluded. No ordered pair is counted twice: the conic quotient is unique, the descent always chooses the uniquely larger coordinate when both exceed \(U\), and on each growing ray it reverses the previous step until it arrives at the oriented seed. Distinct roots mean distinct values, even for a double root.

Suppose \(C\ne0\). For a fixed oriented root \(r\) and \(j\ge1\), let \(\delta_{r,j}\) be the fraction of residues \(k\bmod M=|C|\) with \(\gcd(u_j(k),u_{j+1}(k),M)=1\). This is exactly the periodic coprimality condition. The fixed-depth product is a polynomial in \(k\) with degree \(2j+1\) and leading coefficient \(r^2\); each \(u_i(k)\) has degree \(i\) and leading coefficient \(r\), by (4). Its increasing eventual branch has upper endpoint \((X/r^2)^{1/(2j+1)}+O_{A,B,C,j}(1)\), again by taking the positive root of a polynomial with its leading term and next-order error. Therefore the level \(j\) count is \(b_jX^{1/(2j+1)}+O_{A,B,C,j}(1)\), where
\[
 b_j=\sum_{\text{oriented }r}\delta_{r,j}\, r^{-2/(2j+1)}.
\tag{5}
\]
For the remainder after fixed \(J\), level \(J+1\) contributes \(O(X^{1/(2J+3)})\) by the product lower bound, and all greater levels contribute \(O(X^{1/(2J+5)}\log(2X))\), because possible \(j\) are \(O(\log(2X))\). With \(J\) fixed the latter, as well as the bounded-quotient logarithm, is \(O_J(X^{1/(2J+3)})\).

At depth one, \(u_1=kr-B,\ u_2=ku_1+r'\). If \(\gcd(r,r',B)>1\), its prime divisor divides \(r,B,A=-r-r'\), so every term of the ray is divisible by that prime. Otherwise, for a prime \(\ell\mid r'\) with \(\ell\mid r\), no value of \(k\) makes \(kr-B\) vanish modulo \(\ell\). Each remaining \(\ell\mid r'\) excludes exactly one residue. Thus
\[
 \delta_{r,1}=
 \begin{cases}
 0,&\gcd(r,r',B)>1,\\[2pt]
 \displaystyle\prod_{\ell\mid r',\ \ell\ {\rm prime},\ \ell\nmid r}(1-\ell^{-1}),&\gcd(r,r',B)=1 .
 \end{cases}
\tag{6}
\]
The \(G\) orientation uses \(A\) in place of \(B\). Since \(rr'=C\ne0\), all primes in (6) divide \(M\). The first case gives no primitive pair anywhere on that ray; hence \(b_1=0\) implies the complete absence of a high part.

## 4. A hidden factorization of the odd terms

Define \(P_0=0,\ P_1=1,\ P_{i+1}=kP_i-P_{i-1}\), and \(V_i=rP_{i+1}-BP_i\). The following exact identities are useful both for \(C=0\) and for **prime** pairs with any \(C\):
\[
 \begin{split}
 u_{2m}&=P_{m+1}V_m+r'P_m^2,\\
 u_{2m+1}&=P_{m+1}\bigl(V_{m+1}+r'P_m\bigr).
 \end{split}
\tag{7}
\]
Here \(P_i^2-P_{i-1}P_{i+1}=1\) for \(i\ge1\) by the homogeneous recurrence. For \(r'=0\), substituting the proposed formulas in the two alternating steps of (4) reduces them to
\[
 P_{m+2}V_{m+1}-P_{m+1}V_{m+2}=r,\qquad
 P_{m+3}V_{m+1}-P_{m+2}V_{m+2}=B.
\]
Both follow from the displayed homogeneous recurrence and Cassini identity. The coefficient of \(r'\) in (4) has initial pair \(0,0\) and its steps have additive terms \(+1,0,+1,0,\ldots\). The proposed pair \((P_m^2,P_mP_{m+1})\) advances correctly because \(kP_mP_{m+1}-P_m^2+1=P_{m+1}^2\) (also at \(m=0\) directly) and \(kP_{m+1}^2-P_mP_{m+1}=P_{m+1}P_{m+2}\). This proves (7).

For \(C=0\), \(r'=0\). Consecutive terms at levels \(2m\) and \(2m+1\) respectively share \(P_{m+1}\) and \(V_{m+1}\), by (7). The former exceeds \(1\) for \(m\ge1\); the latter exceeds \(1\) for \(m\ge0\), since it is a growing homogeneous sequence with \(V_0=r\), \(V_1=kr-B>r\). Hence in the zero-constant case the entire high part is empty.

For any \(C\), every \(u_{2m+1}\) with \(m\ge1\) is composite when \(k>K\): \(P_{m+1}>1\), and \(V_{m+1}+r'P_m\ge ((k-1)r-|B|-|r'|)P_{m+1}>1\), using the monotonicity of the \(P_i\) and \(|r'|\le H\). Thus every \(j\ge2\) includes a composite factor, leaving only the first layer \((kr-B,\ k(kr-B)+r')\), with the appropriate orientation. If the opposite quadratic \(G\) is reducible, it has integer roots \(s,t\) and
\[
 r u_2=(rk+s)(rk+t).
\]
Each parenthesis exceeds \(r\), since \(|s|,|t|\le H+2\). Both parentheses are strictly smaller than \(u_2\) by the same identity. If \(u_2\) were prime it would divide one of the parentheses, a contradiction. The exchanged orientation is identical. If the opposite quadratic is irreducible, the second polynomial in \(k\) is irreducible over \(\mathbb Q\) since its discriminant is exactly \(B^2-4C\) (or \(A^2-4C\) in the exchanged orientation).

For example, with \((A,B,C)=(-5,1,6)\), the seed \(r=2\) has factors \(2k-1\) and \(2k^2-k+3\). The pair has no local prime obstruction: modulo \(2,3\) use \(k\equiv4\bmod6\); for each \(\ell\ge5\), the product is a nonzero polynomial of degree at most three modulo \(\ell\), and cannot vanish everywhere. The other positive root \(r=3\) is obstructed by \(2\) on the quadratic for every \(k\). Local admissibility does not give infinitely many simultaneously prime values.

For \(C=0\), the bounded \(3\le k\le K\) part is finite as well. Put \(Q=x^2+y^2-kxy\), \(l=Ax+By\), and \(R=A^2+kAB+B^2\). The conic gives \(Q=-l\). The discriminant \(k^2-4\) is not a square, so \(Q\) has no nonzero rational zero, \(l\ne0\), and \(R\ne0\) unless \(A=B=0\) (when no such pair exists). Modulo \(l\), substitution gives \(B^2Q\equiv R x^2,\ A^2Q\equiv R y^2\). For coprime \(x,y\) this implies \(l\mid R\). For each signed divisor \(l\) of \(R\), the line \(Ax+By=l\) meets \(Q=-l\) at most twice: for \(B\ne0\), elimination gives the nonzero quadratic \(R x^2-(2A+kB)l x+l^2+B^2l=0\); for \(B=0\), \(x\) is fixed and the equation is monic quadratic in \(y\). Thus in the zero-constant case the only unbounded branch can be the affine \(k=2\) family, and \(P(X)=a_2\sqrt X+O_{A,B}(1)\).

## 5. Product sparsity, uniform scope, and examples

Whenever a coefficient in (2) is positive, its leading power of \(X\) is also the leading-order exponent for the number of different eligible products. The upper bound follows from the pair count. For the lower bound retain a single family with that coefficient positive and one eligible residue class. At depth one the product is eventually strictly increasing in \(k\). In the affine \(k=2\) case retain a single nonzero \(d\) and vary \(x\); in the quadratic-parameter case retain one sign of \(d\) and one residue and use the eventual strict monotonicity of the quartic. No equality of constants between different products and ordered pairs is asserted.

For illustration, \((A,B,C)=(0,0,-1)\) has an \(X^{1/2}\) leading term by \(d=1\); \((-5,1,6)\) has an \(X^{1/3}\) leading term by the root \(2\) and no affine contribution; \((-1,-1,2)\) has an \(X^{1/4}\) leading term by odd \(d\), giving integral coordinates of odd difference with gcd dividing \(2\), and has no high part because both quadratics are irreducible. For \((0,0,1)\), the \(k=3\) ray through \((1,1)\) is coprime since the gcd divides \(1\), grows geometrically, and has \(\Theta(\log X)\) visits with product at most \(X\); neither polynomial term occurs. These are examples for integer factors.

For coefficients of magnitude at most \(H\) the same proof gives \(P(X)\ll H^{O(1)}\sqrt X\log(2X)\), with an absolute implied constant and exponent. For \(k=2\), (3) gives \(O(\sqrt X+H+\sqrt H\,X^{1/4})\) even before imposing coprimality: when \(k=2\) and \(xy\le X\), \(\min(x,y)\le\sqrt X\) and \(d^2\le 2H\min(x,y)+H|d|+H\) after writing (3) in the orientation with \(x=\min(x,y)\). The two signs can be counted separately; the affine case counts at most two shifts. The \(3\le k\le K\) box argument is polynomial in \(H\), and the high bound has at most four oriented seeds and \(O(X^{1/3}\log(2X))\) possibilities. Therefore a fixed rule offering only \((\log N)^{O(1)}\) candidate triples of magnitudes \((\log N)^{O(1)}\) by bit length has at most
\[
 \sqrt X(\log(2X))^{O(1)}
\]
different products \(N\le X\) across the whole dictionary with a witness having both coordinates \(>10H+10\) for its own triple. Summing over bit lengths only changes the logarithmic factor. This is not a bound on the complexity of any method outside the promise. On a common dyadic window \(x,y\in[Y,2Y]\) above the cutoff, only \(k=2\) is possible. Equation (3) then gives \(|x-y|=O(\sqrt{HY}+H)\); the promise does not automatically give generic coverage of balanced products.

## 6. Attribution and scope of the computation

[Alekseyev and Khomovsky, *Congruence Jumping in Polynomial Divisibility Systems*, arXiv:2610.00808v1](https://arxiv.org/pdf/2610.00808v1), Proposition 4.7(i)–(iii), give the symmetric monic divisibility/conic bridge and recurrence. Their §7.1 explicitly gives the Fibonacci chain and its relation to the special semiprime sequence OEIS A140362; §7.3 gives a concrete parabolic chain. These individual examples are not new. The Vieta involutions and the homogeneous Chebyshev/Cassini identity are classical, not new claims here. See also their [subsequent treatment of reciprocal dynamics, arXiv:2610.20176](https://arxiv.org/abs/2610.20176). The claims of this note are the product-cut count with a varying high quotient, the explicit coprime weights and the exclusion of all later prime-pair layers via (7). No priority claim is made for the underlying recurrence or modular periodicity.

Independent finite algebra checks performed during development compared (6) with their full periods at 997,500 residue atoms over 13,300 signed root triples, and checked 77,700 adjacent pairs on constant-zero rays. Separate exact arithmetic tests checked 576,156 instances of (7), including 181,944 proper odd-term divisors in the high range, 1,692 first-layer split-opposite exclusions, and 128,454 integral parabolic parameters. A direct bounded enumeration of 11,264 primitive zero-constant solutions with \(k\ge3\) also verified the signed-divisor identity. Such checks are supplementary only; the proof supplies the exact conditions and applies beyond these samples. No software or prime-factor search data forms part of the result.
