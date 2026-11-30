# The two-shell density bound in Rybalov's generic-complexity theorem

This note checks an input-length calculation in [Rybalov, 2023,
§4 Theorems 1–2][R]. It concerns densities of sets of binary
integers, not a method for producing prime factors.

## 1. What the theorem assumes and what it gives

The paper's input is an ordinary binary integer. Its hypothesis
is a deterministic generic algorithm with a polynomial time bound,
correct whenever it returns a value rather than “?”. Its
non-abstaining output is the **complete prime-power factorization**,
not one proper divisor. “Strongly generic” here means that the
fraction of abstentions on each exact input-length shell is
bounded by \(C\sigma^j\) for fixed \(C>0\), \(0<\sigma<1\).
This is an assumption about the existence of such a program;
the theorem does not provide it. See §§1–3 and the hypothesis
of Theorem 1.

Theorem 1 is a bounded-error randomized polynomial bit-time
implication for each fixed input. Its success probability is
over the experiment's random bits, not over a random input.
The displayed finite-length algorithm is permitted to return a
dummy on an abstention; the proof is not a bound on the time of
a zero-error procedure that always produces the answer.
Theorem 2 adds \(\mathsf P=\mathsf{BPP}\) and uses the
corresponding decision problem for the deterministic implication.
That additional hypothesis is not used in the probability
calculation of Theorem 1.

As a separate convention point, §1 calls the asymptotic density an
upper limit and then treats a set of upper density 1 as having
negligible complement. Those are not equivalent without
convergence: taking all even-indexed length shells and no odd ones
gives upper density 1 for both the set and its complement. The
explicit **exponential bound on the complement** is unambiguous
and is the one that matters in §4.

## 2. Exact bound over two shells

Let \(D_j=[2^j,2^{j+1})\cap\mathbb Z\), so the standard binary
length on \(D_j\) is \(j+1\). For a set \(F\) of exceptional
integers put \(F_j=F\cap D_j\) and \(f_j=|F_j|/2^j\).
Keep \(N\in D_n\) fixed, and let \(U\) be uniform on \(D_k\).
For \(j=n+k\), the product \(NU\) lies in \(D_j\cup D_{j+1}\).
In general it does **not** always lie in \(D_j\), contrary to
the one-shell calculation on p.125. For example, \(N=7\),
\(U\in\{4,5,6,7\}\) gives \(28,35,42,49\);
only the first is in \(D_4\). A set containing the other
three and no points of \(D_4\) gives exceptional probability
\(3/4\), not zero.

The exact numbers of products in the two shells are \(u,2^k-u\)
where
\[
 u=\left\lfloor\frac{2^{j+1}-1}{N}\right\rfloor-2^k+1 .
\]
Indeed \(NU\le2^{j+1}-1\) on the lower shell, and
\(2^k\le\lfloor(2^{j+1}-1)/N\rfloor\le2^{k+1}-1\).
Distinct \(U\) give distinct products. It follows that, among
sets with given cardinalities \(K_j=|F_j|\), \(K_{j+1}=|F_{j+1}|\),
the largest possible exceptional probability is exactly
\[
 \frac{\min(u,K_j)+\min(2^k-u,K_{j+1})}{2^k}.
 \tag{1}
\]
The upper bound follows by counting intersections in each shell;
equality is obtained by taking as many of those product points
as the prescribed cardinality permits, then filling the set
from the other points of that shell if needed.

In particular, for every fixed \(N\) the correct upper bound is
\[
 \Pr[NU\in F]\le
  \min\{1,\ 2^n f_j+2^{n+1}f_{j+1}\}.
 \tag{2}
\]
At the quadratic shell scale of the proof, \(k=n^2-n\) and
\(j=n^2\). If \(f_i\le C\sigma^i\), (2) is at most
\(C(1+2\sigma)2^n\sigma^{n^2}=o(1)\), uniformly in \(N\in D_n\).
Thus the missing carry into the next length **does not invalidate**
the theorem. The differing convention between “bit length” and
“dyadic shell index” changes only a bounded additive amount;
(2) explicitly works with the shell index. The sampled integer
and its product in the paper have \(O(n^2)\) bits, so including
both lengths still uses the hypothesized polynomial bit bound.
No worst-case deterministic bound follows from this calculation.

## 3. A sharp density-only threshold for the quadratic scale

For the same \(j=n^2\), suppose merely that
\(f_i\le C2^{-\alpha\sqrt i}\), with \(C,\alpha>0\) fixed.
The limiting worst-case exceptional probability over fixed
inputs of shell index \(n\) and sets with this bound is
\[
 \begin{cases}
  0,&\alpha>1,\\
  \min(1,3C),&\alpha=1,\\
  1,&0<\alpha<1 .
 \end{cases}
 \tag{3}
\]
These are envelope statements for arbitrary exceptional sets;
they do not assert existence of programs with the constructed
exceptional sets.

For \(\alpha>1\), the bound (2) tends uniformly to zero.
For \(\alpha=1\), the two capacities, divided by \(2^k\), are
at most \(C\) and \(2C\,2^{n-\sqrt{n^2+1}}\).
They converge to \(C\) and \(2C\); floors for integer cardinalities
change the normalized values by at most \(2^{-k}\).
Choose the fixed mathematical inputs \(N_n=3\cdot 2^{n-1}+1\).
Then \(u/2^k\to 1/3\) and the remaining proportion tends to \(2/3\).
Formula (1) attains a limit of
\(\min(1/3,C)+\min(2/3,2C)=\min(1,3C)\), which is also the
upper bound from (2). When \(\alpha<1\), both normalized capacities
grow without bound, so the permitted set can contain every
product point at both lengths. Since the pairs of lengths
\(\{n^2,n^2+1\}\) are disjoint, the sharp examples for all
sufficiently large \(n\) can use **one** exceptional set,
not a different choice of set for each \(n\).

More generally, even superpolynomial decay in the shell index
cannot substitute for the needed density estimate merely by
requiring a larger *polynomial* bound on the shell lengths.
Here is a density-only counterexample. Choose increasing integers
\(n_i\) for \(i\ge2\) with \(n_{i+1}>n_i^i\) and
\((i\log_2 n_i)^2\le n_i-1\), possible recursively.
In each shell \(D_j\) with \(n_i\le j\le n_i^i\), include in
\(F\) all multiples of the fixed \(N_i=2^{n_i}+1\).
The intervals of shell indices are disjoint; elsewhere \(F\)
is empty. The fraction in such a shell is at most
\(1/N_i+2^{-j}\le2^{1-n_i}\le2^{-(\log_2 j)^2}\).
Nevertheless, for any fixed polynomial upper bound on the
output shell index, for all sufficiently large \(i\) every
positive multiple of \(N_i\) in that range belongs to \(F\).
This rules out a **density-only** transfer at arbitrary polynomial
lengths under such a bound. It is not a lower bound on a
specific program, nor a claim about its abstention set.

As fixed checks, direct products give the floor formula for
756 pairs of an input \(N\) in the first six nontrivial dyadic
shells and a multiplier shell \(D_k\), \(0\le k\le5\).
For \(n\le4,\ k\le3\) all 8,340 label subsets of the product
points were enumerated and give the full rectangle of allowed
intersection cardinalities. The finite family
\(n=2,4,8,12,20,40\) also satisfies the stated \(1/3\) split
within \(2^{1-n}\) on the exact integers.

[R]: https://www.mathnet.ru/eng/pdm815
[Full journal issue, pp.121–126](https://www.lib.tsu.ru/sp/assets/users/_smirnov/61_2023.pdf)
