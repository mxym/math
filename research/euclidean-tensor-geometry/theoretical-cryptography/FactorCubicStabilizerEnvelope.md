# The stabilizer envelope of a cubic-dressed initialized code

A fixed initialized ancilla register means that the permitted inputs of a shallow circuit are a **stabilizer code**, not the entire computational basis after changing frames. The full-basis rigidity of [the global-parity result](./FactorCubicGlobalParity.md) therefore does not automatically apply.

We give a computable exact criterion for when a weighted cubic phase sends an arbitrary stabilizer code to a possibly different stabilizer code, and otherwise identify its smallest stabilizer envelope and the exact number of residual initialized directions in this compression. Under the criterion, a globally deterministic output parity on **all allowed data inputs with the specified ancillas initialized** is recognizable and simulable in deterministic polynomial time at cubic magic depth two. The same $15/16$ uniform-confidence threshold as in the full-basis theorem forces exactness. Arbitrary initialized ancillary states without the criterion and ordinary bounded-error BQP are not covered.

## 1. Which stabilization directions survive?

Let $R$ be the orthogonal projector of an $n$-qubit stabilizer code of rank $K=2^k$, with its signed generator description. The code stabilizer has dimension $a=n-k$. Its shift image is $L$ of dimension $\ell$, and the diagonal subgroup of dimension $a-\ell$ fixes an affine computational support $A$ of dimension $k+\ell$; write $A_0$ for its direction space. Take a weighted cubic $f:\mathbb F_2^n\to\mathbb Z/8$, and let
$
   R'=D_f R D_f^\dagger,\qquad \rho'=R'/K .
$
Denote by $T_f(u,v,w)$ the constant binary trilinear form $\Delta_u\Delta_v\Delta_w f/4$, including triples of repeated directions. It is well-defined in the weighted convention: third differences take values in $4\mathbb Z/8$, fourth differences vanish, and $\Delta_{u+u'}=\Delta_u+\Delta_{u'}+\Delta_u\Delta_{u'}$ proves addition in each direction after taking the other two differences.

Define
$
  J=\{u\in L:T_f(u,v,w)=0\text{ for all }v,w\in A_0\}.
$
The subgroup of all signed Pauli operators acting as $+1$ on the range of $R'$ has the same diagonal subgroup as $R$ and has shift image **exactly $J$**. Thus its rank is $a-\ell+\dim J$. It can be computed, including signs, by polynomially many linear equations and quadratic Gaussian operations.

To verify this, use the [cubic code band's exact calculation](./FactorCubicPauliFidelity.md). The band of $\rho'$ at a shift $u\in L$ is an original stabilizer linear phase times $\zeta^{\Delta_u f}$, with magnitude $1/|A|$ at all sites of $A$; there is no other band. For a Hermitian Pauli of shift $u$, its expectation is the normalized Fourier transform of an affine Clifford quadratic on $A$. Its magnitude is either zero or $2^{-r_u/2}$, where $r_u$ is its polar rank. That polar is precisely $T_f(u,\cdot,\cdot)$ on $A_0$: the modulus changes from eight to four by taking the first difference and dividing by two, and ordinary quadratic polarization divides by two once more. A Hermitian Pauli has expectation of magnitude one exactly when one of its two signs stabilizes the entire range of $\rho'$, by positivity and its two eigenspaces. Thus there are no stabilizing shifts outside $J$. For $u\in J$ the Gaussian has rank zero and, after solving for its linear frequency on $A_0$, every ambient lift gives magnitude one. Its sign is available from the exact finite phase or Gaussian evaluation. The zero-shift subgroup is unchanged since the computational distribution is unchanged.

The stabilizers are a commuting group (anticommuting Paulis cannot fix a common nonzero vector). Choose independent signed diagonal generators and one signed lift of each basis shift of $J$; their products exhaust it because the kernel of the shift map is the diagonal subgroup. A basis for $J$ uses only the finitely many conditions on pairs of basis vectors of $A_0$, including equal pairs. No random Pauli search is required.

Let $Q$ be the projector of this full group. It is the **smallest stabilizer code containing** the range of $R'$, since every signed Pauli constraint of any such containing code fixes that range. With
$
     e=\ell-\dim J
$
its rank is exactly $2^e K$. In particular $R'$ itself is a stabilizer code projector exactly when $J=L$. This criterion describes mapping to **some** stabilizer code: it does not assert that $R'=R$.

## 2. A direct affine normal form and the residual initialized directions

The criterion has a constructive phase description. By an invertible affine computational Clifford choose coordinates on $A$ of the form $t\in\mathbb F_2^\ell,\ z\in\mathbb F_2^k$, with $t$ along $L$; the $a-\ell$ other coordinates are fixed to zero. Choose the first $\dim J$ coordinates of $t$, denoted $t_+$, along $J$, and write $t_-$ for the remaining $e$ coordinates.

In this gauge the original code has the form
$
    G\bigl(|+\rangle_t^{\otimes\ell}\otimes{\cal H}_z\bigr)
$
on $A$, where $G$ is diagonal Clifford. For an explicit construction, select one Pauli stabilizer with shift $e_i$ for each $t_i$. On $A$ it acts as translation by $e_i$ with phase $i^{b_i}(-1)^{p_i\cdot t+q_i\cdot z}$. The sign constants include the fixed coordinates. Hermiticity gives $b_i=p_i(i)\bmod2$, and commutativity gives $p_i(j)=p_j(i)$. The mod-four phase polynomial
$
   \sum_i b_i t_i+
       2\sum_{i<j}p_i(j)t_i t_j+
       2\sum_{i,j}q_i(j)t_i z_j
$
provides exactly these first differences, so its diagonal $G$ conjugates the bare $X_{t_i}$'s to the chosen stabilizers on $A$. Together with the fixed coordinates that describes the whole code.

In the same coordinates the dressed phase separates as
$
    f|_A(t_+,t_-,z)= 2q(t_+,t_-,z)+g(t_-,z)\pmod8 ,
$
where $q$ is a mod-four Clifford quadratic and $g$ a weighted cubic. Indeed for each basis direction of $t_+$, its first difference of $f|_A$ is a Pauli phase on $A$, by $J$'s defining polar-rank condition. Thus all terms of $f|_A$ containing that coordinate lie in the Clifford quadratic class. In the mod-eight expansion this says its linear coefficient is even, each quadratic coefficient containing it is divisible by four, and each cubic term containing it is zero: the bit derivative of the corresponding monomial exposes that coefficient, with repeated derivatives checking the lower-degree carries. The complement consists exactly of $g$. These coefficients can be read by Möbius inversion from affine-coordinate points of weight at most three; the weighted cubic class is closed under affine substitution.

Absorb the Clifford $D_{2q}$ into $G$. After undoing this combined Clifford and the affine gauge, the range of $R'$ has a fixed $|+\rangle$ state in each $t_+$ coordinate and fixed diagonally initialized coordinates, leaving the state family
$
     D_g\bigl(|+\rangle_{t_-}^{\otimes e}\otimes{\cal H}_z\bigr).
$
The full $t_-,z$ space in this gauge is exactly the envelope $Q$, by the rank already proved. This gives a constructive reduction to **$e$** residual initialized coordinates once operations preserving $Q$ are compressed to their logical actions. It does not promise a simulation merely because $e$ is small.

## 3. An envelope-invariance rigidity bound

One can guarantee that the downstream Clifford preserves this envelope without already knowing exact code invariance. For any stabilizer projector $Q_1$ with signed group $S_1$,
$
       {\rm tr}(\rho' Q_1)=|S_1|^{-1}\sum_{P\in S_1}{\rm tr}(\rho'P).
$
Either every member fixes the support of $\rho'$, in which case this is one, or at most half do (the fixing members form a proper subgroup). Every nonfixing expectation is at most $1/\sqrt2$, by the Gaussian magnitude quantization above, including the possibility of expectation $-1$. Thus a projector not containing the support has overlap at most
$
       \tau_0=(1+1/\sqrt2)/2.
$
In particular if a Clifford $B$ sends $Q$ to a different stabilizer code of that same rank, the overlap of that new code with $\rho'$ is at most $\tau_0$: containment would give another signed subgroup of the same rank inside the full stabilizer subgroup of $\rho'$, forcing equality.

For any orthonormal basis $\psi_x$ of $R'$ and Hermitian Clifford $B$, put $h_x=\langle\psi_x,B\psi_x\rangle$. Since $Q$ contains all $\psi_x$,
$
       |h_x|^2\leq\|Q B\psi_x\|^2,\qquad
       K^{-1}\sum_x |h_x|^2\leq{\rm tr}(\rho' B^\dagger Q B).
$
Consequently mean square $>\tau_0$ forces $B$ to preserve $Q$. In the exact deterministic case this holds automatically. One may then restrict the Clifford to its action on the remaining $k+e$ logical qubits. The logical Clifford representation is efficient: conjugate logical Pauli generators by the original Clifford tableau, use the fixed stabilizer eigenvalues for the eliminated coordinates, and synthesize the resulting signed Clifford (any scalar needed for a signed evaluation can be retained by one phase-aware stabilizer amplitude). If $e>0$, this does not assert preservation of the smaller nonstabilizer subspace $R'$ based on the mean square alone.

When $e=0$ we can improve the invariance threshold: now $Q=R'$ itself is stabilizer. Two stabilizer projectors of the **same rank**, if different, have normalized trace overlap at most $1/2$. To see this, expand both as averages over signed Pauli groups; only terms with matching unsigned labels survive the trace, and the signed sum over their label intersection is either zero or its size by character orthogonality. Unless the signed groups coincide, the normalized overlap is zero or a power of two at most $1/2$. Thus mean square $>1/2$ forces invariance of $R'$ when $e=0$.

## 4. Initialized inputs at two cubic layers

Take $C_2 D_2 C_1 D_1 C_0$ as before, but the physical input is $|x,0^a\rangle$, with all $x\in\mathbb F_2^k$ valid data inputs and $a$ specified clean ancillas. Let $R$ be the stabilizer code spanned by $C_0|x,0^a\rangle$ and use $f$ for $D_1$. The final parity pulls back across $C_2 D_2 C_1$ to the Hermitian Clifford $B$ of the global-parity proof. The comparison states $\psi_x=D_1 C_0|x,0^a\rangle$ are an orthonormal basis of $R'$. In Section 2's gauge the ${\cal H}_z$ part before dressing is a known complete logical stabilizer basis $L_0|x\rangle$ for a logical Clifford $L_0$: the composition of two encoders maps the same standard stabilizer code to itself, so conjugating and restricting a logical Pauli is again a logical Pauli, with its sign.

Suppose the efficient criterion gives $e=0$. If the output parity is deterministic on all permitted data inputs, $B$ preserves $R'$. This can be checked first by ordinary stabilizer comparison on $R'$ and $BR'B^\dagger$; failure means the exact determinism property is false. On preservation, restrict $B$ to its Hermitian logical Clifford on $z$. By the explicit gauge, the expectations now have the form
$
  h_x=\langle x| L_0^\dagger D_g^\dagger B_{\rm logical}D_g L_0|x\rangle
$
with a weighted cubic $g$ on only the data register and a full logical input basis. Apply the exact commutator test and Gaussian sign evaluation of the [global-parity proof](./FactorCubicGlobalParity.md). This proves uniform polynomial-time recognition and exact simulation on every permitted initialized input whenever deterministic. No assumption is made about other output wires.

If the parity confidence on every allowed input exceeds $(2+\sqrt3)/4$, the mean square exceeds $3/4$. This first forces $B$ to preserve $R'$ by the $e=0$ overlap bound, and then forces **exact** logical determinism by the same full-basis rigidity theorem. Again $15/16$ suffices. In particular this covers any number of ancillas whose stabilizer $Z$'s are diagonal at the first phase cut (then $L=0$), and some nondiagonal initialized codes where the cubic preserves the stabilizer structure only on the affine support. It does not cover arbitrary first-layer creation of magic on the frozen modes. Even a $T$ on a fixed $|+\rangle$ destroys the sole shift stabilizer, giving $e=1$.

## Prior scope and replay

[Rengaswamy–Calderbank–Newman–Pfister](https://arxiv.org/abs/2001.04887) and [Hu–Liang–Calderbank](https://arxiv.org/abs/2109.13481) give foundational criteria for diagonal gates preserving the **same** stabilizer/CSS codes and their induced logical actions. Here the criterion is for a weighted cubic image being **some** stabilizer code and for its full Pauli-fixed envelope when the image is not a code; the applications are logical compression and deterministic shallow readout. The stabilizer-subgroup idea is also related to the [stabilizer nullity](https://arxiv.org/abs/1904.01124); we do not claim a new general resource monotone.

Run `python3 verify_factor_cubic_stabilizer_envelope.py` in normal mode. The exact finite check compares signed Pauli magnitudes to the triple-contraction subgroup, verifies the gauge-preserving difference on the surviving shifts, and checks precise overlap gaps against independently generated stabilizer projectors.
