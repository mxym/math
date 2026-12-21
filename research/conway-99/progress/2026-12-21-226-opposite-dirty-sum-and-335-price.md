# Opposite single-hat 226 sums: inverse prices and a low-overlap 335

Zhang, Yongxian

Consider two genuine 226 fields on opposite nonadjacent diagonals of the same physical square. A single-negative-hat field is S; a double-negative-hat field is T. These are rank-free, physical prices for **unordered pairs** on opposite diagonals. The true-shell counts needed for any numerical application are separate. No exclusion of the final rank-38 six-type face is claimed.

Use the [opposite dark-capacity conventions](2026-12-21-226-opposite-dark-capacity.md). The square has diagonals \(P=\{p,q\}\), \(H=\{h,z\}\), four distinct triangle caps, A private wings of p/q, B private wings of h/z, and dark region D. Write \(m_{ab}\) for the unique triangle cap of a square edge \(ab\), and \(d_a=(3I-A)e_a\). For an S \(u\) on P, h is its negative hat and z is the zero hat. It is negative on all four caps, on five A sites per P wing (one forced cap mate and four ordinary negatives per wing), on four \(B_z\) sites, and on five dark sites. Its \(B_h\) wing is zero. These facts use the [full cap theorem](2026-12-21-226-single-hat-127-paths.md) and previous square margins. For a T \(v\) on H the A wings are entirely zero, it is negative at both p/q, has four negatives per B wing, and ten dark negatives.

## Inverse prices for the original sum

For S/S, name the opposite S \(v\) negative at p and zero at q. Set
\[
 \alpha=|N^-(u)\cap N^-(v)\cap A_q|,\qquad
 \beta=|N^-(u)\cap N^-(v)\cap B_z|,\qquad
 k=|N^-(u)\cap N^-(v)\cap D|.
\]
Only \(A_q,B_z\) can have common private negative sites. The sum \(g=u+v\) has charge four, norm \(56+2(\alpha+\beta+k)\), and its only positive entries are \(+1\) at the adjacent \(q,z\). It has \(2+\alpha,2+\beta\) negative-double neighbors of q,z respectively; the two cap neighbors are legitimate constituents of these counts, but one must not treat all negative-double neighbors as caps. The physical cap \(m_{qz}\) is read from \(qz\) without choice. Of the other double-negative neighbors of z, select \(m_{pz}\); its mate in the matching \(N(z)\) is \(p\). The second common neighbor of the nonedge \(p,q\), besides z, then reads h. This gives at most \(1+\beta\) candidate squares. Starting at the other end similarly gives \(1+\alpha\). One can fix an arbitrary orientation of the visible edge \(qz\) and relabel the two indistinguishable inputs accordingly. Thus each such raw physical \(g\) has at most \(\min(1+\alpha,1+\beta)\le5\) S/S preimages.

A candidate square determines both positive pairs and their named negative hats. Its A_p wing is completely zero in \(v\), so \(g\) fixes \(u\) there. Two possible \(u\)'s for this square and \(g\) could therefore exchange at most the four ordinary negatives in the **other** A wing. The [fixed negative hat margin theorem](2026-12-21-226-equal-single-hat-cap/README.md) requires at least five ordinary A exchanges for two distinct such fields, without any absent-shell hypothesis. Thus there is at most one unordered preimage on each candidate square.

For S/T use the same \(u\) on P, \(v\) now T on H, and let \(\beta,k\) be the common negative counts in \(B_z,D\). The sum has charge four, norm \(54+2(\beta+k)\), and its sole positive \(+1\) is z. It has \(2+\beta\) negative-double neighbors of z. The two relevant caps \(m_{pz},m_{qz}\) must come from these; choosing them reads p,q as their z-link mates and therefore h as the other common neighbor of p,q. Thus there are at most \(\binom{2+\beta}{2}\le15\) candidate squares. Both A wings are zero in the T field, so the S partial field there is fixed by g. The same fixed-hat margin proves uniqueness on each such square. These two returns of the original-sum price are disjoint because their sums have different numbers of positive entries.

## A shorter field for opposite S/S

For S/S write \(c=m_{ph}\) and \(Q=\{q,z\}\). The field
\[
 w=g-D_Q+d_c,\qquad D_Q=d_q+d_z,
\]
has charge three and norm \(35+2(\alpha+\beta+k)\). Indeed \(D_Q\) has cost 36 and pairs to \(15+15\) with g. After subtracting \(D_Q\) the coordinate at c is still \(-2\); adding \(d_c\) there changes the cost by \(23+2(-14+4)=3\). The intermediate field has p and h positive, q and z negative, the cap \(m_{qz}\) zero, the two cross caps \(m_{qh},m_{pz}\) negative single, and c negative double.

The c-cap has its sole old negative neighbor h in u and p in v; no exterior neighbor of c is therefore negative in either input. Its two exterior private contacts are one apiece in \(A_q,B_z\), both simultaneous zeros. These become \(+1\) after subtracting \(D_Q\), then zero on adding \(d_c\), as do p,h. The ten dark neighbors of c were zero and become negative singles. The positive labels of w are c together with the remaining \(\alpha,\beta\) simultaneous zeros in \(A_q,B_z\): those wings have simultaneous-zero counts \(1+\alpha,1+\beta\), because their two negative subsets have sizes 5 and 4. The only nonunit coordinates of w are the k negative doubles in D from the common dark negatives. All other coordinates are unit: every light simultaneous negative touches exactly one of q,z; the only two-contact cap touched by Q is \(m_{qz}\), already accounted for; and the selected c touches none of those common dark negative sites.

If \(k>0\), any common dark negative needs two distinct simultaneous zero sites in each private wing, so \(\alpha,\beta\ge1\). Consequently:
* at \(\alpha+\beta+k=0\) this gives a **genuine 335** with sole positive c;
* at \(\alpha+\beta+k=1\) it gives a **genuine 337**;
* at \(\alpha+\beta+k=2\) it gives a **genuine 339**.
No classification of the higher outputs or multiplicity of 337/339 is used.

For the 335 case, a given physical w has at most **six** unordered preimages of this low-overlap kind. Here is the reverse proof. Its unique positive identifies c; c has exactly four zero neighbors, namely the old p,h and the two just-described private witnesses. Hence there are at most two unordered zero-zero edges in \(N(c)\) to serve as the old \(ph\). For each candidate edge fix one of its endpoints as h; interchanging p and h simply interchanges the two input fields and causes no extra factor. The row at h, which is zero and sees one positive c, gives seven negative neighbors. The h-link is a matching, so there are at most three negative-negative h-link edges. The old q and the cap \(m_{qh}\) must be the endpoints of one such edge (the triangle over \(qh\)).

The orientation within this edge is unique if it exists. In the 335 output q has exactly two negative neighbors: \(m_{qh}\) and z. Its entire \(A_q\) wing is zero because when \(\alpha=0\) the unique simultaneous zero was the private c-witness and every other old coordinate in the wing was a single negative; the q,z station turns the latter all to zero. The q-edge-cap of qz is zero and the other corner h is zero. Thus q's other negative, z, misses c. In contrast \(m_{qh}\)'s other negative must be adjacent to c. The only positive c is nonadjacent to \(m_{qh}\), so the field row gives \(m_{qh}\) two negative neighbors. Apart from q, its original physical exterior neighbors are one in \(A_p\), one in \(B_z\), and ten dark sites. The \(A_p\) witness was zero in both inputs (it is forced zero by u's h-negative cap and the whole \(A_p\) wing is zero in v). The \(B_z\) witness was the v-negative mate of that cap, so it was zero in u when \(\beta=0\), and its old single negative disappears upon subtracting \(D_Q\). Neither witness becomes negative when \(d_c\) is added: the first misses c because c's A witness is instead in \(A_q\); the second was negative in v whereas c has no exterior v-negative neighbor. The ten dark neighbors of \(m_{qh}\) were zero in both fields (every dark negative misses every cap), so the only possible new negative neighbor there is a dark neighbor of c. Other caps are mutually nonadjacent. This proves that at most one endpoint of a candidate h-link edge can be q.

Finally q determines z as the other common neighbor of p,q besides h. The data restore \(g=w+D_{\{q,z\}}-d_c\), and the original-sum argument above provides at most one unordered preimage for this fixed square. Thus the total number of opposite S/S pairs with \(\alpha=\beta=k=0\) is at most \(6U_{335}\). A small 335 inventory alone does not force all opposite S/S pairs into this low-overlap stratum.
