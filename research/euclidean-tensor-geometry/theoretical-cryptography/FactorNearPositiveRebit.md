# Universal real circuits whose entire trajectories nearly lie in the positive cone

This gives a different target for deterministic classical simulation: evaluate a **nonnegative recurrence** with local linear mixing followed by coordinatewise clipping. If it can be evaluated to constant readout accuracy in deterministic polynomial time on the explicit promise family below, then all PromiseBQP, and in particular all of BQP, can be solved in deterministic polynomial time. Small signed negative mass, even summed over all native gate cuts, is not a restriction to a smaller quantum computational problem in this sense.

**Theorem.** There is a fixed finite gate set of efficiently computable real one-, two- and three-qubit gates and a uniform classical polynomial-time reduction from explicit bounded-error quantum circuit acceptance to circuits \(U_1,\ldots,U_T\) over that set with the following simultaneous properties. The input is all zero, there are no intermediate measurements or postselection, and one final computational-basis bit has acceptance probability at most \(1/3\) or at least \(2/3\). At every *actual* gate cut let \(\psi_t=U_t\cdots U_1|0\rangle\) be the real unit state, \(x_-(i)=\max(-x(i),0)\), and \(L\) be the bit length of the explicit gate table (wire count specified explicitly). Then
\[
       S:=\sum_{t=1}^T\|(\psi_t)_-\|_2^2
            \ \le\ \min\{1/4096,L^{-1/4}\}.                    \tag{1}
\]
One may prescribe any additional inverse-polynomial upper bound in the **source** length, at polynomial cost. This is a promise about the actual computational-basis wavefunctions, not about all entries of the gates, all input states, or the absence of negative transition coefficients. Quantum membership uses ordinary gate synthesis/measurement; it need not verify (1).

Define the clipped real recurrence
\[
    z_0=|0\rangle,\qquad z_t=(U_tz_{t-1})_+,
    \qquad x_+(i)=\max(x(i),0).
                                                               \tag{2}
\]
All \(z_t\) are nonnegative. Under (1), comparison of the final marked **unnormalized squared mass** of \(z_T\) to the thresholds \(5/12\) and \(7/12\) is also PromiseBQP-complete. The clipping is a mathematical update rule, not a physically implemented quantum measurement.

For context, [Hastings' nonnegative wavefunctions](https://arxiv.org/abs/1506.08883) concern state structure, teleportation and ground states. [Mari and Eisert's classical simulation with positive Wigner functions](https://arxiv.org/abs/1208.3660) assumes positivity also for the quasiprobability representations of operations. Those notions of positivity are different from (1). The real source gate universality is the usual [Hadamard–Toffoli theorem](https://arxiv.org/abs/quant-ph/0301040). The key ingredients here are a coherent, fixed-at-zero quadratic mask, an all-native-cut implementation of the background-preserving rotations, and amplification of a readout linear in the small encoded component.

## 1. A deterministic mask ensemble with a sixth-moment bound

Write \(D=2^n\), and for every coefficient word \(s\) of length \(n+\binom n2\) let \(q_s(x)\) be the binary polynomial using its linear and squarefree quadratic coefficients, with constant term zero. Write \(F_s=H^{\otimes n}\operatorname{diag}((-1)^{q_s(x)})\). The seed will be part of the quantum register in a uniform superposition: no good seed must be found, even on a worst-case source trajectory.

For distinct nonzero \(x\), the signs \((-1)^{q_s(x)}\) are six-wise independent for uniform \(s\). To prove this, a nonempty mod-two linear relation involving at most six evaluations would give zero sums for all degree-one and degree-two monomials. If its cardinality is odd, add the point \(0\), which does not change those sums. The resulting set \(B\) has even cardinality \(r\in\{2,4,6\}\) and also vanishing sum for the constant 1. In the \(r\)-coordinate restriction space over \(\mathbb F_2\), the span \(W\) of the constant column and all coordinate columns is self-orthogonal, since dot products correspond to the vanishing sums of monomials of degree at most two. So \(\dim W\le r/2\). Taking a basis of \(W\) containing the constant column, the \(r\) distinct points have distinct remaining coordinate tuples in at most \(2^{\dim W-1}\) possibilities. But \(2^{r/2-1}<r\) for \(r=2,4,6\), a contradiction.

For any real unit vector \(\psi\) and any coordinate \(x\),
\[
                 \mathbb E_s |(F_s\psi)(x)|^6\le15 D^{-3}.
                                                               \tag{3}
\]
Indeed expand the sixth power of \(D^{-1/2}\sum_y(-1)^{x\cdot y+q_s(y)}\psi(y)\). All indices other than \(0\) must have even multiplicity to survive; the index \(0\) then has even multiplicity as well. Each surviving product is nonnegative and can be assigned to at least one of the 15 pairings of the six positions. Summing the contributions for each pairing gives \(D^{-3}(\sum_y\psi(y)^2)^3\). Also, with \(u=|+\rangle^{\otimes n}\),
\[
                 F_s|0\rangle=u,\qquad
                 \langle u,F_s\psi\rangle=\psi(0)
                                                               \tag{4}
\]
exactly for every \(s\), because \(q_s(0)=0\).

## 2. Embed a signed computation into a common positive background

With \(\alpha=\sqrt{1-\beta^2}\), \(0<\beta<1/\sqrt{2}\), define on the seed, fresh flag, and data registers the real state
\[
 \Xi(\psi)=\frac{1}{\sqrt{\#\{s\}}}
       \sum_s |s\rangle\bigl(\alpha|+\rangle u+\beta|-\rangle F_s\psi\bigr).
                                                               \tag{5}
\]
The flag branches are orthogonal, so this is a unit vector. The algorithm starts with \(\Xi(|0\rangle)\). By (4) it is a product of uniform positive seed/data states and the flag \(\alpha|+\rangle+\beta|-\rangle\), all with nonnegative coordinates. The final computational-basis measurement of this *same flag* has probability
\[
                  \Pr[\mathrm{flag}=1]=\frac12-\alpha\beta\,\psi(0).
                                                               \tag{6}
\]
There is no final change of basis on that flag or on the data. In particular, for the real circuit word \(C^{\mathsf T}Z_f C\) (chronologically \(C,Z_f,C^{\mathsf T}\)), \(\psi(0)=1-2p\), with \(p\) the true source acceptance probability. On the two source promise sides this flag lies at least \(\alpha\beta/3\) below or above \(1/2\).

The negative squared mass of (5), in its stated fixed basis, is uniformly small for **every** real unit \(\psi\):
\[
 \|(\Xi(\psi))_-\|_2^2
 =\tfrac12\mathbb E_s\sum_x(\beta |(F_s\psi)(x)|-\alpha/\sqrt D)_+^2
 \ \le\ \frac{15\beta^6}{2\alpha^4}.
                                                               \tag{7}
\]
For the inequality use \(v^2\mathbf 1_{v>c}\le v^6/c^4\) and then (3). Averaging is an exact sum over the physically present orthogonal seed labels, not a random existence argument or a classical estimate of \(\psi\).

## 3. Implement the embedding with fixed native gates, not a black-box macro

We show how to implement \(\Xi(\psi)\mapsto\Xi(G\psi)\) along the real source computation, while preserving the bound at every native cut. Include one unused data wire to deal with determinants. Each finite-library real source gate, tensored with identity on that wire, has determinant one on a local space of at most four qubits. It is an exact product of finitely many Givens rotations on coordinate planes (including angle \(\pi\) for remaining paired sign flips).

Each such coordinate-plane factor is a product of a constant number of rotations \(e^{\theta X^a Z^b}\) with \(a\cdot b=1\), for a fixed finite list of angles. To see this, use an affine bit permutation to send the two distinct plane labels to the pair where one bit can vary and the other bits are zero. The generator is then \(J=XZ\) on the varying bit and a product of \((I+Z_i)/2\) on the fixed bits. Expand into at most \(2^3\) commuting real skew Pauli terms and distribute the angle. Conjugation back by the affine permutation again gives signed skew Pauli terms. The source gate library is fixed, so the decomposition and the possibly subdivided rotation angles are fixed constants independent of input length. For the usual algebraic real source library these Givens rotations may be chosen with algebraic sine and cosine by real elimination in fixed dimension, and angle subdivision preserves algebraicity. Treat one such rotation as a logical step.

For a binary quadratic \(q_s\), write \(B_s\) for its polar matrix. Conjugation gives an exact signed skew monomial
\[
  F_s X^a Z^b F_s^{\mathsf T}=\pm X^{a_s}Z^{b_s},
  \qquad (a_s,b_s)=(b+B_s a,a),\qquad a_s\cdot b_s=1.
\]
The sign is efficiently computable from \(s,a,b\): diagonal conjugation contributes \(q_s(a)\), and the final Hadamards interchange \(X,Z\) with their commutation sign. From \(a_s,b_s\) choose an invertible binary linear change of coordinates \(L_s\) with first row \(b_s^\mathsf T\) and other rows a basis of the annihilator of \(a_s\). Then \(L_s a_s=e_1\), \(L_s^{-\mathsf T} b_s=e_1\). Its computational-basis permutation takes the conjugated skew monomial to \(\pm J\) on bit 1, and an extra affine flip \(X_1\) removes the minus sign by conjugation if needed, since \(X_1 JX_1=-J\).

All of this transport is a **classical reversible permutation** \(\Pi\) on seed, data and clean work space. To build it, compute the seed-dependent parameters by polynomial-size reversible Boolean arithmetic, and implement their Gaussian-elimination row operations by controlled NOT/CNOT/SWAP operations with seed-dependent bits. If an index is variable, enumerate its polynomially many possible labeled locations and use the corresponding equality control. The work label at the end is a function of the seed alone; partial operations are ordinary computational-basis permutations, including their work wires. No gate acts on an uncomputed source amplitude.

At the center use the fixed two-qubit gate
\[
       \mathcal R_\theta=
         |+\rangle\langle+|\otimes I+
         |-\rangle\langle-|\otimes e^{\theta J}
\]
on the flag and transported data bit 1. Then undo the entire permutation \(\Pi\). The plus background is unchanged by \(\mathcal R_\theta\), and the minus part exactly implements the desired conjugated rotation. Both the state before the center and the state just after it are permutations of the respective clean macro endpoints (with blank work space before permutation); all other native cuts differ from one of them only by a permutation as well. This is why the \(\ell_2\) negative mass bound (7) applies throughout native compilation, not just to a gate declared to be an arbitrary sparse global operation. The actual fixed gates are one-qubit Hadamard, classical reversible NOT/CNOT/Toffoli (and SWAP if desired), the finitely many two-qubit \(\mathcal R_\theta\), and the two prep rotations in the next section.

## 4. Choose a small component without a large negative intermediate state

For a dyadic \(0<b\le1/16\) we need a flag with \(\alpha\ge1/2\) and \(b\le\beta\le\pi b\), preparing it at nonnegative native cuts. This can be done even with a *fixed* gate set. Use rotations by the two fixed angles \((\pi/2)\xi\) and \((\pi/2)(\xi-1)\), where \(\xi=\sqrt2-1\). In units of \(\pi/2\), start the flag at \(1/2\) by one Hadamard and apply either angle depending on whether the next step wraps past 1. These choices are computed **classically from the known rotation sequence**, not from a measurement. This walks on \(t_j=(1/2+j\xi)\bmod1\) while every actual prepared angle is in the first quadrant.

The continued fraction for \(\xi\) has all partial quotients 2. Choose a convergent \(p/q\) with \(8/b\le q\le24/b\) (successive denominators grow by a factor less than 3). The first \(q\) angles of the rational orbit form an exact \(1/q\) grid, and each corresponding irrational angle is within \(1/q\) in circular distance, from \(|\xi-p/q|<q^{-2}\). Thus among them there is one in \([1/2-2b,1/2-b]\). Find it by deterministic scan, using exact comparisons in \(\mathbb Q(\sqrt 2)\) with polynomial bit length. Stop there. The difference from \(1/2\), expressed as an actual angle, is between \(\pi b/2\) and \(\pi b\). Its sine is \(\beta\ge b\), its cosine is \(\alpha\ge1/2\). All native preparation cuts are nonnegative, including the Hadamards on individual zero seed/data bits used in (5). The gate count of this flag preparation is \(O(b^{-1})\). The two rotations have efficiently computable fixed entries; allowing them does not enlarge BQP, since for any quantum membership calculation they can be approximated by a standard fixed gate set to inverse-polynomial precision. Their exact promised trajectory refers to the displayed fixed gate set, not to the cuts inside that optional synthesis.

Run \(k\) disjoint copies of the described real computation, where \(k\) is the smallest odd integer at least \(36/b^2\). The biases are at least \(b/6\) by (6), and computational flag outcomes are independent before aggregation. Compute their majority on a fresh zero final bit by reversible classical arithmetic without intermediate measurements. Counting by binary increments uses \(O(k\log k)\) gates on allocated workspace; retaining the count is allowed. This reversible permutation preserves every coordinate sign. Hoeffding's bound gives error at most \(e^{-2}<1/3\). Thus the final physical output gap is the usual constant one, not an inverse-polynomial gap left unamplified.

For any normalized real product state, the squared negative part is at most the sum of squared negative parts of its factors: sample indices with their squared-amplitude product law and use that a negative product needs at least one negative factor. During one copy at a time, other factors are already completed, unstarted, or separately in product preparation. Their total negative squared mass at any cut is therefore at most \(C_0 b^4\), for a fixed \(C_0\), by \(k=O(b^{-2})\) and (7). For example \(C_0=20{,}000{,}000\) is sufficient from \(\alpha\ge1/2,\ \beta\le4b\) and \(k\le38/b^2\). It also bounds all cuts of reversible aggregation.

Let \(Q(M)\) bound the one-copy gate count and wire count excluding the \(O(b^{-1})\) flag preparation. This is a fixed polynomial in source length \(M\), from the reversible compile above. Take a sufficiently small dyadic \(b\le1/[Q(M)+1]\). Then \(T=O(b^{-3})\), \(L=O(b^{-3}\log(1/b))\), and \(S\le C_0 T b^4=O(b)\). For small enough \(b\), this is at most both \(1/4096\) and \(L^{-1/4}\). One can enforce it without estimates of unknown states: halve \(b\) as needed and test \(C_0 T b^4\) against those bounds using the measured gate-list lengths (the second check is a fourth-power rational comparison). Termination at an inverse-polynomial \(b\) follows from the bounds just proved; shrinking by another inverse-polynomial source factor gives any fixed inverse-polynomial source tolerance. This proves the uniform polynomial-time link to the entire original PromiseBQP problem.

## 5. A uniformly valid squared-error certificate for clipping

For any real scalars \(a,v\),
\[
           (a_+-v)^2\le (a-v)^2+(v_-)^2.
\]
If \(a\ge0\) this is immediate. If \(a<0\) the increase is \(2av-a^2\), which is nonpositive for \(v\ge0\) and at most \(v^2\) for \(v<0\) by completing the square. Thus using orthogonality and (2),
\[
     \|z_t-\psi_t\|_2^2
        \le \|z_{t-1}-\psi_{t-1}\|_2^2+\|(\psi_t)_-\|_2^2
        \le S .
\]
Also \(\|z_t\|\le1\). For the physical flag projection \(P\), the difference in final marked squared masses is at most \(2\sqrt S\le1/32\). This gives hardness for the clipped threshold \(5/12,7/12\), and membership on that promise by ordinary quantum execution of the unmodified circuit and a constant-error estimate. Nothing is conditioned on the retained mass; the squared-error certificate is in absolute probability units.

The conclusion is that **nonnegative state vectors alone**, even with a constructive small-error replacement of the entire trajectory by a nonnegative recurrence, do not yield a classical simulation without an algorithm for the recurrence. Its local updates remain nonlinear in the squared weights. For example, a rotation on two positive inputs \((a,b)\) may have both outputs positive but involve a term \(2ab\sin\theta\cos\theta\) in a squared output, so replacing it by a basis-probability stochastic kernel is not valid in general. This does not say that exact zero negative mass has the same complexity, or that a positive Wigner model or a stoquastic gate model can be universal. It also does not prove a lower bound against deterministic algorithms for (2). It provides a new explicit, nonrelativized route: an efficient uniform contraction or approximation of these nonnegative local updates on the promised family would decide the full original gap.

[The dependency-free verification script](./verify_near_positive_rebit.py) checks mask independence and sixth moments, signed transport through actual local flag rotations, exact flag probabilities, quadrant preparation and clipping. The uniform reduction and error bounds are analytic.
