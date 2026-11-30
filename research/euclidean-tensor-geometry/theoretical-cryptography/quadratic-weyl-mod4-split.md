# One fixed quadratic Weyl determinant and the mod-4 split of an odd integer

For odd \(N\ge3\), put \(R=\mathbb Z/N\mathbb Z\), \(V=R[X]/X^N\), and let \(M,D\) be multiplication by \(X\) and ordinary differentiation. This note studies the fixed, \(N\)-independent operator \(T=M^2+D^2\). For \(p^e\Vert N\) let \(\epsilon_p=(-1)^{(p-1)/2}\). Define \(N_+\) and \(N_-\) as the products of the full prime powers dividing \(N\) with respectively \(\epsilon_p=1\) and \(\epsilon_p=-1\); empty products are \(1\). Let \(E_-\in R\) be zero modulo \(N_+\) and one modulo \(N_-\).

The two main identities, for \(\chi_N(y)=\det(yI-T)\), are
\[
 \chi_N(y)\equiv (y^p-\epsilon_p y)^{N/p}\pmod{p^e}
 \quad\text{in }(\mathbb Z/p^e\mathbb Z)[y],
 \qquad
 \chi_N(a)=E_-(2a)^N\quad\text{in }R\quad(a\in R).
\]
The second assertion is **pointwise**, not an identity of formal polynomials. Thus the fixed value \(\det(I-T)\) and the partition \(N=N_+N_-\) determine each other in deterministic polynomial bit time; the partition does not in general factor either part. This is an equivalence of two evaluation problems, not a bit-polynomial evaluator from \(N\) alone. In contrast to the [sparse Appell operators](./appell-weyl-spectral-content.md), here even a fixed operator can give a nontrivial partition without a prime appearing in its description.

## 1. Triangularization over a quadratic algebra

Use the free extension \(S=R[i]=R[u]/(u^2+1)\). No square root in \(R\), choice of prime divisor, or field hypothesis is needed. Put \(U=M+iD\). The cyclic vectors \(v_j=U^j1,\ 0\le j<N\), form a basis, since each is monic of degree \(j\).

One needs \(U^N=0\), not merely nilpotence after reduction at each prime. For clarity, the monic relation of \(U\) is the specialization of the Appell recurrence in the preceding note. Equivalently the polynomials \(H_0=1,\ H_1=y,\ H_{n+1}=yH_n-inH_{n-1}\) satisfy \(H_j(U)1=X^j\) below the truncation and \(H_N(U)1=0\). Solving the recurrence gives
\[
 H_N(y)=\sum_{m=0}^{\lfloor N/2\rfloor}
   \frac{(N)_{\underline{2m}}\,(-i)^m}{2^m m!}y^{N-2m}.
\]
For \(m>0\), \((N-1)_{\underline{2m-1}}/m!\) is an integer: at least \(m\) consecutive factors occur. Since \(2\) is invertible in \(R\), all nonleading coefficients vanish in \(S\). The relation on \(1\) and cyclicity now give \(U^N=0\).

Using \([D,M]=I\) (also at the top truncated monomial, since \(N=0\) in \(R\)), calculate \([T,U]=-2iU\) and \(T1=U^2 1-i\). Therefore
\[
 Tv_j=v_{j+2}-i(2j+1)v_j,\qquad v_j=0\quad(j\ge N).
\]
The matrix is triangular. As \(2j+1\) permutes residues modulo odd \(N\),
\[
 \chi_N(y)=\prod_{t=0}^{N-1}(y+it)
 = y\prod_{t=1}^{(N-1)/2}(y^2+t^2)
 \quad\text{in } R[y].
\]
Here the first display product is initially in \(S[y]\); pairing opposite residues gives the expression over \(R\), and \(R\to S\) is injective. The length of this product is linear in \(N\), not in the length of its binary encoding.

## 2. Prime powers and scalar evaluations

For odd \(p\), let \(F_s(y)=\prod_{t=0}^{p^s-1}(y+it)\) over the Gaussian integers. Modulo \(p\),
\(F_1(y)=y^p-i^{p-1}y=y^p-\epsilon_p y\), by the finite-field polynomial with roots all elements of \(\mathbb F_p\) (the identity remains valid in the extended coefficient ring). For \(s\ge2\), group \(t=r+kp^{s-1}\) for \(0\le k<p\). The first-order term in this group product has a factor \(p^{s-1}\sum k\), divisible by \(p^s\) since \(p\) is odd. All higher terms contain \(p^{2(s-1)}\). Thus \(F_s\equiv F_{s-1}^p\bmod p^s\). Raising congruent polynomials modulo \(p^t,\ t\ge1\), to their \(p\)-th powers increases congruence precision by at least one power. Induction proves \(F_e\equiv (y^p-\epsilon_p y)^{p^{e-1}}\bmod p^e\). The full product consists of \(N/p^e\) identical blocks modulo \(p^e\), proving the coefficientwise formula.

At any scalar \(a\), \(a^p-\epsilon_p a\equiv(1-\epsilon_p)a\bmod p\). Since \(N/p\) is a multiple of \(p^{e-1}\), this may be substituted before raising to the power \(N/p\) modulo \(p^e\). For \(\epsilon_p=1\) the result is zero. For \(\epsilon_p=-1\) it is \((2a)^{N/p}\equiv(2a)^N\bmod p^e\): when \(p\nmid a\) use \(\varphi(p^e)\mid (N-N/p)\); when \(p\mid a\), both powers vanish since \(N/p\ge p^{e-1}\ge e\). The scalar result follows by CRT.

## 3. Complexity boundary and checks

Given the partition into the two coprime parts, one CRT calculation and a binary power suffice for every scalar value. Conversely \(\gcd(N,\chi_N(1))=N_+\) since \(2\) is a unit. In particular even arbitrarily many scalar evaluation queries to this **one fixed** polynomial give no finer partition than is already sufficient to compute them all. For \(N=15\), the formula gives \(\chi_{15}(1)=5\bmod 15\); when the prime divisors are all in the same residue class, the resulting split is trivial. No corresponding statement about individual formal coefficients follows from the scalar identity.

An independent calculation on the original monomial basis uses no quadratic extension: the even and odd powers form tridiagonal blocks. For each parity \(h=0,1\), start with \(K_{-1}=0,\ K_0=1\); at block index \(r\), put \(t=2r+h<N\) and take \(K_{r+1}=yK_r-t(t-1)K_{r-1}\). Multiply the two final continuants. For every odd \(3\le N\le201\), direct polynomial recurrence matched every coefficient modulo each exact prime power (150 comparisons). Scalar recurrence at every residue of each of the 100 dimensions matched all 10,200 CRT predictions. These are finite checks, not the asymptotic proof.

**Context.** Finite-characteristic Weyl determinants have a substantive literature, e.g. [Kontsevich, *Holonomic D-modules and positive characteristic*](https://arxiv.org/abs/1010.2908). Complete-residue products and harmonic-oscillator ladder operators are classical. The point of this calculation is the exact composite-modulus readout and its limitation in the binary-input model; no priority claim for the underlying identities is intended.
