# The four triangle caps at a blind square of a genuine 020

Zhang, Yongxian

Let the ambient graph have parameters (99,14,1,2). In any genuine 020 with independent shores, the four exterior triangle caps of a square blind to the field have together **at most 22 neighbors in the 020 support, counted with incidence multiplicity**. No rank assumption is needed.

Write P and M for the ten-point shores and h(v) for the common number of neighbors in each shore at an exterior station. Set h=0 on the support. Each support vertex has four neighbors in the opposite shore. From A²=12I−A+2J one gets, on the 79 exterior vertices,
    
    sum h = 100,    sum h² = 160,
    B + count(h=3) + 3 count(h=4) + 6 count(h=5) + … = 9,

where B counts exterior height zero. The third identity is half the sum of (h−1)(h−2). Furthermore, at an exterior x,

    sum_{v~x} h(v) = 20−5h(x).

Indeed, h=A1_P−4·1_M, so Ah=A²1_P−4A1_M. Equivalently at any exterior x, if N0(x) counts its exterior blind neighbors, then N0(x)=3h(x)−6+sum_{exterior v~x, h(v)≥2}(h(v)−1): x has 14−2h(x) exterior neighbors.

The four vertices of a blind square Q already give B≥4. Its four edge caps are distinct and each meets exactly the two roots of its edge (the two diagonal pairs have used both common neighbors). Height ≥5 is impossible by the census. A cap of height four would need at least six exterior blind neighbors; the two nonadjacent square roots add two more while the census allows at most six. Thus each cap has height ≤3.

If all four caps had height three, the census would give B≤5. Each would require a third blind neighbor, necessarily the same exterior point b off Q. It is not a cap. Therefore b touches at most one root of Q (touching two would either violate the diagonal quota or make it an edge cap). Its fourteen neighbors include the four height-three caps, at most one exterior blind neighbor, and *no* support vertex since b is blind. Their heights sum to at least 4·3+9=21, in conflict with 20. Consequently the four heights sum to at most 11 and the four cap-to-support incidence counts to at most 22.

## Application to the rank-38 fourth exact-eight +125 case

Take five genuine unoriented 016 lines sharing a literal square on this support, where 018,026,228,230 are absent. Orient consistently on the square. Their pairs all have ordinary product four, no other common stations. For each pair the genuine 024 difference has one or two internal edges on each shore (write e=1,2). The known physical five-pencil construction [five-source square pencils](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-26-rank38-230-five-pencil) gives a true 020 W supported on the four dark private vertices of each source: two positive and two negative. It equals the sum of the sources minus (3I−A) applied to the signed square vector. The five 8-wing sets exhaust the 40 singly attached seats. The 020 has independent shores: an edge in its shore would yield a genuine 228. Its entire support is anticomplete to Q.

Let I be the sum of the five internal dark cross-edge counts, and C the number of incidences between the four caps and the twenty dark points. A dark point u from source i has k neighbors in its own dark group, hence 4−k in its own wings. Let a be its neighbors of opposite sign in the other groups' wings. It has 4−k dark neighbors in the other source groups, all of opposite sign because W has independent shores. At every other source u has balanced positive/negative neighbor counts, so it has a+4−k same-sign wing neighbors in those other groups. Counting the eight length-two paths between u and the four nonneighboring Q roots gives eight = (4−k)+a+(a+4−k)+2c, where c is the number of its cap neighbors. All intermediates are physical wings or caps, as every wing seat is occupied. Hence a+c=k, and C≤sum k=2I. Summing yields precisely 2I−C cross-source dark-to-wing edges of opposite signs.

Let t count e=1 among the ten source pairs. The total number of opposite-sign private edges between different sources equals 2 sum e=40−2t. The cross-source dark-to-dark part is 40−I. The cross-source dark-to-wing part just computed is 2I−C; write w≥0 for the opposite-sign cross-source wing-to-wing part. Thus

    C = I+2t+w,    C≤min(2I,22).

This entails 2t≤min(I,22−I)≤11, so **t≤5**. In particular a fivefold square must use at least five e=2 differences, not merely three. The result is not a bound on square multiplicity below five and does not exclude this support. On supports with genuine 228, independence of W is not automatic; the application does not cover them.