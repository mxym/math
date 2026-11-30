# Full Pauli nullity of the actual all-plus complete-bank prefixes
**Scope.** This tests the uniquely prescribed state, not a space required to contain gate-optional alternatives. For every nonempty complete-bank all-plus word with adjacent pair-linearity, the actual output state has **no nontrivial Pauli stabilizer**. In particular the two frozen prefixes immediately before their four-axis readout have full nullity 15 and 18. A single stabilizer-code quotient or Clifford extraction of fixed stabilizer wires cannot compress either exact prefix. This does not bound the number of stabilizer states in a sum, the error of an approximate representation, or the complexity of the measured bias.

## Square the existing exact residue, rather than calculating higher digits
Write \(n=3m\) and use the physical chart with full Hadamards between the true cubic matching banks. Look at a fixed nonempty \(d\)-bank word in the **uniform X** product chart. Its integer path numerator has a factor \(2^{md}\) times an odd integer \(u(z)\) at every label \(z\); the remaining physical scaling is common to all labels. We may square that odd numerator modulo 16 using just its already-established residue modulo eight. This is an exact obstruction to an equality of magnitudes, not a claim that low digits approximate those magnitudes.

Recall the [three-bit endpoint formula](FactorEndpointResidueLocality.md). Put \(l=d\) (number of summed complete layers), \(B=ml\), \(J=n(l-1)\) internal Hadamard links, \(L=|z|\) output half-links, \(A\) the count of link pairs incident at distinct positions of one cube, and \(T\) the count of three-position stars. Then
\[
 u(z)\equiv 3^B[1+2c+4g]\pmod8,\qquad
 c=3J+L,\quad g={J+L\choose2}-A+T.
\]
An exterior sign, if using the uniform Z variant with \(l=d-1\), disappears on squaring. Since \(3^{2B}\equiv1+8B\bmod16\), squaring gives
\[
    u(z)^2\equiv 1+8\left[B+{c+1\choose2}+g\right]\pmod{16}.
\]
Now \({c+1\choose2}+{J+L\choose2}\equiv L\bmod2\), by substituting \(c=(J+L)+2J\). The result is \(1+8(B+L+A+T)\).

For \(l\ge2\), at the last summed layer each local wire has \(1+z_i\) incident links. Within its triple, the sum of pairwise products plus the triple product, reduced modulo two, is
\[
 \sum_{i<j}(1+z_i)(1+z_j)+\prod_i(1+z_i)
       \equiv z_1+z_2+z_3+z_1z_2z_3 .
\]
At the first layer all incidence counts are 1 and contribute \(3+1\equiv0\); interior layers likewise contribute 0 (all counts are 2). Since the last matching covers all wires, the linear term cancels \(L\). Thus the squared magnitude fingerprint is exactly
\[
 u(z)^2\equiv 1+8(B+D_{\rm last}(z))\pmod{16},
 \qquad D_{\rm last}(z)=\sum_{g\in G_{\rm last}}\prod_{w\in g}z_w.
\]
Here \({\rm last}\) means the last **summed** bank in the chosen output chart. For \(l=1\) the last incidence counts are just \(z_i\); the same calculation instead gives the XOR of the three-bit OR functions on the single matching, plus \(B\). Its top cubic part is the same. The uniform X chart always has \(l\ge1\). No separate higher-residue oracle is used.

## Nontrivial flips are excluded by a four-label witness
If a Pauli \(X^a Z^b\), with any allowed global phase, fixes the state up to scalar, equality of true squared amplitudes under translation \(z\mapsto z+a\) is necessary. Hence its mod-16 fingerprint must have that period. But the matching's cubic leading part has no such nonzero translation periods. Pick a triple in which a coordinate \(i\) of \(a\) is nonzero, and let \(j,k\) be its other two coordinates. The coefficient of \(z_jz_k\) in the Boolean difference \(D(z+a)+D(z)\) is exactly \(a_i=1\), including for the one-layer XOR-of-ORs variant. Other triples cannot cancel it, and translating degree-two or lower terms contributes only degree one or lower. Since the difference has degree at most two, its discrete second difference on \(j,k\) at zero is 1. In particular at least one of four labels \(0,e_j,e_k,e_j+e_k\) gives unequal squared residues under the proposed translation. For \(a=0\), full support implies no nonzero phase-label \(b\) can fix the state up to a scalar. This proves trivial Pauli stabilizer group, and the result is unaffected by a Clifford change from the X chart back to the desired alternating frame.

For a nonempty frozen prefix, checking the local adjacency condition and its last matching suffices; no amplitude, readout, or history span needs to be formed. Because a Clifford only relabels Pauli stabilizers, no Clifford can express this exact \(n\)-wire state on fewer free wires with the remaining wires fixed to any stabilizer-state factor, or put it inside a proper Pauli stabilizer subspace. This is an exact, basis-independent statement within that representation class. It does not prohibit a nonlinear state encoding or a sum of several stabilizer-supported pieces.

## Verification
The checker uses only the gate lists to generate witnesses at the actual 13- and 7-bank cuts. Independent small integer-Walsh trajectories in 32 random pair-linear words checked 20,504 exact squared residues and 13,964 explicit nonzero translation witnesses in Z and X charts where the formula is applicable. Another literal six-wire scan tested all 4,096 Pauli labels after one bank and confirmed that only the identity survives. No full frozen trajectory or known answer is used.
