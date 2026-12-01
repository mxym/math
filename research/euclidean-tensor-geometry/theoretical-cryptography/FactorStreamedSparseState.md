# Exact streamed preflight for coordinate-sparse state memory

The earlier static Fourier coloring of the two actual frozen words reduced entry visits, but kept the full $2^n$ state allocated and did not meet the joint runtime threshold. Here keep those **same** verified charts, without changing any coloring, mask criterion, layout, or floating kernel. Test a different representation: store only a selected set of explicit nonzero wavefunction coordinates. This asks whether an ideal reducer with at most one quarter of the full amplitude slots could get through the true early word under a generic physical $\pm0.05$ bias certificate.

Both actual fixtures fail, by exact **lower bounds on the best coordinate-sparse state approximation at a true intermediate cut**, not merely by an observed error or a loose greedy upper error bound. The lower bounds are specific to the fixed charts and the coordinate-sparse family.

## A streaming exact best-$K$ cut test

Use the known static charts $h=23816$ on 15 wires and $h=233524$ on 18 wires. Prepare the integer-seeded array supported on the complementary subcube; its physical normalization is $2^{-(n-|h|)/2}$. A gate in this chart is either a controlled swap or a four-value rank-one real reflection, applied on the computational-one control sector. Given a dictionary of at most $K$ current numerator/value pairs, the next nonzero values can be **generated**, not materialized as a whole:
- A swap emits the current entries with selected labels permuted, exactly.
- A two-X reflection leaves the unselected coordinates scaled by two in the new common integer denominator. Its active fibers are those obtained by clearing the two X bits of some currently nonzero active coordinate. Each such fiber has four independent output entries, with the exact common-denominator update obtained by subtracting or adding the signed sum of its four input integers. A fiber absent from the list is identically zero. A fiber appears once, and its output labels do not overlap other fibers.

During this scan keep the $K$ largest squared integer values with a size-$K$ heap, count nonzero values, and accumulate the total squared mass. No more than $O(K)$ coefficient records plus $O(K)$ fiber identifiers are used, and there is no length-$2^n$ state allocation. This is a diagnostic of required retained **coordinate slots**, not an engineering claim about hash-table memory bytes or runtime. The omitted mass $q$ in physical normalization is an exact rational. By selecting the largest squares, $\sqrt q$ is exactly the distance of the scanned wavefunction to the union of all coordinate subspaces of dimension at most $K$, allowing any coefficients in those subspaces.

Use the streamed selection as a **certificate witness**, not as an assumed optimal time path. If its previous distance from the true state is at most $e$, the next scanned state before its projection is still within $e$, by unitarity. For any set of vectors, distance to that set is 1-Lipschitz, by the triangle inequality inside the infimum. Hence the new true unprojected state has best $K$-coordinate distance at least
\[
   \max(0,\sqrt q-e).
\]
The next witness after projection is within $e+\sqrt q$, again by the triangle inequality. Start with $e=0$, round roots outward with integer square roots, and stop once the true lower bound exceeds the threshold. This lower bound applies to the true state independently of how a putative approximation might have reached that cut; the witness can be chosen just for ease of computation.

For a unit true state $\psi$, the smallest pure-state trace distance to **any normalized** $K$-coordinate vector is also its best unnormalized coordinate distance. Indeed for any allowed support the greatest normalized overlap is the norm of the orthogonal projection, and the pure-state trace distance is the square root of one minus this overlap squared. To certify absolute physical bias error $.05$ via the usual norm-one observable bound $2T$, the trace distance would need to be at most $1/40$. This is a worst-observable certificate and is preserved through an exact remaining suffix. It is **not** a lower bound on the actual one-bit bias error of the known suffix: signs or readout-specific insensitivity can be much better.

## The two actual short-prefix stops

The test fixes $K=2^{n-2}$ and uses the literal gate order inside each bank. Layer and gate indices in the following table are zero based. Nothing is evolved beyond the first certified failure.

| Width / depth | Layer, gate | $K$ | Generated nonzero entries | Exact missing squared mass of the streamed state | Lower bound for the true best coordinate-sparse distance |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 3, 0 | 8,192 | 9,692 | $4507/4194304$ | $>.0327$ |
| 18 / 10 | 3, 0 | 65,536 | 65,740 | $51/33554432$ | $>.00123$ |
| 18 / 10 | 3, 1 | 65,536 | 97,858 | $684097/134217728$ | $>.0701$ |

For 15 wires the first overflow is a scan of the exact true input, so the omitted mass is already the true best-coordinate loss. For 18 wires the first overflow is small. The input to the next gate is therefore a bounded witness within the outward square root of $51/33554432$ of the true input. At the next cut the true distance is bounded below by the outward difference
\[
 \sqrt{684097/134217728}-\sqrt{51/33554432}>.0701.
\]
The 97,858 nonzeros there are counted on the **witness**, not asserted to be the exact true-state support. The lower bound is nevertheless on the true state, not just that witness. Thus both cases obstruct the quarter-cap coordinate-sparse representation with this generic certificate before a full benchmark. Arbitrary relabeling of computational addresses or multiplying coordinates by phases would not alter the best-coordinate loss in the chosen charts; other bases or structured non-coordinate representations are not tested.

Run **python3 verify_factor_streamed_sparse_state.py**. The independent tiny oracle applies the actual local rank-one matrix to arbitrary signed inputs and validates both the streaming emitter and the exact top-$K$ space in 48 controls. The two frozen probes use only bounded dictionaries, exact dyadics and integer square-root intervals. They never query a dense frozen wavefunction, final readout, or runtime comparison, and they do not assert a complexity lower bound.
