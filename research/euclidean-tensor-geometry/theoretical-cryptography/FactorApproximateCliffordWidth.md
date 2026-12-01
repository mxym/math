# Sharp approximate Clifford-frame limits for low-Pauli-norm trajectories

**Question.** Does a known polynomial upper bound on the true Pauli \(\ell_1\) at every primitive force an approximation, in a Clifford frame with \(O(\log N)\) active qubits, to each backward observable? Here \(N\) is the explicit gate-list size. Under either uniform operator-norm or normalized Hilbert–Schmidt error, **no**. The obstruction below uses a standard finite Clifford+\(T\) list with a true trajectory bound \(O(1+\epsilon\sqrt n)\) on \(n\) qubits. Approximating even the initial-cut observable to error \(\epsilon\) needs a linear number of active qubits. It has an exact matching arbitrary-observable Hilbert–Schmidt scaling when \(L\) is the input Pauli norm bound.

A Clifford frame with \(k\) active bits means that after a Clifford change of coordinates the candidate is block diagonal on the other \(n-k\) computational address wires. The frame and all candidate blocks may be freely chosen; this is not a computational search lower bound. The result closes the proposed implication to a single approximate frame for [the moving-sector rank-splitting receiver](FactorMovingHeisenbergSectors.md). It does not constrain mixtures of frames, input-specific approximations, other norm-sensitive representations, or a direct deterministic simulator. These example circuits are easy for a representation that keeps their anticommuting generators.

## 1. Exact distance for a weighted anticommuting family

Write \(\|A\|_{\rm av,2}^2=2^{-n}\operatorname{Tr}A^\dagger A\). Let \(P_1,\ldots,P_M\) be distinct pairwise anticommuting Hermitian Pauli words and \(F=\sum_i a_i P_i\) for real \(a_i\). Order by decreasing \(|a_i|\). For \(q=\min(M,2k+1)\), the least approximation error over **all** Hermitian candidates with a Clifford frame having at most \(k\) active bits is
\[
              \left(\sum_{i>q} a_i^2\right)^{1/2}
                                                        \tag{1}
\]
in **both** normalized Hilbert–Schmidt and operator norm.

To see this, a frame specifies an isotropic binary Pauli subgroup \(S\) of dimension \(n-k\), obtained by taking the inverse Clifford image of the address \(Z\) operators. An operator has this block form precisely when it commutes with each of those operators, which means that its Pauli expansion is supported in \(S^\perp\) for the symplectic commutation pairing. The pairing on \(S^\perp\) has radical \(S\) and rank \(2k\). The Gram matrix of any \(\ell\) of the anticommuting labels is \(I_\ell+J_\ell\) over \(\mathbb F_2\), and has rank \(2\lfloor\ell/2\rfloor\). Hence at most \(2k+1\) such labels can be retained by any frame. This uses only the Gram rank, even if the labels have one linear dependence. By Pauli orthogonality the squared Hilbert–Schmidt error is at least the sum of the remaining squared coefficients; operator norm is at least the normalized Hilbert–Schmidt norm.

For attainability, take the span \(V\) of the \(q\) largest labels. Its restricted pairing has rank \(2\lfloor q/2\rfloor\le2k\), since the given Gram matrix is the pullback along a surjection onto \(V\). Symplectic elimination puts \(V\) on at most \(k\) active pairs with its remaining radical on commuting \(Z\)'s, so all \(q\) terms have one allowed frame. Equivalently \(V^\perp\) contains an isotropic subgroup of dimension at least \(n-k\). Use the sum of just those \(q\) terms as candidate. Its error is an anticommuting sum, so its square is \((\sum_{i>q} a_i^2)I\), attaining the same bound in operator norm. This also shows an approximating candidate can be a Hermitian contraction when \(F\) is one.

For comparison, for **any** Hermitian observable \(O\) with Pauli norm \(L\), retaining its \(s\) largest coefficients in a proof of existence gives an error of at most \(L/(2\sqrt s)\) in normalized Hilbert–Schmidt norm. Indeed if these coefficients have total absolute mass \(A\), the largest omitted one is at most \(A/s\) and the squared tail is at most \(A(L-A)/s\le L^2/(4s)\). The retained label span has commutation rank at most \(s\), giving a frame with at most \(\lfloor s/2\rfloor\) active qubits. Thus \(k=O(\min\{n,1+L^2/\epsilon^2\})\) always suffices in that norm, as an existence statement only. This is not an operator-norm assertion or a way to find the large coefficients.

## 2. An explicit primitive trajectory attaining the obstruction

Take \(n\) a power of two. Let \(m=2n\), and on the original \(n\) qubits use the work words
\[
 P_{2j-1}=Z_1\cdots Z_{j-1}X_j,\qquad
 P_{2j}=Z_1\cdots Z_{j-1}Y_j\quad(1\le j\le n),\qquad
 P_0=Z_1\cdots Z_n.
\]
All \(2n+1\) words pairwise anticommute, including the added parity \(P_0\). Let \(0<\epsilon\le1/4\) and \(\eta=2\epsilon\). The intended input-cut observable is
\[
                 F=\sqrt{1-\eta^2}\,P_0+
                          \frac{\eta}{\sqrt m}\sum_{i=1}^m P_i .  \tag{2}
\]
This is a Hermitian involution. Its norm \(L_0=\sqrt{1-\eta^2}+\eta\sqrt m\) is its *actual* Pauli coefficient sum. Equation (1), keeping the dominant \(P_0\) and at most \(2k\) tails, gives the exact ideal distance \(\eta\sqrt{1-k/n}\) for each \(0\le k\le n\), in both norms.

To obtain (2), begin at the ordinary measured \(Z_1\) and propagate backwards through the Clifford parity computation to \(P_0\). A rotation about \(iP_0P_1\) mixes \(P_0\) into \(\sqrt{1-\eta^2}P_0+\eta P_1\). For any distinct pair in the family, \(Q=iP_iP_j\) is a Hermitian Pauli up to a signed phase choice. Backward conjugation by the rotation \(\exp(-i\theta Q/2)\) maps \(P_i\) to \(\cos\theta\,P_i+\sin\theta\,P_j\) with the appropriate sign, and leaves every other family member fixed. Split the \(P_1\) component repeatedly into an occupied and a previously unused family label at angle \(\theta=\pi/4\), in a balanced binary schedule. Since \(m\) is a power of two, there are \(m-1\) splits and each final tail weight is \(\eta/\sqrt m\). The tail's Euclidean norm is \(\eta\) at every split. Its \(\ell_1\) is at most \(\eta\sqrt m\), so the exact full norm at the completed split cuts is at most \(1+\eta\sqrt m\).

Each split is exactly a Clifford conjugation of one \(T\) (or its inverse) because \(\exp(-i\pi Q/8)\) is a \(T\)-axis gate up to phase. The Clifford to one physical Pauli axis is explicitly synthesizeable with polynomially many standard one- and two-qubit Clifford primitives. Consequently the same norm bound holds on **every** split primitive: before the central \(T\) it is a Clifford image of the incoming cut and afterwards it is a Clifford image of the outgoing cut. The initial angle with \(\sin\theta=\eta\) need not be exactly in this finite alphabet. Bring its axis to one qubit in the same way, and approximate the single-qubit rotation to operator accuracy \(2^{-n-5}\epsilon\), with no added qubits, by [constructive Solovay–Kitaev](https://arxiv.org/abs/quant-ph/0505030). Required precision has polynomial bit length in the width and target accuracy parameter. Throughout this single-qubit synthesis the incoming Pauli has a single-qubit Bloch axis tensor an unchanged Pauli, so the true norm at its unfinished primitives is at most \(\sqrt3\). Subsequent unitary propagation preserves the operator error, at most \(2^{-n-4}\epsilon\). On \(n\) qubits \(\|E\|_{\mathcal P,1}\le2^n\|E\|_\infty\) by normalized trace Cauchy–Schwarz, so errors from this initial synthesis add at most \(\epsilon/16\) to the true norm at every later primitive. No approximate macro gate is left in the written Clifford+\(T\) list.

In total the compiled list has the **known true all-cut bound**
\[
                   L \le \max\{\sqrt3,\,1+2\epsilon\sqrt{2n}
                                                    +\epsilon/16\}.   \tag{3}
\]
It has deterministic polynomial construction cost in \(n\) and the parameter bit length (including \(\log(1/\epsilon)\)). Its actual input-cut observable differs from (2) by less than \(\epsilon/16\) in both requested error norms. By the distance triangle inequality, if a Clifford frame with \(k\) active bits achieves error at most \(\epsilon\), then \(2\epsilon\sqrt{1-k/n}\le(17/16)\epsilon\). In particular \(k>2n/3\). The lower bound therefore holds for the **actual** gate table, not just the ideal continuous description. The all-zero physical input has ideal bias \(\sqrt{1-\eta^2}\), and the same standard NO gap survives synthesis; a final sign flip gives the YES gap with no change to (3) or to distances. These two decisions are simple and no PromiseBQP hardness is asserted.

For a fixed-accuracy example requiring no approximate angle at all, choose \(\eta=1/\sqrt2\). The initial mixing is another exact \(T\)-axis rotation, and the remaining construction and (1) apply directly. The parameter-dependent version above is useful for the sharp \(L^2/\epsilon^2\) scaling.

Moreover small commutators with **individual** frame generators are not a global block approximation. For the all-\(Z\) center at the ideal cut, each \(\|[F,Z_j]\|_\infty=2\eta/\sqrt n\) because \(Z_j\) anticommutes with exactly the two tail words on site \(j\). Nevertheless the distance to that fully diagonal frame is \(\eta\). This shows exactly the accumulation to be controlled if approximate commuting generators, rather than the block error, are the available data.

## 3. Consequences and the missing bridge

For a fixed constant target error such as \(1/20\), the listed circuits have polynomial (indeed \(O(\sqrt n)\)) true Pauli norm throughout and require linear active width, even if all optimizing Clifford charts can be chosen independently at each real cut. Normalized Hilbert–Schmidt approximation cannot rescue the logarithmic-width goal, and operator-norm approximation has exactly the same ideal obstruction rather than only an exponentially small pure-input mismatch. Equations (1)–(3) exhibit the \(L^2/\epsilon^2\) worst-case active-width scale, up to constants and the cap at \(n\), for the generic Hilbert–Schmidt existence bound. They do not show such a lower bound at a fixed near-minimum \(L\) and fixed error.

The contrast is algebraic: this family always lives in a very small written **linear** collection of pairwise anticommuting generators, yet cannot be compressed into one Clifford center with few active bits. A general nontruncating algorithm would have to exploit some different representation, or the actual input/readout alone instead of one operator-wide Clifford frame. Full polynomial \(\ell_1\) still does not give such an algorithm, nor does this witness say such an algorithm is impossible. The companion exact-arithmetic checks verify the Pauli Gram-rank argument against exhaustive small isotropic subspaces, and verify the native-angle splitting and exact error formula.
