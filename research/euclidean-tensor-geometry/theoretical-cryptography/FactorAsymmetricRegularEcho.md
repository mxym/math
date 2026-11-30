# Removing wire-permutation symmetry from the regular cubic echo stress

**Result.** The nine-wire regular echo in the [earlier stress note](FactorRegularEchoStress.md) has a real coordinate symmetry shortcut: its allowed wire-permutation group has 18 elements and only 48 binary-state orbits instead of 512. An exact integer orbit contraction recomputes the physical bias. We give a new connected twelve-wire matching schedule whose color-preserving automorphism group is trivial, and on which the old normalized rank/pivot screen still gives no usable signed estimate. More generally a connected properly edge-colored triple schedule has exponentially many binary-state orbits even under its entire color-preserving automorphism group, so this particular quotient cannot be a generic polynomial-state solution. None of these records is a hardness proof for a circuit or for \(BQP\).

## 1. A simple general orbit bound for connected colored triple schedules

Consider a connected 3-uniform hypergraph on \(n\) vertices with its edges colored so that each color is a matching. Choose a root vertex, then an exploration that successively takes an edge with some already reached vertex and adds all its as-yet unreached vertices, until all vertices have been reached. Such an edge adds one or two vertices. A color-preserving automorphism first chooses the root image, at most \(n\) options. At each edge its color and the image of an already assigned vertex determine the image edge (only one edge of that color through that image). If it adds one vertex, the image is forced whenever the partial assignment is still consistent. If it adds two, there are at most two ways to assign the remaining positions. There are at most \(\lfloor(n-1)/2\rfloor\) steps adding two vertices, so
\[
 |\mathrm{Aut}_{\rm color}|\leq n\,2^{\lfloor(n-1)/2\rfloor},\qquad
 \#\text{binary-string orbits}\geq \frac{2^{(n+1)/2}}{n}.
\]
The full group allowed to permute \(c\) named colors can be at most \(c!\) times larger. The latter need not commute with a time-ordered circuit. The result bounds the explicit orbit-coordinate method only; it does not constrain other algebraic structure within the invariant subspace.

Full simultaneous Hadamards commute with all wire permutations, and the CCZ layer on a matching commutes with all permutations preserving that matching. If the input is invariant, an entire interleaved trajectory is constant on computational-basis orbits. For an orbit \(P\), let \(x_P\) be its representative; the unnormalized Hadamard matrix in per-coordinate amplitude variables is
\[
 M_{P,Q}=\sum_{y\in Q}(-1)^{x_P\cdot y}.
\]
The denominator for one full layer is \(2^{n/2}\). Each CCZ layer is diagonal on these orbit variables, with its sign evaluated at \(x_P\). At the end an \(X_t\) expectation uses the integer multiplicities of pairs of orbits of \(x\) and \(x+e_t\); the measurement itself need not be invariant. This is an exact signed quotient, not an estimate based on rank or absolute weight.

## 2. Verify the hidden symmetry in the original calibration

Use the original nine-wire matchings
\[
 (805,147,623),\quad(782,465,130),\quad(024,375,816).
\]
The first two give the rows and columns of a \(3\times3\) grid. The third is a Latin-square parallel class, which can be identified by row/column relabeling with the level sets of \(x+y\) over \(\mathbb F_3\). A permutation preserving each of the first two colors is a row and column permutation. Each is affine over \(\mathbb F_3\); preserving the third color forces the same nonzero slope in both. This gives the 18 translations and common-sign linear maps. Explicitly, the identity fixes all \(2^9\) bitstrings, each of the eight nonidentity translations fixes \(2^3\) strings, and each of the nine common-sign reversals with translations has cycle structure \(1,2,2,2,2\) and fixes \(2^5\) strings. Orbit counting gives \((512+8\cdot 8+9\cdot32)/18=48\).

On the original two rounds with full interlayer Hadamards, the exact quotient matches integer state-vector evolution at every gate layer and gives \(3309/8192\) for the original \(X_6\) readout. In fact all wire choices yield this bias by transitivity. Thus that example by itself was not an asymmetric stress of the signed reducer, even though its stated rank-screen failure is correct.

## 3. An asymmetric twelve-wire stress with actual signal

The new matchings are the following, each displayed as disjoint triples:
\[
\begin{array}{c|llll}
0&(0,5,8)&(1,3,7)&(2,6,10)&(4,9,11)\\
1&(0,10,11)&(1,5,9)&(2,7,8)&(3,4,6)\\
2&(0,2,9)&(1,6,8)&(3,5,11)&(4,7,10)
\end{array}
\]
They are connected, linear and 3-regular. The complete exploration-and-verify enumeration from Section 1 finds only the identity even when color order is fixed. Start on the basis word with bit 9 set (equivalently apply a \(Z_9\) after the initial plus preparation), repeat the three matchings twice with full interlayer Hadamards, then measure \(X_6\) (a final \(H_6\) followed by \(Z_6\)). An independent exact integer state-vector computation gives
\[
 \beta=\frac{34425}{131072}>0.
\]
The physical echo before reduction has 134 free path bits and prefactor \(2^{61}\) in front of its normalized raw Boolean bias. The exact common-radical elimination leaves 86 bits, 31 cubic terms, and prefactor \(2^{37}\). The four-pivot screen from the earlier note uses all 31 nodes and drops no cubic leaf. Even giving its rank-only Cauchy screen the exact ranks cannot give an estimate below one, since its underlying absolute-rank error expression is at least \(2^{37-86/4}>1\). This is a lower bound on the *error bar of that method*, not a hardness statement about the actual signed bias.

Here the one-copy bias is below the usual \(1/3\) decision threshold; it is not passed off as larger. For a standard-gap version take three independent copies and compute a reversible majority on their measured bits into one clean output. On three spins of mean \(\beta\), the majority spin equals \((s_1+s_2+s_3-s_1s_2s_3)/2\), so its actual mean is
\[
 \frac{3\beta-\beta^3}{2}
 =\frac{1733454589461975}{4503599627370496}>\frac13.
\]
The amplification uses the obvious copy factorization, not a new claim of connected hardness. The asymmetric one-copy primitive is the stress of the signed contraction, and the majority merely puts the measurable signal into the conventional promised-gap range.

**Checks.** Run `python3 verify_factor_asymmetric_regular_echo.py` normally beside the earlier regular echo checker. It verifies the full color-preserving automorphism groups by backtracking, the orbit-level transfer and full-state identity for the nine-wire example, and the exact plus-preparation state, asymmetric statistics, cubic reducer and majority in the twelve-wire example.
