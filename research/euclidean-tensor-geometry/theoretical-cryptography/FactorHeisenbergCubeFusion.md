# Heisenberg Pauli-cube products: an exact Clifford test and observable-specific fusion

This is a sufficient circuit simplification for one observable, and a quantitative limit on keeping just one Clifford operator. It gets around fixed common-monomial-basis obstructions for a family with many opposed cubes, but not on the two frozen deep inputs and not for general BQP.

## 1. The product of two cubes

A real Pauli cube is \(G=I-2\Pi\), where \(\Pi\) is a rank-\(2^{n-3}\) stabilizer projector on three independent commuting real symmetric Pauli axes (including their chosen eigenvalues). Write \(S\subset\mathbb F_2^{2n}\) for its three-dimensional label space; let \(H\) have label space \(T\). Let \(d=\dim(S\cap T)\). Call the target constraints *compatible* if, on every common label, the signed Pauli from the projector subgroup is the same for both projectors. This is equivalently agreement of their two eigenvalue prescriptions on the common subgroup, with the Pauli multiplication signs included.

**Theorem 1.** \(HG\) is Clifford if and only if \(S=T\). For distinct spaces, its normalized squared Hilbert–Schmidt overlap with every Clifford \(V\), even complex, satisfies
\[
\left|2^{-n}\operatorname{Tr}(V^\dagger HG)\right|^2\le 25/32.
\]
Consequently its operator distance from a unit-modulus multiple of any Clifford is at least \(\sqrt{2-5/(2\sqrt2)}>0.48\). Its operator distance from *any scalar multiple* of a Clifford is at least \(\sqrt{7/32}>0.46\).

**Proof.** If the label spaces coincide, take a common real Clifford diagonalizing them. Each projector selects one of the eight binary syndromes on the same three independent eigenbits; the two signs multiply to the difference (over \(\mathbb F_2\), the sum) of two triple affine predicates with independent linear forms. Their common top monomial cancels: the coefficient of the three-way monomial is the parity of a syndrome singleton's truth table, hence one for both. The product is an at-most-quadratic diagonal sign and therefore a real Clifford. No compatibility of the target choices is necessary in this case.

For the converse and the gap, use the trace-orthonormal real Pauli basis \(X^a Z^b\), which is unitary though not necessarily Hermitian. Write the projector as \(2^{-3}\sum_{s\in S}P_s\), where the \(P_s\) form the signed stabilizer subgroup for the selected eigenvalues. Analogously use \(Q_t\) for \(T\). In the compatible case, every label of \(S+T\) has exactly \(2^d\) representations \(s+t\); replacing \((s,t)\) by \((s+u,t+u)\) for \(u\in S\cap T\) does not change the signed product. Indeed the common signed \(P_u=Q_u\) commutes with each subgroup and has square \(I\). In \(HG=I-2\Pi_S-2\Pi_T+4\Pi_T\Pi_S\), the absolute Pauli coefficient numerators over denominator 16 are thus:

| Label class | Magnitude numerator | Multiplicity |
|---|---:|---:|
| \(0\) | \(8+2^d\) | \(1\) |
| \(S\cap T\), nonzero | \(8-2^d\) | \(2^d-1\) |
| Exactly one of \(S,T\) | \(\lvert4-2^d\rvert\) | \(2(8-2^d)\) |
| \(S+T\), outside both | \(2^d\) | \(2^{6-d}-16+2^d\) |

If the constraints are incompatible, some common Pauli prescribes opposite eigenvalues, so \(\Pi_T\Pi_S=0\). Exactly half the common labels agree: the ratio of the two signs is a nontrivial binary character on the common labels. The expansion then has magnitude \(1/2\) with multiplicity \(2^{d-1}\), including the identity, and magnitude \(1/4\) on \(2(8-2^d)\) further labels. All remaining coefficients vanish.

A Clifford has constant Pauli-coefficient magnitude \(1/\sqrt{K}\) on a support of size \(K\) a power of two. One way to see this is to map its normalized Choi stabilizer state to the Bell computational basis by a Clifford, then use the uniform absolute amplitudes of a stabilizer packet. There is no restriction to real Clifford candidates in using this fact. Thus the overlap is at most \(1/\sqrt K\) times the sum of the \(K\) largest absolute Pauli coefficients of \(HG\). It is safe to ignore affine support restrictions and phases; the resulting number is just an upper bound, not asserted attainable. Substituting the above short tables gives the following squared upper bounds after maximizing over powers of two:

| \(d\) | Compatible | Incompatible |
|---:|---:|---:|
| 0 | \(169/256\) | impossible |
| 1 | \(361/512\) | \(49/64\) |
| 2 | \(25/32\) | \(25/32\) |

For example when \(d=2\) is compatible, the ordered nonzero magnitudes are \(3/4\) and seven \(1/4\)'s, maximized at \(K=8\). Values beyond the first power of two larger than the nonzero list only decrease. These bounds are strictly less than 1 and give the two distances by expanding the normalized Frobenius norm and minimizing the complex scalar; operator norm dominates that normalized norm. This proves the claims.

**Single-Clifford backward test.** If the current Heisenberg observable \(K\) is a Clifford, then \(GKG=K (K^\dagger G K)G\) is Clifford exactly when \(K^\dagger S K=S\) at the level of labels. A failed test is not a benign rounding error in uniform operator norm: substituting any one scalar Clifford costs at least the gap of Theorem 1. This does *not* bound the readout error on a specified input; different non-Clifford parts can cancel in later propagation.

When the test succeeds, the update is constructive at polynomial cost. Identify the two signs on three syndrome bits and keep their quadratic difference, including its constant. Under conjugation by this quadratic sign, a signed Pauli with syndrome translation \(a\) picks up the affine derivative of that quadratic at shift \(a\). The constant gives a Pauli sign, and the three linear coefficients specify products of the three commuting axes. Update the ordinary Clifford tableau by this rule; the constant of the quadratic sign itself is kept in a Clifford gate list if an exact global phase is needed.

## 2. Leaving a short cube word instead

A useful exact rule holds even when the one-Clifford test fails. Suppose \(d=2\), the common constraints are compatible, and all axes of one cube commute with all axes of the other. Let \(P\) be the projector onto their shared two-axis constraints. Outside \(P\) both cubes are identity; inside \(P\) each is minus a signed Pauli for its remaining axis. The product inside \(P\) is the product of those two Pauli axes. They commute, and its label is independent of the two common axes. Therefore the pair is exactly **one new Pauli cube**, using the two shared constraints and the minus eigenspace of this product. The signed subgroup derivation fixes the desired eigenvalues; just intersecting unsigned supports would not suffice. If the remaining axes anticommute instead, the enabled product is skew and the one-cube rule is not applied here.

Two Pauli cubes commute if and only if their cross commutator rank is zero or their common target constraints are incompatible. The rank-zero case has commuting Pauli expansions. In the incompatible case the projector product in either order is zero. Otherwise some pair of axes anticommutes, and all decompositions of its sum label have the same sign and commutator bit (a common added label commutes with both spaces). Thus the two orderings have opposite nonzero coefficients at that label.

These operations give an exact, observable-specific conditional compiler. Flatten the fixed Clifford prefixes as in the [previous compiler](FactorPauliCubeMonomialCompiler.md). Represent the current Heisenberg observable as \(K W\), with \(K\) a single Clifford and \(W\) an ordered cube word. Initially \(K\) is the transformed Pauli readout and \(W\) is empty. Processing the next cube \(G\) backward inserts \(K^\dagger G K\) at the left of \(W\) and \(G\) at the right. Reorder only across commuting intermediate cubes. When a pair merges into one cube as above, shorten the word. For equal label spaces merge the pair into a Clifford and move it all the way left through the preceding portion of \(W\), conjugating those cubes by the inverse of that Clifford, and append it to \(K\). Keep the actual Clifford factors, not just their action modulo global phase. Every reduction decreases the number of explicit cube occurrences, so polynomial-time preprocessing suffices (a brute scan over all pairs and intermediates is already polynomial). The procedure need not be optimal; no unrestricted search over equivalent cube words is invoked.

If the final length is \(k=O(\log(n+m))\), expand \(W\) into \(8^k\) exact weighted Pauli terms. For each term, the overlap of \(K\) times that Pauli on the original stabilizer input is an efficiently computed signed stabilizer overlap. Such overlaps are exactly represented in \(\mathbb Q(\sqrt2)\), with polynomial bit length for a polynomial-sized real Clifford and logarithmic \(k\). Thus the one physical readout is evaluated deterministically in \(8^k\operatorname{poly}(n,m)\) bit operations. This theorem does not require small intermediate word length, but it provides no useful simulation cost bound when the final word is large.

## 3. Physical calibrations and the scope of the failure

Here is a growing family in which a common monomial gauge would need a linear number of excluded cubes but the observable simplifies exactly. Let the output be \(X_0\) just after the last \(G_0=\mathrm{CCZ}(0,1,2)\), so after propagating that last gate the observable is \(K_0=X_0\mathrm{CZ}(1,2)\). On a fresh wire \(w_i\) choose two earlier cube occurrences with respective signed axes
\[
 (Z_0 X_1,Z_2,Z_{w_i}),\qquad (Z_0 X_2,Z_1,X_{w_i}),
\]
targeting the \(-1\) eigenspace for each displayed axis. They are ordinary real-Clifford conjugates of CCZ. Both cubes commute exactly with \(K_0\), because \(K_0\) fixes the last two axes and maps the first to minus itself times the second. On the prescribed \(-1\) second-axis sector that change is invisible. In contrast each cube's first axis anticommutes with the original \(X_0\). The cross commutator matrix of each pair has full rank 3, so no common monomial gauge can keep both, independently of other pairs or the initial Clifford. Thus at least \(m\) cubes among \(2m\) earlier occurrences must be excluded in that presentation. But backward readout simplifies to \(K_0\) with no leftover word at all. On an all-plus input the physical bias is \(1/2\), including the \(m=128\) case with 131 wires and 257 actual cubic gates. A final H on wire 0 implements the \(X_0\) readout as a standard Z readout.

For comparison, the frozen cyclic same-matchings have the following exact profiles. The pure Clifford prefix count means the number of successful cubes processed backward before the first failed single-Clifford update. On each deep fixture that first failed pair is nevertheless a valid one-cube merge (compatible \(d=2\), cross rank zero). Continuing the greedy rules does **not** keep the word short.

| Wires | CCZ layers | Original cubes | Pure Clifford prefix | Final residual cubes |
|---:|---:|---:|---:|---:|
| 6 | 6 | 12 | 2 | 18 |
| 9 | 6 | 18 | 3 | 27 |
| 15 | 16 | 80 | 7 | 139 |
| 18 | 10 | 60 | 6 | 95 |

This sharp negative observation explains why a single Clifford or this restricted short-word representation cannot replace the existing signed buckets on those deep examples. It does not rule out a different residual representation, a better simplifier, or structured observable-dependent approximations. None of these facts establishes either direction of P versus BQP.

## 4. References and checks

The phase-tableau and Choi stabilizer ingredients are standard, as in [Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0304125). For the Pauli support of ordinary Clifford operators see also [Pllaha, Rengaswamy, Tirkkonen and Calderbank](https://arxiv.org/abs/2006.14040). The specific cube-pair counting, gap, exact fusion and observable-dependent finite tests above are the scope of the note. No priority assertion is made.

Run \(\texttt{python3 verify\_factor\_heisenberg\_cube\_fusion.py}\) with normal assertions and NumPy from this directory. It replays 1,400 signed products spanning all seven intersection/compatibility types, 300 independent integer computational-basis matrix normalizer checks (139 pass and 161 fail the test), 36 full observable identities after every step (including 172 equal-space and 9 one-cube fusions), and the analytic long circuit and frozen profiles. The checker tests the exact word transformations and not scheduling optimizations.
