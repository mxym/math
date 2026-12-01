# A fixed-input limit for stationary physical outcome sectors

A readout-specific way to avoid propagating a whole state is to certify some of its probability from **non-coordinate subspaces on which the outcomes are already fixed**. This is not a uniform approximation of a readout operator or a bound in pure-state trace distance. The resulting intervals depend on the actual input mass captured. On each of the two frozen words, a local exact calculation shows that even granting every stationary outcome subspace cannot capture enough physical probability. No frozen prefix or suffix is evaluated.

## The positive-weight certificate and its threshold

Let the true initial state be $\phi=|+\rangle^{\otimes n}$, let the true measured observable be $O=Z_t$ in the alternating Fourier frame, and let $U$ be the true product of banks. Choose any two subspaces $S_+$ and $S_-$ satisfying:

- $S_\pm$ are contained in the respective $\pm1$ eigenspaces of $O$.
- Each whole bank maps each of $S_+$ and $S_-$ to itself. There is no restriction at all on its internal action, which can be noncommuting, and no coordinate or stabilizer assumption on the subspaces.

Individual-gate invariance is not required. Bank invariance of a subspace under a finite-dimensional unitary implies that its orthogonal complement is invariant as well. Let $w_\pm=\|\Pi_{S_\pm}\phi\|^2$. Exactly $w_\pm$ norm weight is guaranteed to reach the corresponding physical outcome, with no sign interference with the orthogonal remainder. Therefore
\[
 p_+\in [w_+,1-w_-],\qquad
 b=2p_+-1\in [2w_+-1,1-2w_-].
\]
The radius of the bias interval is the **unaccounted probability weight** $w=1-w_+-w_-$. It is not its square root, nor a state-distance surrogate. Before attempting any search for thin subspaces or a faster simulator, a necessary condition for a $.05$ midpoint certificate of this form is $w_++w_-\ge .95$. Below we grant the largest admissible subspaces for two of the banks and still rule this out.

## A non-coordinate upper bound from the actual first and last banks

Both frozen words are even-depth and have the same color in their first and last banks: the zero-based last indices are 15 and 9, multiples of three. Thus the first bank is complete computational $D$, and the last is complete reflected $R$, with the **same** triple $(t,u,v)$ containing the true output wire. Let $Q=|--\rangle\langle--|$ on the two other wires $u,v$, tensored with identity elsewhere. The reflected gate on the measured triple acts as $X_t$ on $Q=1$ and identity on $Q=0$. The remaining reflected gates are disjoint from this triple. Therefore the kernel of the full commutator $[R,O]$ is exactly $\ker Q$: the disjoint part is invertible, and $[X_t,Z_t]$ is invertible on the measured qubit.

For any allowed $S_\pm$, $O$ acts as a scalar and $R$ preserves $S_\pm$, so $S_\pm\subseteq\ker[R,O]=\ker Q$. Also $D$ preserves $S_\pm$, forcing $S_\pm\subseteq\ker D^\dagger QD$. Restricted to the two eigenspaces of $Z_t$, the real computational CCZ acts respectively as identity and $\mathrm{CZ}_{u,v}$ on the partners. All other gates in $D$ are disjoint and cancel out of the conjugation of $Q$.

Accordingly the largest possible sectors satisfying just these two banks are
\[
 \begin{aligned}
 \widehat S_+ &= |0\rangle_t\otimes v_0^\perp\otimes\mathcal H_E,\\
 \widehat S_- &= |1\rangle_t\otimes\operatorname{span}(v_0,v_1)^\perp\otimes\mathcal H_E,\\
 v_0&=|--\rangle,\qquad v_1=\mathrm{CZ}|--\rangle ,
 \end{aligned}
\]
where $\mathcal H_E$ is the whole exterior Hilbert space and orthogonal complements are in the four-dimensional partner space. The containments just proved allow arbitrary entanglement with $\mathcal H_E$. Conversely these sectors themselves are invariant under both banks: the active reflected gate acts identically there, and the active diagonal gate swaps the two constraints in the measured-minus sector and is identity in the plus sector. Thus this upper bound is exact for the relaxed two-bank problem, not a counting surrogate.

For the actual plus input, the partner vector $|++\rangle$ has overlaps 0 with $v_0$ and $-1/2$ with $v_1$, while $\langle v_0,v_1\rangle=1/2$. Its squared overlap with their whole span is $1/3$, from the inverse of the $2\times2$ Gram matrix with diagonal one and off-diagonal $1/2$. The weights in $\widehat S_+$ and $\widehat S_-$ are consequently $1/2$ and $(1/2)(2/3)=1/3$. Therefore
\[
 w_++w_-\le 5/6,\qquad w\ge1/6
\]
for the whole fixed word. No stationary sector certificate of this probability-weight-only type can have bias radius $.05$ on either actual input. This rejects the preflight even when dimension, construction time, and internal gate complexity of the subspaces are allowed for free.

The result limits only **fixed** subspaces which each bank preserves with the same known outcome sign, and use of their captured weights without a sharper estimate on the rest. It does not limit sectors transported between times, known sign changes or permutations of sectors, or amplitudes optimized for this one fixed input and full suffix. The actual prediction error need not be $1/6$; this is a limit on the stated certificate, not a complexity lower bound or a general P vs BQP result.

Run **python3 verify_factor_stationary_readout_sectors.py**. It independently constructs the exact local $8\times8$ diagonal, reflected, and readout matrices; checks that the described projector is idempotent, reduces both operators and the readout, and has the asserted physical plus mass; and checks the specified true target triple in both gate tables. No complete frozen state or final readout is obtained.
