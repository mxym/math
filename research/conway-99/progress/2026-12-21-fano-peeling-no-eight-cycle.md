# A Fano-root second moment rules out a detached eight-cycle

Zhang, Yongxian

Take a neutral norm-28 field f with opposite doubles +2 at x and −2 at y, x,y nonadjacent. With D=3I−A, b=f−D e_x+D e_y is the signed norm-14 Fano field. The [two-point peeling lemma](2026-12-21-double-coordinate-peeling.md) says that after deleting x,y the only possible extra component, besides the one containing the four far Fano sites, is an alternating cycle of length six or eight. We rule out length eight here at all ranks and without a physical 020 decomposition.

Let S be the fourteen Fano sites. In b, x is negative and y positive. Put A=N(x)∩S and B=N(y)∩S, of size four each, and let F=S∖({x,y}∪A∪B), the two far positive and two far negative points. As in the peeling lemma, F induces K(2,2). An exterior site of b meets either one vertex of each sign or neither. Let W be the fifteen sites of the latter kind. Each pair of adjacent opposite Fano sites has a unique triangle cap, necessarily exterior, carrying those endpoints as its only Fano contacts.

Suppose the peeled field has a separate 8-cycle U. Its four vertices in N(x) are the caps on the four edges xA, one per edge. Indeed eight exterior sites meet x but miss y. Four of those directly see the two far positives (two per positive), and the others meet some member of A by their unique Fano-positive contact. These are precisely the four distinct edge caps, each paired to its A neighbor in the matching on N(x). The analogous four vertices of U are the caps on yB. Write X0 and Y0 for the four non-cycle wing sites on each side which directly touch F. The only edges on U are its cycle edges. At any U vertex, its two neighbors on the other wing exhaust its two common-neighbor slots with the opposite root; its own wing is handled by its cap pairing on its root neighborhood. In particular all eight X0,Y0 sites miss U.

For the remaining 77 sites t outside S∪U put d(t)=|N(t)∩U| and l(t)=|N(t)∩F|+[t∈W]. We record three exact counts.

1. The pairs of U have 2·binom(8,2)−8=48 common-neighbor witnesses. In S the two roots contribute six each and all other points at most a single contact. In U each of its eight sites has two contacts. Therefore Σ binom(d,2)=28.
2. Every cap v∈U is nonadjacent to the four sites of F and has eight common-neighbor slots with them. Exactly one is witnessed in S: its private A neighbor (or B neighbor) sees one site in the opposite far pair. Indeed this neighbor in A has four negative Fano contacts: x and two of the four points in B, the latter two being its two common neighbors with y; the last is in F. Its root x sees none of F. U contains no witness, since U misses F. The cap also has three neighbors in W: the two-step walk count from v to S is 2·14−2=26, of which 8 are from its two Fano neighbors (four support contacts each) and two apiece from its nonblind exterior neighbors. Thus it sees nine nonblind exterior sites and three blind ones. It follows that Σ dl=8·(7+3)=80.
3. The four far sites have ten exterior neighbors each, none in U. No exterior site sees two far Fano sites of the same sign. An exterior double contact with F is exactly the cap of one of the four edges between its two signs, and each such edge contributes its unique cap. Since W misses all F, Σ binom(l+1,2)=40+4+15=59.

Expanding over all these sites,
```
             Σ binom(d−l,2) = 28−80+59 = 7.
```
But each of the eight sites X0∪Y0 has d=0 and l=1 (its other Fano contact is its root). Each contributes binom(−1,2)=1. All integer triangular numbers v(v−1)/2 are nonnegative, contradiction.

Thus a disconnected peeled graph in this branch could have only a single extra alternating 6-cycle, not an 8-cycle. No realizability of the smaller alternative is inferred.
