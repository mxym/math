# Recognizing a common control plane for real Clifford–CCZ readout

This is a deterministic **sufficient** circuit compiler, not a general simulation theorem. Its input is an explicitly listed real Clifford plus CCZ circuit, a computational-zero initialization, and one final Z readout (or a specified signed real Pauli readout). A preceding real Clifford may prepare an arbitrary real stabilizer state. We neither approximate the full output distribution nor claim that every BQP circuit admits the certificate below.

## 1. An intrinsic deletion parameter for a fixed Pauli-cube presentation

Slide the fixed real Clifford gates to the output. Each original CCZ becomes
\[
G_j=I-2\prod_{i=1}^3 (I-P_{ji})/2 ,
\]
where the three independent commuting real, symmetric, signed Paulis are obtained by conjugating the three original Z axes by the inverse of the preceding **Clifford-only** prefix. Their product order is retained. The final Clifford conjugates the readout and otherwise disappears. Pauli labels are \(v=(a,b)\) for \(X^a Z^b\); their commutator and transpose signs are given by
\[
[v,w]=a\cdot b'+b\cdot a',\qquad q(v)=a\cdot b.
\]
Thus each occurrence has a three-dimensional totally singular label space \(S_j\). Sign bits are retained separately. Reordering CCZ gates is not part of this flattening.

For a retained set \(I\), let \(H_I=\sum_{j\in I}S_j\) and \(R_I=H_I\cap H_I^\perp\). Call a common control plane a totally singular subspace \(C\subseteq H_I^\perp\) with \(\dim(S_j\cap C)\ge 2\) for each retained \(j\). The exact test is
\[
\text{a common control plane exists}\quad\Longleftrightarrow\quad
\dim(S_j\cap R_I)\ge2\quad(j\in I).
\]
Indeed \(S_j\cap C\subseteq R_I\) for necessity. For sufficiency, \(q\) is linear on \(R_I\), since its polarization is the commutator, and \(C=R_I\cap\ker(q|_{R_I})\) has all the desired intersections because \(q\) vanishes on \(S_j\). The kernel cannot in general be omitted merely because a radical is isotropic.

Let \(B\) be the least number of cube **occurrences** to delete before this test holds. For an allowed integer budget \(b\), one can find a qualifying set or prove \(B>b\) in \(3^b\operatorname{poly}(n,m)\) bit operations, where \(m\) is the number of listed gates. In fact a failing \(S_i\) gives rank at least two in its array of commutators against the basis vectors of all currently retained cubes. Two independent columns come from occurrences \(j,k\), possibly with \(j=k\). Every retained set containing \(i,j,k\) still fails, because the very same columns remain. Branch on deleting any one of these at most three occurrences. Every yes branch is checked by the same rank criterion, and every feasible solution deletes an occurrence in the witness. The linear algebra is over binary labels of length \(2n\); no computational-basis matrices are formed.

By elementary real Clifford operations one can map the chosen \(C\) to coordinate Z axes on \(d=\dim C\) data qubits in polynomial time. For example, use CNOTs to take any nonzero X part of a basis row to a single pivot, CZs to clear its other Z coordinates (its pivot Z bit is zero because \(q=0\)), and H to turn X into Z. If the row is Z-only, CNOTs suffice. Swap the pivot to its designated coordinate, clear the corresponding Z bit of every other row by row addition, and repeat on the remaining coordinates. The commuting condition means the other rows have no X bit on a completed pivot. Track all Pauli signs through the actual gates.

## 2. From the plane to a physically normalized cubic sum

**Theorem.** For any certified deletion set of size \(B\), the single signed readout has a deterministic additive-\(\epsilon\) estimator running in \(\operatorname{poly}(n,m,1/\epsilon)\,2^{O(B)}\) bit operations (for \(0<\epsilon\le 1\)). In particular, recognition and estimation are deterministic polynomial time when \(B=O(\log(n+m))\), given a logarithmic budget. Arbitrary depth and arbitrary numbers of retained CCZ gates are allowed. The theorem applies also to a real stabilizer input with its real Clifford preparation explicitly supplied.

**Retained gate.** Choose two independent axes in \(S_j\cap C\) and complete them to a basis of \(S_j\). The desired eigenvalue for the product of a subset of the *original signed axes* is \((-1)^{\#\text{chosen axes}}\). Hence the first two axes specify two affine conditions on the data word \(x\), whose product \(w_j(x)\) is an enable of degree at most two. When either test fails the gate is the identity. When both pass, the gate is \(-\eta P\), where \(P\) is the third signed Pauli and \(\eta\) its prescribed eigenvalue. It has no data-X part, since \(C\subseteq H_I^\perp\). Thus the gate contributes a fixed workspace Pauli conditioned on \(w_j\), and a data sign of degree at most three, namely the enable times an affine phase. If the third axis lies entirely in the data plane, it contributes only the sign.

**Deleted gate.** Do not omit it from the physical circuit. Expand it into the eight Paulis of its cube: identity coefficient \(3/4\), and seven coefficients of magnitude \(1/4\). This is an exact expansion with \(\ell_1\) mass \(5/2\). It is valid after the gauge, regardless of individual Pauli weight, and possible skew individual data/workspace factors pose no difficulty when working with signed \(X^aZ^b\) labels.

**Input.** The changed basis takes the zero input (or the specified real stabilizer input) to a real stabilizer packet. Its computational-basis support is affine and its sign is quadratic. To see explicitly why this need not be a product state, project its support onto data to get an affine set \(A\), choose an affine section \(s(x)\) of its workspace words and an injective linear parametrization \(Vt\) of the fibers. On words \((x,s(x)+Vt)\) the phase splits into a quadratic in the free data coordinates, a fixed quadratic in \(t\), and a bilinear form. The data is uniform on \(A\) with its data sign. Prepare a fixed workspace Clifford packet on the \(t\) coordinates, supply the bilinear sign by workspace Z gates enabled by affine functions of \(x\), extend \(V\) to an invertible workspace linear map, and supply \(s(x)\) by workspace X gates enabled by affine functions of \(x\). This realizes precisely the original normalized packet. All constructions use binary linear algebra and quadratic sign tracking. In particular the data dimension of \(A\), not the whole data register size, is the relevant normalizing exponent.

**Joint output.** Fix one expansion branch \(r\) of the deleted gates, with coefficient \(c_r\). Data is translated only by a fixed bit pattern \(u_r\). The common fixed workspace Clifford can be pulled to the readout. The workspace, in that common frame, is the label \(p_r(x)\) of degree at most two, and the scalar sign \(f_r(x)\) has degree at most four. The latter bound comes from the multiplication law \(Z^{b}X^a=(-1)^{a\cdot b}X^a Z^b\), applied to controlled Pauli labels of degree at most two. Importantly:
- \(p_r+p_s\) has degree at most one, because translating data by branch-dependent constants changes any enable only by an affine polynomial; fixed branch Paulis contribute constants.
- \(f_r+f_s\) has degree at most three. The retained gate signs separately have degree at most three. The only degree-four contributions come from multiplying two degree-two workspace label components. Those top two homogeneous parts are branch independent, so the computed degree-four parts are also branch independent.

Let \((a_D,a_W)\) be the translation component of the signed Pauli readout in the common frame. For a pair of branches the bra data is the ket data at \(x+\Delta\) where \(\Delta=a_D+u_r+u_s\). Thus the intersection is empty or specified by
\[
x\in A,\quad x+\Delta\in A,\quad p_r(x)+p_s(x+\Delta)=a_W.
\]
All these equalities are affine because \(p_r,p_s\) agree in their top quadratic parts and the translation is fixed. On this affine locus the sign combines \(f_r(x)+f_s(x+\Delta)\) with the readout's phase on the ket label. This has degree at most three; the readout phase is at most quadratic and constant translation lowers the degree of a difference. Solve the affine equations exactly. On their nonempty solution space \(T\), the pair contributes the exact probability \(|T|/|A|\) times \(c_r c_s\) times an **unamplified** normalized cubic bias (including the Pauli sign). No exponentially amplified raw path bias is being approximated.

There are at most \(64^B\) pairs, and their total absolute coefficient mass is at most
\[
\sum_{r,s}|c_rc_s|\,|T_{rs}|/|A|\;\le\;(25/4)^B.
\]
Set the ordinary cubic bias accuracy to \(\epsilon(4/25)^B\) and enumerate Viola's degree-three generator from a standard explicit small-bias construction. The generator seed length is \(O(\log(n+1)+B+\log(1/\epsilon))\), without input-specific advice, and its finite output average is deterministically evaluated. The sum has physical readout error at most \(\epsilon\); the probability error for a Z decision is half as much. The exponent \(O(B)\) here is not a claim that the present evaluator is fast when \(B\) is large. Polynomial-size degree-four and lower ANFs and dyadic weights suffice: input normalizations and branch denominators use \(O(n+B)\) bits and seed averages use at most the seed length in additional denominator bits. This argument does not substitute an additive cubic-bias estimate for an arbitrarily normalized universal path sum.

## 3. Frozen controls and a sharp negative screen for this presentation

The checker independently compares 84 small physical circuits (including randomly interposed real Clifford gates, and generally non-coordinate choices of the control basis) against integer state-vector sums. It also matches minimum deletion budgets against exhaustive subset tests based on actual radical intersections, rather than reusing the witness search. These cases give 23,029 nonzero joined affine cells, and 83 have a nonzero selected control plane. Eight deliberately scrambled controls each require one exception, including an exact readout \(-1/2\). This tests the signed reduction and normalization, not the seed enumeration performance; the theoretical estimator uses the cited generator.

For the fixed cyclic repeated-matching circuits from the existing depth study, the flattened cubes are pure coordinate X or pure coordinate Z triples. An identical triple with opposite axes has full commutator rank three; at least one occurrence from such a pair must be deleted. Pair disjoint copies on each repeated mask for a lower bound, and retain one whole axis type for an upper bound. At depth six every occurrence pairs with the occurrence three layers away, giving \(B=n\) exactly. This does not contradict the earlier different simulation for these depth-six inputs.

For an additional exact small-width calculation, label each wire X-only, Z-only, or used by both types. An unused wire can be assigned an arbitrary role. An X triangle can be kept if no wire is Z-only and at least two are X-only, and conversely for Z. Any compatible retained subset induces one such role assignment: in a pure X cube the intersection with the radical is the coordinate subspace of wires not touched by any retained Z cube, and vice versa. Conversely keeping all role-compatible cubes never introduces an opposite axis on a single-type wire and gives the required two-dimensional intersections. Hence enumerating \(3^n\) roles computes the exact budget for this special presentation independently of the general witness search.

| Wires | CCZ layers | Cubes | Exact budget or bounds |
|---:|---:|---:|---:|
| 6 | 4 | 8 | 4 |
| 9 | 4 | 12 | 6 |
| 9 | 6 | 18 | 9 |
| 12 | 6 | 24 | 12 |
| 15 | 6 | 30 | 15 (analytic) |
| 15 | 16 | 80 | 40 (all \(3^{15}\) roles) |
| 18 | 10 | 60 | 24 to 30 |

These are structural tests on one fixed flattening. They do not paper over an exact transformation changing the ordered cube collection, do not rule out approximate estimates without a control plane, and are not lower bounds against general deterministic simulation. In particular this compiler does not close the large-width cases of the signed-message experiment.

## 4. Prior ingredients and replay

[Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0304125) give the binary symplectic and signed-quadratic description of Clifford gates and stabilizer states; that representation is not a contribution of this note. [Viola, Theorem 2](https://www.cs.columbia.edu/~viola/papers/d.pdf), gives the explicit fixed-degree bias approximation step. [Ni and Van den Nest](https://arxiv.org/abs/1204.4570) study commuting circuit simulation, including a sampling result for commuting exponentiated Paulis. The retained cubes here need not commute: the two directions of each cube in the common radical leave a third workspace direction that can anticommute across gates. The narrower contribution is the exact basis-free radical test, its small witnesses for deletion, and a compilation to earlier physically normalized signed-bias bounds with no path-history cost. Compare the fixed data/workspace model and the directly specified feedback exceptions in [the previous research note](https://github.com/mxym/math/commit/adcf03fe88fb539118738c48ef402214c60bf2cd). No priority assertion is made.

Run from this directory with Python in ordinary (not optimized) mode and NumPy 2.x:
\[
\texttt{python3 verify\_factor\_pauli\_cube\_control\_compiler.py}.
\]
The imports are the existing neighboring checkers for affine guards, conditional Pauli paths, exceptional Pauli paths, and observable residual streaming. The largest exact role scan uses \(3^{15}\) assignments, streamed in chunks.
