# Opposite nonadjacent doubles of a neutral norm-28 field may both be deleted without disconnecting support

Zhang, Yongxian

Let f be a neutral integral −4 field of norm squared 28 in a putative SRG(99,14,1,2), with values +2 at x and −2 at y, where x and y are nonadjacent. The support after deleting both x,y is connected. There is no rank, symmetry, seed or other field-type assumption. The proof below is a uniform small counting contradiction, without enumeration.

**The rooted Fano configuration.** As in the [two-double peeling lemma](2026-12-21-double-coordinate-peeling.md), put b=f−D e_x+D e_y with (D=3I−A_G), where (A_G) is the adjacency matrix. This is a signed Fano field of norm 14 with b_x=−1 and b_y=+1. Write S for its fourteen sites, A=N(x)∩S and B=N(y)∩S (four each), and Fp,Fn for the two remaining positive and two remaining negative Fano sites. The cross incidence on S is the complement of the Fano plane incidence; Fp∪Fn induces K(2,2). Outside S a vertex either sees one member of each Fano shore (its two labels) or none.

The two common vertices Z=N(x)∩N(y) are exterior and nonadjacent to one another, since they share x,y. Outside these and S there are eight x-only neighbors X and eight y-only neighbors Y. The peeled support is exactly Fp∪Fn∪X∪Y. Four sites X0 of X directly meet Fp, two per far positive by its codegree with x, and the other four sites of X are the triangle caps on the four edges xA. Each cap is paired to its private A site in the matching on N(x). Similarly four sites Y0 of Y meet Fn, two per far negative, and the other four are the caps on yB.

If the peeled support were disconnected, a component missing the K(2,2) core would consist only of X and Y sites missing that core. At such an X site the positive double x contributes two, and it has at most two Y neighbors by codegree with y. Its signed row forces exactly two Y neighbors and no same-sign neighbor. The symmetric statement holds on Y. Thus this component is an alternating cycle of edge caps, with k X caps and k Y caps. A square is impossible because its X pair already shares x, so k=3 or 4.

**The complete star layer.** Let V denote the k cycle caps on the y side, Q the q=8−k noncycle sites of X, and R the q noncycle sites of Y. The 32-site layer L consists of S,X,Y,Z; all counts below called exterior are over the remaining 67 sites. A member of V has exactly four layer neighbors: y, its private B label, and its two specified X cycle neighbors. Indeed these are all its neighbors in S and they use its one matched neighbor within N(y) as well as both common-neighbor slots with x. In particular it has ten exterior neighbors. None of its four layer neighbors meets Q: y misses X; no B point is a second negative label for an X site (which already sees x); and every X cycle cap is paired to its A label, hence has no Q neighbor in N(x). Nor does any of those four meet Fn: y and the B sites miss Fn, and the X cycle caps have x as their only negative Fano label.

In N(x) all four A sites are matched to their four edge caps. Its two vertices Z are nonadjacent and each must be paired to a different one of the four remaining X0 sites, leaving the other two X0 sites paired to each other. Thus Q has at least one internal edge. The same reasoning in N(y) pairs the two Z vertices to two distinct Y0 sites. Every R site has precisely two common neighbors with x. These can belong only to Q or Z: its positive Fano label is y (not in A), and the x-side cycle sites already have their two y-wing contacts in the cycle. Exactly those two R sites paired to Z therefore have one Q contact, and each other R site has two. In particular the Q−R edge count is 2q−2, and these R sites witness q−2 Q pairs. Each of the q−4 noncycle y-side edge caps sees two Q sites (it is paired to its B site, not to Z); hence exactly (2q−2)−2(q−4)=6 Q−R edges go to the four Y0 sites.

**A negative integer triangular number.** For each exterior t put b(t)=d_V(t) and h(t)=d_Q(t)+d_Fn(t), with d_T(t)=|N(t)∩T|. We have
```
  Σ b=10k,       Σ b d_Q=2kq,       Σ b d_Fn=4k.
```
For the second and third identities every indicated pair is nonadjacent and has no layer witness by the preceding description.

We bound the pair sums in the other direction.
* For V pairs there are at most 2·binom(k,2) witnesses. The common root y accounts for binom(k,2), and the k x-side cycle sites each account for one. Thus Σ binom(b,2)≤binom(k,2)−k.
* Q pairs have at most 2·binom(q,2)−1 witnesses, since Q includes an edge. Remove binom(q,2) for their common x, two for the two same-Fp-label pairs in X0, and q−2 for the R witnesses just counted. Thus Σ binom(d_Q,2)≤binom(q,2)−q−1.
* For Q×Fn all 2q pairs are nonadjacent, giving 4q slots. The four X0 positive labels in Fp witness eight incidences, as each sees both members of Fn. Each of the q−4 other Q labels in A sees exactly one member of Fn: its four negative Fano neighbors are x, two of B (its two common Fano neighbors with y) and that far negative. The six Q−Y0 edges supply six more witnesses, each Y0 site being attached to its Fn label. Consequently Σ d_Q d_Fn≤4q−8−(q−4)−6=3q−10. There is no exterior witness for the pair in Fn: their two common neighbors are already positive Fano points. Thus d_Fn≤1.

For all integers b,h one has b(h−1)≤binom(b,2)+binom(h,2), since the difference is binom(h−b,2)≥0 with binom(v,2)=v(v−1)/2. Summing and using the bounds above requires
```
  2k(q−3) ≤ [binom(k,2)−k] + [binom(q,2)−q−1] + [3q−10].
```
For (k,q)=(3,5) this reads 12≤9; for (4,4) it reads 8≤5. Both fail. Hence no component can miss the connected far core, as claimed.
