# Stretched-exponential sparsity for the divisor barrier

Research note, not externally refereed. The result counts exceptions; it does not exclude every exception in the original Erdős problem.

Let \(\tau\) denote the divisor-counting function, and put
\[
 \vartheta=\frac{\log 2}{1+\log 2}=0.409\ldots,\qquad
 H=\left\lfloor c_0(\log X\log\log X)^\vartheta\right\rfloor ,
\]
where \(c_0>0\) is a sufficiently small absolute constant.

**Theorem.** Except for \(O\bigl(X\exp(-cH/\log\log X)\bigr)\) integers \(H<n\le X\), there is a shift \(1\le j\le H\) with
\[
 \tau(n-j)>j+H.
 \tag{1}
\]
Here \(c>0\) is absolute. In particular the number of \(n\le X\) satisfying \(\max_{1\le m<n}(m+\tau(m))\le n+2\) is
\[
 \ll X\exp\!\left(
       -c_1\frac{(\log X)^\vartheta}{(\log\log X)^{1-\vartheta}}
       \right)
 \tag{2}
\]
for an absolute \(c_1>0\).

More generally, (1) holds with \(\tau\) replaced by any function \(f\) satisfying \(f(m)\ge b^{\omega(m)}\) for all positive integers \(m\), where \(b>1\) is fixed and \(\omega\) counts distinct prime factors. Replace \(\vartheta\) by \(\vartheta_b=\log b/(1+\log b)\); the constants and the large-\(X\) threshold may depend on \(b\). For example, the usual \(r\)-fold divisor function admits \(b=r\) for fixed integer \(r\ge2\): each prime power has at least \(r\) ordered allocations among the factors.

## 1. The budget after counting the smallest primes

Prove the general case. Let \(L=\log X\), \(J=\log L\), and \(\theta=\vartheta_b\). Set
\[
 H=\lfloor c_0(LJ)^\theta\rfloor,\qquad
 k=\left\lfloor\frac{H}{J}\right\rfloor,\qquad
 z=\exp\!\left(\frac{L}{20k}\right).
\]
As \(X\to\infty\), \(k\to\infty\) and \(H<z<X\) eventually. In the rest of the proof, \(\mu\) denotes a mean, not the Möbius function. For each integer \(n\), put
\[
 P_H(n)=\prod_{j=1}^H(n-j),\qquad
 Z(n)=\sum_{H<p\le z}{\bf 1}_{p\mid P_H(n)},\qquad
 \mu=H\sum_{H<p\le z}\frac1p.
\]
Every \(p>H\) divides at most one member of the block of length \(H\), whereas every \(p\le H\) divides at least \(\lfloor H/p\rfloor\) members. For \(n>H\) all block members are positive. If (1) fails for \(f\), then \(\omega(n-j)\le\log(2H)/\log b\) at each shift, by \(b^{\omega(n-j)}\le f(n-j)\le j+H\le2H\). The large-prime contribution consequently satisfies
\[
 Z(n)\le B:=
 \frac{H\log(2H)}{\log b}-H\sum_{p\le H}\frac1p+\pi(H).
 \tag{3}
\]
The small-prime subtraction uses \(\lfloor H/p\rfloor\ge H/p-1\). In particular, it is a uniform deterministic subtraction, not an independence assumption at small primes.

The mean \(\mu\) reflects the \(H\) allowable residues modulo each \(p>H\). Combining it with (3) gives
\[
 \frac{\mu-B}{H}
 = \sum_{p\le z}\frac1p-\frac{\log(2H)}{\log b}-\frac{\pi(H)}{H}.
 \tag{4}
\]
By Mertens' theorem for prime reciprocals, \(\sum_{p\le z}1/p=\log\log z+M_1+o(1)\), where \(M_1\) is the prime Mertens constant. Also \(\pi(H)/H=o(1)\). The parameter expansions are
\[
 \begin{split}
 \log H&=\theta J+\theta\log J+\log c_0+o(1),\\
 \log k&=\theta J+(\theta-1)\log J+\log c_0+o(1),\\
 \log\log z&=(1-\theta)J+(1-\theta)\log J-\log(20c_0)+o(1).
 \end{split}
\]
Since \(\theta/\log b=1-\theta\), the growing terms cancel in (4), giving
\[
 \frac{\mu-B}{H}=
 -(1+1/\log b)\log c_0-\log 20
 -\frac{\log 2}{\log b}+M_1+o(1).
 \tag{5}
\]
Choose \(c_0\) small enough, depending only on \(b\), so that eventually \(\mu-B\ge 10H\). We also have \(k\le \mu\le 2HJ\) for all large \(X\): by the same prime reciprocal estimate,
\[
 \mu/H=\log\log z-\log\log H+o(1)=(1-\theta+o(1))J.
\]

## 2. A growing centered moment and its CRT error

Let \(I_p\) be independent Bernoulli variables with means \(H/p\), indexed by \(H<p\le z\), and put \(Y=\sum_p I_p-\mu\). For \(|t|\le1\),
\[
 {\mathbb E}e^{tY}
 \le \exp(\mu(e^t-1-t))
 \le \exp(\mu t^2).
 \tag{6}
\]
The first inequality follows by using \(1+s\le e^s\) in each Bernoulli generating factor; the second follows from the power series of the exponential. For \(t>0\),
\[
 |Y|^{2k}\le (2k)!\,t^{-2k}(e^{tY}+e^{-tY})
\]
by keeping the \(2k\)-th term in \(e^{t|Y|}\). Taking \(t=\sqrt{k/\mu}\le1\) and applying (6) gives
\[
 {\mathbb E}|Y|^{2k}\le 2(2k)!\,(\mu/k)^k e^k
 \le 2(4e k\mu)^k .
 \tag{7}
\]

The same moment for integers \(n\le X\) agrees with the independent model up to a small absolute remainder:
\[
 \sum_{1\le n\le X}(Z(n)-\mu)^{2k}
 =X {\mathbb E}|Y|^{2k}+O\bigl((\mu+Hz)^{2k}\bigr).
 \tag{8}
\]
To see uniformity at the growing order, expand the binomial and then expand each \(Z(n)^i\) into ordered products of \(i\) indicators, permitting repeated primes. A product involving \(r\le i\) distinct primes, with product \(d\), has \(H^r\) root classes modulo \(d\), by the Chinese remainder theorem. Hence its sum over \(1\le n\le X\) is \(XH^r/d+O(H^r)\), with absolute constant. The main term is exactly \(X\) times the corresponding Bernoulli product expectation, including repetitions. There are at most \(z^i\) ordered products in degree \(i\); taking absolute values of all binomial weights gives the error in (8). The \(i=0\) term uses the usual \(O(1)\) rounding of \(X\).

Since \(2k\log z=L/10\), \(k\log H=O(H)=o(L)\), and \(\mu\le 2HJ\) is negligible compared to \(Hz\), the total error in (8) is \(X^{1/10+o(1)}\). Thus no estimate for a fixed number of forms is being used with a growing number of shifts.

If \(Z(n)\le B\), then \(|Z(n)-\mu|\ge10H\). By (7)–(8), the cardinality of this event among \(n\le X\) is at most
\[
 2X\left(\frac{4e k\mu}{100H^2}\right)^k+
 O\left(\frac{X^{1/10+o(1)}}{(10H)^{2k}}\right).
\]
Since \(k\le H/J\) and \(\mu\le 2HJ\), the ratio in parentheses is at most \(8e/100<1/4\). This proves the bound \(O(Xe^{-cH/J})\), and therefore (1) by (3). For an original fixed-slack candidate \(n>H\), one has \(\tau(n-j)\le j+2\le j+H\) at every tested shift once \(H\ge2\). The remaining \(n\le H\) contribute only \(H\), which is absorbed into (2).

## 3. Comparison and scope

[Erdős problem #647](https://www.erdosproblems.com/647) asks whether there can be an \(n>24\) for which every earlier \(m\) satisfies \(m+\tau(m)\le n+2\). [Hughes's public consolidation manuscript, §3](https://github.com/scottdhughes/erdos647-proof-chain/blob/main/paper/main.tex) records a seven-prime-form bound and attributes a growing-window bound \(X\exp(-(\log\log X)^{2-o(1)})\) to a separate companion manuscript. The consolidation describes the latter as using the multiplicity budget \(\Omega(n-j)\le j+1\), a Rankin moment and an upper-bound sieve. The proof here instead uses the stronger logarithmic budget for **distinct** primes, retains the deterministic contribution of primes at most the window length, and transfers a centered moment at order \(k\asymp H/\log\log X\). It makes no assertion about bounding \(\Omega\) by \(\log\tau\).

[Mian and Siddique, arXiv:2608.17880](https://arxiv.org/abs/2608.17880) give a different result, a kernel-checked finite exclusion through \(10^9\). Neither that finite bound nor a modular reduction or prime-tuple conjecture is used here. Bound (2) is a stronger sparsity estimate, not a proof of finiteness, and no optimality of \(\vartheta\) is claimed.
