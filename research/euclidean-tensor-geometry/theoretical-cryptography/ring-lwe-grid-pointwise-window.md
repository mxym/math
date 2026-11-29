# Sharp phase-preserving uniform approximation for a fixed number of wrapped ring rows

We study the already specified forward mixture with uniform input and independent uniform public ring rows. The organizing quantity is the maximum **relative** density error against the product law that keeps the actual fine grid phase. It has a sharp pointwise transition at fixed heat time, even though total variation is already small in this window. Modulus two has a genuinely random limiting multiplicative factor; fixed odd moduli, including composite moduli, do not.

This is a uniform approximation result for a known forward distribution. It is not a method to infer an unknown input, and its reference is not the full uniform response of decisional Ring-LWE. The proof does not use or address any deployed parameters.

## 1. Model and result

Let \(q=2\) or let \(q\ge3\) be a fixed odd integer. Let \(n\) tend to infinity through powers of two, put \(R_n=(\mathbb Z/q)[X]/(X^n+1)\), and fix \(\ell\ge2\). Draw \(A_i\) independently and uniformly in \(R_n\). At each fixed design \(A\), the **given** forward density \(F_{A,t}\) on \(\mathbb T^{N}\), \(N=\ell n\), is the law of
\[
             (A_1S,\ldots,A_\ell S)/q+E \pmod{\mathbb Z^N},
\]
where the input prior \(S\) is uniform on \(R_n\) and the entries of \(E\) are independent copies of \(f_t(y)=\sum_{k\in\mathbb Z}e^{-tk^2}e^{2\pi i k y}\). All vectors use the coefficient grid. Set
\[
 g_t(y)=q^{-1}\sum_{j=0}^{q-1}f_t(y-j/q)=f_{q^2t}(qy),\qquad
 G_t=g_t^{\otimes N},\qquad \Theta(t)=f_t(0).
\]
Our reference \(G_t\) is generally not Haar. Define \(D_A(t)=\|F_{A,t}/G_t-1\|_\infty\),
\[
 U_n(t)=q^{-n}\left(\frac{\Theta(t)}{\Theta(q^2t)}\right)^N,\qquad
 M_A=\begin{cases}1& q\text{ odd},\\
 |\ker(s\mapsto(A_1s,\ldots,A_\ell s))| & q=2.
 \end{cases}
\]

**Theorem.** For every compact \(I\subset(0,\infty)\), uniformly for \(t\in I\),
\[
 \mathbb E_A|D_A(t)-M_AU_n(t)|
 \le C_{q,\ell,I}\,\frac{(\log n)^{3/2}}{\sqrt n}\,(1+U_n(t)).       \tag{1}
\]
In fact, for every design (and every \(q\ge2\), without any asymptotic),
\[
 D_A(t)=F_{A,t}(0)/G_t(0)-1.                                      \tag{2}
\]
There is a unique \(t_*>0\) with \(\ell\log[\Theta(t_*)/\Theta(q^2t_*)]=\log q\). Let \(\kappa=-\ell\,\frac{d}{dt}\log[\Theta(t)/\Theta(q^2t)]_{t=t_*}>0\). If \(n(t-t_*)\to u\in\mathbb R\), then \(D_A(t)\to e^{-\kappa u}\) in \(L^1\) for odd \(q\). At \(q=2\), its difference from \(2^{K_n}e^{-\kappa u}\) tends to zero in \(L^1\), where
\[
 \Pr(K_n\ge r)=2^{-\ell r}\quad(0\le r\le n).
\]
Consequently the binary limiting law is \(2^K e^{-\kappa u}\) with \(K\) geometric on \(\mathbb Z_{\ge0}\) and survival probabilities \(2^{-\ell r}\). At each fixed \(t>t_*\), \(\mathbb E D_A(t)\le e^{-c n}\) for odd \(q\), and \(\mathbb E D_A(t)\le e^{-c\sqrt n}\) for \(q=2\), for sufficiently large \(n\) and some \(c>0\). At each fixed \(t<t_*\), \(D_A/U_n-M_A\to0\) in \(L^1\).

Thus on the large-heat side, with probability tending to one faster than any inverse power, the product reference evaluates the completely specified forward density at **all** supplied points to any fixed inverse-polynomial relative accuracy. This is a forward evaluation statement, not an algorithm for arbitrary accuracy below the approximation floor or a computational theorem about search or decision.

## 2. Why the relative maximum is at the origin

For an arbitrary additive subgroup \(C\le(\mathbb Z/q)^N\), replace the shift \(AS\) by a uniform element of \(C\). Write a scalar response as \((j+u)/q\) with \(j\in\mathbb Z/q\), \(u\in[0,1)\). The grid shift leaves \(u\) unchanged. Conditional on \(u\), the noise digit law \(p_u(j)\) is proportional to \(f_t((j+u)/q)\); Poisson summation identifies it as the reduction of an integer Gaussian with exponent \(-a(k+u)^2\), \(a=\pi^2/(q^2t)\). At \(u=0\),
\[
        \widehat p_0(r)=
       \frac{\sum_{k\equiv r\ (q)}e^{-tk^2}}{\Theta(q^2t)}>0.       \tag{3}
\]

We need a phase-uniform comparison rather than the usual unnormalized theta maximum. For \(a>0\), the characteristic function of \(D_{\mathbb Z,h,a}\), with mass proportional to \(e^{-a(k-h)^2}\), satisfies
\[
 |\mathbb E_h e^{i\omega k}|
       \le |\mathbb E_0 e^{i\omega k}| \qquad(h,\omega\in\mathbb R). \tag{4}
\]
Indeed, let \(k,k'\) be independent at center \(h\), and let \(d=k-k'\). By completing the square, its weight is \(e^{-ad^2/2}\) times \(Z_h(2a)\) for even \(d\), and times \(Z_{h-1/2}(2a)\) for odd \(d\), where \(Z_z(v)=\sum_j e^{-v(j-z)^2}\). The ratio \(Z_{h-1/2}/Z_h\) is minimized at \(h=0\): by Poisson and the Jacobi product, \(Z_z\) is strictly decreasing in \(z\in[0,1/2]\), periodic and even. The normalized cosine expectation for even \(d\) is \(\theta_3(\omega,e^{-2a})/\theta_3(0,e^{-2a})\); for odd \(d\) it is \(\theta_2(\omega,e^{-2a})/\theta_2(0,e^{-2a})\). The first is positive and at least the absolute value of the second, by [Jacobi's identity 20.7.4](https://dlmf.nist.gov/20.7.E4). Thus \(\mathbb E_h\cos(\omega d)=|\mathbb E_h e^{i\omega k}|^2\) is maximized by minimizing the odd weight. This proves (4).

Finite Fourier inversion for each fixed phase vector expresses \(F_{A,t}/G_t-1\) as a sum over \(r\in C^\perp\setminus\{0\}\), with coefficients \(\prod_j\widehat p_{u_j}(r_j)\) and phases of modulus one. Bound each by (4). At the all-zero response, every term reaches this bound with positive sign by (3). The original ratio is continuous; hence (2) also gives its essential supremum. In particular even after dividing out the nonuniform phase, the maximum is the sum of the positive Fourier weights, not just an upper bound. Write it as
\[
 H_A(t):=\Theta(q^2t)^N D_A(t)
   =\sum_{\substack{v\in\mathbb Z^{N}\\ 0\ne v\bmod q\in C^\perp}}
                e^{-t\|v\|^2}.                                  \tag{5}
\]
Let \(B(t)=q^{-n}\Theta(t)^N\), so \(B(t)/\Theta(q^2t)^N=U_n(t)\). Evaluating the original mixture at zero, every grid input in the kernel contributes \(\Theta(t)^N\) before the averaging factor \(q^{-n}\). Dropping all the other positive terms gives
\[
                 H_A(t)\ge M_A B(t)-\Theta(q^2t)^N.               \tag{6}
\]
This is where the finite kernel enters; there is no inversion of \(A\).

## 3. Odd fixed moduli: an exponential proper-ideal gap

Throughout this section the moduli are fixed odd, allowed composite. Write \(V\) for a row of \(n\) independent integers with weights \(e^{-tv^2}/\Theta(t)\), subsequently reduced mod \(q\). For a Fourier tuple \(v=(v_1,\ldots,v_\ell)\), the probability over \(A\) that it annihilates \(C=\operatorname{im}(A)\) equals
\[
                 |J(v)|^{-1},\qquad J(v)=\sum_i R_n(v_i\bmod q).   \tag{7}
\]
The adjoint of negacyclic multiplication uses the involution \(X\mapsto X^{-1}\); the sum of the resulting independent uniform ideal elements is uniform on the generated ideal. The formula is valid even when the public image has a nontrivial kernel.

For every nonzero proper ideal \(J\), set \(r_J=\log |R_n/J|\) and \(L(t)=\log[\Theta(t)/\Theta(q^2t)]\). We show a uniform gap:
\[
       \log\Pr(V\in J)\le -\frac{r_J}{\log q}\,L(t)-c n.           \tag{8}
\]
First work in a qualifying fixed base ring \(R_{n_0}\). In the additive group \(R_{n_0}/J_0\), order the columns \(c_j=X^j\bmod J_0\), write \(G_j=\langle c_0,\ldots,c_{j-1}\rangle\), and let \(d_j\) be the size of the new cyclic factor upon adding a column. Each \(d_j\mid q\) and \(\sum_j\log d_j=\log|R_{n_0}/J_0|\). To get zero in the group, reveal digits in reverse order; at each step one residue class modulo \(d_j\) is required, or the desired residual is already impossible. The maximum integer Gaussian class mass modulo \(d_j\) is \(\Theta(d_j^2 t)/\Theta(t)\). It is unique at the zero class when \(d_j>1\), by the positive Fourier series on the circle for a shifted Gaussian mass after Poisson.

The function \(s\mapsto \log\Theta(e^s)\) is strictly convex. A direct check writes its second derivative as \(t[t\,\operatorname{Var}(k^2)-\mathbb E k^2]\) in the \(e^{-tk^2}\) law. For \(t\ge\pi\), \(\mathbb E k^2\le2\sum_{k\ge1} k^2(1/20)^k<1/8\) and \(\operatorname{Var}(k^2)\ge \mathbb E k^2(1-\mathbb E k^2)\). The other half follows by \(\Theta(t)=\sqrt{\pi/t}\Theta(\pi^2/t)\). Consequently
\[
 \log \Theta(d_j^2t)-\log\Theta(t)
     \le -\frac{\log d_j}{\log q}\,L(t),
\]
strict if \(1<d_j<q\). If all \(d_j\in\{1,q\}\), the columns paying \(q\) form a basis of a product of \(q\)-cyclic factors. A nonzero proper ideal implies at least one nonpivot column, and it is nonzero because \(X\) is a unit. After conditioning on nonpivot digits, the pivot part has product class probabilities, with unique peak at zero in the quotient. The nonpivot sum takes a nonzero value with positive probability by full support; averaging therefore strictly lowers the probability at zero compared with the pivot peak.

To pass from the base ring to all \(n=n_0 h\), take \(n_0\) sufficiently large dyadic, depending only on \(q\). For each odd \(p\mid q\), every irreducible factor of \(X^n+1\) mod \(p\) has degree \(\operatorname{ord}_{2n}(p)=h\operatorname{ord}_{2n_0}(p)\). The eventual doubling follows by lifting the valuation of \(p^{2^j}-1\): for \(j\ge1\) it increases by one under another squaring. Substituting \(X^h\) in each base irreducible factor gives a factor whose roots have order \(2n\), so degree comparison makes it irreducible; the substitution also carries the coprime Hensel factors from mod \(p^e\) to the enlarged ring. Each such local factor ring has ideals \(p^j\): an element is a power of \(p\) times a unit unless zero, by reducing its unique coefficient expansion and using the field residue. CRT at all rational primes and all these factors shows that every enlarged ideal is the extension of one fixed base ideal. The enlarged ring is free over the base, with blocks \(1,X,\ldots,X^{h-1}\) when the base variable is \(X^h\); the extended ideal is the direct sum of \(h\) copies of the base ideal in these coefficient blocks. The block masses multiply. The strict base gaps are uniform on compact heat intervals by finiteness and continuity, proving (8). This same argument also gives a bound independent of \(n\) on the number of ideals.

In (5)–(7), give every nonzero reduced tuple the baseline factor \(q^{-n}\), and then add only the nonnegative excess needed for proper nonzero ideals. The baseline in \(\mathbb E D_A\) is \(U_n-q^{-n}\). For a proper \(J\), the correction is bounded above by
\[
 \frac{(\Theta(t)/\Theta(q^2t))^N}{|J|}\Pr(V\in J)^\ell
            \le e^{-c n}\,U_n^{\log |J|/(n\log q)}.               \tag{9}
\]
The upper bound uses all tuples in \(J^\ell\), not just exact generators. Thus
\[
             |\mathbb E D_A-U_n|\le C e^{-c n}\max(1,U_n).        \tag{10}
\]

## 4. Binary ramification: the mean picks out the kernel factor

For \(q=2\), write \(J_r=(X+1)^r R_n\) (\(0\le r\le n\)). Put \(\alpha=\mathbb E_t(-1)^k\) for the integer Gaussian \(k\), and put \(\beta=(1-\alpha)/(1+\alpha)\); both lie strictly in \((0,1)\). Hence
\[
 p_0=\frac{\Theta(4t)}{\Theta(t)}=\frac{1+\alpha}{2},\quad
 1+\beta=p_0^{-1},\quad
 \frac{\log U_n}{n}=\ell\log(1+\beta)-\log2.
\]
Here \(p_0\) is a scalar residue mass of the integer distribution in (5)–(7), not the conditional digit law \(p_u\) in §2. Let \(P_r=\Pr_t(V\in J_r)\). The binary dual of \(J_r\) is \(J_{n-r}\), as follows from the coefficient pairing and \((X+1)^n=0\). We have
\[
 2^rP_r=\sum_{w\in J_{n-r}}\alpha^{|w|},\qquad
 \frac{P_r}{p_0^n}=\sum_{v\in J_r}\beta^{|v|},                     \tag{11}
\]
where \(|w|\) is Hamming weight. If \(k\le n\) and \(D\) is the least dyadic integer at least \(k\), then \(J_{n-k}\) is a code of words repeating \(n/D\) times a base space of dimension \(k\) and length \(D\). This follows from
\((X+1)^{n-D}=1+X^D+\cdots+X^{n-D}\) in characteristic two, and the dimension of the residual base ideal. Selecting any \(k\) independent coordinates of the base gives, for \(0<x<1\),
\[
             \sum_{v\in J_{n-k}}x^{|v|}\le (1+x^{n/D})^k.         \tag{12}
\]
For \(k=0\) the sum is 1.

For a nonzero reduced tuple with generated ideal \(J_j\), its probability in (7) equals \(2^{j-n}=2^{-n}+\sum_{r=1}^{j}2^{r-1-n}\). Using (5) and removing exactly the all-zero-residue term gives
\[
 \mathbb E D_A=U_n-2^{-n}
       +\sum_{r=1}^{n-1}2^{r-1-n}\bigl(p_0^{-N}P_r^\ell-1\bigr).  \tag{13}
\]
Because \(M_A=2^{K_n}\) with \(K_n=\min_i \nu_{X+1}(A_i)\) capped at \(n\), uniform independent rows give \(\Pr(K_n\ge r)=2^{-\ell r}\). In particular
\[
                  \mathbb E M_A=1+\tfrac12\sum_{r=1}^n2^{-(\ell-1)r}.
\]
This is bounded uniformly in \(n\) for \(\ell\ge2\).

We check that (13) differs from \(U_n\mathbb E M_A\) by at most \(C e^{-c\sqrt n}\max(1,U_n)\). For \(1\le r\le\sqrt n\), (11)–(12) give \(2^rP_r=1+O(e^{-c\sqrt n})\) uniformly, since \(n/D\ge n/(2r)\); the subtraction on these terms costs \(e^{-c n}\). For \(\sqrt n<r\le n/2\), their positive parts are bounded by
\(\frac12 U_n [2^{1-\ell}(1+\alpha^2)^\ell]^r\).
If \(a=(\log U_n)/n\), then
\(\log[2^{1-\ell}(1+\alpha^2)^\ell]\le -a-c\) uniformly on compact heat intervals (use \(\alpha^2<\alpha\)). The terms are thus at most \(\max(1,U_n)e^{-c r}\). In the other half put \(k=n-r\). If \(k\le\sqrt n\), use the second identity of (11) in (13), **retaining** the subtraction by 1, and (12) with \(x=\beta\), giving \(O(e^{-c\sqrt n})\) per term. If \(\sqrt n<k<n/2\), the corresponding term is at most \(\frac12[(1+\beta^2)^\ell/2]^k\); its logarithmic base is at most \(a-c\). This proves the uniform first-moment claim, with constants weakened to absorb the number of terms. It also shows why simply replacing ramification by its average rank would lose the actual limiting random factor.

## 5. The pointwise window from a tilt, not a second moment

We use a positive-weight comparison rather than independence of different Fourier tuples. For \(t\) in a fixed positive compact interval and \(U_n(t)\ge1\), set \(m_t=N\mathbb E_t k^2\). The expected part of \(H_A(t)\) in (5) with energy larger than
\(m_t+C_1\sqrt{n\log n}\), divided by \(B(t)\), is \(O(n^{-3})\) for sufficiently large \(C_1\). To see this, the baseline is exactly bounded by the tail for \(N\) independent integer Gaussian squares, whose uniform exponential moment near zero gives \(n^{-C_2}\) for arbitrarily large \(C_2\) when \(C_1\) is increased. At odd \(q\) the proper-ideal excess divided by \(B(t)\) is exponentially small by (9). At \(q=2\) truncate (13)'s layers at \(r_0=\lceil C_3\log n\rceil\): all \(r>r_0\) contribute \(O(n^{-4})\) by the two-half bounds, choosing \(C_3\) large. For \(r\le r_0\), removing the restriction \(V\in J_r\) from the *tail* only multiplies the independent baseline tail by at most \(2^{r_0}\). The zero-residue tuple remains excluded in every layer; for the near-zero layers their total nonzero mass, including the subtraction used in (13), bounds the tail. This proves the assertion.

Use \(t'=t-\delta\), \(\delta=C_4\log n/n\). Strict log-time convexity in §3 implies that \(L(t)\) is strictly decreasing, with derivative bounded away from zero on a compact interval enlarged a little. The same proof holds for \(q=2\). The limits of \(L\) at 0 and \(\infty\) are \(\log q\) and 0; these also give uniqueness of \(t_*\). If \(U_n(t)<n^{-1}\), the first-moment estimates already imply (1). Otherwise take \(C_4\) so \(U_n(t')\ge n^2\). By (6), the energy cut, and positivity of all weights,
\[
 \frac{H_A(t)}{B(t)}
 \ge \frac{B(t')}{B(t)}e^{-\delta(m_{t'}+C_1\sqrt{n\log n})}
       \left(M_A-U_n(t')^{-1}-\frac{H_A^{\rm tail}(t')}{B(t')}\right).
\]
The prefactor is \(\exp[-O(n\delta^2+\delta\sqrt{n\log n})]\), bounded above by 1 and arbitrarily close to 1 uniformly, because \(\frac{d}{dt}\log B(t)=-m_t\), \(m_t\) decreases, and its derivative is uniformly \(O(n)\). The tail has mean \(O(n^{-3})\). Since \(\mathbb E M_A\) is uniformly bounded, this bounds the expected negative part of \(D_A/U_n-M_A\) by \(O((\log n)^{3/2}/\sqrt n)\). Its signed expectation is exponentially or stretched-exponentially small times \(1+U_n^{-1}\) by §§3–4. Adding twice the negative part gives (1). Taylor expansion yields the window, and the first moments yield the assertions on either fixed side.

For the positive forward evaluation claim, \(G_t\) is a product of one-dimensional positive heat kernels bounded below on a compact heat interval. Fourier series or the Poisson expansion gives each factor to \(P+O(\log N)\) bits in time polynomial in \(P,N\) and the bit lengths of the supplied point and time. The omitted Fourier tail decays as \(e^{-c M^2}\) at truncation index \(M\). A union bound is not required over response points: (2) already controls them simultaneously, and Markov's inequality applies to \(\mathbb E D_A\) on the large-heat side. This does not approximate the likelihood of any unknown input.

## 6. Scope and comparisons

[LPR, *On Ideal Lattices and Learning with Errors over Rings*, §3](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) defines the ring observation model; [PRSD, *Pseudorandomness of Ring-LWE for Any Ring and Modulus*](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) proves a conditional worst-case-to-decision quantum reduction for specified different quantifiers and error families. Neither such a hardness reduction nor an inference algorithm is claimed here. The ordinary (unnormalized) lattice flatness factor and its Poisson bound are classical; see [Ling–Luzzi–Belfiore–Stehlé, §III](https://arxiv.org/abs/1210.6673). [Debris-Alazard–Ducas–Resch–Tillich, §§3–4](https://arxiv.org/abs/2205.10552) use Fourier and average counting to bound total variation for classical random codes/lattice ensembles. [Pathegama–Barg, Theorem 3.3](https://arxiv.org/html/2308.11009) obtain Rényi smoothing capacity including order infinity for their general binary random coding model: after conditioning the phase to zero, the scalar first-order binary rate in this note is the corresponding Bernoulli min-entropy threshold. The random negacyclic design, full phase-preserving supremum, \(1/n\) window and binary random multiplier are separate conclusions. Log-time convexity of \(\Theta\) is known, e.g. [Faulhuber–Steinerberger, “Refined logarithmic convexity for \(\theta_3\)”](https://arxiv.org/abs/1601.02972); we supplied a short proof for the form used.

The earlier fixed-row [grid-resolvability note](ring-lwe-grid-forward-resolvability.md) uses conditional Shannon entropy and an \(n^{-1/2}\) **total-variation** window, not (2) or the present \(n^{-1}\) pointwise window. At the new odd-modulus transition, its mean is already strictly on the smoothed side: (4) and Fourier inversion give \(\max_j p_u(j)\le p_0(0)=e^{L(t)}/q\) in *the §2 conditional digit notation*, and strict positivity gives \(H(J\mid U)>\log q-L(t)\). The [earlier pointwise note](ring-lwe-pointwise-density-transition.md) treats \(e^{-t}=\beta/n\) and a growing number of rows; its unnormalized flatness approximation there is not an origin identity for a nontrivial phase reference. The [binary rank-window note](ring-lwe-ramified-binary-rank-window.md) identifies the rank factor in statistical label success, not the above phase-preserving forward-density window. Equations (4), (8), and the tilt argument here are the additional ingredients. There is no claim for even \(q>2\), non-product coefficient errors, arbitrary probabilistic designs, or a computing bound for general Ring-LWE.

The accompanying checker replays generated finite identities and small numerical phase checks only; it does not replace the asymptotics.
