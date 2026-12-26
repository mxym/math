# Native 028 positive triples charged by a true 123, including a positive edge

Zhang, Yongxian

Work in a putative (99,14,1,2) graph. Let N count genuine native charge-one norm-23 fields and E count those having a positive edge (there is at most one such edge per field). Write T_i for the sum, over **all oriented raw native** charge-zero norm-28 fields Z, of the number of unordered triples on which Z takes the value +1 at all three points and which have exactly i edges. In the original rank-38 221-variable accounting T1+2T2=49896 a1913+16632 a2837. The number 49896 counts all one-edge triples, and 8316 all two-edge triples; the marked coordinates of (+++) for the two graph types reduce respectively to ['T1','C',[-6,86,2,2,3]] and ['T2','C',[-6,72,2,1,2]] in the original shells.json.gz. The combinatorial price does not depend on the rank, where a native field means in the original station lattice.

For every such graph,
 
    T1+2T2 >= 264 N − 119 E.

More precisely sum over the actual native Y as follows.

* If its six positive vertices P are independent, charge at least 264+20J_Y, where J_Y is 1 if the unique negative edge has a positive cap and 0 otherwise.
* If P has the edge ab, let j be 1 for a negative cap of ab, else 0. Let J_Y be the number of its two negative edges with positive cap, and J_iso the number with a cap in P minus {a,b}. Let z count triples consisting of two isolated positives and a common zero neighbor. Its **six forward fields alone** charge exactly 129+35j+3z+8J_Y+3J_iso, always at least 145.

**Fields and no double counting.** For each positive p set Z=Y−d_p, where the station d_p has value 3 at p and −1 at its neighbors. Then Z is native with charge zero, squared norm 23+23−2(7+2)=28. Its only −2 point is p even when it has a +2 as well. Thus (Y,p) is recovered from Z. If p has no positive neighbor then Z has no +2 and −Z, whose only double is positive, is not the forward field of *any* pair. In particular the six reverse fields used for an independent P also cannot duplicate each other or any forward field.

The equation AY=−4Y−2 gives six positives and seventeen negatives, and any negative site has at least two positive neighbors. The negative edge graph is a matching of size 1+|E(P)|: the basic edge count gives that size, and its possible P3 is impossible. Indeed its center would see four P sites and each leaf three; each leaf shares at most one P with the center, so both leaves see both positives outside those four; they would share those two and the center. Thus there are 2+2|E(P)| negative sites of positive degree 3 and the rest of positive degree 2.

Each zero site has h positive neighbors and h+2 negative neighbors. Its length-two walks to P total 12−h; those through negatives alone number at least 2(h+2). Hence h≤2. The +1 sites of Z are the other P sites not adjacent to p together with its zero neighbors. They induce a triangle-free graph: the zero neighbors are contained in the matching neighborhood of p; an edge among them cannot see another P since its unique common neighbor is p. A remaining edge ab of P cannot have any of these wings as a common neighbor since the wing would see three positives, p,a,b. Therefore each edge between +1 singles contributes exactly s−2 to T1+2T2, with s the number of such singles. This accounting includes raw nonunit fields and would not apply to the true-unit 028 shelf alone.

**Independent case.** For each p there are 5 other positives and 8 zero wings (s=13). The zero wings have 1+k_p internal edges, where k_p counts paired negative neighbors of p. This follows from the seven matching edges in its neighborhood, with six negative and eight zero tips. In the sum over p the number of edges between an old positive and a zero wing is Σ_zero h(h−1)=2(2*C(6,2)−15*C(2,2)−2*C(3,2))=18: distribute the common neighbors of the fifteen positive pairs, subtract their negative shared neighbors. The six fields thus have 24+J_Y internal edges in total. For −Z the eleven positive singles are the Y negatives not adjacent to p. The only possible internal edge is Y's unique negative edge. Its endpoints each have three positive neighbors and share one exactly when the cap is positive. Thus exactly J_Y choices of p miss both endpoints; those contribute nine each. Total 11(24+J_Y)+9J_Y=264+20J_Y.

**One-edge case.** There are four isolated roots p with s=13. Summed over those roots, the numbers of edges among old positives, among zero wings, and joining the two groups are respectively 4, 4+J_iso and 2z+v. Here v counts zero common neighbors with one parent among the four isolated positives and one in {a,b}. Each edge root has s=10 (four old positives and six zero wings), with no edges among old positives. For its 7 negative, 1 positive and 6 zero tips let k_p be its number of paired negative tips; the single positive tip is paired with a negative exactly if j=1. The zero-wing edge count is −1+k_p+j by degree summation. Across the two roots their joining edges total v. Since all positive pairs have a total of 29 common neighbors counted with multiplicity and the 13 ordinary negatives and four negative-edge endpoints account for 13+4*C(3,2)=25, the zero common neighbors total four. Consequently v=4−z−(1−j). The six fields contribute

    11(8+J_iso+2z+v) + 8(−2+J_Y−J_iso+2j+v)
      = 129+35j+3z+8J_Y+3J_iso.

If j=0, nonnegativity of −1+k_p at each endpoint forces k_p≥1 on both, so J_Y=2 (there are only two negative edges). If j=1, the constant term is already 164. This proves the asserted uniform bound. It provides a necessary price, not by itself a graph exclusion.
