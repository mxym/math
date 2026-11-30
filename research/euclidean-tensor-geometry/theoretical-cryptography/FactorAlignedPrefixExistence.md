# A named prefix of a single aligned readout can hide an NP-complete search

For the explicit [uniform aligned compiler](FactorUniformAlignedCompilation.md), a target key is an \(X\)-shift whose unique Pauli word in the nominated output coset has nonzero expectation in the source. The question whether a single target has any key is NP-complete. Moreover on an explicit subfamily whose nominated output has normalized bias **identically one**, deciding whether some key has a particular designated shift bit set is NP-hard, with witnesses verifiable in polynomial time even without the promise. This is an obstruction to finding keys one by one or descending through target-specific prefix deficits. It is not a decision-gap hardness result for estimating the output itself, which is trivial on the padded instances.

## A duplicated triple with an exact no-sign condition

Use the local ordered Pauli form \((a,z)\) and the compiled history bijection of the preceding note. A CCZ with \(X\)-bits \(a\in\mathbb F_2^3\) allows only the \(Z\)-increment \(w=0\) when \(a=0\), and if \(a\ne0\) allows every \(w\in a^\perp\), each with real coefficient \(\pm\tfrac12\).

Start with a 3-uniform hypergraph \(J\) and its monotone NAE assignment problem. As before work backwards. From \(Z_t\) on the main readout wire, first \(H_t\) makes \(X_t\). Give every vertex \(i\) a seed pair \(s_i,h_i\) and propagate through \(CCZ(t,s_i,h_i)\), with \(h_i\) ultimately prepared in plus. This forces the change on \(h_i\) to zero but leaves one freely selected bit on \(s_i\), both choices with coefficient \(+\tfrac12\). Apply \(H_{s_i}\) to represent the selected bit as the \(X\) component \(b_i\) of the seed. The seed then has initial backward \(Z\) component zero.

For each hyperedge \(\{i,j,k\}\) dedicate **two disjoint three-wire blocks**. Before the seed gates, add \(Z(c)\) to each occurrence block by controlled \(Z\)s from main \(t\) (chronologically in reverse order immediately after \(H_t\)), for a fixed odd-weight \(c\) such as \(100\). The three occurrence \(X\) labels of each block are initially zero. Now fan out \(b_i,b_j,b_k\) from the seeds by CNOTs into their matching occurrence wires in both blocks. The two initial \(Z(c)\) backactions on the seeds cancel. Both blocks enter their own CCZ with the same \(X\)-bits \(a=(b_i,b_j,b_k)\), and with \(Z\)-bits \(c\) on each. Let \(w,w'\) be their two increments. Undo the occurrence copies using the inverse fanout. Both occurrence \(X\) labels are again zero, and the net feedback to seeds from these two fanouts is exactly \(w+w'\), coordinate by coordinate.

At the input end of the six occurrence wires prepare the CSS stabilizer state
\[
  2^{-2}\sum_{x\in\mathbb F_2^3,\ \lambda\in\mathbb F_2}
        |x,\ x+\lambda\ell\rangle,\qquad \ell=(1,1,1).
\]
For example begin with plus registers \(x_1,x_2,x_3,\lambda\) and two zero bits; copy \(\lambda\) onto the two zeros and then add each \(x\) into the corresponding slot of the second triple. This is a constant Clifford circuit of H and CNOTs from all plus and may be absorbed into the uniform compiler; its Pauli propagation is deterministic. Its pure \(Z\) support is exactly
\(K=\{(u,u):\ell\cdot u=0\}\), with value \(+1\) on all of \(K\), by character orthogonality of \(\mathbb F_2^4\). Since the six occurrence \(X\) components are already zero, this boundary allows \((c+w,c+w')\) precisely if
\[
       w=w',\qquad \ell\cdot w=1.
\]
It enforces cancellation of the net \(Z\) feedback to the seeds, so **no constraint is transmitted to any other hyperedge**. It simultaneously squares the two signed CCZ coefficients, giving \(+1/4\) for each permitted increment. The induced relation is empty if \(a=0\) (no nonzero increment) or \(a=\ell\) (all allowed increments have even weight), and has exactly two solutions for each of the other six values of \(a\) (two independent linear equations in three bits).

Thus the doubled six-wire gadget realizes NAE, including exact multiplicity and all signs, with no adaptive branch. For \(m\) seeds, \(e\) triples, \(C\) NAE assignments, the base circuit has \(2^eC\) distinct keys, each of signed coefficient \(+2^{-(m+2e)}\); its physical output bias is \(2^{-(m+e)}C\). The construction uses linear size and, on compiling, retains each distinct history as a distinct key. The CSS preparation and every CNOT are realized by the allowed gates using \(H\)-\(CZ\)-\(H\).

## Passing the existence hardness to a one-bit prefix at unit bias

For the unpadded circuit there is a key iff the hypergraph is 2-colorable, the standard NP-complete monotone not-all-equal clause problem (see [Schaefer](https://doi.org/10.1145/800133.804350), dichotomy for the ternary NAE relation). A fixed key is checked in polynomial time by the local Walsh support condition of the compiler, so the existence problem is in NP.

Use the same fresh \(p=|+\rangle,q=|0\rangle\) padding as in the previous counting barrier. Its backward four terms have Pauli \(X_pZ_t^sZ_q^u\) and coefficient \(\tfrac12(-1)^{su}\). Both \(u\) boundaries survive and, for \(s=1\), cancel exactly in the physical output. At \(s=0\) there are just two keys with positive coefficient, giving unit total bias. Insert \(HH=I\) on wire \(t\) between the base and the padding. On the intermediate physical site of these two Hadamards, the shift coordinate is the \(X\) bit of the propagated \(Z_t^s\), i.e. exactly \(s\). It follows that the padded circuit has a key whose designated coordinate is one iff a base key exists. This subproblem is in NP even with a one-bit prescribed coordinate, and NP-hard already under the unit-bias promise. Reordering coordinate names makes the prescribed coordinate the first bit. The unsliced key-existence question under a unit-bias promise is of course always yes.

These exact reductions show why polynomial deterministic simulation cannot simply look for the right single-target branch by a generic prefix-feasibility oracle. In this example direct *signed* aggregation erases the difficult prefix completely. They give no obstacle to algorithms that work directly with that signed aggregate, and do not establish a lower bound for constant-additive approximation to the full bias.

## Replay

The proof reuses the local Pauli-path conventions from the companion note. Run `python3 verify_factor_aligned_prefix_existence.py` in this directory (ordinary mode; uses its neighboring exact helper `verify_factor_uniform_aligned_compilation.py`). The replay checks hundreds of local constraints, complete returned keys for small labeled clause families, the Fano hypergraph and its puncture, exact physical sign and normalization by direct small-circuit integer amplitudes, and the intermediate bit of the padded construction.
