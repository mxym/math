# The four triangle caps at a blind square of a genuine 020

Zhang, Yongxian

Let the ambient graph have parameters (99,14,1,2). In any genuine 020, a square blind to the field forces both shores to be independent. Its four exterior triangle caps then have together **at most 22 neighbors in the 020 support, counted with incidence multiplicity**. No rank assumption is needed.

Write P and M for the ten-point shores and h(v) for the common number of neighbors in each shore at an exterior station. Set h=0 on the support. Write e=e(P)=e(M), since at a support station the cross degree is four plus the within-shore degree. Let R be the sum of squared within-shore degrees, so R≥4e. From A²=12I−A+2J one obtains on the 79 exterior vertices

    sum h=100−4e,    sum h²=160−18e−R,
    B + count(h=3) + 3 count(h=4) + 6 count(h=5) + … = 9−3e−R/2 ≤9−5e.

For the square sum, the full norm of A1_P is 320−2e. Its contribution on the two shores is 160+16e+R. A blind square gives B≥4, so e≤1. If e=1, exactly the four Q roots are blind, no height exceeds two, and there are precisely 21 exterior height-two stations (height sum 96, 75 exterior nonblinds). At a blind root x, Ah(x)=20 regardless of e: A²1_P(x)=20 and no support station neighbors x. Two root neighbors are blind; the other twelve are nonblind exterior, hence eight have height two. The four roots require 32 incidences to height-two sites. At most four exterior sites can each meet two roots (the distinct edge caps); the other exterior sites can meet at most one, as both diagonal common-neighbor quotas are full. The 21 sites therefore provide at most 25 incidences. This excludes e=1, proving unconditional independence. Now on the exterior we have
    
    sum h = 100,    sum h² = 160,
    B + count(h=3) + 3 count(h=4) + 6 count(h=5) + … = 9,

where B counts exterior height zero. The third identity is half the sum of (h−1)(h−2). Furthermore, at an exterior x,

    sum_{v~x} h(v) = 20−5h(x).

Indeed, h=A1_P−4·1_M, so Ah=A²1_P−4A1_M. Equivalently at any exterior x, if N0(x) counts its exterior blind neighbors, then N0(x)=3h(x)−6+sum_{exterior v~x, h(v)≥2}(h(v)−1): x has 14−2h(x) exterior neighbors.

The four vertices of a blind square Q already give B≥4. Its four edge caps are distinct and each meets exactly the two roots of its edge (the two diagonal pairs have used both common neighbors). Height ≥5 is impossible by the census. Any exterior station off Q neighbors at most two Q roots. At height four it would need at least six exterior blind neighbors; the two or more missed square roots add at least two further blinds while the census allows at most six. Thus every exterior height is at most three, not merely the four cap heights.

If all four caps had height three, the census would give B≤5. Each would require a third blind neighbor, necessarily the same exterior point b off Q. It is not a cap. Therefore b touches at most one root of Q (touching two would either violate the diagonal quota or make it an edge cap). Its fourteen neighbors include the four height-three caps, at most one exterior blind neighbor, and *no* support vertex since b is blind. Their heights sum to at least 4·3+9=21, in conflict with 20. Consequently the four heights sum to at most 11 and the four cap-to-support incidence counts to at most 22.

## Application to both rank-38 fourth supports without genuine 230

Take five genuine unoriented 016 lines sharing a literal square on either no-230 support, where true 018,026,230 are absent; genuine 228 is allowed. Orient consistently on the square. Their pairs all have ordinary product four, no other common stations. For each pair the genuine 024 difference has one or two internal edges on each shore (write e=1,2). The known physical five-pencil construction [five-source square pencils](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-26-rank38-230-five-pencil) gives a true 020 W supported on the four dark private vertices of each source: two positive and two negative. It equals the sum of the sources minus (3I−A) applied to the signed square vector. The five 8-wing sets exhaust the 40 singly attached seats. Its entire support is anticomplete to Q, so the unconditional result above makes its two shores independent even when true 228 is present elsewhere.

Let I be the sum of the five internal dark cross-edge counts, and C the number of incidences between the four caps and the twenty dark points. A dark point u from source i has k neighbors in its own dark group, hence 4−k in its own wings. Let a be its neighbors of opposite sign in the other groups' wings. It has 4−k dark neighbors in the other source groups, all of opposite sign because W has independent shores. At every other source u has balanced positive/negative neighbor counts, so it has a+4−k same-sign wing neighbors in those other groups. Counting the eight length-two paths between u and the four nonneighboring Q roots gives eight = (4−k)+a+(a+4−k)+2c, where c is the number of its cap neighbors. All intermediates are physical wings or caps, as every wing seat is occupied. Hence a+c=k, and C≤sum k=2I. Summing yields precisely 2I−C cross-source dark-to-wing edges of opposite signs.

Let t count e=1 among the ten source pairs. The total number of opposite-sign private edges between different sources equals 2 sum e=40−2t. The cross-source dark-to-dark part is 40−I. The cross-source dark-to-wing part just computed is 2I−C; write w≥0 for the opposite-sign cross-source wing-to-wing part. Thus

    C = I+2t+w,    C≤min(2I,22).

This entails 2t≤min(I,22−I)≤11, so **t≤5**. In particular a fivefold square must use at least five e=2 differences, not merely three. The result is not a bound on square multiplicity below five and does not exclude this support. This covers both no-230 supports, including the one admitting genuine 228.