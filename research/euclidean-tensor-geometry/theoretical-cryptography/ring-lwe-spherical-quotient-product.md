# Robust nonfactorization of the spherical noise quotient in dyadic ring experiments

Splitting the finite residue ring is not the same as splitting the **continuous** Gaussian law after quotienting by the known noiseless image. We give an exact positive criterion for when an orthogonal split exists under a short-vector condition, and a dimension-independent separation from all linear-torus product models when no orthogonal split exists. Uniform public dyadic rows satisfy the latter case with exponentially high probability, uniformly for every odd prime.

The distribution analyzed here is fully specified, including all public coefficients and the noise law. No unknown parameter or inference problem is involved. A product conversion means a continuous group isomorphism to a product of positive-dimensional tori; arbitrary nonlinear measure transports or distribution-specific computation models are not restricted by this result.

## 1. Statement

Let \(C\le\mathbb F_q^N\) be a supplied linear code, with \(q\) an odd prime, and consider the lattices
\[
 \Lambda=\mathbb Z^N+C/q,\qquad
 \Gamma=\Lambda^*=\{v\in\mathbb Z^N:v\bmod q\in C^\perp\}.
\]
The expression \(C/q\) uses arbitrary integer representatives; adding \(\mathbb Z^N\) makes the choice irrelevant. Let \(\mu_t\) be the spherical Gaussian on \(\mathbb R^N\) wrapped onto \(\mathbb R^N/\Lambda\), with time normalized by
\(\widehat\mu_t(v)=e^{-t\|v\|^2}\) for \(v\in\Gamma\) and \(t>0\). This is also the distribution of the given spherical noise after quotienting the coefficient torus by \(C/q\). The scaling in dyadic canonical coordinates only changes the heat time; the statements below hold for every \(t>0\).

* If every integral lift of a nonzero element of the **hull** \(C\cap C^\perp\) has squared norm greater than \(q^2\), then \(\Gamma\) is an orthogonal direct sum over a nontrivial partition if and only if \(C\) is an ordinary coordinate product. More precisely, every orthogonal projection preserving \(\Gamma\) is a coordinate projector. A coordinate product does give an exact product for the wrapped law, in the corresponding torus factors. Under this hull condition all independent factors can therefore be read from the usual systematic-generator support graph in polynomial time.
* If \(\Gamma\) is orthogonally indecomposable, then, for every group isomorphism to two positive-dimensional tori and every product probability measure \(\nu\) there, the transformed \(\mu_t\) satisfies
  \[
       \operatorname{TV}(\mu_t,\nu)\ \ge\
                       \frac{e^{-tq^2}(1-e^{-2t})}{6}.                \tag{1}
  \]
  The product of its own marginals has a bound three times as large. If \(\Gamma\) does have an orthogonal splitting, the corresponding factorization is exact. This gives the exact existence criterion at each \(t>0\) independently of the short-hull condition.
* For any fixed \(\ell\ge2\), dyadic \(n\to\infty\), any odd prime \(q=q_n\), and independent uniform \(a_1,\ldots,a_\ell\in R=\mathbb F_q[X]/(X^n+1)\), take \(N=\ell n\) and \(C=\{(a_1x,\ldots,a_\ell x):x\in R\}\) in the power basis. With probability \(1-e^{-\Omega_\ell(n)}\) uniformly over \(q\), both the short-hull condition and coordinate indecomposability hold. Thus (1) holds simultaneously for all \(t>0\) and all such torus factorizations on this event. No public row is conditioned to be a unit.

This is a structural statement about the known spherical forward quotient (compare the dyadic-coordinate form of the [original Ring-LWE distribution](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf)). It is not a search or decision reduction, a hardness result, or an analysis of a parameter set in use. The bound (1) depends on \(q,t\), and may be very small; it is not asserted constant as either varies.

## 2. Short axes detect every oblique split

A torus product gives a direct decomposition of its character lattice, \(\Gamma=\Gamma_1\oplus\Gamma_2\). Let \(P:\mathbb R^N\to\mathbb R^N\) be the corresponding linear idempotent onto the real span of \(\Gamma_1\) along that of \(\Gamma_2\). It preserves \(\Gamma\). If \(P\) is symmetric, the two spaces are orthogonal and the Fourier coefficients \(e^{-t\|u+v\|^2}\) factor for \(u\in\Gamma_1,v\in\Gamma_2\). Uniqueness of a measure from its characters gives the exact product. This is the usual Gaussian orthogonal-splitting criterion.

If \(P\) is not symmetric, set \(u_i=P(qe_i)\), \(v_i=(I-P)(qe_i)\), with \(e_i\) the standard unit vectors. Both are in \(\Gamma\subseteq\mathbb Z^N\). The trace identity
\[
 \sum_i u_i\cdot v_i
   =q^2\big(\operatorname{tr}P-\|P\|_{\rm F}^2\big)
   =-\frac{q^2}{2}\|P-P^{\mathsf T}\|_{\rm F}^2<0
\]
uses \(P^2=P\). Hence for some \(i\) the integral dot product is at most \(-1\), and \(\|u_i\|^2+\|v_i\|^2\ge q^2+2\). The actual Fourier value at \(qe_i\) is \(e^{-tq^2}\). The product of the marginals has Fourier value \(e^{-t(\|u_i\|^2+\|v_i\|^2)}\). Since character integrals of two laws differ by at most twice their total variation, the distance to the product of marginals is at least \(\tfrac12 e^{-tq^2}(1-e^{-2t})\). If another product law is at distance \(\delta\), each of its marginals is at distance at most \(\delta\) from the corresponding actual marginal. A triangle inequality through this product gives distance to the product of actual marginals at most \(3\delta\). This proves (1).

## 3. An orthogonal noncoordinate split needs a short hull vector

Suppose an orthogonal projector \(P\) preserves \(\Gamma\). As \(P\) is self-adjoint it preserves \(\Lambda\) too. With \(qe_i\in\Gamma\) and \(e_i\in\Lambda\), the vector \(M_i=qPe_i\) belongs to both \(\Gamma\) and \(q\Lambda\); its class modulo \(q\) is in \(C^\perp\cap C\). But \(\|M_i\|^2=q^2\|Pe_i\|^2\le q^2\). Under the stated hull condition the class vanishes for every \(i\), so \(P\) is integral. Every column \(Pe_i\) has squared norm equal to \(P_{ii}\in[0,1]\), and integral entries. If the column is nonzero the norm is one and \(P_{ii}=1\), so the column is \(e_i\). Otherwise the column is zero. Thus \(P\) is a coordinate projector. Coordinate projectors preserving \(\Gamma\) are precisely the ones preserving \(C\), by duality and reduction modulo \(q\). To find these, take any information set and write a row generator as \([I\mid B]\). A mask with diagonal parts \(D_I,D_{I^c}\) preserves the code exactly when \(D_I B=B D_{I^c}\). Thus its selected coordinates must be a union of components of the bipartite graph of nonzero entries of \(B\), with isolated positions included. This gives the claimed polynomial test for exact products under the hull condition.

The short-hull assumption cannot just be deleted. With \(q=3\) and \(C\) the span of \((1,1,1)\), the code is coordinate-indecomposable but the orthogonal projector \(P=\mathbf1\mathbf1^{\mathsf T}/3\) preserves \(\Gamma=\{v:\sum_i v_i\equiv0\bmod3\}\). This gives a noncoordinate product. For context, the Eichler–Kneser uniqueness theorem concerns orthogonal lattice summands (see [Hemkemeier–Vallentin, Theorem 2.2](https://eccc.weizmann.ac.il/report/1998/052/download/), as an exposition of the classical theorem), and [Chandrasekaran–Gandikota–Grigorescu](https://arxiv.org/abs/1512.02734) classify Construction-A lattices with a fully orthogonal basis for binary and ternary codes. We use neither that more restrictive notion of an orthogonal basis nor a new claim about uniqueness. The quantitative short-character obstruction in §2 applies to any oblique torus split.

## 4. The random dyadic hull is too short in conductor to contain a short Euclidean lift

All distinct irreducible factors of \(X^n+1\) have degree \(f=\operatorname{ord}_{2n}(q)\). Put \(m=n/f\), \(Q=q^f\ge2n+1\), and \(\bar a=a(X^{-1})\). The coefficient adjoint of multiplication by \(a\) is multiplication by \(\bar a\), since the matrix for multiplication by \(X\) is a signed cyclic shift. Consequently
\[
      (a_1x,\ldots,a_\ell x)\in C^\perp
        \quad\Longleftrightarrow\quad
            Sx=0,\qquad S=\sum_{i=1}^\ell \bar a_i a_i.              \tag{2}
\]
Let \(J\) be the ideal of \(R\) supported on the \(K\) CRT factors where \(S=0\). All blocks of a hull element belong to \(J\) by (2); this does not require that \(x\mapsto Ax\) is injective. Let \(L=K\log Q=\log|J|\), also equal to \(\deg \gcd(S,X^n+1)\log q\) and thus checkable without a factorization.

We bound the exponential moment of \(L/8\). The involution \(X\mapsto X^{-1}\) acts on the factors in pairs, or fixes them all: precompose each root with a fixed primitive-root power to see the orbit condition is unchanged. On a pair, the zero event for \(S\) occurs simultaneously at both factors. It is the vanishing of the dot product of two independent uniform vectors in \(\mathbb F_Q^\ell\), after identifying conjugate fields. Its probability is \(Q^{-\ell}+(1-Q^{-\ell})/Q\le 2/Q\). Events across pairs are independent. Thus
\(\mathbb E e^{L/8}\le \exp(mQ^{-3/4})=\exp(O(n^{1/4}))\).
If the factors are fixed, the involution on their fields is nontrivial, since it sends a primitive \(2n\)-th root to its distinct inverse. It is quadratic conjugation on \(\mathbb F_Q\) over \(\mathbb F_{\sqrt Q}\). In particular \(q^{f/2}\equiv-1\bmod2n\) and \(\sqrt Q\ge2n-1\). At one factor, conditioning on all but one norm term, the probability of a specified norm is at most \((\sqrt Q+1)/Q\le 2/\sqrt Q\). Again the factors are independent, so
\(\mathbb E e^{L/8}\le \exp(2m Q^{-3/8})=\exp(O(n^{1/4}))\).
By Markov, for any fixed \(c>0\) the event \(L>c n\) has probability \(e^{-\Omega_c(n)}\), uniformly in odd prime \(q\).

We now apply the dyadic phase-energy bound [Eq. (5) of the ideal smoothing proof](https://github.com/mxym/math/blob/579f0e401ad79822200b65288cea39807f427051/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-ideal-joint-smoothing.md#3-phase-energy-and-independent-coefficients). It states that a nontrivial additive character \(\chi\) of \(\mathbb Z[\zeta_{2n}]\) with ideal conductor \(I_\chi\) of log norm \(s\le n\) has
\[
     \sum_{i=0}^{n-1}\operatorname{dist}(t_i,\mathbb Z)^2
                     \ge e^{-2}n/(4s),
          \qquad \chi(\zeta_{2n}^i)=e^{2\pi\mathrm{i}t_i}.            \tag{3}
\]
For any nonzero \(v\in J\), take the character given by the coefficient dot product with \(v/q\). Its conductor modulo \(q\) is \(\operatorname{Ann}(\bar v)\), by the same coefficient adjoint identity, so its log norm is the log size of the residue ideal supported by \(v\) and at most \(L\). Its \(t_i\)'s are exactly the centered coefficient residues divided by \(q\). On \(0<L\le e^{-2}n/8\), (3) therefore gives squared norm at least \(2q^2\) for every integral lift; if \(L=0\), \(J=0\). Any nonzero hull element contains a nonzero block of this kind. This proves the short-hull condition with exponentially high probability without a Hamming approximation for large alphabets.

## 5. A coordinate product forces an exponentially rare signed ring symmetry

Consider the Boolean algebra of coordinate subsets \(E\) whose coordinate projector preserves \(C\). It is closed under complements and intersections because the projectors are diagonal. Its atoms give the finest coordinate-product partition. The simultaneous negacyclic shift on every block preserves \(C\), hence permutes the atoms. It acts on coordinate positions by the unsigned cyclic shift, and its orbits are the full row blocks. Every full union of atom orbits thus corresponds to a union of entire row blocks.

With probability \(1-e^{-\Omega_\ell(n)}\) every pair of distinct row blocks has a CRT factor where both \(a_i,a_j\) are nonzero. For one pair the failure probability is at most \((2/Q)^m\le e^{-n\log(3/2)}\). Such pairwise overlap forbids any nontrivial union of whole row blocks as a code factor: over a common CRT factor the image of \(C\) is one line with a nonzero coordinate on each side, and zeroing one side does not preserve it. Thus there can only be one orbit of atoms.

Suppose this orbit has length \(b>1\). Since \(b\mid n\) and \(n\) is dyadic, \(b\) is even. Color the atoms by the parity of the number of cyclic shifts from a chosen atom; the coloring alternates as each individual block advances in its coefficient positions. The diagonal operator which has value \(+1\) on the even atoms and \(-1\) on the odd atoms preserves \(C\). On row \(i\) it must take a polynomial \(z_i(X)\) to \(\sigma_i z_i(-X)\) for a constant sign \(\sigma_i\in\{1,-1\}\) depending on the row. Consequently the ring automorphism \(X\mapsto -X\) twisted by some fixed row signs would preserve \(C\).

For each fixed sign tuple this event has exponentially small probability, as follows. The automorphism sends every root \(\rho\) to \(-\rho=\rho^{n+1}\); it either pairs the CRT factors or fixes them all. In the paired case, conditional on the vector \(A\) at the first factor of any pair, the vector at the second factor is independent uniform. If the first vector is nonzero, the second must lie on a prescribed projective line and be nonzero; if zero, the second must be zero. The unconditional probability at a pair is at most \(2 Q^{-(\ell-1)}\). Independence over pairs gives a bound \((2Q^{-(\ell-1)})^{m/2}\le e^{-\Omega(n)}\), uniformly in \(q\).

If the factors are fixed, the automorphism is nontrivial quadratic conjugation on \(\mathbb F_Q\) at every factor. Each sign twist on this field can be absorbed by scaling the corresponding coordinate by \(1\) or by any nonzero trace-zero field element, so a uniform vector is invariant in distribution under this rescaling. The invariant projective lines are exactly the \((r^\ell-1)/(r-1)\) lines over the fixed field \(\mathbb F_r\), \(r=\sqrt Q\). To see this, normalize a nonzero vector on its first nonzero coordinate: an invariant line then has a normalized vector fixed componentwise by conjugation. Counting nonzero vectors on these lines and adding the zero vector, the per-factor probability is
\[
             \frac{1+(Q-1)(r^\ell-1)/(r-1)}{Q^\ell}
              \le (1+1/r)r^{1-\ell}.
\]
This is at most \((4/3)Q^{-(\ell-1)/2}\). Independence over factors again gives \(e^{-\Omega(n)}\), uniformly since \(r\ge3\). The union over the \(2^\ell\) sign tuples and the whole-block overlaps proves coordinate indecomposability. By §§2–4 the desired uniform high-probability result follows.


## 6. The criterion is distinct from finite tree tractability

As a deterministic example, fix an odd prime \(q\ge5\) and take \(u=1+X+\cdots+X^{n-1}\), \(A=(u,(2+X)u)\). Both known rows are dense. The common polynomial degree is one, so the [grouped finite forward tree criterion](https://github.com/mxym/math/blob/579f0e401ad79822200b65288cea39807f427051/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-common-polynomial-degree.md) is small. The sphere-product criterion here gives a different answer: after normalizing the first row, the second is \(2+X\), whose two offsets connect the systematic-generator support graph. Also \(S\), up to a unit, is \(6+2(X+X^{-1})\); multiplying by \(X\) gives a nonzero polynomial of degree two. For large dyadic \(n\), the common irreducible factor degree \(\operatorname{ord}_{2n}(q)\) exceeds two at fixed odd \(q\) (by the elementary repeated-squaring valuation formula), so \(S\) is a unit and the hull is zero. The spherical quotient does not split. Acceleration of a given finite weighted contraction and exact independence of a continuous law are genuinely different positive structures.
