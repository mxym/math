# No hidden Clifford advantage for exact disjoint-cube bank cuts

This is a different sufficient structure from the [exact gate-word compiler](FactorCoxeterGateWord.md): before any state calculation, ask whether the written banks can split over a small number of logical subsystems under a **single arbitrary Clifford change of basis**, allowing some listed cubes as exceptions. An exact positive split would allow independent simulation of the factors, treating the exceptions as bridges. We prove that for the given gate structure an arbitrary Clifford cannot improve the minimum number of exceptions. This does not bound the rank of a bank that fails to factor.

## A factorized bank puts every cube wholly on one logical side

Use the alternating Fourier frame. Each bank is a product of disjoint three-wire cubes in a common Pauli axis, and a retained subset of any bank is also such a product. A cube $G=I-2\Pi$ has Pauli support equal to its three-bit label space $S_j$: its identity coefficient is $3/4$, and the seven other coefficients have magnitudes $1/4$. Different cubes in a bank have independent label spaces; the product coefficient at $z=\bigoplus_j z_j\in S=\bigoplus_j S_j$ therefore has magnitude
$$ 4^{-m}3^{m-w(z)},\qquad w(z)=\left|\{j:z_j\ne0\}\right|, $$
with $m$ cubes. The full coefficient support is exactly $S$. Conjugation by any Clifford sends Pauli labels by a binary symplectic map and preserves these magnitudes (see [Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0304125)). Allow complex Cliffords.

Fix a proposed split into logical subsystems. Pull their Pauli subspaces back to the original labels; these are mutually symplectic-orthogonal nondegenerate factors $V_i$. A product of local operators has a Cartesian coefficient support. Since the identity coefficient is nonzero, bank factorization would imply
$$ S=\bigoplus_i (S\cap V_i). $$
For $x\in S\cap V_i$ and $y\in S\cap V_{i'}$ with $i\ne i'$, the product coefficient matrix must have
$$ |c(x+y)c(0)|=|c(x)c(y)|. $$
The displayed magnitudes make this exactly $w(x+y)=w(x)+w(y)$. Block Hamming weight is strictly subadditive if $x$ and $y$ are simultaneously nonzero in any one original cube block. Hence each block $j$ has a nonzero projection of $S\cap V_i$ for at most one $i$. The direct sum covers $S$, so the entire $S_j$ is in this one $V_i$: in decomposing a vector supported only on block $j$, components in any other block cannot cancel across sides, since only one side projects nontrivially to each block. Conversely, if every $S_j$ lies in just one side, each cube is local and the bank factors. This argument rules out cancellations of cross-cut coefficients merely by multiplying a disjoint bank in a different Clifford chart.

## Dominance of an ordinary wire partition

Fix any set of retained cubes, in any set of original banks, and logical subsystem sizes $k_i$ summing to $n$. Suppose every retained bank factors in a fixed Clifford chart. By the result above each retained cube has one logical side, and it assigns each of its three original axis labels to that side.

The same physical wire cannot be assigned to distinct sides. If two retained cubes use the same axis on it, its nonzero Pauli label cannot lie in two disjoint subspaces. If they use opposite axes, its $X$ and $Z$ anticommute and so cannot lie in mutually orthogonal subspaces. For each wire assigned to a fixed side pick one of its available single-wire labels. The chosen labels are independent and pairwise commute, so span an isotropic space inside the side's dimension-$2k_i$ symplectic space. Its dimension is at most $k_i$ (an isotropic space lies in its symplectic complement). Fill the unused capacities with untouched wires. This gives a physical **wire partition with the same subsystem sizes and all the same retained cubes internal**. The converse is simply to use that wire partition as a Clifford chart.

Consequently, the minimum count, or any nonnegative occurrence-weighted total, of deleted cubes needed to make each remaining bank factor is exactly the minimum ordinary hyperedge cut for those cardinalities. No hidden Clifford cut can do better for this criterion. It is not an optimization over time-dependent changes of chart, factorization of several noncommuting banks taken together, or the ranks of nonfactorizing banks. It does not require the initial logical state to be product; even granting a product logical input for free cannot evade the structural count. The corresponding ordinary wire chart does start with the actual product input.

One can also check a restricted uniform approximation alternative. If a single cube is not local, its coefficient matrix has a two-by-two submatrix with $|c(0,0)|=3/4$ and $|c(x,y)|=1/4$, both $x,y$ nonzero. If its support does not split, select $x,y$ whose separate projections are absent, so the two-by-two matrix is diagonal. Otherwise use nonzero members of the two split sides, with the remaining two coefficient magnitudes $1/4$. The determinant magnitude is at least $1/8$ in either case. The largest singular value is at most 1 because the whole unitary has normalized Pauli coefficient norm 1. The distance from every rank-one approximation is therefore at least $1/8$ in normalized Frobenius norm, hence also in operator norm. A gatewise uniform operator-norm error budget of $1/40$ for a bias tolerance of $1/20$ cannot replace even one such crossing cube by a single product. This is **not** a lower bound on the physical bias error on the specified input, where state-specific cancellation may help.

## Frozen inputs and a branch-budget refusal

For a smaller side of size $k$, let $h$ be the number of exceptional occurrences. Test the exact cut-and-expand route that uses a dense smaller simulator for each block and one independent binary split per bridge. A crossing cube in a physical wire cut decomposes as $I-2\Pi_L\otimes\Pi_R$. Even granting two choices for each bridge in an arbitrary chart, cheaply initialized independent input, and a free final recombination, the all-branches budget $2^h2^{n-k}$ can only be below a single $2^n$ array traversal when $h<k$. This is a **sufficient cost screen for that written expansion**, not a lower bound for branch merging or exploiting additional cancellations.

The exact compiled hyperedge counts for the two fixed schedules (counting every occurrence) are:

| Wires / banks | Minimum $h$ by $k=1,2,\ldots,\lfloor n/2\rfloor$ | Minimum $h-k$ | Minimum $h-k$ even omitting the first and last three banks |
|---|---|---:|---:|
| 15 / 16 | 16, 26, 30, 36, 37, 37, 39 | 15 | 9 |
| 18 / 10 | 10, 16, 18, 22, 23, 24, 25, 25, 26 | 9 | 0 |

Neither reaches the structural threshold, even with six endpoint banks handled for free, so the complete branch solver is **not** run. The compiler uses no known outcome to refuse. Nine one-thread interleaved cold runs, pinned to one logical CPU, gave median wall about 18.44 / 49.59 ms for matching generation plus the full-cut screen, against 22.87 / 75.75 ms for the same-hardware complete [alternating Fourier frame](FactorAlternatingFourierFrame.md). The cheaper screen returns no bias; those timings are not a speedup claim. The optional endpoint-grant diagnostic is separate.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_clifford_cut_dominance.py --test` with NumPy 2. The independent checks build 300 full small-bank coefficient magnitude matrices after binary Clifford maps and test direct rank-one conditions; they also replay the induced ordinary cut and its per-bank retained gates. This gives a limited obstruction to exact split-and-enumerate compilers, not to general simulation, low-rank **nonfactorized** logical banks, or P versus BQP.
