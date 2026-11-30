# An all-plus three-rail code for programmable **sparse** cubic banks
**Result.** Arbitrary H/CCZ circuits on a computational basis input compile exactly into alternating Z- and X-basis cubic-phase banks starting from the physical input \(|+\rangle^{\otimes n}\), with no measurements until the final readout and no physical product pins. Here a bank may be empty or contain a single true triple; the gate table is programmable from bank to bank. Adjacent banks need not reuse any wire pair. With mandatory perfect matching at every bank, the same encoding and the [previous matching extension](FactorAdjacentPairLinearUniversality.md) remove the need for physical \(|1\rangle\) and \(|-\rangle\) pins but still require a pool of physical \(|0\rangle\) guards. Neither statement settles the simultaneous all-plus, perfect-matching, fixed-three-color restriction of the frozen trajectories.

## The two-axis distinction

Encode one real logical qubit on three rails by
\[
 E|0\rangle=|+\!+\!+\rangle,\qquad E|1\rangle=|-\!-\!-\rangle.
\]
The physical initial all-plus state is therefore an exact logical all-zero state. A physical X-basis CCZ on three rails of the same block implements logical \(Z\); two distinct rails from one block and one from a second implement logical \(CZ\); one rail from each of three blocks implements logical \(CCZ\). In the common physical X basis the corresponding Boolean phase \(b_i b_j b_k\) reduces using \(b_i^2=b_i\) when rails share a block.

For comparison, consider any product of **Z-basis** CCZ gates conserving the code, allowing any number of repeated rails in distinct gates but keeping each individual gate on three different physical wires. The physical phase as a Boolean function is a sum of homogeneous degree-three monomials. The encoded logical X-basis states have disjoint physical computational support: one state is the uniform vector of each coset of the block-parity map
\[
 \pi_i(x)=x_{i,1}\mathbin\oplus x_{i,2}\mathbin\oplus x_{i,3}.
\]
A diagonal sign operator preserves their span exactly when its sign is constant within each such coset. Equivalently its Boolean phase has the form \(P(x)=g(\pi(x))\). Restrict to strings with only the first rail of each block possibly nonzero. This makes \(\pi\) the identity on those rail bits, so \(g\) is necessarily homogeneous degree three in **distinct logical blocks**, by uniqueness of the Boolean algebraic normal form. Thus no pure Z-phase word that preserves this code supplies a nontrivial lower-degree logical X phase. The same argument applies to any repetition length. Conversely, any specified logical cubic phase on three distinct blocks lifts through \(\pi\). For three rails it is realized by \(3^3=27\) physical Z-CCZ terms, one for each way of picking one rail from each block.

This is a sharp one-axis distinction for the encoding. Three rails is minimal for producing a native one-block logical \(Z\) by an X-only cubic phase word, because such a word on at most two rails cannot have a term confined to that block, and substitution of its repeated logical labels cannot lower a term involving another block to degree one. It is not a no-go theorem for mixed-axis gadgets with two rails or for different encodings.

## Removing an auxiliary condition without physical pins

Write \(R_{ijk}\) for logical X-basis CCZ, realized by the 27-term macro. Logical \(Z_k\) interchanges the X eigenstates on the third block. Hence the commuting product
\[
 R_{ijk}(Z_kR_{ijk}Z_k)=CZ^{(X)}_{ij}\otimes I_k
\]
works for *every* state of block \(k\). It uses 56 genuine physical gates and does not consume a prepared \(|1\rangle\) or \(|-\rangle\) ancilla. The analogous product of two \(CZ^{(X)}_{is}\) with \(Z_s\) around one implements logical \(X_i\) independently of the state on \(s\), using 114 physical gates in this concrete construction.

The exact two-logical-qubit identity
\[
 CZ_{is}\,CZ^{(X)}_{is}\,CZ_{is}=(H_i\otimes H_s)\,\mathrm{SWAP}_{is}
\]
gives a logical H in 58 physical gates, using a shared scratch block \(s\). The data move to \(s\), and the old data block becomes the scratch; its known state toggles between logical \(|0\rangle\) and \(|+\rangle\). Use one extra logical block \(k\) as the switch in the product above. It is available at all times and can be returned unchanged because the product acts identically on it. No purity or special eigenstate on an individual physical rail is needed in those roles.

On \(q\) source wires the compiler uses \(3(q+2)\) physical wires. Set any desired computational-basis input bits via the logical \(X\) word, then replace source H and CCZ gates and track the data positions. For \(h\) H gates, \(c\) CCZ gates, and classical input \(x\), the number of active physical gates in this implementation is
\[
                   a=58h+c+114\,\mathrm{wt}(x).
\]
Schedule each separately at the first permitted parity at least two banks after the preceding active gate; even indices are physical Z-axis phases and odd indices are X-axis. This ensures adjacent pair-linearity because there is an empty bank between active triples, with depth at most \(\max(1,3a+1)\) after choosing an odd total depth. Measuring physical X on any rail of the final logical target measures logical Z exactly. In the ordinary physical frame, for this odd depth the same measurement is a terminal single-wire H followed by Z, with the usual full Hadamards between banks.

Using [Hadamard–Toffoli universality](https://arxiv.org/abs/quant-ph/0301040), the resulting sparse all-plus programmable bank family has a BQP-complete promise readout problem. Toffoli translates to H/CCZ by conjugating its target by H, and the described compilation preserves the physical output probability exactly. This neither gives an algorithm for \(P=BQP\) nor proves a complexity separation.

## Remaining coverage restriction

The earlier deterministic filler construction can now add separate \(|0\rangle\) and \(|+\rangle\) guard pools around this same payload, preserving all parity choices and that probability, with true perfect triple matchings at every bank and no adjacent repeated pairs. In that version the payload and all X-guards start all-plus, and the Z guards are the **only** extra input basis type. The sparse proof itself cannot fill an even bank wholly from all-plus guards: a Z-basis cubic phase is not an identity there. In particular a product of 27 Z CCZ gates preserves the code as a whole, but its intermediate physical factors need not; one cannot insert mandatory X gates arbitrarily inside it. This is a real missing step toward the exact frozen specification, not an implicit claim that the remaining guards are constructible or unnecessary.

## Reproduction

The verifier compares five direct primitive/macros on independent nontrivial encoded inputs, and twelve complete sparse physical circuits on 12 or 15 physical wires, including nonzero computational source input cases, against their independent logical H/CCZ evolutions. It checks exact finite-field amplitudes on the whole encoded output, scratch and auxiliary rail blocks included, and the physical requested X-basis output probability. The finite-field arithmetic is an independent check on the algebraic identities, not a postselection or a numerical guarantee used by the proof. No frozen-state benchmark was run because the result concerns exact expressivity, not a speed claim.
