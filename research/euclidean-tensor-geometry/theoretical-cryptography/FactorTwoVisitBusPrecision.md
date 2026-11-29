# One versus two bus contacts for exact Pauli readout

A single-qubit bus interacts in sequence with product-initialized leaves; there are no leaf-to-leaf gates, measurements before the final readout, or postselection. One visit per leaf is easy for exact Pauli expectations. Two visits already make one specified Pauli parity \(\#\mathrm P\)-hard to evaluate exactly. The hard instances also lie at **zero** distance from the phase-trajectory class with a deterministic bounded-error simulation, isolating the exact-precision boundary.

## Model and theorem

The input specifies the initial pure product, all bus–leaf gates in order, and a single product Pauli observable; its \(\pm1\) outcome is the final parity. Single-site gates may be included; in the hard instances they are not needed after initialization. A visit is a listed two-qubit primitive on the bus and one leaf. Gate entries belong to a fixed algebraic number field and have explicit polynomial-bit descriptions; the hardness uses a fixed finite gate set. No global gate is counted as one visit. In particular the fixed two-qubit primitive \(\mathrm{SWAP}\,e^{i\alpha Z\otimes Z}\) is allowed as a single gate, not asserted to be one \(H,T,\mathrm{CNOT}\) gate.

1. If every leaf is visited at most once, the exact Pauli expectation is computable in deterministic polynomial bit time.
2. If every leaf is visited at most twice, this same exact function is \(\#\mathrm P\)-hard under one exact query followed by polynomial-time arithmetic. The hard circuits are pure, start in the known all-plus state, have diagonal logical phase graph of maximum degree three, and use only two-qubit members of a fixed finite gate set. Their true checkpoint states are exactly full-support phase digit states with \(p=2,r=5,d=8\) in the [affine-trajectory model](FactorAffinePhaseTrajectories.md).

The hardness applies to a **Pauli string**, not to a Pauli on the final bus alone. There is no implied hardness for constant-gap decisions, approximate sampling, or arbitrary additive accuracy. The corresponding bounded-error promised decisions here are already in deterministic P by the phase-trajectory theorem.

## 1. One visit: a two-dimensional transfer

Move all single-site gates on a leaf before or after its sole bus interaction into its input state \(\rho_i\) or output observable \(O_i\), respectively. If the current bus matrix is \(R\), the next interaction \(U_i\) replaces it by
\[
 R\longmapsto \operatorname{Tr}_i[(I\otimes O_i)
                         U_i(R\otimes\rho_i)U_i^\dagger].
\]
Apply the intervening bus-only gates explicitly and take its final trace against the bus observable. Untouched leaves contribute independent scalars. The transfers are constant-dimensional linear maps over a fixed number field. Number-field degree is constant and multiplication increases the denominator and numerator bit bounds by at most the cumulative input bit lengths plus a linear operation-count bound, so exact arithmetic has polynomial cost. The same argument works for arbitrary product observables in the fixed field.

## 2. An exact counting target with nonnegative pair penalties

Take a Boolean circuit of AND and NOT gates and regard each internal wire, and each input, as a bit variable. The penalty
\(xy-2xz-2yz+3z\) is a nonnegative integer on bits and zero exactly when \(z=x\wedge y\). A NOT relation uses \((x+z-1)^2\), and output one uses \(1-o\). (A fixed constant wire may be penalized by \(x\) or \(1-x\).) Their sum \(E\) is a nonnegative quadratic Boolean polynomial, using \(x^2=x\). Zero-energy assignments are in bijection with accepting inputs since all internal wires are determined.

Introduce a reference sign \(s_0\) and one sign \(s_i\) per bit, with bit \(x_i=(1-s_0s_i)/2\). Every bit assignment has exactly two sign lifts. Expanding gives
\[
        4E=C+\sum_{i<j}J_{ij}s_i s_j
\]
for integer coefficients (allowing \(i=0\)). Let \(B=\sum |J_{ij}|\). Form the nonnegative integer cost \(H\) by including \(|J_{ij}|\) penalties of equality for \(J_{ij}>0\), inequality for \(J_{ij}<0\). Then \(2H=B+\sum J_{ij}s_i s_j\), so
\[
                      H=H_0+2E,\qquad H_0=(B-C)/2.
\]
All coefficients, and \(B\), have polynomial magnitude in the source circuit size. The threshold \(H_0\) is integral by evaluation on any sign assignment. If outside \([0,B]\) the answer is zero. Write \(t\) for the number of signs, including the reference, and define
\[
                 F(z)=\sum_{\boldsymbol s\in\{\pm1\}^t}
                                        z^{H(\boldsymbol s)} .
\]
The desired count is half its coefficient at \(H_0\).

The proof will get \(F(1/R)\) from **one** exact expectation, with \(R=2^{t+1}\). The integer \(R^B F(1/R)\) then has the coefficients of \(F\) as base-\(R\) digits in reverse exponent order (every coefficient is at most \(2^t<R\)). Extract the \(R^{B-H_0}\) digit and divide by two. Its exact bit length is polynomial.

## 3. Ports, mediators, and two visits

All physical qubits start in \(|+\rangle\). Draw a graph with one active type, the **clone** ports, and one mediator type. For each logical sign make a block of clone vertices, with as many ports as its penalty incidences and optional spacers. Consecutive clones are joined by **alternation mediators**: each is between its two clones in the ordering and has only those two neighbors, both at angle \(\pi/8\). They will enforce that the clone of index \(v\) in the block carries spin \((-1)^v s_i\), with the block's first clone at index zero.

For each unit penalty in \(H\) make \(j=2(t+1)\) replicas, each using fresh ports of its two signs. Include one **weighted mediator** per replica, with those ports as its only neighbors. Both weighted angles are \(\pi/16\). For a logical equality cost choose even-index ports on both signs; for an inequality cost choose one even and one odd. To obtain a port's prescribed parity insert at most one unused spacer before it, and keep at least one clone for an isolated sign. All weighted mediators occur **after every clone block** in the ordering. Each clone is a port to at most one weighted mediator; its graph degree is therefore at most three. No mediator is a clone, and every nonzero edge crosses the partition. The whole size is polynomial.

Prepare the diagonal phase state by holding the current logical vertex on the bus. To advance to the next vertex, interact with a new physical leaf by \(\mathrm{SWAP}\,e^{i\alpha Z\otimes Z}\), with the listed angle on a consecutive alternation-block edge or \(\alpha=0\) if there is no such edge. This deposits the processed vertex in that new leaf and leaves the next vertex on the bus. When a weighted mediator is current, visit its two previously stored port leaves with the indicated \(e^{i\alpha Z\otimes Z}\) (without swaps), before advancing. Each port had its deposition contact and has precisely that one optional return contact. Other leaves never return. Logical labels and the final Pauli mask are obtainable by tracking these swaps. At the terminal step the last logical vertex remains on the bus. This construction uses only \(\mathrm{SWAP}\), the fixed advance gate for \(\pi/8\), and the fixed return gate for \(\pi/16\). Both nonzero angles are positive.

Up to the known logical permutation the resulting state is
\[
       2^{-n/2}\sum_{\boldsymbol z\in\{\pm1\}^n}
                          e^{i\sum_{e=\{u,v\}}\alpha_e z_u z_v}
                                  |\boldsymbol z\rangle_Z.
\]
Measure \(X\) on every clone (identity on mediators) and output the product of the signs. Flipping all clone spins reverses the entire phase, because all edges cross the partition. Conditional on the clone spins, summing the uniform spin of a mediator with neighbors \(u,v\) gives
\(\cos(2\alpha_1 z_u+2\alpha_2 z_v)\). For an alternation mediator this is 1 on opposite signs and 0 on equal signs. The surviving clone assignment of each block is therefore unique after fixing its first sign. For a weighted mediator the factor is \(c=1/\sqrt2\) when its **physical** port signs are equal, and 1 otherwise. By the assigned parities this is exactly the prescribed logical cost. Thus the \(j\) replicas multiply the cost factor to \(c^j=1/R\).

If \(N\) is the total number of clones, the final Pauli expectation is exactly
\[
                              2^{-N} F(1/R).                          \tag{1}
\]
This is a rational dyadic answer, even though the allowed gates lie in a fixed cyclotomic field. The one-query extraction from Section 2 proves the claim. The \(2^{-N}\) factor is part of the model; discarding it would incorrectly turn an exact reduction into a constant-gap one.

## 4. Hard instances are exact bounded-degree phase trajectories

Every gate is a diagonal phase or such a phase followed by a permutation, so at every checkpoint the amplitudes have equal modulus. In the current physical coordinates the phase is \(\exp(i\pi P(x)/16)\), where, up to a constant global phase, \(P\) is an integer sum of terms \(\ell_i x_i\) with even coefficients and \(q_{ij}x_i x_j\) with coefficients divisible by four. Indeed each edge exponent arises from an integer multiple of \((1-2x_i)(1-2x_j)\). This is true at partial times as well: swaps only permute coordinates.

Work modulo 32 and take nonnegative representatives of the coefficients. Over \(\mathbb F_2\), the coefficient of \(u^{2^b}\) in \((1+u)^{P(x)}\) is bit \(b\) of \(P(x)\); this follows directly from the binary factorization into \((1+u^{2^a})\)'s. For a Boolean monomial \(m(x)\) of degree one or two, split its coefficient into binary digits. The corresponding factors are \(1+m(x)u^{2^a}\), for each nonzero digit \(a\) of that coefficient. Every such factor has \(\deg m\le 2^{a-1}\), since the exponent coefficient was even for a linear term and divisible by four for a quadratic term. Consequently the coefficient of \(u^{2^b}\) is a binary polynomial of degree at most \(2^{b-1}\) for \(b\ge1\); bit zero is constant. The five bits, up to \(b=4\), have degree at most eight. Removing the constant phase here is done before the bit-degree argument, not by assuming that carry operations preserve a degree class. This gives the claimed exact phase-trajectory inclusion.

If all diagonal two-body angles were integer multiples of \(\pi/8\), this construction could not give the same exact obstruction: in that coarser grid the doubled angles in any Pauli-string derivative are integer multiples of \(\pi/4\), which are Clifford \(ZZ\) rotations. A possible linear Pauli character is Clifford as well, so the corresponding uniform-state overlap is exactly computable by stabilizer arithmetic on any logical phase graph. Our positive return angle \(\pi/16\) is one finer dyadic grid.

## Related results and scope

[Fujii and Morimae](https://arxiv.org/abs/1311.2128) connect commuting quantum circuits and Ising partition functions; [Bremner, Jozsa and Shepherd](https://arxiv.org/abs/1005.1407) study IQP sampling. [Pichler, Choi, Zoller and Lukin](https://arxiv.org/abs/1702.02119) already give a two-interaction single-emitter scheme producing resources for universal **adaptive** measurement-based computation. The present reduction targets a fixed, nonadaptive Pauli parity, with a one-versus-two contact boundary for the exact scalar and a proof that those hard exact instances still meet the additive simulation promise. It does not exchange adaptive measurements for a constant-gap final parity, or settle \(P\) versus \(BQP\).

[Exact regression](verify_factor_two_visit_bus_precision.py) checks the bit penalties, reference sign identity, mediator formula, contact count, single-query digit extraction, and finite Boolean phase digit degree.
