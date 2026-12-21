# Two square-recoverable raw prices for opposite double-hat 226s

Zhang, Yongxian

Assume true 026 is absent, so a double-negative-hat 226 is unique on each positive diagonal. Let \(u,v\) be genuine double-hat 226 fields on the two opposite diagonals of the same square \(Q\). Let \(k\) be the overlap of their isolated dark negative ten-sets. The [opposite-dark bound](2026-12-21-226-opposite-dark-capacity.md) gives \(1\le k\le6\) without any shell absences. The following are inverse bounds on physical raw outputs, not statements about which station extensions contain them.

**Original sum.** \(g=u+v\) has charge four and norm \(52+2k\). It is nonpositive: the four corners are zero; the four caps and the \(k\) shared dark points are its \(-2\) entries; all other nonzero entries are single negatives. Let \(B=\{x:g(x)=-2\}\), with \(|B|=k+4\). The row equation gives \(Ag(x)=0\) at such a double, so all its neighbors are zeros. In the physical graph keep the zero sites with exactly two neighbors in \(B\), and keep only an edge whose unique triangle cap lies in \(B\). Each retained vertex has degree at most two, because each of its two \(B\) neighbors can be mated to just one other neighbor in its link. Every inverse square is an entire \(C_4\) component of this graph: each corner is retained with precisely its two cap neighbors in \(B\), and both square edges are retained. Different inverse squares are therefore vertex-disjoint. The number of retained sites is at most
\[
 \min\{2\binom{k+4}{2},\,7(k+4),\,59+k\}.
\]
The bounds respectively count pairs of double neighbors (each pair has at most two shared zeros), double-to-zero incidences, and all zeros. Given the recovered square, the two fields are unique by their diagonals. Divide the displayed bound by four and round down for the inverse price.

**Neutral reflected sum.** \(w=u+v-D_Q\) has charge zero and norm \(48+2k\). It is \(-1\) on all four square corners, zero on the caps, and zero or \(+1\) on the private wings. Its remaining negatives lie on the dark union, with \(20-2k\) singles and \(k\) doubles there. The old four corners miss all dark points. They constitute an entire induced \(C_4\) component in the negative-support graph of \(w\). Thus each physically possible inverse square is one such component consisting entirely of negative singles. This gives at most \(\lfloor(24-2k)/4\rfloor\) inverse squares per output, namely \(5,5,4,4,3,3\) for \(k=1,\ldots,6\).

For each \(k\) the number of opposite-double squares is bounded by the smaller of the corresponding upper prices times their respective physical raw-profile populations. No upper estimate on either of these high-shell stocks is asserted here. In the additional subcase where the two input residues are in a common extension and add to the original class, the neutral output \(w\) is original and has norm divisible by 14, hence necessarily \(k=4\) and norm 56. This is not a restriction on opposite-double pairs lacking that additional compatibility.

