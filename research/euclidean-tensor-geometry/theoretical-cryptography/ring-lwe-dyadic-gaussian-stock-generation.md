# Global generation by declared dyadic Gaussian sample vectors

For a known integer ring, checking that a finite set of supplied vectors generates the intended module is a classical integer-linear problem. The probabilistic question is whether a *small* stock of independent Gaussian draws will pass that check. For the dyadic ring and product Gaussian model below, all odd-prime failures vanish, uniformly from a mesoscopic sparse range to arbitrarily broad widths. The limiting probability is the elementary finite-field rank probability at the unique prime over 2. The ring and the sampling law are given throughout.

## 1. Statement

Let \(n\to\infty\) through powers of two, \(R=\mathbb Z[\zeta]\) for \(\zeta\) of order \(2n\), and let \(r\ge1,\ m\ge r+1\) be fixed integers. A random \(r\times m\) matrix \(X\) has independent entries, each of the prescribed form
\[
     x=\sum_{j=0}^{n-1} Z_j\zeta^j,\qquad
     \Pr(Z_j=z)=
       \frac{e^{-\pi z^2/\sigma^2}}{\sum_{v\in\mathbb Z}e^{-\pi v^2/\sigma^2}},
                  \quad z\in\mathbb Z .
\]
All the \(Z_j\)'s are independent and \(\sigma=\sigma_n>0\) is given. The canonical squared norm of an entry is \(n\sum_j Z_j^2\), so this is the full spherical discrete Gaussian on the given dyadic integer ring at canonical width \(\sqrt n\,\sigma\).

Put
\[
   \beta=\min\{1/16,\ e^{-\pi/\sigma^2}/3\},\qquad
   h=m-r+1,\qquad
   \varepsilon_n=\frac{\sqrt{\log n}}{\beta n^{3/2}} .
\]
Assume \(\beta\ge n^{-1/2+\tau}\) for some fixed \(0<\tau<1/2\), eventually. There is no upper restriction on \(\sigma\). Then
\[
 \Pr\big(XR^m=R^r\big)
    =\prod_{j=0}^{r-1}(1-2^{j-m})+
         O_{r,m,\tau}\big(n^{1-h}+n\varepsilon_n^{h-1}\big).
                                                                  \tag{1}
\]
The probability that some **odd** prime ideal causes rank failure is itself bounded by the displayed error, which tends to zero. The purely local contribution from the prime over 2 differs from the product by only \(O_{r,m}(e^{-c\beta n})\).

In particular, for any width bounded below by a fixed positive number, two declared samples generate \(R\) as an ideal with probability \(3/4+O(\sqrt{\log n/n})\). For \(h=3\) the odd loss is \(O(\log n/n^2)\), and for \(h\ge4\) it is \(O(n^{1-h})\), with fixed positive width lower bound. Formula (1) also covers widths tending to zero if the displayed mesoscopic lower bound on \(\beta\) holds. It does not address the square case \(m=r\) or the bounded expected nonzero-count regime.

An exact generating-stock check is deterministic polynomial bit time from the entries: in the power basis form the integer span of the vectors \(\zeta^j X_{\cdot,i}\), \(0\le j<n,\ 1\le i\le m\), and compare its Hermite normal form to the **given** \(R^r\). This check does not factor any ideal or any modulus. In particular no independent reduction-modulo-every-prime computation is required to verify a stock.

## 2. An atom bound simultaneously over odd residue fields

First the scalar law has a mixture component of weight at least \(\beta\) that is uniform on an even-length interval of consecutive integers. For \(\sigma\le2\) use \(\{0,1\}\), since the scalar Gaussian normalizer is at most \(1+\sigma\). For \(\sigma>2\), use \(\{-L,\ldots,L-1\}\) with \(L=\lfloor\sigma/2\rfloor\); its length is at least \(\sigma/2\), and each point in it has mass at least \(e^{-\pi/4}/(1+\sigma)\). Such an interval is the sum of an independent fair bit and a variable on an even-step progression. Thus for \(\theta\in\mathbb R\),
\[
       |\mathbb E e^{2\pi i\theta Z_j}|
                 \le e^{-2\beta\,\operatorname{dist}(\theta,\mathbb Z)^2}.
                                                                  \tag{2}
\]
Indeed the fair bit contributes \(|\cos(\pi\theta)|\), and \(1-|\cos(\pi\theta)|\ge2\operatorname{dist}(\theta,\mathbb Z)^2\). The same mixture argument bounds every scalar point mass by \(1-\beta/2\), both over \(\mathbb Z\) and after reduction modulo **any** rational prime: each two-point pair in the interval has distinct residues.

Let \(\mathfrak p\) lie over an odd rational prime \(\ell\), with residue field \(\kappa\) of size \(Q=\ell^f\). The residue \(\bar\zeta\) has order exactly \(2n\), since its \(n\)-th power is \(-1\) and \(2n\) is a power of two. Also \(\kappa=\mathbb F_\ell(\bar\zeta)\), so any \(f\) consecutive powers of \(\bar\zeta\) form a basis over \(\mathbb F_\ell\). In particular the \(n\) coefficients \(v_j=\bar\zeta^j\), \(0\le j<n\), are nonzero and distinct up to sign. We prove that the maximum atom of \(x\bmod\mathfrak p\) is at most
\[
                        Q^{-1}+C_{\tau}\varepsilon_n .             \tag{3}
\]
If \(f\ge8\log n/\beta\), condition on all but \(f\) consecutive input coordinates. A given output then forces one value of each of the \(f\) remaining independent scalar residues, since their \(v_j\)'s are a basis. Its probability is at most \((1-\beta/2)^f\le n^{-4}\), which already gives (3).

For the lower-degree case, identify the additive dual of \(\kappa\) with the linear functionals \(a:\kappa\to\mathbb F_\ell\), writing their characters as \(\exp(2\pi i a(v)/\ell)\). Use the symmetric subset
\[
 E(a)=\sum_{j=0}^{n-1}\operatorname{dist}(a(v_j)/\ell,\mathbb Z)^2,
       \qquad S_t=\{a:E(a)\le t\}.
\]
Here \(a(v_j)\) can be represented by any integer modulo \(\ell\). If \(E(a)\le n/(4\pi^2)\), then
\[
    F(a)=\sum_j\cos(2\pi a(v_j)/\ell)\ \ge n/2 .
\]
Orthogonality of additive characters and distinctness up to signs give \(\mathbb E_a F(a)^2=n/2\). Consequently \(|S_t|/Q\le 2/n\) for \(t\le n/(4\pi^2)\).

The key extra point is that one can **grow** \(S_t\) by taking sumsets without losing the \(Q^{-1}\) term. For \(t\le n/(400 f)\), take
\[
                            L=\left\lfloor
                         \sqrt{\frac{n}{100 f(t+1)}}\right\rfloor .
\]
For all sufficiently large \(n\) in the present lower-degree range, \(L\ge1\) and \(L\) is at least a constant times \(\sqrt{n/(f(t+1))}\) with an absolute implied constant. Triangle inequality in the coordinate distances gives \(L S_t\subseteq S_{L^2t}\), where \(L S_t\) is the \(L\)-fold sumset and \(L^2t\le n/(100 f)\). Its stabilizer is trivial. In fact \(0\in L S_t\), so a nontrivial stabilizer \(H\) would be contained in \(S_{L^2t}\). Being an additive subgroup of an elementary abelian \(\ell\)-group, \(H\) is a vector space over \(\mathbb F_\ell\). Every \(v_j\) not annihilated by \(H\) has uniform \(a(v_j)\) as \(a\) ranges over \(H\). A nonzero functional in \(H\) is nonzero on at least one power in every full block of \(f\) consecutive powers. It follows that
\[
     \mathbb E_{a\in H} E(a)\ge
        \left\lfloor n/f\right\rfloor\frac{\ell^2-1}{12\ell^2}
        \ge\frac{n}{27 f}>L^2t.
\]
The second inequality uses \(f\le n/2\), valid in this range for large \(n\). This is a contradiction. [Kneser's addition theorem](https://arxiv.org/abs/1303.3539), applied to the aperiodic sumset, yields
\(|L S_t|\ge L(|S_t|-1)+1\). For example, all preceding sumsets are also aperiodic since their stabilizers are contained in that of the final sumset; then the two-set inequality iterates. Combining this growth with the second-moment bound gives
\[
                 \frac{|S_t|}{Q}\le
                    \frac1Q+\frac{C\sqrt{f(t+1)}}{n^{3/2}}
                           \qquad(t\le n/(400 f)).                 \tag{4}
\]
In particular we did not assume the additive group itself was prime cyclic, or choose a one-dimensional projection that could identify many of the powers.

Fourier inversion and (2) bound any atom of \(x\bmod\mathfrak p\) by \(\mathbb E_a e^{-2\beta E(a)}\). Integrate the distribution function in (4) with measure \(2\beta e^{-2\beta t}\,dt\); the part beyond the displayed range is at most \(e^{-c\beta n/f}\). The result is at most
\[
          Q^{-1}+\frac{C\sqrt f}{\sqrt{\beta}\, n^{3/2}}
                         +e^{-c\beta n/f}.
\]
Since \(f<8\log n/\beta\) and \(\beta\ge n^{-1/2+\tau}\), the exponential term is \(O_\tau(n^{-4})\). This proves (3) uniformly. The use of Parseval and small-spectrum growth is in the spirit of Halász anti-concentration (for comparison see [Ferber–Jain–Zhao, On the Number of Hadamard Matrices via Anti-Concentration](https://doi.org/10.1017/S0963548321000377)); the explicit elimination of stabilizers here uses the consecutive basis property of the dyadic residue powers.

## 3. From residue atoms to all odd-prime ranks

At any finite field where independent entries have maximum atom \(u\), the probability that an independent row vector of length \(m\) belongs to a fixed codimension-\(c\) linear subspace is at most \(u^c\). Choose \(c\) pivot positions whose values are forced by the other positions. Conditional on preceding rows, the span of \(j\) rows has codimension at least \(m-j\), so the probability that \(r\) rows fail to have full rank is at most \(r u^{m-r+1}=r u^h\).

Each odd prime ideal has \(Q\equiv1\bmod 2n\). There are at most \(n\) ideals of any given prime-power norm \(Q\) (a norm determines its underlying rational prime). In particular for \(h\ge2\),
\[
            \sum_{\mathfrak p\ \mathrm{odd}}(N\mathfrak p)^{-h}
                       \le n\sum_{j\ge1}(1+2nj)^{-h}
                       =O_h(n^{1-h}).                             \tag{5}
\]
When \(\sigma\le n^6\), use (3) and the row bound for \(Q\le n^{3/2}\): there are \(O(n^{3/2})\) possible ideals by the same count. Their total failure probability is at most
\(O_{r,m,\tau}(n^{1-h}+n^{3/2}\varepsilon_n^h)\).
The latter error is \(O(n\varepsilon_n^{h-1})\) because \(\sqrt n\,\varepsilon_n\) is bounded. For larger norms we cannot simply sum the additive error in (3) over infinitely many primes. Instead we use a finite **anchor of candidate primes**, obtained from an independent square minor.

Here are the details of the anchor for every possible deficient rank. At a bad prime, take a nonzero left-kernel vector with minimal row support \(S\), of size \(s\le r\). The restricted row matrix on \(S\) has rank \(s-1\): any proper subset of its rows is independent by the minimal support condition. Choose \(s-1\) columns \(J\) witnessing this rank on \(S\). The signed cofactors of those columns on \(S\) form a nonzero vector modulo \(\mathfrak p\). The left kernel of the complete restricted matrix is contained in the one-dimensional cofactor line, so a bad prime of this type must annihilate the cofactor pairing with **every** column outside \(J\). Consider one fixed pair \((S,J)\) of this type as a potential anchor, and fix the first remaining column \(i\). Write \(D\in R\) for its cofactor pairing. Condition on the columns in \(J\). If the cofactor vector is zero over the field \(K\) the chosen type is impossible. Otherwise \(D=0\) has probability at most \((1-\beta/2)^n\): conditioning on all but an entry with nonzero cofactor specifies a single value of that ring entry, whose maximum point mass is the product of the \(n\) integer atom bounds. The convention \(s=1,J=\varnothing\) uses the cofactor 1.

If \(D\ne0\), the candidate primes with nonzero residual cofactor vector are among the prime divisors of its principal ideal. With probability \(1-O_{r,m}(n^{-8})\), all scalar coefficients in the anchor are bounded by \(C\sigma\sqrt{\log n}\). One way to see it is that Poisson summation gives \(\rho_\sigma(\mathbb Z-z)\le\rho_\sigma(\mathbb Z)\) for all real \(z\); completing the square in the scalar moment generating function gives the subgaussian tail \(2e^{-\pi T^2/\sigma^2}\). Apply a union bound to the anchor only. The canonical norm then bounds each conjugate of an entry by \(Cn\sigma\sqrt{\log n}\). Hadamard's determinant bound gives
\[
  \log |N_{K/\mathbb Q}(D)|\le
    C_r n\big(\log n+\log(2+\sigma)+\log\log(3n)+1\big).
\]
For \(\sigma\le n^6\) it follows that at most \(O_r(n)\) prime divisors can have \(Q>n^{3/2}\), counting distinct ideals. Condition on this anchor, including \(D\). At each such prime with a nonzero cofactor, at least \(m-s\ge h-1\) other independent columns remain. The cofactor pairing condition forces each of those columns to hit one affine hyperplane, with probability at most \(u^{h-1}\) when each entry has maximum atom \(u\). For the large norms here, (3) gives \(u=O_\tau(\varepsilon_n)\). The union over these \(O_r(n)\) primes therefore costs \(O_{r,m,\tau}(n\varepsilon_n^{h-1})\). There are only \(\sum_{s=1}^r\binom rs\binom m{s-1}\) possible choices \((S,J)\), a constant. If needed, take the initial scalar tail exponent larger than 8 (depending on fixed \(r,m\)); the anchor exception is thus smaller than the error claimed in (1) for any fixed \(h\). The \(D=0\) exception is superpolynomially small by the lower bound on \(\beta\).

For \(\sigma>n^6\) use a simpler separate argument with uniform bit-scale range. For \(\ell\le\sqrt{\sigma}\), scalar Poisson summation on \(\ell\mathbb Z\) gives a maximum residue atom at most \(\ell^{-1}(1+4e^{-\pi\sigma})\). Conditioning on all but \(f\) consecutive coefficients therefore gives an atom at most \(2/Q\) for large \(n\), since \(f\le n\). Equation (5) and the row bound give a total odd failure \(O_{r,m}(n^{1-h})\) over such primes, even when there are very many. For \(\ell>\sqrt\sigma\), the same Poisson formula and the scalar Gaussian integral give an atom at most \(1/\ell+1/\sigma\le2/\sqrt\sigma\), even when conditioned on all but one coefficient. Use the same anchor as above, now with \(\log Q\ge\frac12\log\sigma\); the norm bound shows at most \(O_r(n)\) candidate ideals independent of the magnitude of \(\sigma\). The resulting failure is \(O_{r,m}(n\sigma^{-(h-1)/2})\), which is smaller than \(O(n^{1-h})\). The anchor exceptions are handled as before. This proves the stated odd-prime error uniformly without an upper-width restriction.

## 4. The prime over 2, verification, and relation to reductions

Modulo 2 the defining polynomial is \((X-1)^n\), so there is a unique prime ideal above it and reduction to its residue field is \(x\mapsto\sum_j Z_j\bmod2\). By (2) its bias is at most \(e^{-c\beta n}\). All entries remain independent modulo that prime; total variation from a fully uniform \(\mathbb F_2\) matrix is \(O_{r,m}(e^{-c\beta n})\) by product coupling. The full-row-rank probability of a uniform \(r\times m\) binary matrix is \(\prod_{j=0}^{r-1}(1-2^{j-m})\), by exposing the rows and avoiding the prior span. No independence between different prime ideals is needed: we subtract at most the established odd failure from the binary success probability.

The \(R\)-module quotient \(R^r/XR^m\) is finitely generated. It is zero precisely when reduction modulo every maximal ideal has zero cokernel, by localization and Nakayama's lemma. Thus the local events just analyzed are exactly the generation criterion. For already supplied vectors, multiplying by the \(n\) root powers and doing integer HNF verifies the criterion directly on the known integer coordinates. This arithmetic is polynomial in the bit length of the supplied stock and does not require knowing the primes dividing an anchor. The proof uses the anchors only to bound a probability. The error estimate is stated for exact discrete Gaussian inputs. A whole-stock approximation of total variation \(\delta\) changes the pass probability by at most \(\delta\); for independently approximated scalar coefficients within total variation \(\delta_0\), product coupling gives \(\delta\le rmn\delta_0\). Thus the finite integer check has no rounding ambiguity, and the statistical precision budget is separate from the proved rank-failure term.

The anchor argument is adapted from the [sparse Hall–Mahler result](dyadic-sparse-hall-mahler.md), with explicit attribution: the support-minimal cofactor trick there is used for fixed sparse patterns and very small coefficient widths. The present uniform spectral estimate (3) and its mesoscopic-to-unbounded-width consequence concern a different regime; in particular they do not follow from fixing the sparse count and taking a Poisson limit. The [real-spanning-at-smoothing note](discrete-gaussian-span-at-smoothing.md) addresses real rank rather than generation over the integers or over \(R\). Fixed-field zeta-density limits for generators under different growing boxes are classical in related contexts; see for example [De Sanctis–Reid, On the Probability of Relative Primality in the Gaussian Integers](https://arxiv.org/abs/1305.5502). Here the field degree grows, the coefficient law may be much narrower, and precisely the dyadic local obstruction survives.

The connection to [PRSD, Definition 2.10 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) is the declared centered lattice-Gaussian stock: in the spherical dyadic integer-ring case a finite independent stock is now known to pass a stronger, exact \(R\)-generation test at the quantified rate. This result neither constructs a sampler for an arbitrary input fractional ideal nor permits replacing independent samples by one fixed generating set. It does not change the decision oracle, outer quantum step, or any general solve guarantee. The companion checks only small declared finite fields and ring matrices, including the additive-energy and anchor identities.
