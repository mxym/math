# Limits of reusable compilation into affine-flat native trajectories

The target class is the explicit real circuit model of [affine-flat support reconstruction](FactorAffineFlatSupportReconstruction.md): at each actual cut the pure state lies close in Euclidean norm to a real signed flat vector on an affine binary support, with total error at most \(0.01\). The full physical output is one ordinary bit, not a rescaled amplitude. Uniform gap-preserving compilation to that approximate class would give \(\mathrm{PromiseBQP}\subseteq\mathrm{PromiseBPP}\); the exact version would instead give \(\mathrm P=\mathrm{BQP}\) for total languages. Here we directly test natural **compilation** routes, not the state reconstruction algorithm. We show a sharp geometric obstruction to real linear code simulation and an exponential-width obstruction to a broader nonlinear phase-transport route.

Neither conclusion excludes an arbitrary output-specific compiler which reads the entire promised gate table and need not simulate any logical state at an intermediate interface.

## 1. Geometry of the admissible code states

Use real unit vectors throughout. A signed flat state on an affine \(S\subseteq\mathbb F_2^m\) is a vector of entries \(\pm|S|^{-1/2}\) on \(S\), zero elsewhere. If two such states use distinct supports, their absolute overlap is at most \(1/\sqrt2\). Indeed, unequal support sizes are powers of two and intersection is at most the smaller size, and distinct equal-size affine supports meet in at most half the points. Thus the angular separation is at least \(\pi/4\) (also on real rays). Put
\[
          \delta_*=\sqrt{2-2\cos(\pi/8)}=2\sin(\pi/16).
\]
For any \(\delta<\delta_*\) the closed radius-\(\delta\) Euclidean neighborhoods of these unit vectors are disjoint across distinct supports. This uses the angle triangle inequality, not a lower bound obtained by dividing chord distance by two. There are finitely many affine supports for fixed physical width, each with finitely many signs; their separated neighborhoods partition the allowed set into closed-and-open pieces.

Consequently, a **continuous** family of physical unit vectors on a connected domain that remains \(\delta\)-close to signed affine-flat states has one common approximating support. Signs may vary; the conclusion is not that the family is constant. This remains true for normalized nonlinear encodings, and for approximate states or approximate global sign choices as long as the stated distance after phase alignment is below the same threshold. A change of support therefore requires leaving this neighborhood somewhere along a connected family.

A useful immediate limitation is at the readout interface. If this connected family includes two states requiring opposite outcomes under the **same** fixed reusable decoder, and the decoder followed by the final gate again produces \(\delta\)-affine-flat states throughout the domain, the terminal support is common too. Each true single-bit probability differs by at most \(\delta\) from the fair marginal on that common support (pure-state trace distance is at most the Euclidean vector error). Two outputs cannot differ by \(1/3\) at \(\delta=0.01\). This conclusion requires flatness at both promised endpoints **and between them**. One cannot apply it merely to two disconnected YES/NO preparation regions.

## 2. Sharp impossibility of a reusable real linear encoding

Suppose a real isometry \(V\) encodes a logical rebit plane at a common physical cut. As \(\theta\) varies, write the physical states \(u_\theta=x\cos\theta+y\sin\theta\) where \(x,y\) are fixed orthonormal real vectors. If the entire circle has distance \(<\delta_*\) to the affine-flat set, section 1 forces a common support \(S\). Its best overlap at \(\theta\), over arbitrary flat signs on \(S\), is \(\sum_{s\in S}|u_\theta(s)|/\sqrt{|S|}\). The mean over the circle satisfies
\[
 \frac{2}{\pi\sqrt{|S|}}\sum_{s\in S}\sqrt{x_s^2+y_s^2}
 \le\frac{2\sqrt2}{\pi}<\cos(\pi/8).
\]
The integral uses the mean absolute cosine \(2/\pi\); the inequality is Cauchy--Schwarz and \(\|x\|=\|y\|=1\). This contradicts the supposed approximation. More specifically, if all states are forced to use a single support, some distance is at least \(\sqrt{2-4\sqrt2/\pi}\), about \(0.447\). If support is allowed to change, the optimal worst-case obstruction is \(\delta_*\), about \(0.390\). It is tight: for the ordinary real one-qubit encoding the eight signed flat vectors are precisely the circle directions spaced by \(\pi/4\), and halfway directions are at distance \(\delta_*\).

This can be falsified in any proposed uniform reusable code without demanding a continuum of source descriptions. Take a fixed finite angular mesh of constant precision, prepare each logical state to constant error using the [real-universal Hadamard--Toffoli alphabet](https://arxiv.org/abs/quant-ph/0301040), and compare at the same logical cut (the preparation words may be identity-padded). If the compiled vectors approximate the **same** isometry on these states, the mesh radius plus the simulation and flatness errors bound the omitted points by triangle inequality. Any sum below \(\delta_*\) is impossible. This also applies to a time-dependent code chosen independently of the word at that tested cut. It is not a lower bound if a whole-word optimizer rewrites the preparations or uses unrelated encodings for them.

A different word-specific trick is to tensor the logical state with a catalyst, then apply a signed basis permutation. This also does not flatten a single tilted factor, even with an arbitrary non-flat catalyst chosen from the whole gate list. For \((\cos(\pi/8)|0\rangle+\sin(\pi/8)|1\rangle)\otimes|c\rangle\), group the amplitudes in pairs labelled by a coordinate of \(c\), undoing the chosen permutation to identify the pairs. On each pair a flat candidate has magnitude direction along one axis or the equal-magnitude diagonal, or is zero. Its overlap with the tilted direction is at most \(\cos(\pi/8)\) times the product of the two pair norms. Sum by Cauchy--Schwarz over the pairs to get global overlap at most \(\cos(\pi/8)\) and distance at least \(\delta_*\). This particular bound even allows the flat candidate's support to be an arbitrary subset. It says nothing about genuinely entangling nonlinear encodings.

## 3. Robust nonlinear obstruction for monomial transport of logical phases

It is natural to try nonlinear feature codes: use many sign patterns so that a fresh logical state remains represented by almost uniform computational magnitudes, and implement logical changes of phase as physical reversible permutations with optional signs. The following obstruction does **not** assume a formula for the feature map, linearity, exact flatness, exact permutation covariance, or a Gaussian sampling model.

Let \(D=2^n\) be the logical dimension, \(e_0,\ldots,e_{D-1}\) its real basis and \(N=2^m\) the physical dimension. For every \(1\le j<D\) let \(u_j^+\) and \(u_j^-\) be the prescribed code vectors of
\[
                 v_j^\pm=(e_0\pm e_j)/\sqrt2 .
\]
Assume:

1. All these physical unit vectors are \(0.01\)-close to signed flats on one **common** support \(S\) of size \(M\). This also follows from section 1 for any continuous encoder with the stated affine-flat promise on the connected logical unit sphere. The argument below does not require them to be flat at any other time.
2. For each \(j\) a physical readout (possibly a different fixed decoder for different \(j\)) separates \(u_j^+\) and \(u_j^-\) by at least \(1/3\) in ordinary accepting probability. These are logical native experiments: an invertible binary linear map sends \(e_j\)'s basis label to a single active bit, and a final \(H\) on that bit distinguishes \(v_j^\pm\) exactly. Thus the stipulated separation is the usual full BQP gap for this simple phase-discrimination family, not a demand for precise probability or full decoding.
3. Write \(\Delta=(\Delta_1,\ldots,\Delta_{D-1})\in\{\pm1\}^{D-1}\) for the logical diagonal sign transform fixing \(e_0\). Each \(\Delta\) has a **single** signed physical permutation \(P_\Delta\) (with a common global sign allowed) such that, for every \(j\) and both input signs, \(P_\Delta u_j^\pm\) is within \(\epsilon\le0.005\) of \(u_j^{\pm\Delta_j}\). A different arbitrary global sign for each input state is not a coherent phase transport assumption and is not used.

Then \(m\ge c(D-1)-2=\Omega(2^n)\) for a universal constant \(c>0\). The requirement on all sign transforms is met, in particular, if reusable monomial gadgets for the individual logical basis-pattern sign flips have common vector error at most \(1/[200(D-1)]\) on these code vectors: compose at most \(D-1\) gadgets and telescope under isometries. Every individual logical pattern flip is an explicit \(O(\operatorname{poly}(n))\)-length source word (conjugate zero literals by \(X\), implement multiply controlled \(X\) into a phase target \(|-\rangle\), and clean work). The accuracy in this consequence has only \(O(n)\) bits. This does not assert that per-gate constant-error gadgets for only short words promise accurate transport for an exponentially long composition, nor that the encoder has fixed width if it is allowed to depend on that full source length.

**Proof.** Choose flat approximants \(\bar u_j^\pm\) on \(S\) and form \(\bar d_j=(\bar u_j^+-\bar u_j^-)/2\). Its entries are in \(\{0,\pm1/\sqrt M\}\). The readout gap and contractivity of trace distance imply \(\|u_j^+-u_j^-\|_2\ge1/3\), so
\[
 \|\bar d_j\|_2^2\ge \left(\frac{1/3-0.02}{2}\right)^2> \beta=1/50 .
\]
Similarly \(\|P_\Delta\bar d_j-\Delta_j\bar d_j\|_2\le\eta=\epsilon+0.02\le1/40\) for every \(\Delta,j\). List the rows \(r_s=(\sqrt M\bar d_j(s))_{1\le j<D}\in\{0,\pm1\}^{D-1}\), for \(s\in S\). Let \(J_s\) be the nonzero positions, \(h_s=|J_s|\). The sum of row densities is at least \(\beta(D-1)M\) active entries. Rows with \(h_s\ge\beta(D-1)/2\) account for at least \(\beta(D-1)M/2\) active entries by discarding the others.

For fixed \(\Delta\), compare each active entry in row \(s\) against the corresponding entry of the source row of its signed physical permutation, treating a source outside \(S\) as the zero row. Every mismatch costs at least \(1/M\) in one of the squared column errors. Their total count over all \(s,j\) is at most \(M(D-1)\eta^2\). Average over uniform \(\Delta\) and weight the dense rows by \(h_s\). There is a fixed dense row \(s_0\) whose expected mismatch fraction on \(J_{s_0}\) is at most \(2\eta^2/\beta\le1/16\). Hence at least half the sign patterns \(\Delta\) admit the corresponding physical source row with at most \(h_{s_0}/8\) mismatches to \((\Delta_j r_{s_0,j})_{j\in J_{s_0}}\). A source outside \(S\) cannot be one of these matches.

For this fixed row, the target restricted signs are independent fair bits as \(\Delta\) varies. They are covered on at least half the binary cube by Hamming balls of radius \(h_{s_0}/8\) about at most \(2M\) ternary centers (one row and a common sign). Replacing a zero center coordinate by either sign can only enlarge its covered set of binary strings. Each such ball has size at most \(2^{h_2(1/8)h_{s_0}}\), with \(h_2\) binary entropy. Thus
\[
       m\ge\log_2 M
        \ge (1-h_2(1/8))\,\frac{\beta(D-1)}2-2 .
\]
This bound is on the number of physical qubits of that reusable interface, not merely on the number of distinct signed permutation matrices. It does not depend on the time to implement the physical permutations.

## 4. Scope

These arguments target two concrete approaches to the all-cut compilation, not just special fixed gate tables. Linear real reusable codes already fail a constant geometric error test before considering cumulative error. Allowing nonlinear phase features removes that proof, but keeping a common near-flat support, coherent monomial phase transport and a real constant-gap decoder requires exponential width. An alternative reducing every promised source would need to avoid at least one of those constraints, for example through a word-dependent encoding that need not support a family of reusable logical phase operations, or physically non-monomial transport. The result does not rule out that possibility, does not upgrade the approximate simulator from randomized to deterministic, and does not separate P from BQP.
