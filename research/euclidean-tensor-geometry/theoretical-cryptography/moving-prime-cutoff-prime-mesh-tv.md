# Moving large-prime cutoffs: a total-variation law on the prime mesh

Let \(N_x\) be uniform on the positive integers at most \(x\), and put
\(L=\log x\), \(t=\log y\), and \(u=L/t\), for \(2\le y\le x\).
This note studies arithmetic distributions, not algorithms for separating
the factors of a supplied integer.

The main result compares the **entire** multiset of prime factors larger
than \(y\) to the Poisson–Dirichlet process on a specified discrete mesh.
There is no fixed-dimensional hypothesis. The error is of exact order
\(1/\log y\) away from \(y=x\), including when \(y\) moves on a
subpower scale. A separate finite-panel comparison allows the cutoff for
the integer \(n\) to be \(n^\alpha\).

## 1. Statement and scope

Write \(q_1<q_2<\cdots\) for the increasing sequence of prime powers,
with \(q_j=p_j^{a_j}\), and use the mesh of Haddad–Koukoulopoulos:
\[
 \lambda_0=e^{-\gamma},\qquad
 \lambda_j=\exp\left(-\gamma+\sum_{i\le j}\frac1{a_iq_i}\right),\qquad
 h(s)=\log q_j\quad(\lambda_{j-1}<s\le\lambda_j).
\]
Take \(h(s)=0\) below the first cell. Let \(V=(V_i)_{i\ge1}\) have the
\(\operatorname{PD}(1)\) law, in decreasing order. Define
\[
 R_y=\prod_{p>y}p^{v_p(N_x)},\qquad
 Q_y=\prod_{\{i:\,\exp h(LV_i)>y\}}\exp h(LV_i).
\]
These integer-valued random variables are just encodings of prime
multiplicity vectors. It is permissible that a power \(q_j>y\) on the
Poisson–Dirichlet side has base \(p_j\le y\); the total probability of
such cells, together with all other nonsingle-prime cells above \(y\),
will be part of the error. No additional prime is inserted into \(Q_y\).

Use \(P^-(1)=\infty\) and \(\{z\}=z-\lfloor z\rfloor\).
For every fixed \(B>0\), uniformly over \(2\le y\le x\),
\[
 \boxed{\displaystyle
 d_{\rm TV}\big(\mathcal L(R_y),\mathcal L(Q_y)\big)
 =\frac1x\sum_{\substack{x/y<d\le x\\ P^-(d)>y}}\left\{\frac xd\right\}
    +O_B(t^{-B}).} \tag{1}
\]
In particular it is \(O(1/t)\), and, uniformly as \(y\to\infty\) with
\(u\ge1+\epsilon\), for any fixed \(\epsilon>0\),
\[
 d_{\rm TV}\big(\mathcal L(R_y),\mathcal L(Q_y)\big)
     =\frac{(1-\gamma)\,\omega(u)}{t}+o_\epsilon(1/t), \tag{2}
\]
where \(\omega\) is the Buchstab function. The same statements hold
after replacing both integer outputs by their radicals. In the moving
subpower regime \(t=o(L)\), \(t\to\infty\), the coefficient in (2)
tends to \((1-\gamma)e^{-\gamma}\). In the fixed-power regime
\(y=x^\alpha\), \(0<\alpha<1\), it is
\(\alpha^{-1}(1-\gamma)\omega(1/\alpha)\) when the rate is written as
\(1/L\).

For clarity, this is not TV convergence of the *raw* log point process.
Before quantization, nonempty arithmetic configurations belong to a
countable set to which the continuous process assigns zero mass. The
only common atom is the empty configuration, so in the subpower regime
the raw TV distance tends to one. The mesh in (1) is fixed by the displayed
weights, not chosen after seeing a particular integer.

## 2. Exact masses and a rounding estimate

Let \(j_0\) be the last index with \(q_{j_0}\le y\), and put
\(\tau=\lambda_{j_0}\). The prime number theorem with any fixed
logarithmic saving, followed by partial summation, gives
\[
 \tau=t+O_A(t^{-A}),\qquad
 |h(s)-s|\ll_A s^{-A}\quad(s>\tau), \tag{3}
\]
for every fixed \(A>0\) as \(t\) grows. Indeed, the prime-power Mertens
sum is \(\log\log z+\gamma+O_C((\log z)^{-C})\); exponentiation loses
one power, and one can start with \(C\) arbitrarily large. For the
two ends of a cell use the left and right values of this same sum at
\(q_j\); their jump is \(1/(a_jq_j)\). This is the same Mertens argument
as in Haddad–Koukoulopoulos, equations (2.1)–(2.4) and Appendix A.

Write \(\rho\) for the Dickman function, extended by zero on negative
arguments and with \(\rho(0)=1\). The law of the unordered configuration
\(\{LV_i:LV_i>\tau\}\), with \(k\) points at \(s_1,\ldots,s_k>\tau\),
has the following Janossy formula:
\[
 \rho\left(\frac{L-\sum_i s_i}{\tau}\right)
       \frac{1}{k!}\prod_{i=1}^k\frac{ds_i}{s_i}. \tag{4}
\]
The same formula includes \(k=0\), an atom. For example, use the
scale-invariant Poisson process on \((0,M]\) with \(M\ge\max(L,\tau)\)
conditioned to total \(L\). Its total has density
\(e^{-\gamma}\rho(s/M)/M\). The probability factor for exactly the
specified points above \(\tau\) contributes
\(\exp[-\log(M/\tau)]\); the density of the sum of points at most
\(\tau\) contributes \(e^{-\gamma}\rho((L-\sum s_i)/\tau)/\tau\).
Dividing by the marginal density at \(L\) gives (4). This is the
conditioning description of Arratia–Barbour–Tavaré, Theorem 3.1
and Corollary 3.1 (with scaling); alternatively the same density follows by exponential
tilting from the gamma process. The standard first and second
factorial intensities, in these units, are
\(\mathbf 1_{s<L}\,ds/s\) and
\(\mathbf 1_{s_1+s_2<L}\,ds_1\,ds_2/(s_1s_2)\), respectively.
They also follow by inserting one or two points before conditioning.

Discarding all configurations on the Poisson–Dirichlet side that have
a prime-power cell \(q>y\) of exponent at least two costs
\(O(y^{-1/2})\): by the first intensity their probability is at most
\(\sum_{p^a>y,a\ge2}(a p^a)^{-1}\). The number of squarefull
integers at most \(Z\) is \(O(\sqrt Z)\), by the representation
\(b^2c^3\) with \(c\) squarefree. Partial summation bounds this last
sum. Discarding any repeated prime cell costs \(O(1/y)\) by the
second intensity, since a prime cell has exact intensity \(1/p\).
On the integer side, a repeated \(p>y\) costs \(O(1/y)\) by
\(\Pr(p^2\mid N_x)\le1/p^2\). On the remaining configurations the
outputs are labeled by squarefree \(y\)-rough integers \(d\).
All of these exclusions are harmless for any \(O_B(t^{-B})\).

Let \(\nu\) be the image under summation of the **unweighted** measures
in (4), without the \(\rho\) factor. Write
\(\phi_\tau(s)=\mathbf1_{s>\tau}/s\). Then
\[
 \nu=\sum_{k\ge0}\frac{\phi_\tau^{*k}}{k!}=\delta_0+g_\tau(s)\,ds.
\]
Here and below the \(k=0\) convolution is \(\delta_0\).
For \(s>\tau\), symmetry in a \(k\)-fold convolution of total \(s\)
gives
\[
 s\,g_\tau(s)=1+\int_{0}^{s-\tau}g_\tau(v)\,dv .
\]
In particular \(g_\tau(s)=\omega(s/\tau)/\tau\) for \(s>\tau\)
and \(0\le g_\tau(s)\le1/\tau\) everywhere; this upper bound also
follows inductively in intervals of length \(\tau\) from the displayed
identity. All convolutions here are locally finite.

For a configuration set \(\Delta=\sum_i |h(s_i)-s_i|\).
The image under summation of the unweighted configuration measures
times \(e^\Delta-1\) has a density \(O_A(t^{-A-1})\), uniformly in
the sum coordinate. To see this, put
\(\psi(s)=(e^{|h(s)-s|}-1)\phi_\tau(s)\).
By (3), \(\|\psi\|_1\ll_A t^{-A}\) and
\(\|\psi\|_\infty\ll_A t^{-A-1}\). The claimed image is
\[
 \nu*\sum_{\ell\ge1}\frac{\psi^{*\ell}}{\ell!}.
\]
The sum of convolutions has both \(L^1\) and \(L^\infty\) bounds of
the indicated respective orders, using
\(\|\psi^{*\ell}\|_\infty\le\|\psi\|_\infty\|\psi\|_1^{\ell-1}\).
Convolving with \(\delta_0+g_\tau(s)ds\) proves the claim. In
particular the same bound applies to weighting by \(\Delta\).

We now replace the kernel in (4) by
\(\rho((L-\sum_i h(s_i))/t)\) in absolute integral, with error
\(O_B(t^{-B})\). First replace \(\tau\) by \(t\) in the denominator
while keeping the raw sum \(s=\sum_i s_i\). For \(z=L-s\ge0\) the
difference is
\(O(|t-\tau|/t\cdot (z/t)e^{-c z/t})\); it vanishes for \(z<0\).
This uses \(|\rho'(v)|\ll e^{-cv}\) almost everywhere on \(v>0\),
an immediate consequence of the Dickman equation and
\(\rho(v)\le 1/\lfloor v\rfloor!\). The latter follows from
\(v\rho(v)=\int_{v-1}^v\rho(w)dw\), \(v\ge1\), and monotonicity.
Integration against \(\nu\), including the atom, costs
\(O_A(t^{-A-1})\).

For the second replacement keep denominator \(t\).
If \(z>0\) and \(\Delta<z/2\), the error is at most
\(C\Delta e^{-cz/(2t)}/t\), and the bound for the weighted image
applies. If \(z<0\) and \(\Delta<|z|/2\), both kernels vanish.
The remaining error is at most one and is confined to
\(\Delta\ge |z|/2\). The zero-point atom has \(\Delta=0\) and
contributes no error. For the nonempty configurations split at
\(|z|=\eta>0\). The strip has unweighted mass \(O(\eta/t)\), and
outside it the weighted-image bound gives
\[
 O_A(t^{-A-1})\int_{|z|\ge\eta}\frac{dz}{e^{|z|/2}-1}
     \ll_A t^{-A-1}(1+|\log\eta|)\qquad(0<\eta\le1).
\]
Choose \(\eta=t^{-B}\) and take \(A\) sufficiently large. This
argument controls the jump at residual zero, even if an individual
cell straddles it, without multiplying an error by the possible number
of occupied cells.

For a prescribed squarefree \(y\)-rough \(d\), integrating the
replaced kernel over its prime cells gives exactly
\[
 k_d=\frac1d\,\rho\left(\frac{\log(x/d)}{t}\right). \tag{5}
\]
For nonempty configurations the \(k!\) in (4) cancels the \(k!\)
permutations of the distinct cells and each cell has integral \(1/p\).
The empty configuration gives (5) with \(d=1\). Sum all the absolute
errors just proved. Thus, on this squarefree set, the Poisson–Dirichlet
masses and the \(k_d\) differ in \(L^1\) by \(O_B(t^{-B})\).
The values \(k_d\) are a comparison measure, not assumed in advance
to sum to one.

## 3. Why the error is an exact floor deficit

Let \(\Psi(W,y)\) count the positive \(y\)-smooth integers at most
\(W\), and take it to be zero for \(W<1\). The arithmetic mass at a
\(y\)-rough \(d\) is \(\Psi(x/d,y)/\lfloor x\rfloor\).
Replacing \(\lfloor x\rfloor\) by \(x\) changes the whole measure by at
most \(1/x\) in \(L^1\). On the squarefree set compare (5) to
\(b_d=\Psi(x/d,y)/x\); the omitted mass and the preceding change
are \(O_B(t^{-B})\). Total variation of probabilities equals either
one-sided deficit. The sum of \((k_d-b_d)_+\) therefore computes the
desired TV to the same error.

Put \(z=\log(x/d)\). When \(0\le z<t\), every integer at most
\(x/d=e^z<y\) is \(y\)-smooth, and \(\rho(z/t)=1\). The deficit is
exactly \(\{x/d\}/x\). At \(z=t\) the same floor identity holds, but
including its single possible \(d\) contributes at most \(1/x\).

For the other \(d\), take \(U=C_B\log t\) with a sufficiently large
constant. The Saias estimate, in the form (1.7) in Tenenbaum's
author version, applies to \(W=e^z\) when \(t\le z\le U t\).
It replaces \(\Psi(W,y)/W\) by \(\Lambda(W,y)/W\) with relative
error \(O_B(t^{-B})\), or arbitrarily more powers if desired:
\(t\) exceeds every fixed power of \(\log\log W\) in this range,
and the stated relative error is stretched exponential in \(t\).
The total arithmetic mass being at most one, this replacement costs
\(O_B(t^{-B})\) after summing the \(1/d\)-weighted errors.
Now set \(F(r)=\lfloor r\rfloor/r\), \(H(r)=1-F(r)\) for \(r\ge1\).
For \(f(r)=\rho(\log(W/r)/t)\), \(1\le r\le W\), the
Lebesgue–Stieltjes description of \(\Lambda(W,y)/W\) and integration
by parts give
\[
 \frac{\Lambda(W,y)}{W}
  =\int_{1^-}^{W} f(r)\,dF(r)
  =\rho(z/t)-H(W)+\int_1^W H(r)f'(r)\,dr .
\]
The last integral is nonnegative because \(H\ge0\) and \(f\) is
nondecreasing. This uses the right-continuous convention at integer
\(W\); the jump there is included. Thus the only possible remaining
deficit is bounded by \(d^{-1}H(W)\le d^{-1}e^{-z}\).
These bounds sum to \(O(e^{-t})\) for \(z\ge t\): for example
\(d^{-1}e^{-z}=1/x\) and there are at most \(x/y\) such integers.

For \(z>Ut\), it suffices to bound the tail of the nonnegative
comparison measure (5). The classical rough-number bound
\(\Phi(W,y)\ll W/t\) for \(W\ge y\) gives
\[
 \sum_{\substack{d>1,\ P^-(d)>y\\a\le\log d<a+1}}\frac1d\ll 1/t
\]
uniformly in the real number \(a\): if the interval can contain such
a \(d\), its upper endpoint in integer units exceeds \(y\).
Divide \(z\) into unit intervals and use the exponential bound for
\(\rho\). The total tail is \(O(e^{-cU})\), including the possible
\(d=1\) atom. Values \(z<0\) contribute neither a deficit nor mass.
This proves (1) for squarefree \(d\). Adding the non-squarefree rough
integers to the displayed sum changes it by at most
\(\sum_{p>y}1/p^2=O(1/y)\), even without evaluating fractional
parts. The bounds hold for sufficiently large \(t\), depending only
on \(B\); increasing constants covers bounded \(t\). The same
exclusions prove the assertion for radicals.

## 4. The uniform leading term

De Bruijn's estimate for \(\Phi(W,y)\) gives
\(\Phi(W,y)/W=\omega(\log W/t)/t+O_\epsilon(t^{-2})\) when
\(\log W/t\ge1+\epsilon\). To see the uniformity, in the integrated
Buchstab main term replace \(\omega(v)\) by its endpoint value; its
Lipschitz bound costs \(O(t^{-2})\), and the remote endpoint costs
\(O(e^{-\epsilon t}/t)\). The PNT error there is smaller than
any fixed logarithmic power. This follows from the original de Bruijn
estimate or from the equivalent formula recorded in Fan, (1.6).

For any fixed \(0<\delta<1\), uniformly for \(u\ge1+\epsilon\) and
\(v\in[\delta,1]\),
\[
 \frac1x\Phi(xv,y)
 =\frac{v\,\omega(u)}{t}+O_{\epsilon,\delta}(t^{-2}).
\]
Approximate the bounded Riemann-integrable function \(v\mapsto\{1/v\}\)
on \([\delta,1]\) by upper and lower step functions and use these
distribution functions at the endpoints. The omitted part below
\(\delta\) costs \(O_\epsilon(\delta/t)\) by the global rough bound
for all sufficiently large \(t\); the imposed cutoff \(d>x/y\) lies
below \(\delta x\) by then. Letting \(\delta\) tend to zero and
using the uniformity above gives (2), since
\[
 \int_0^1\{1/v\}\,dv
 =\sum_{j\ge1}\left(\log(1+1/j)-\frac1{j+1}\right)=1-\gamma.
\]
The standard Buchstab limit is \(\omega(u)\to e^{-\gamma}\);
also \(\omega(u)\ge1/2\) for \(u\ge1\) directly from its integral
recursion. This proves the claimed sharp order throughout the stated
range, without asserting it for cutoffs arbitrarily close to \(x\).

## 5. Unrounded counts at arbitrary finite panels

For \(m\ge1\) and \(t_j\in[\log2,L]\), compare the vector of counts
\(\#\{i:LV_i>t_j\}\) with the vector counting prime factors of
\(N_x\) above \(e^{t_j}\), or instead above \(N_x^{t_j/L}\).
Both comparisons have the uniform bound, for any fixed \(A>0\),
\[
 d_{\rm TV}\ll_A \frac{1+m}{L}
                           +\sum_{j=1}^m t_j^{-A}. \tag{6}
\]
Prime factors may be counted with or without multiplicities.
In particular for fixed \(\delta>0\) and \(t_j\ge L^\delta\) one
can take the bound \(O_\delta((1+m)/L)\). This controls the entire
joint distribution, not merely a fixed rank, and holds for panels
whose dimension grows with \(x\). For cutoffs common to all
\(n\le x\), (1) gives the additional bound
\(O_A(1/\min_j t_j+\sum_j t_j^{-A})\) by projecting the prime
mesh and bounding the mismatch between a cutoff and its mesh
boundary using (3) and the first factorial intensity.

For (6), use the **different**, coupled variable \(M_x\) of
Haddad–Koukoulopoulos, Section 2 and Proposition 2.4. In GEM
order let \(Z=L G_1\) be the first stick, uniform on \((0,L)\).
All remaining sticks are \((L-Z)W_i\) in log units, where
\(W\) is an independent GEM sequence. Quantizing those sticks gives
the product \(J\) of their cells. Their construction chooses an
extra prime \(P\le x/J\) with probability proportional to \(\log p\),
or \(P=1\) if \(x/J<2\); \(M_x=JP\) can be coupled to \(N_x\) with
failure \(O(1/L)\). No other coupling of the first stick is assumed.

Uniformly conditional on \(Z\), \(|Z-\log(x/J)|\) is bounded by
the aggregate quantization displacement of the other sticks, which
has an exponential moment bounded uniformly by their Lemma 2.3
applied with logarithmic parameter \(L-Z\). Conditional on the
sticks, the gap \(\max(0,\log(x/J))-\log P\) itself has
exponentially decaying tail: for \(x/J\ge2\), use
\(\theta((x/J)e^{-d})/\theta(x/J)\ll e^{-d}\), and for \(x/J<2\)
the gap is bounded. It follows that
\(\Pr(|Z-\log P|>d\mid Z)\ll e^{-cd}\), uniformly. Integrating this
conditional tail over \(Z\) shows that an individual cutoff is
crossed by the first-stick replacement with probability \(O(1/L)\).

For the other sticks a cutoff can be crossed by rounding only in
the \(O_A(t_j^{-A})\) neighborhood of the cutoff from (3); use
the first factorial intensity. On success \(M_x=N_x\), a
prime-power cell above the smallest cutoff that is not prime
implies \(p^a\mid N_x\), \(p^a>\exp(\min_j t_j)\); this costs
\(O(\exp(-\min_j t_j/2))\) as above. Repetitions above the smallest
cutoff are still negligible. A union bound gives the absolute
threshold version of (6).

For the adaptive version, on
\(r\le\log(x/N_x)<r+1\), \(r\) a nonnegative integer, only primes
in \((e^{t_j(1-(r+1)/L)},e^{t_j}]\) can cross the \(j\)th cutoff
under this change. Up to \(r+1\le L/2\), the reciprocal-prime sum
over this interval is
\(O_A((r+1)/L+t_j^{-A})\), by strong Mertens and the log ratio of
the two endpoints. The probability of divisibility by any such \(p\)
and \(N_x\le xe^{-r}\) is at most
\(xe^{-r}\sum_p 1/p\,/\,\lfloor x\rfloor\), by exact counting
multiples. Sum over \(r\). The excluded integers below \(e\sqrt x\)
give \(O(x^{-1/2})\) once for the whole panel. This proves (6).

There is a sharp difference in the first-order bias of the two
normalizations even in a one-bit count. Fix \(\alpha\in(1/2,1)\).
A count above either cutoff is at most one. Its Poisson–Dirichlet
success probability is \(-\log\alpha\). At the absolute cutoff
\(x^\alpha\), its arithmetic probability is
\(-\log\alpha-(1-\gamma)/L+o(1/L)\) by strong Mertens and the
floor deficit over primes \(p>x^\alpha\). The prime number theorem
on each macroscopic interval, followed by truncation near zero,
gives \(L/x\) times this fractional-part sum tending to
\(\int_0^1\{1/v\}dv\), as in Section 4.
At the adaptive cutoff \(n^\alpha\), the additional contributing
pairs are exactly the multiples \(pm\), \(p\le x^\alpha\), with
\(m<p^{1/\alpha-1}\); no two such primes can contribute to the
same integer. By partial summation and the prime number theorem,
their number is \(x/L+o(x/L)\), the floor/strict-endpoint error
being \(O(\pi(x^\alpha))=o(x/L)\). Hence the adaptive probability
is \(-\log\alpha+\gamma/L+o(1/L)\).
In particular a smaller uniform \(o(1/L)\) bound for all panels
is not possible even for \(m=1\).

## Source and novelty check

- [Haddad–Koukoulopoulos, JEP 12 (2025), §§2, 4 and App. A](https://jep.centre-mersenne.org/articles/10.5802/jep.317/)
  supplies the mesh, quantitative log-distance coupling and the
  extra-prime construction. The main comparison here uses **no**
  extra prime: the claim is the sharp TV mass deficit for the
  uncorrected mesh law, not a restatement of their Wasserstein rate.
  [Haddad, arXiv:2512.13669](https://arxiv.org/abs/2512.13669)
  compares certain unquantized events via boundary estimates and
  applies this to the presence of a divisor in an interval.
- [Arratia–Barbour–Tavaré, CPC 8 (1999), Theorem 3.1](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT99a.pdf)
  and Corollary 3.1 provide the scale-invariant conditioning description used in (4).
  The related small-component TV comparison described in
  [ABT, Notices AMS 44 (1997), pp. 909–910](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT97.pdf)
  compares the arithmetic prime multiset to independent geometric
  counts, not a quantized \(\operatorname{PD}(1)\) multiset above
  the cutoff. Their discussion explicitly distinguishes continuous
  and discrete spaces. An Arratia–Stark manuscript is cited there;
  a publicly readable full text was not located in the source check.
- [Tenenbaum, QJM 51 (2000), (1.4)–(1.7), author version](https://tenenb.perso.math.cnrs.fr/PPP/Billingsley.pdf)
  already gives sharp uniform results for *fixed* ranks and reports
  the [Saias estimate](https://doi.org/10.1016/0022-314X(89)90099-1)
  used above. The relative rare-event result for a fixed rank is not
  claimed as new here. The comparison is at the level of the joint
  law, with an identified signed source of first-order TV loss.
- For the rough count use [de Bruijn (1950), original paper](https://people.clas.ufl.edu/alladik/files/de-bruijn-on-the-number-of-uncancelled-elements-in-the-sieve-of-eratosthenes-1950.pdf),
  or [Fan, (1.6)](https://arxiv.org/abs/2306.03347).
  The branch's preceding large-prime-count note addresses
  fixed-power limiting likelihood ratios and a fixed-count
  asymptotic; neither is used or re-proved here.
