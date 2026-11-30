# A counting clarification for Lenstra–Pomerance, Theorem 11.1

Source: H. W. Lenstra Jr. and C. Pomerance, [*A rigorous time bound for factoring integers*](https://doi.org/10.1090/S0894-0347-1992-1137100-0), JAMS 5 (1992), 483–516 ([author-hosted copy](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf)). The relevant locations are (2.12), Lemmas 11.2–11.3, Theorem 11.1 (p. 511), and its final estimate and following remark (p. 513).

This note concerns a counting estimate and the order of an image of an abstract class group. It does not change the paper's algorithm, its complexity, or its output guarantees. It gives neither a factoring procedure nor a factoring time lower bound.

## 1. The constant in the counting proof

Let \(h(\Delta)=|C_\Delta|\) for a negative discriminant \(\Delta\). As in the paper, \(P(a)\) is the largest prime factor of \(a\) for \(a>1\), with \(P(1)=1\), and
\[
\mathcal T=\{p\text{ prime}:\min(P(p-1),P(p+1))>p^{1/3}>3\}.
\]
Theorem 11.1 counts \(n\le x\) for which every negative discriminant divisible by \(n\) has \(h(\Delta)\) divisible by a prime \(>y\). Its stated lower bound is \(x/(40y^3\log y)\) for sufficiently large \(y\le x^{1/9}\). Its final displayed reciprocal-square estimate uses \(t=y^3\) and a coefficient \(1/36+o(1)\) against \(1/(t\log t)\). Taken alone, this gives \(1/108+o(1)\) against \(1/(y^3\log y)\). The following partial summation gives the missing margin using the same prime-density lemma.

Write \(A(u)=\#\{p\in\mathcal T:p\le u\}\) and \(B_t(u)=A(u)-A(t)\) for \(u\ge t\). For any fixed \(H>3\), Lemma 11.3 and the prime number theorem give
\[
 B_t(vt)\ \ge\ (v/3-1-o_H(1))\,t/\log t,\qquad 3\le v\le H,
\]
uniformly as \(t\to\infty\). Indeed the lemma bounds \(A(vt)\) below for all large \(vt\), and \(A(t)\le\pi(t)\). Partial summation gives the exact identity
\[
 \sum_{\substack{t<p\le Ht\\p\in\mathcal T}}\frac1{p^2}
 =\frac{B_t(Ht)}{(Ht)^2}+2\int_t^{Ht}\frac{B_t(u)}{u^3}\,du.
\]
Since \(B_t\ge0\), omit the integral below \(3t\). The coefficient of \(1/(t\log t)\) in the resulting lower bound is
\[
 \frac{H/3-1}{H^2}+2\int_3^H\frac{v/3-1}{v^3}\,dv
 =\frac19-\frac1{3H},
\]
up to \(o_H(1)\). For \(H=12\) the two terms are \(1/48\) and \(1/16\), respectively, giving \(1/12\).

## 2. Uniform count with a coprimality condition

In fact one may require the counted \(n\) to have a witness \(p\in\mathcal T\), \(t<p\le Ht\), with
\[
 v_p(n)=2,\qquad P(p-1)\nmid n,\qquad P(p+1)\nmid n. \tag{1}
\]
For each \(p\) in the interval put \(\ell_\pm=P(p\pm1)>y\). The count of eligible multiples of \(p^2\) is at least
\[
 \frac{x}{p^2}-1-\frac{x}{p^2}\left(\frac1p+\frac1{\ell_-}+\frac1{\ell_+}\right).
\]
Here each \(\ell_\pm\ne p\); the three subtractions upper-bound the exclusions individually. For distinct \(p,q\), the common count is at most \(x/(p^2q^2)\). Bonferroni therefore gives at least
\[
 (1-1/t-2/y)\,x\sum_{\substack{t<p\le Ht\\p\in\mathcal T}}p^{-2}
 -O_H(t/\log t)-O(x/t^2)
\]
distinct \(n\). The floor loss uses \(\pi(Ht)=O_H(t/\log t)\), and the pair loss uses \(\sum_{p>t}p^{-2}=O(1/t)\). Relative to \(x/(t\log t)\) these errors are \(O_H(t^2/x)=O_H(1/t)\) and \(O(\log t/t)\), since \(y\le x^{1/9}\) implies \(x\ge t^3\). Thus the lower bound, uniformly in that range, is
\[
 \left(\frac1{27}-\frac1{9H}-o_H(1)\right)\frac{x}{y^3\log y}.
\]
In particular \(H=12\) gives \(1/36-o(1)>1/40\) for large \(y\). All these \(n\) meet the original conclusion by Lemma 11.2, so this proves the published constant. For the count where \(p\) may belong to the full range \(p>t\), taking the uniform liminf first with fixed \(H\), then \(H\to\infty\), gives a lower bound with coefficient \(1/27-o(1)\). No effective cutoff is claimed independently of Lemma 11.3.

## 3. The power-image remark and its boundary

For each \(n\) counted under (1), fix one witness \(p\). For **every** negative discriminant \(\Delta=-dn\) with \(v_p(\Delta)=2m\) even, \(|[n]C_\Delta|\) has a prime divisor \(>y\), where \([n]C_\Delta=\{g^n:g\in C_\Delta\}\). This includes, but is not limited to, \(p\nmid d\) as in the remark on p. 513.

Indeed, write \(\Delta=p^{2m}\Delta_0\), where \(p\nmid\Delta_0\) and \(\Delta_0\) is still a negative discriminant. In (2.12), the square-root term changes by \(p^m\), and the imprimitive Euler factor at \(p\) is \(1-(\Delta_0/p)/p\). The larger order has two units, so the ratio of class numbers is
\[
 \frac{h(\Delta)}{h(\Delta_0)}
  =\frac{2}{w_0}\,p^{m-1}\left(p-\left(\frac{\Delta_0}{p}\right)\right),
 \qquad w_0\in\{2,4,6\}.
\]
The Legendre symbol here is \(1\) or \(-1\), so one of the neighboring primes \(\ell_-,\ell_+\) divides \(h(\Delta)\); the unit denominator cannot remove a prime \(>3\). By (1) that prime does not divide \(n\). The \(n\)-th power map is an automorphism on its Sylow subgroup, which therefore remains in the image.

The parity qualifier cannot simply be dropped. For a small abstract example take \(y=3,\ p=43,\ n=3\cdot43^2,\ \Delta=-12\cdot43^3\). The primes \(\ell_-,\ell_+\) are \(7,11\), neither dividing \(n\), but \(v_{43}(\Delta)=3\). The reduced primitive forms of discriminant \(-516\), using (2.2), are
\[
 (1,0,129),(2,2,65),(3,0,43),(5,\pm2,26),(6,6,23),
 (7,\pm4,19),(10,\pm2,13),(11,\pm10,14).
\]
They exhaust the possibilities by \(a\le\sqrt{516/3}<14\), even \(b\), and \(4ac=b^2+516\). Thus \(h(-516)=12\), and (2.12) gives \(h(\Delta)=43\cdot12\) since \(43\mid-516\). The image of the \(n\)-th power map has order \(4\): it retains the \(2\)-primary subgroup and kills the \(3\)- and \(43\)-primary subgroups. This example concerns the image, not the full group in Theorem 11.1; it is not an asymptotic counterexample.

## 4. Complexity scope

Theorem 10.5 is an unconditional expected **bit** bound for complete prime factorization for every fixed positive input. Sections 1 and 12 specify the cost unit and take the expectation over independent fair bits, not an input distribution. Its proof's literal count of all recursive nodes is too small: if the odd part has \(r>0\) distinct prime factors, the leaves have disjoint nonempty prime supports, so there are at most \(r\) leaves and \(2r-1\) total nodes. This still gives the stated \(O(\log n)\) recursion overhead and does not change the theorem. The order and counting statements above neither improve that theorem nor imply a lower bound on general factoring.
