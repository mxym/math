# A search-preserving short-secret reduction through a low-degree subfactor

**Status, 2026-11-30.** The earlier [short-subfactor filter](ring-lwe-short-subfactor-filter.md) produces a lower-degree twisted Ring-LWE instance, but applying it directly to a uniform secret only recovers one quotient of that secret. This note supplies the missing search interface: apply ordinary Ring-LWE normal form first, then the subfactor filter. A cyclotomic determinant bound proves that the filter is **injective on the typical short-secret set** at the selected parameters. A hypothetical polynomial-time solver for the resulting degree-\(\Theta(N\log\log N/\log N)\) twisted short-secret instance would therefore yield a polynomial-time solver for the original split-prime Ring-LWE instance. The hypothetical solver is still missing.

## 1. An exact injectivity criterion

Use the notation of the short-subfactor note: \(N=hr\) with \(N,h\) powers of two, \(q\equiv1\pmod{2N}\) prime, \(\eta^h=-1\bmod q\), and a filter \(g\in\mathbb Z^h\) satisfying \(g_k\equiv c\eta^k\bmod q\) for a nonzero \(c\). On each group of \(h\) coefficient positions, the filter is

\[
F_g(z_0,\ldots,z_{h-1})=\sum_{k<h}g_kz_k\bmod q
=c\sum_{k<h}\eta^kz_k\bmod q. \tag{1}
\]

**Injectivity lemma.** The map \(F_g\) is injective on the integer cube \([-T,T]^h\) whenever

\[
2T\sqrt h<q^{1/h}. \tag{2}
\]

*Proof.* If two cube points collide, their nonzero difference \(d\in[-2T,2T]^h\) gives a polynomial \(D(Y)=\sum_{k<h}d_kY^k\) with \(D(\eta)=0\bmod q\). Let \(M_D\) be integer multiplication by \(D\) in \(\mathbb Z[Y]/(Y^h+1)\). This cyclotomic polynomial is irreducible over \(\mathbb Q\), so \(\det M_D\ne0\). Evaluation at \(\eta\) shows \(M_D\) is singular modulo \(q\), hence \(q\mid\det M_D\). Every column is a signed rotation of \(d\), so Hadamard gives \(q\le|\det M_D|\le\|d\|_2^h\). Thus \(\|d\|_2\ge q^{1/h}\), whereas \(\|d\|_2\le2T\sqrt h\), contradicting (2). \(\square\)

This proof is independent of how the usable short filter \(g\) is found. It says the quotient's single field residue can uniquely encode all \(h\) small integer errors in one coefficient group. The inverse is constructive: enumerate the \((2T+1)^h\) cube points once, key them by (1), and look up each output residue.

## 2. The target-width asymptotic regime

Assume \(2N+1\le q\le N^C\), and independent centered coefficient discrete Gaussians with standard-deviation parameter \(\sqrt{\log N}\ll\sigma\le(\log N)^A\), where \(A>1/2\) and \(C\) are fixed. Choose the largest power of two \(h\) below

\[
H=\frac{\log q}{(A+1)\log\log N},\qquad r=N/h, \tag{3}
\]

and compute \(g,c\) by the degree-\(h\) exact-SVP step of the preceding note. That step is polynomial time because \(h=O(\log N/\log\log N)\), and its bound gives \(c\ne0\) for large \(N\). Choose any function \(D_N\to\infty\) with \(D_N=o(\log\log N)\), for example \(D_N=\sqrt{\log\log N}\), and put

\[
T=\left\lceil\sigma\sqrt{2(D_N+2)\log N}\right\rceil. \tag{4}
\]

Then \(q^{1/h}\ge(\log N)^{A+1}\), \(h=O(\log N/\log\log N)\), and therefore

\[
\frac{2T\sqrt h}{q^{1/h}}
=O_{A,C}\!\left(\sqrt{\frac{D_N+2}{\log\log N}}\right)=o(1)<1. \tag{5}
\]

for sufficiently large \(N\). Thus (2) holds. The discrete-Gaussian subgaussian tail and a union bound put an entire \(N\)-coefficient error polynomial in \([-T,T]^N\) with probability at least \(1-2N^{-(D_N+1)}\), a negligible failure probability. The lookup table has exactly \((2T+1)^h\) distinct entries by injectivity and is constructible in polynomial time:

\[
\log(2T+1)^h
\le\left(\frac{A+1/2}{A+1}+o(1)\right)\log q. \tag{6}
\]

The filter acts independently on \(r\) disjoint coefficient groups. Consequently it is injective on the *entire* typical error cube \([-T,T]^N\), and all \(N\) input error coefficients can be recovered from its \(r\) output coefficients in polynomial time. In fact the exact typical-alphabet size of each output coefficient is \(K=(2T+1)^h\), so the total typical secret candidate count is \(K^r=(2T+1)^N\). The transform repackages the short secret; it does not make brute-force search polynomial.

The output degree \(r=\Theta(N\log\log N/\log N)\) is order-optimal for any cube-injective map into \(\mathbb F_q^r\): counting alone requires \(q^r\ge(2T+1)^N\), or \(r\ge N\log(2T+1)/\log q\). When \(\sigma=(\log N)^A\), this lower bound has leading coefficient \(A+1/2\) in units of \(N\log\log N/\log q\), while (3) uses coefficient at most \(2(A+1)\) because \(h\) is rounded down to a power of two. This is a compression statement, not a decoding algorithm.

## 3. Search-preserving normal-form transformation

For a uniform original secret \(s\in R_q\), select a first sample \((a_0,b_0=a_0s+e_0)\) with \(a_0\) a unit. Since the split ring has \(N\) field slots, this occurs with probability \((1-1/q)^N\ge1-N/q>1/2\). For each later sample \((a_i,b_i=a_is+e_i)\), form

\[
\widetilde a_i=-a_i a_0^{-1},\qquad
\widetilde b_i=b_i-a_i a_0^{-1}b_0
=\widetilde a_i e_0+e_i\pmod q. \tag{7}
\]

Conditional on the first public sample and response, \(e_0\) retains its independent coefficient-Gaussian law because \(a_0s\) is uniform and independent of it. The \(\widetilde a_i\) are independent uniform ring elements. Apply the public subfactor map to the later rows:

\[
a'_i=\pi_\eta(\widetilde a_i),\qquad
b'_i=T_g(\widetilde b_i)
=a'_i s'+e'_i\pmod q,\qquad
s'=T_g(e_0),\quad e'_i=T_g(e_i). \tag{8}
\]

This is a degree-\(r\) Ring-LWE instance over the twisted quotient \(Q_\eta=\mathbb F_q[X]/(X^r-\eta)\), with uniform public multipliers and independent, identically distributed coefficient errors. Its secret and errors share the same product distribution obtained by filtering the original Gaussian. If a solver returns \(s'\), invert the table from §2 on its \(r\) coefficients to recover \(e_0\), then calculate

\[
s=a_0^{-1}(b_0-e_0)\pmod q. \tag{9}
\]

For any fixed polynomial number of later samples, the growing \(D_N\) in (4) makes the joint Gaussian-tail failure negligible, while the table-construction cost remains polynomial. Thus a polynomial-time search algorithm for the **specified** twisted short-secret distribution, with inverse-polynomial success probability, would give a polynomial-time search algorithm for the original split-prime coefficient-Gaussian Ring-LWE distribution. No such twisted-instance solver is supplied here; algebraic isomorphism with a standard negacyclic ring need not preserve this error law.

The companion [scalar torus-LWE reduction](ring-lwe-sublinear-scalar-lwe-interface.md) extracts one coefficient per projected row and adds negligible-width public Gaussian smoothing. It gives a search-preserving interface to **ordinary scalar LWE** of the same reduced dimension, with a precisely stated continuous Gaussian error law.

## 4. Constant-sample uniqueness, without efficient search

Let \(E=F_g([-T,T]^h)\subseteq\mathbb F_q\), so \(|E|=K\) and \(\delta=K/q\le q^{-1/[2(A+1)]+o(1)}\) by (6). Suppose \(m\) reduced rows are generated from a fixed true secret and their error coefficients lie in \(E\). A candidate \(t\in Q_\eta\) passes if every coefficient of every residual \(b'_i-a'_it\) belongs to \(E\). The true candidate passes.

For a wrong \(t\), put \(\Delta=s'-t\), and let \(d\ge1\) be the number of nonzero split-CRT slots of \(\Delta\). Multiplication by a fresh uniform \(a'_i\) makes \(a'_i\Delta\) uniform on an \(d\)-dimensional ideal. Any affine \(d\)-dimensional subspace of \(\mathbb F_q^r\) has an injective projection onto some \(d\) coefficient positions, so it meets \(E^r\) in at most \(K^d\) points. Conditional on the fixed error, the chance that one wrong residual passes is therefore at most \(\delta^d\). Independent rows and a union bound over \(\binom rd(q-1)^d\) possible differences of support \(d\) give

\[
\Pr[\text{some wrong candidate passes}]
\le\sum_{d=1}^r\binom rd(q-1)^d\delta^{md}
=\bigl(1+(q-1)\delta^m\bigr)^r-1. \tag{10}
\]

Because \(r\le N<q\), any fixed integer \(m>4(A+1)\) makes this failure probability vanish as \(N\to\infty\). With the Gaussian-tail event included, a constant number of reduced rows therefore identifies a **unique** projected secret information-theoretically. Checking one candidate is polynomial time using the table; finding that unique candidate without enumerating \(q^r\) possibilities is the remaining algorithmic problem.

## 5. Exact finite verification

Run `python verify_lossless_subfactor_normal_form.py` (SymPy required). It enumerates each filter alphabet, checks the strict injectivity criterion, and carries forty random toy modular instances with bounded integer errors through (7)--(9), recovering the original secret from the filtered short secret. The \((N,q,h,T)=(128,12289,8,1)\) control case violates (2) and has actual collisions: 6,305 distinct outputs for 6,561 input digit vectors. The \((256,2013265921,8,2)\) case satisfies (2) and has all 390,625 outputs distinct. These checks validate finite algebra and show that the strict condition matters; the asymptotic reduction follows from the proof above.
