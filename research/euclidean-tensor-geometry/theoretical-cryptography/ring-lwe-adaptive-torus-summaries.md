# Adaptive low-rank torus summaries of a supplied ring forward law

A forward law may differ strongly from its simple product reference, even while **every** low-rank integer torus projection of it is close to the corresponding projected reference. The comparison holds multiplicatively and survives adaptively choosing the integer projections after seeing earlier replies. The odd-prime and binary ring ensembles have different concentration of the resulting error exponent. The analysis is purely a comparison of two known laws and a restricted class of mathematical summaries.

## 1. Model and results

Let \(q\) be a fixed odd prime or \(q=2\), fix \(1\le k<\ell\), and let \(n\) grow through powers of two. Put \(R=(\mathbb Z/q)[X]/(X^n+1)\) and \(N=\ell n\). The public matrix \(A\in R^{\ell\times k}\) has independent uniform entries. At fixed \(A\), the prescribed law \(P_A\) on \(\mathbb T^N=(\mathbb R/\mathbb Z)^N\) is that of
\[
          Y=AS/q+E\pmod1 ,
\]
where the stipulated input \(S\) is uniform on \(R^k\), and the noise coefficients are independently drawn with the common wrapped heat kernel \(f_t(y)=\sum_{j\in\mathbb Z}e^{-t j^2}e^{2\pi i j y}\). We compare to \(G=\bigotimes_{i=1}^N g_t\) with \(g_t(y)=f_{q^2t}(q y)\), the coordinatewise uniform grid shift followed by the same noise. The time \(t\) lies in a fixed compact interval \(0<t_0\le t\le t_1\). The reference is generally not Haar.

A torus summary is \(DY\bmod1\) for any integer matrix \(D\), possibly chosen from the complete public design, with arbitrarily large entries and arbitrarily many rows; its rank means real matrix rank. An adaptive transcript asks integer scalar torus queries one at a time, each chosen as a measurable function of previous torus replies, public data and independent randomization. Require that the integer rows on every path have joint rank at most \(r\). A finite path can be of a variable length, and no cap on the number of rows other than finiteness on each path is needed. Arithmetic interpretations other than integer torus homomorphisms are not included.

* **Odd prime.** There are constants \(\kappa,c>0\) such that, except on a design event of probability \(e^{-c n}\), every rank-\(\kappa n\)-or-less summary, and every such adaptive transcript, has its law under \(P_A\) between \(1-e^{-c n}\) and \(1+e^{-c n}\) times its law under \(G\), in measure order.
* **Binary.** For every \(0<\eta\le\eta_0\) the analogous assertion at rank at most \(\kappa\eta n\) has multiplicative error \(e^{-c\eta n}\), outside a design event of probability at most \(C e^{-c/\eta}\). In particular \(\eta=1/\log n\) gives error \(e^{-\Omega(n/\log n)}\) on all these transcripts with probability tending to one. In contrast, for \(q=2\) no deterministic exponent \(c_*>0\) can give TV at most \(e^{-c_*n}\) simultaneously on all rank-one torus summaries with design probability tending to one.
* These uniform comparisons need not imply closeness of the original laws. Let \(C(t)=\log q-H(J\mid U)\), with \(J=\lfloor qE\rfloor\bmod q\), \(U=qE\bmod1\) for one scalar error. If \(\ell C(t)-k\log q\) exceeds a fixed positive constant, then the full TV between \(P_A\) and \(G\) is at least \(1-e^{-\Omega(n)}\) for **every** public design. There are finite positive heat times with this margin: \(H(J\mid U)\to0\) as \(t\downarrow0\), by the explicit prediction argument below.

In particular, once the rank condition holds, any downstream statistical functional of a specified transcript may use the explicit product model instead at the stated TV error, even for a dense adaptively selected integer torus map. This is not a statement about arbitrary real observations, nonlinear maps, or computational difficulty of general Ring-LWE.

## 2. A deterministic projection inequality

Write \(\mathcal K_A=\{v\in\mathbb Z^N: A^*(v\bmod q)=0,\ v\bmod q\ne0\}\), where \(A^*\) is the coefficient adjoint, i.e. ring transpose with \(X\) replaced by \(X^{-1}\). Suppose
\[
                                 \|v\|_2^2\ge L \quad (v\in\mathcal K_A).   \tag{1}
\]
Let \(\Theta(s)=\sum_{j\in\mathbb Z}e^{-s j^2}\) and \(g_*=\inf_{t_0\le t\le t_1,\ y\in\mathbb T}g_t(y)>0\). For every integer torus map \(D\) of rank \(d\), its image \(H=D\mathbb T^N\) is a connected compact subtorus. With densities relative to Haar on \(H\),
\[
 \left\|\frac{d(D_\#P_A)}{d(D_\#G)}-1\right\|_\infty
                     \le e^{-t_0 L/2}\left(\frac{\Theta(t_0/2)}{g_*}\right)^d.
                                                                             \tag{2}
\]
This bound is simultaneous over all \(D\), with no dependence on their coefficient sizes or the number of rows.

To prove it, the characters of \(H\) pull back injectively to a rank-\(d\) sublattice of \(\mathbb Z^N\) contained in the real span of the rows of \(D\). Equivalently use Smith normal form on \(D\); independent integer characters on its image extend to ambient torus characters. On a character with pullback \(v\), the coefficient of the difference \(D_\#P_A-D_\#G\) is zero unless \(v\in\mathcal K_A\), and in that case it is \(e^{-t\|v\|^2}\). This is because averaging a character over either uniform grid domain is exactly its annihilator indicator. The Fourier sum converges absolutely. Indeed choose \(d\) ambient coordinate pivots for the pullback real span, so projection there is injective, sends integers to integers, and can only shorten Euclidean length. Hence the sum of \(e^{-t_0\|v\|^2/2}\) over the pullback lattice is at most \(\Theta(t_0/2)^d\). Use (1) on the other half of the exponent to bound the absolute projected density difference relative to Haar.

For the denominator, choose \(d\) original input coordinates whose column images span the real image of \(D\). Their \(d\) scalar \(G\)-densities dominate \(g_*^d\) times product Haar. Their torus map surjects onto \(H\): its image is a connected subgroup with the same tangent span and hence the same dimension. Its pushforward of Haar is therefore Haar on \(H\). Convolution by the remaining independent \(G\) coordinates preserves the bound. This gives a pointwise lower bound \(g_*^d\) for the reference density on \(H\), completing (2). The proof also handles redundant rows without incorrectly treating a singular law as a density on the entire ambient output torus.

## 3. The adaptive transfer uses measure domination, not a union bound

Fix the public design on which (2) holds with \(\epsilon\) at the stipulated rank, and fix the independent randomness of a querying procedure. For each possible finite sequence of queried integer rows, collect them in a matrix \(D\). There are only countably many such sequences. The set of their possible reply vectors consistent with this exact sequence and the procedure's stop rule is a measurable subset of the corresponding output torus. Indeed each prescribed query choice can be checked by substituting the previous replies as input to its measurable rule. A reply vector from the actual input gives this sequence and falls in an output event if and only if \(DY\) lies in the corresponding consistency set intersected with that event. This equivalence follows by induction on the query positions, including the stopping decision.

Apply \((1-\epsilon)D_\#G\le D_\#P_A\le(1+\epsilon)D_\#G\) on each such set. Sum over the countable disjoint transcript-branch events, and then integrate the independent randomness. The same measure domination holds for the entire transcript, and therefore after any fixed measurable postprocessing of it. An additive TV bound on each fixed projection alone would not justify this argument: summing the resulting additive errors over the branches could be invalid. The relative bound is the operative ingredient.

## 4. Odd and binary weighted support bounds

For a given nonzero residue tuple \(u\in R^\ell\), let \(I(u)\) be the ideal generated by its entries. The event \(A^*u=0\) has probability \(|I(u)|^{-k}\), since each of its \(k\) independent ring equations is an additive uniform map onto \(I(u)\). Any integer lift of \(u\) has squared length at least the coefficient support size of \(u\). It thus suffices to exclude small nonzero residue supports.

For fixed odd prime \(q\), the factors of \(X^n+1\) have degree \(\operatorname{ord}_{2n}(q)\ge c_q n\) for a constant \(c_q>0\), by the repeated-squaring valuation formula (or the [fixed-base construction](ring-lwe-critical-product-mixtures.md)). Each nonzero ideal has size at least \(q^{c_q n}\). The number of nonzero coefficient vectors of support at most \(\eta n\) is bounded by
\[
          \exp\!\big(\ell n\,h_2(\eta/\ell)+\eta n\log(q-1)\big)
\]
for sufficiently small \(\eta>0\), using the usual entropy bound for a binomial sum. Taking \(\eta\) small in terms of the fixed parameters makes this count times \(q^{-k c_q n}\) at most \(e^{-c n}\). Thus (1) with \(L=\eta n\) holds with exponentially high probability. In (2), \(d\le\kappa n\) absorbs the theta and reference factors for a small enough \(\kappa\), and §3 proves the odd assertion.

At \(q=2\), write \(z=X+1\), so \(R=\mathbb F_2[z]/z^n\). An ideal of dimension \(j\) is \(z^{n-j}R\). If \(D_0\) is the smallest power of two at least \(j\), then
\[
       z^{n-D_0}=\sum_{h=0}^{n/D_0-1}X^{h D_0}
\]
in \(\mathbb F_2[X]\), as seen by multiplying by \(X^{D_0}+1\). Every vector in \(z^{n-j}R\) is therefore the repetition, \(n/D_0\) times, of a block of \(D_0\) coefficients. A nonzero row tuple with support at most \(\eta n\) must have \(D_0\ge1/\eta\), and its \(\ell\) base blocks have at most \(\eta D_0\) nonzero coefficients in total. There are at most \(\exp[\ell D_0 h_2(\eta/\ell)]\) such tuples for this \(j\). With \(D_0\le2j\) and \(\eta_0\) small, multiplying by \(2^{-kj}\) gives at most \(e^{-c' j}\). Necessarily \(j\ge1/(2\eta)\), so summing over \(j\) gives \(C e^{-c/\eta}\). Insert \(L=\eta n\) in (2) to get the binary conclusion and again apply §3.

The failure of a fixed deterministic exponential rate for binary rank-one summaries can also be seen exactly. For a fixed dyadic \(D_0\) and \(n\ge D_0\), take a specified coefficient character vector \(v\) that is the above repeated block with just one initial one in the first row, zero in the other rows. Its norm squared is \(n/D_0\); modulo two its ideal has dimension \(D_0\). With probability \(2^{-kD_0}\) over \(A\) this character has nonzero coefficient difference \(e^{-t n/D_0}\) between the two laws. For the rank-one projection \(v\cdot Y\bmod1\), TV is at least half this coefficient difference, by testing against a modulus-one circle character. Given any \(c_*>0\), choose fixed \(D_0>2t_1/c_*\). For all sufficiently large \(n\), the difference on this positive-probability design event strictly exceeds \(e^{-c_* n}\) in TV. This does not contradict the asserted growing-\(1/\eta\) probability bound.

## 5. Full-law separation in the same experiment

For each phase vector \(\phi\) the full error-digit law \(K_\phi\) is a product. At the actual noise draw its log mass is \(-\ell n H(J\mid U)+o(n)\), with exponential tails for deviations by any fixed positive multiple of \(n\), by concentration of bounded scalar conditional surprisal. More explicitly, if \(\Delta=\ell C(t)-k\log q\ge\Delta_0>0\), the true error digit has
\[
                 q^{(\ell-k)n}K_\phi(J)>e^{\Delta_0 n/2}
\]
outside probability \(e^{-\Omega(n)}\). At those phases, there can be at most \(q^{(\ell-k)n}e^{-\Delta_0 n/2}\) atoms above this cutoff. The union of all their translates by the supplied grid image has cardinality at most \(q^{\ell n}e^{-\Delta_0 n/2}\), regardless of \(A\). It captures all the true noise events just estimated and has that exponentially small conditional mass under the uniform-digit reference. Integrate over the shared phase law. This yields the asserted lower bound for the full TV, without an assumption that large squared-density error means large TV.

The small-heat inequality needed to choose a strictly separated example follows by guessing the grid digit closest to zero at each phase \(u\). If the signed scalar noise representative satisfies \(|E|<1/(2q)\), this guess is correct, a probability tending to one as \(t\downarrow0\). If the guess error is \(\epsilon\), the conditional digit entropy is at most \(h_2(\epsilon)+\epsilon\log(q-1)\), by splitting on whether the guess was correct. Thus \(\ell C(t)\to\ell\log q> k\log q\).

The earlier [declared torus projection density theorem](ring-lwe-declared-projection-theta-evaluation.md) computes a fixed-dimensional projection to relative precision for each given design. The new result is instead the same product substitution for **every** low-rank integer homomorphism at once, including adaptive exact (not additionally noised) replies, together with the binary exponent difference. It uses the usual Fourier annihilator viewpoint as in [the classical code/lattice smoothing literature](https://arxiv.org/abs/2205.10552), but does not substitute an assertion about noisy coordinate-degree tests for actual transcript measure domination. The data in the model are known laws, there is no deployed parameter or system, and the claims neither construct a recovery procedure nor constrain arbitrary computation.
