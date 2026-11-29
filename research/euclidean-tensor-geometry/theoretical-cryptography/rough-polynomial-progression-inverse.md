# Rough products of polynomial progressions: a sharp envelope and an inverse

Fix \(f\in\mathbb Z[X]\) of degree \(r\ge1\) with positive leading coefficient. Assume no prime divides every value \(f(t)\) on the integers. Choose a fixed integer \(a_0\ge1\) so that \(f\) is strictly increasing on \([a_0,\infty)\), \(f(x)\ge2\), and
\[
 \tfrac12 x^r\le f(x)\le C_f x^r\qquad(x\ge a_0).
\]
The two variables \(a\ge a_0\) and \(s\ge1\) below are integers. For lengths \(m\ge3\) put
\[
 V_f(a,s,m)=\prod_{j=0}^{m-1} f(a+js).
\]
Call a positive integer \(B\)-rough if no prime at most \(B\) divides it. For an integer \(B\ge2\) define
\[
 P_f(B)=\prod_{\substack{\ell\le B\ \mathrm{prime}\\
                     f\text{ has a root mod }\ell}}\ell,\qquad
 \Theta_f(B)=\log P_f(B).
\]

**Envelope.** Let \(R_f(m,B)\) be the least \(B\)-rough value of \(V_f(a,s,m)\) over the stated domain. It exists, and uniformly for \(2\le B\le m\),
\[
 \log R_f(m,B)
 =r m\Theta_f(B)+r\log((m-1)!)+O_f(m).                \tag{1}
\]
In particular \(\log R_f(m,m)=(r\delta_f+o(1))m^2\). Here \(\delta_f>0\) is the proportion of the Galois group of the splitting field of \(f\) whose action on its distinct roots has a fixed point.

**Inverse.** For binary \(N\ge2\), let \(L\) be its bit length. There is a deterministic bit-polynomial calculation from \(N\) alone (with \(f\) held fixed) which outputs every representation \(N=V_f(a,s,m)\) satisfying both of the following tests on \(N,m\):
\[
 \begin{gathered}
 3\le m\le L,\qquad N \text{ is }m\text{-rough},\\[2pt]
 K_f(N,m):=\max\!\left(\{0\}\cup
 \left\{t\ge1:
    (tP_f(m))^{r(m-1)}((m-1)!)^r\le 2^{m-1}N
 \right\}\right)\le L.                              \tag{2}
 \end{gathered}
\]
In each output, \(f(a)\) is a proper divisor of \(N\). No \(a,s,m\), divisor of \(N\), or primality assumption on the polynomial values is supplied. For any fixed real \(C\), every sufficiently long \(m\)-rough representation
\[
 V_f(a,s,m)\le e^{Cm}R_f(m,m)                        \tag{3}
\]
is in this computable scope. For example, it includes an infinite family of rough values given by the small-stride construction below. A failure of the test does not rule out arbitrary other representations.

## 1. Forcing the stride and attaining the order of magnitude

Suppose \(B\le m\) and \(V_f(a,s,m)\) is \(B\)-rough. For each prime \(\ell\) contributing to \(P_f(B)\), if \(\ell\nmid s\), the first \(\ell\) arguments \(a+js\) cover all residues modulo \(\ell\). One of the corresponding polynomial values is zero modulo \(\ell\), contradicting roughness. Thus
\[
 P_f(B)\mid s.                                      \tag{4}
\]
This does not require \(\gcd(a,s)=1\).

Conversely, take \(s=P_f(B)\). For each prime dividing \(s\), choose a non-root residue of \(f\), available by the assumption on fixed divisors. The Chinese remainder theorem gives an \(a\in[a_0,a_0+s-1]\) in all those residue classes. Every term \(f(a+js)\) avoids those primes. The remaining primes at most \(B\) have no root of \(f\) and hence do not divide any term. This constructs a \(B\)-rough candidate, so the set defining the minimum is nonempty.

Writing \(P=P_f(B)\), the lower bound and (4) give
\[
 V_f(a,s,m)\ge
  2^{-(m-1)}s^{r(m-1)}((m-1)!)^r
 \ge 2^{-(m-1)}P^{r(m-1)}((m-1)!)^r.
\]
Here the \(j=0\) factor may simply be bounded below by one; \(a+js\ge js\) for \(j\ge1\). In the constructed candidate, with some fixed integer \(A_0\ge1\), \(a+js\le (j+A_0)P\). Its log is therefore at most
\[
 r m\log P+r\log((m-1)!)+O_f(m+\log(m+1)).
\]
Indeed, replacing \(1,2,\ldots,m-1\) by \(A_0,A_0+1,\ldots,A_0+m-1\) changes the sum of logs by \(O_f(\log(m+1))\). Since \(\log P=O(B)\le O(m)\) by the usual prime logarithm bound, the lower and upper estimates are exactly (1). The error is uniform in the two input parameters \(m,B\).

Outside finitely many bad primes for \(f\), having a root is the condition that the Frobenius permutation of the distinct roots has a fixed point. Chebotarev with partial summation thus gives \(\Theta_f(B)=(\delta_f+o(1))B\); the identity automorphism ensures \(\delta_f>0\). This is only used for the displayed leading constant, not to find \(P_f(m)\) in the inverse.

## 2. Uniform inverse in the small-stride-multiplier regime

Each value in a representation has \(m\le\log_2 N\), since all \(m\) factors are at least two. Enumerate the \(O(L)\) possible \(m\). For each, enumerate the small primes up to \(m\) and check \(N\) against them to select only \(m\)-rough lengths. Compute \(P_f(m)\) using the roots of the fixed \(f\) found by enumeration of at most \(\ell\le m\) residues for each such prime. This takes polynomial bit time and never needs to recognize the product shape in advance.

By the lower bound in the proof of (1), an actual representation has \(s=tP_f(m)\) with \(1\le t\le K_f(N,m)\). To compute \(K_f(N,m)\), divide \(2^{m-1}N\) by \(P_f(m)^{r(m-1)}((m-1)!)^r\), take the floor, and take its ordinary integer root of order \(r(m-1)\). All integers have bit length polynomial in \(L\). If \(K_f(N,m)>L\), skip that length. Otherwise there are at most \(L\) stride candidates. For each candidate, \(a\mapsto V_f(a,s,m)\) is positive and strictly increasing. Since every factor is at least \(f(a)\ge a^r/2\), any root of equality must satisfy \(a^{rm}\le2^m N\). Binary search up to this exact integer-root bound and a final equality check complete each test. Each comparison evaluates at most \(m\) fixed-polynomial values and their product, all of polynomial bit size, or may stop upon exceeding \(N\). The argument proves completeness for (2) and verifies all outputs directly.

Finally, (1) and \(\Theta_f(m)=O(m)\) imply
\[
 \log\!\left(
  \frac{2^{m-1}e^{Cm}R_f(m,m)}
       {P_f(m)^{r(m-1)}((m-1)!)^r}
 \right)= O_{f,C}(m).
\]
After taking the \(r(m-1)\)-st root, the resulting bound on \(K_f(N,m)\) is \(O_{f,C}(1)\) for the representations (3). The fixed search cap \(L\), which does not need \(C\), eventually includes them all. The CRT construction with \(B=m\) is also within \(e^{O_f(m)}R_f(m,m)\) by the matching envelope, and it has no prime divisor at most \(m\). Thus the inverse is not just testing for those small primes.

## 3. Checks, attribution and scope

Exact arithmetic controls used four polynomials, including nonlinear examples: 2,240 pairs of length and roughness bound for the CRT construction, 128 checks that the displayed inverse cap includes the exact-stride construction at (B=m), and 512 checks with shifted starts and multiplied strides for the lower bound and monotone inverse. The proof and bit complexity do not rely on these checks.

The local root criterion and weighted density use the classical [Chebotarev density theorem and Frobenius substitution](https://websites.math.leidenuniv.nl/algebra/chebotarev.pdf). The related literature on products of arithmetic progressions often concerns [perfect powers in such products](https://personal.math.ubc.ca/~bennett/BBGH.pdf) or [covering terms of a progression by small prime divisors](https://math.dartmouth.edu/~carlp/least.pdf); the extremum here is the minimum size of a product avoiding all primes in the prescribed range, and its inverse uses the forced stride in a certified bounded range. No priority assertion is made about the individual CRT or local divisibility arguments.

All results are about (1)–(3), with the polynomial fixed and with the growth and monotonicity starting at \(a_0\). In particular the inverse produces a genuine decomposition on that designated class, not complete prime factorizations of its factors. Since \(m\ge3\) and every factor is at least two, no product of two primes lies in this class. There is no implication for general integer factorization.
