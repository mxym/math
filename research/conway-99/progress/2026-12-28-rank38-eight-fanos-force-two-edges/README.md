# Eight Fanos at a point force three product-two pairs

Zhang, Yongxian

**Rank 38, with every marker class allowed.** If eight unoriented Fano lines contain the same vertex, at least three unordered pairs among them have absolute ordinary product two. The pairs need not be disjoint.

Consequently, with B the genuine positive-charge 337 count, Z the positive-charge 335 count and N the unoriented genuine 018 count,

    B + 25N ≥ 4,255,       B − Z + 55N ≥ 1,896.

In particular the no-018 branch requires **at least 4,255 genuine 337s**. If equality holds there must be at least 81,529 unoriented genuine 026s by the [previous 2B+T inequality](../2026-12-28-rank38-fano55-and-no018-337/). This does not exclude the full branch.

## Local cover

Orient all eight fields positively at x. In the [rooted Fano representation](../2026-12-24-rank38-eight-and-fiftysix/) each row selects four mutually nonadjacent negative tips among the fourteen neighbors of x. The neighbors are paired into seven edges, called mate pairs. Two rows share j=0,1 or 2 tips, and their ordinary product equals 2 to the power j. The six positive sites of a row besides x are exactly the six nonmate pair labels on the selected tips. A label denotes the other common neighbor of its two tips.

If there is at most one product-two pair, order the rows so the first seven have only even intersections. The eighth has zero or one odd intersection with the first seven. Build the fourteen incidence columns from left to right in row number. When equal columns are present only the number selected from that group matters, so use its initial segment. Reorder rows by explicit permutations and sort the resulting columns. Identical outputs are equivalent. Complete isomorphism reduction is unnecessary.

No column can occur in more than six rows by the [edge bound](../2026-12-24-rank38-fano-edge-six/). Two columns cannot occur jointly in four rows by the common-square bound in the rooted representation. Mates must have disjoint incidence columns. At every partial stage the checker tests existence of a perfect matching of such columns. It also takes the Gram with diagonal zero and off-diagonal 1, 2 or 4 over the field of seven elements. In the [six-dimensional space](../2026-12-24-fano-affine-cliques/) its rank is at most six. When the rank is six the determinant of its nonsingular part is a square. The checker takes congruent pivots, using a basis sum for a nonzero off-diagonal if all remaining diagonal entries vanish.

The numbers of retained incidence lists through seven rows are 1, 2, 5, 15, 44, 87 and 86. The final steps leave 89 lists with no odd intersection and one list with a single odd intersection.

For exactly two odd intersections there are two covers. If they share a row, introduce that row last after seven rows with even intersections. If they are disjoint, put one endpoint of each in the final two rows, introducing one odd intersection in each step. After row permutation the latter test retains exactly those arrays where the odd pairs use four endpoints. The union has 26 retained lists. In the output the integer after the row count is the number of odd intersections introduced on that step. The histogram counts half the total tip-pair incidences minus half this last increment, rounded down, as a diagnostic only. Enumerate the actual mate pairings up to permutations of equal columns. Two matchings with the same multiset of pairs of column labels are equivalent by such permutations.

For each row the remaining three negative sites match the six tips in its unused three mate pairs across those pairs. There are eight choices, obtained by connecting each two of the three groups once. These negatives cannot be positives of any row or negatives of another row by the [Fano intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). In a product-two pair there must be a mate edge across the two exclusive triples, as in the rooted representation. Indeed each tip of the first exclusive triple sees x and must see one negative of the second field. The shared tip cannot serve. At most two of the second field's three remote negatives can serve, since one is blind to the first support and each of the other two can see only one negative therein. This forces a mate crossing.

## Exact last tests

The remaining boards are run through the unmodified, hash-checked [rooted graph verifier](../2026-12-24-rank38-eight-and-fiftysix/verify.js). It takes the row count from the supplied array. It enforces the Fano incidences between positive and negative labels, the blind sets, and the physical neighbor and common-neighbor quotas. Its second pass also uses the matching on the twelve remote labels incident with each tip. A search limit never certifies a board.

| Product-two pairs | Boards | First test | Second test | Left |
|---:|---:|---:|---:|---:|
| 0 | 976 | 928 | 48 | 0 |
| 1 | 32 | 16 | 16 | 0 |
| 2 | 320 | 320 | 0 | 0 |

Run `python3 -IB verify.py` using Python 3.10+ and Node.js. The option `--inputs` checks the five input digests and arithmetic only. The [record](replay.txt) includes the tests on the first two lists together, the third, the fourth, then the fifth in eight batches of 40. The lists are a cover, so their counts need not count orbits.

## Graph-wide consequence

Let F be the number of Fanos, b the number of unordered product-two pairs, and n8 the number of vertices on eight Fanos. Sum the local theorem. Each product-two pair intersects in just two vertices, so 2b≥3n8. The [eight-per-point bound](../2026-12-24-rank38-eight-and-fiftysix/) gives n8≥14F−693. For F=55 the [equality histogram](../2026-12-28-rank38-fano55-and-no018-337/) gives n8=94. Thus b≥141 there. The same histogram gives b+3(c+d)=1192, in the notation of the preceding result. This forces b≡1 modulo 3 and b≥142. For F≤54 we have 2b≥42F−2079. Combining these gives for every F≤55,

    2b ≥ 95F−4941.

At F≤54 this is at most 42F−2079. For P=G127 we have P≥2b from the two unit images per product-two edge in the same price package. Thus the earlier inequality named minor satisfies

    P−2F+56 ≥ 230−93(55−F).

In the B certificate of that package, after multiplying by 27,171,923, the coefficients of minor and 110−2F are 4,568,617 and 402,569,422. In the gap certificate, after multiplying by 7,822, they are 1,967 and 471,023/2. In each case twice the latter coefficient exceeds 93 times the former. Substituting and dropping the nonnegative remainder gives

    27,171,923 (B+25N) ≥ 115,594,763,476,
    7,822 (B−Z+55N) ≥ 14,827,249.

The local checker reads the four coefficients directly. For the underlying 221-coordinate identities run the [preceding verifier](../2026-12-28-rank38-fano55-and-no018-337/verify.py). All rounding is after the substitution.

## The first integer level without 018

If B=4,255 and N=0, the slack after this last substitution is only 21,768,889 in the scaled B identity. The nonnegative terms for 55−F, 142−D and G222−2F have coefficients 380,257,463, 916,040,268 and 86,711,798. All three deficits therefore vanish. The terms for P−284 and Z−16 now have respective coefficients 4,568,617 and 27,277,003/2. Thus

    F=55,    D=142,    G222=110,    284≤P≤288,    16≤Z≤17.

In particular 142≤b≤144. Since b≡1 modulo 3, this gives b=142. The bound 4d≤Z and d≥4 give d=4. Therefore the earlier Fano pair counts are exactly (a,b,c,d)=(993,142,346,4). The three sites lying on six Fanos must form a triangle by d=7−e_X. Furthermore, only two incidences of product-two pairs remain after assigning three to each of the 94 sites lying on eight Fanos. These are necessary conditions at the first integer level only.
