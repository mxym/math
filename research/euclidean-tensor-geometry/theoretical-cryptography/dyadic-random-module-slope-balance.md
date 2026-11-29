# Uniform determinant-slope balance for random dyadic module lattices

A random ring-module kernel has an exponentially small probability of any excessively dense Euclidean sublattice, after accounting for the determinant scale. The proof uses only a first moment of Gaussian mass, but makes it as small as \(e^{O(n)}\) through exact ideal prefix sizes. It includes every prime-power modulus, both unramified odd primes and the totally ramified even case, and the number of independent module constraints may vary.

## 1. Statement

Let \(n\) be dyadic, \(q=p^a\) a prime power, \(1\le k<\ell\), and \(R_q=(\mathbb Z/q)[X]/(X^n+1)\). Take a \(k\times\ell\) matrix \(A\) with independent uniform entries in \(R_q\). Use the coefficient Euclidean norm and the full lattice
\[
 \Lambda_A=\{\mathbf v\in(\mathbb Z^n)^\ell:A\bar{\mathbf v}=0\text{ in }R_q^k\}.
\]
Here bar denotes reduction modulo \(q\). Put \(\lambda=q^{k/\ell}/(16\ell)\). Then
\[
 \Pr\left\{\exists\,0\ne L\subseteq\Lambda_A:
                    (\det L)^{1/\operatorname{rank}L}<\lambda\right\}
 \le
 \begin{cases}
    e^{1/2-(\log2-1/8)n},&p\text{ odd},\\
    \dfrac{2n}{1-2^{-n}}e^{-(\log2-1/8)n},&p=2.
 \end{cases}                                                     \tag{1}
\]
A bound above 1 may be replaced by 1. The determinant of a lower-rank lattice is in its Euclidean span. In particular, after normalizing the full determinant to one, every sublattice determinant per rank is at least \(1/(16\ell)\) with the same probability, since \([\mathbb Z^{\ell n}:\Lambda_A]\le q^{kn}\). We do not claim exact lattice stability, or that this lower scale is sharp.

For a secondary forward consequence, in the prescribed equal-width wrapped spherical coefficient model with \(\ell\) ring outputs, uniform specified input in \(R_q^k\), and independent uniform public rows, the likelihood density \(F_{A,t}\) has the kernel lattice above as its Fourier support (after transpose and the ring adjoint). On the event in (1) its comparison to Haar is
\[
  \|F_{A,t}-1\|_\infty\le
   \tfrac12\exp[-(t-t_0)\lambda^2]
       \quad(t\ge t_0),\qquad
  t_0=\frac{\pi[10(\log(\ell n)+2)]^2}{\lambda^2}.                \tag{2}
\]
Thus a constant forward evaluator suffices at this explicit broad heat, uniformly over points on good designs. This is not an algorithm for finding the dense sublattice, a secret, or for deciding an unknown sample; nor is the broad heat in (2) a sharp uniformity threshold.

## 2. Two elementary structural reductions

Let \(\Theta_L(s)=\sum_{v\in L}\exp(-\pi\|v\|^2/s^2)\) use a width rather than an inverse width. Let \(\mu(\Lambda)\) be the least value of \((\det L)^{1/\operatorname{rank}L}\) over nonzero sublattices. The minimum is attained by a saturated sublattice: for each rank a bounded covolume gives finitely many possibilities for the primitive exterior product up to sign, and saturation can only lower covolume. For rational spans \(U,V\), with \(\Lambda_U=\Lambda\cap U\), one has
\[
         \det\Lambda_{U+V}\det\Lambda_{U\cap V}
                    \le\det\Lambda_U\det\Lambda_V.
\]
Take a basis for the saturated intersection and extend it in each lattice; after removing the intersection orthogonally, the volume of concatenated bases is no greater than the product of their volumes. Saturating the sum further lowers its determinant. The zero-dimensional determinant is 1. Consequently the sum of two minimum-slope spans is again minimum slope by the dimension identity, so the minimum-slope span of largest rank is unique and invariant under every lattice isometry. This is the first step of [Grayson's canonical filtration](https://www.graysonfamily.org/dan/Papers/ReductionTheoryI.pdf).

Multiplication by \(X\) simultaneously in all \(\ell\) coordinates preserves \(\Lambda_A\) and is a signed orthogonal shift. Its minimal polynomial over \(\mathbb Q\) is the irreducible polynomial \(\Phi_{2n}=X^n+1\). Therefore the canonical least-slope rational span is linear over the degree-\(n\) field \(\mathbb Q[X]/(\Phi_{2n})\). In particular its rank \(d\) is at least \(n\). If \(\mu(\Lambda_A)<s/2\), Poisson summation on this sublattice gives
\[
                  \Theta_{\Lambda_A}(s)\ge s^d/\det L>2^d\ge2^n. \tag{3}
\]
No assumption of independent Archimedean embeddings or spectral control is made.

For the first moment fix a residue tuple \(\mathbf v\) and let \(I(\mathbf v)=\sum_i R_q\bar v_i\). Each public row maps it uniformly onto \(I(\mathbf v)\) (it is a surjective homomorphism onto that ideal), so the chance of \(k\) zero equations is \(|I(\mathbf v)|^{-k}\). For each ideal \(I\), let \(\widehat I=\{v\in\mathbb Z^n:\bar v\in I\}\). Grouping exact ideals, then allowing every vector in \(\widehat I^\ell\), gives
\[
                \mathbb E_A\Theta_{\Lambda_A}(s)
                    \le \sum_{I\unlhd R_q}|I|^{-k}\Theta_{\widehat I}(s)^\ell .
                                                                    \tag{4}
\]
The too-large relaxation in (4) will still suffice for (3). It avoids counting short projective generators or trying to control the first minimum alone. In particular it handles the deterministic vectors in \(q\mathbb Z^{\ell n}\).

## 3. Exact prefix size and theta cost of an ideal

Write \(\pi_j\) for the first \(j\) coefficients in the power basis starting with \(1\). For \(I\unlhd R_{p^a}\) let \(I_b\) for \(b=0,\dots,a-1\) be the mod-\(p\) ideal of residues of \(u\) with \(p^b u\in I\). This is equivalently reduce \((I\cap p^b R_{p^a})/p^b\) modulo \(p\), since changes of a lift by \(p^{a-b}\) do not affect its reduction. Set \(d_b=\dim_{\mathbb F_p}I_b\); these dimensions are nondecreasing. Then
\[
                     |\pi_j(I)|=p^{\sum_{b=0}^{a-1}\min(j,d_b)}. \tag{5}
\]
Over \(\mathbb F_p\), every ideal in \(\mathbb F_p[X]/(X^n+1)\) is generated by a divisor \(g\) of \(X^n+1\), also when the polynomial is not squarefree. Its representatives are \(g\,a\), \(\deg a<d_0\). The constant coefficient of \(g\) is nonzero, so the first \(d_0\) coefficients of \(ga\) determine \(a\) by triangularity. In particular for \(j<d_0\) the prefix map is onto mod \(p\), and then \(\pi_j(I)\) equals the full module \((\mathbb Z/p^a)^j\): choose \(j\) columns lifting a mod-\(p\) basis, obtaining an invertible determinant modulo \(p^a\). This agrees with (5), since all \(d_b\ge d_0\). If \(j\ge d_0\), the mod-\(p\) projection is injective on \(I_0\); hence an element with prefix zero mod \(p\) is zero mod \(p\) throughout. The kernel of mod-\(p\) reduction on \(\pi_j(I)\) is exactly \(\pi_j(I\cap pR_{p^a})\), and upon division by \(p\) its prefix count is given by induction on \(a\) for the layers \(I_1,\dots,I_{a-1}\). This proves (5) including \(j=d_0\).

Let \(D_j=|\pi_j(I)|/|\pi_{j-1}(I)|\). Given an admissible prefix, each next integer coefficient ranges in one congruence class modulo \(q/D_j\); there is no need to know the prefix value. Indeed the continuation mod \(q\) is a coset of the fixed kernel of the corresponding projection, a subgroup of \(\mathbb Z/q\) of order \(D_j\). The Gaussian theta of such a shifted scalar class is at most its centered value by the positive Fourier coefficients of the periodized Gaussian. Sequential summation (or a reverse induction on suffixes) gives
\[
          \Theta_{\widehat I}(s)\le\prod_{j=1}^n\Theta_{(q/D_j)\mathbb Z}(s)
                         \le \prod_{j=1}^n(1+s D_j/q).
\]
The last inequality compares the two decreasing Gaussian tails with their real integrals. Since \(|I|=\prod_j D_j\), at width \(s=cq^{k/\ell}\) the contribution in (4) is at most
\[
      \prod_{j=1}^n\left[D_j^{-k/\ell}
                            +c(D_j/q)^{1-k/\ell}\right]^\ell.    \tag{6}
\]

## 4. Summing the costs over prime-power ideals

**Odd prime.** Write \(f=\operatorname{ord}_{2n}(p)\), \(P=p^f\), and \(g=n/f\). Modulo \(p\), the \(2n\)-th primitive roots form Frobenius orbits of length \(f\); the \(g\) factors are distinct. Their Hensel lifts to \(\mathbb Z/p^a\) give \(g\) unramified local rings with residue field size \(P\) and ideals that are powers of \(p\). An ideal chooses independently a length \(b_i\in\{0,\ldots,a\}\) at each factor, with that component \(p^{a-b_i}\) times the local ring. The layer \(I_b\) in (5) has dimension \(f\#\{i:b\ge a-b_i\}\). Therefore the list of \(D_j\)'s is \(p^{b_i}\), each repeated \(f\) times, with the list ordered by decreasing \(b_i\); the order does not affect (6).

It follows that the total of (6) over all ideals is at most
\[
       \left(\sum_{b=0}^a
          [p^{-kb/\ell}+c\,p^{-(1-k/\ell)(a-b)}]^{\ell f}
                                           \right)^g.
\]
Use the triangle inequality in \(\ell f\)-norm for the two positive sequences. Their separate \(\ell f\)-power sums are at most \((1-P^{-k})^{-1}\) and \((1-P^{-(\ell-k)})^{-1}\), the latter with factor \(c^{\ell f}\). The preceding display is thus at most
\[
                      (1+c)^{\ell n}(1-P^{-1})^{-g}
                               \le (1+c)^{\ell n}e^{1/2}.
\]
Indeed \(P\ge2n+1\) from the order of \(p\), and \(-g\log(1-P^{-1})\le g/(P-1)\le1/2\). Take \(c=1/(8\ell)\), so the right side is at most \(e^{n/8+1/2}\).

**Prime two.** Put \(T=X-1\). In \(R_{2^a}\), \((1+T)^n+1\) has constant term 2 and all intermediate coefficients even, so \(T^n=-2u(T)\) with \(u(0)=1\). Thus \(T^{an}=0\), \(u(T)\) is a unit, and \(2R_{2^a}=T^nR_{2^a}\). The ring is local with principal nilpotent maximal ideal \((T)\) and residue field \(\mathbb F_2\). It is a chain ring: an element of minimal order in any ideal is \(T^j\) times a unit and generates that ideal. Each nonempty step of the maximal-ideal filtration has order-two quotient, and the total length is \(an\) by the cardinality of the ring. For \(I=T^iR_{2^a}\), the layer \(I_b\) is \(T^{\max(0,i-nb)}\) in \(\mathbb F_2[T]/T^n\), with dimension truncated at zero. If \(\log_2|I|=nz+r\), \(0\le r<n\), formula (5) gives \(r\) entries \(D_j=2^{z+1}\) and \(n-r\) entries \(D_j=2^z\). This includes \(I=R_{2^a}\) as \(z=a,r=0\).

Let \(F(z)=[2^{-kz/\ell}+c\,2^{-(1-k/\ell)(a-z)}]^\ell\). The cost for this ideal in (6) is \(F(z+1)^rF(z)^{n-r}\) for \(r>0\), and \(F(z)^n\) for \(r=0\). Each is bounded by the sum of the two neighboring endpoint costs (or the sole endpoint if \(z=a\)). Summing all ideals is at most \(2n\sum_{z=0}^a F(z)^n\). The \(\ell n\)-norm triangle inequality now bounds that sum by \((1+c)^{\ell n}/(1-2^{-n})\), since \(k,\ell-k\ge1\). With the same \(c\) this bounds (4) by \(2n e^{n/8}/(1-2^{-n})\). Combining both cases with (3) and Markov's inequality proves (1), with \(s/2=q^{k/\ell}/(16\ell)\).

**Fixed composite cofactors.** For a general integer \(q\), the conditional prefix periods \(D_j=|\pi_j(I)|/|\pi_{j-1}(I)|\) are still defined, and the shifted scalar bound (6) holds without (5). In particular each factor is at most \((1+c)^\ell\), so (3)–(4) yield the same bound times the number of ideals of \(R_q\) in place of the prime-power prefactor. For fixed \(q\) that number is bounded apart from a factor \(O_q(n)\) for the 2-primary part, by the odd base splitting and the even chain above. More generally if \(q=p^a m\) with fixed \(m\) coprime to \(p\), each prefix period factors by CRT and \(D_j^{-k/\ell}\le (D_j^{(p)})^{-k/\ell}\), \((D_j/q)^{1-k/\ell}\le(D_j^{(p)}/p^a)^{1-k/\ell}\). So one can multiply (1) by the number of ideals of \(R_m\), which is \(O_m(n)\). These extensions are not uniform in arbitrary varying composite moduli.

## 5. Forward comparison and scope

For known uniform \(S\in R_q^k\), the coefficient-character pairing with each output is linear in \(S\); its average is zero unless the adjoint matrix annihilates the residue frequency, and one otherwise. The adjoint of negacyclic multiplication is obtained by the involution \(X\mapsto X^{-1}\), a bijection of \(R_q\); thus the frequency lattice has exactly the ensemble analyzed here. Independent wrapped Gaussian noise multiplies that Fourier coefficient by \(e^{-t\|v\|^2}\). On the good event of (1), all subdeterminants of \(\lambda^{-1}\Lambda_A\) are at least one. The [Regev–Stephens-Davidowitz reverse Minkowski theorem](https://annals.math.princeton.edu/2024/199-1/p01) bounds its theta by \(3/2\) at inverse-width factor \(10(\log(\ell n)+2)\), which in the Fourier heat convention gives \(t_0\) in (2). Every nonzero \(v\in\Lambda_A\) has length at least \(\lambda\), by the rank-one case of the event. Hence the whole nonzero Fourier tail beyond \(t_0\) has the extra factor \(e^{-(t-t_0)\lambda^2}\), giving (2).

The basic determinant symmetry and Poisson lower bound are classical; the added ingredient is (5) and the resulting first-moment estimate on the *random kernel* over any prime power. The earlier [growing-prime sharp pointwise window](ring-lwe-growing-prime-pointwise-window.md) concerns the actual forward density for one specified uniform input ring coordinate and a fixed row count; (1) instead controls every Euclidean sublattice, including small projections and highly ramified moduli, and (2) is correspondingly only a broad sufficient condition. No uniform extrapolation to arbitrary varying composite moduli, non-dyadic rings, standard hard-parameter inference, or algorithmic solution is made.
