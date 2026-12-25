# Every same-bin 016 pair pays once along one of three clean relative-position routes, or a real defect

Zhang, Yongxian

Let Z=sum over oriented source bins of binom(D_rho,2), taking one orientation per projective bin, and let N1,N2 denote the actual same-bin pairs with one or two opposite-sign coincidences. The latter have the [real native 123/Fano inverse prices](https://github.com/mxym/math/commit/0711e1ab2e6dc7ff444142cdd52860bc8efec4f4), and no higher defect exists. Write U36 for unoriented signed-unit 036s, X36 for the population of physical integral neutral norm-36 lines with exactly two double sites, of opposite sign and adjacent, all other entries in 0/±1. These are disjoint. For distinct actual signed-unit 230s count one orientation of absolute charge two, and count true 022s as unoriented. Then, **at all ranks and every palette**,
~~~
 Z ≤ G230 + 4 L022 + X36 + N1 + N2,
 Z + 20D + ceil(P/9) ≤ G230 + 4 L022 + L36_all + N1 + N2.
~~~
Here D is the 016 line count, P the actual common-032-parent pair count, and L36_all the unoriented full physical neutral norm-36 population (no assertion that all such fields are unit). The second inequality uses the [disjoint green and common-parent unit 036 supply](https://github.com/mxym/math/commit/71ab423b2ed8b356de60b9f4f9315d496e7baade); in fact the first one separates out **only X36**. Other nonunit sources cannot be added to X36 without proving disjointness. The following proofs are for clean pairs; the bound four for a true 022 is not an unrestricted improvement for pairs with defects.

## One source pair and its key

True 016 fields in one coherent residue have real Gram 14I+2J. A pair f,h with no opposing coincidence meets in exactly two stations, with matching signs there. Put S=f+h, of square 36, and let d_x=(3I−A)e_x. At each other station |S|≤1.

1. If their two common entries are the same sign, orient both positively at x,y. Then x,y are nonadjacent. The output b=S−d_x−d_y has square 30, ordinary sum 22 and b(x)=b(y)=−1. It is **signed-unit**: a neighbor of a positive root cannot be positive in either source; the only possible issue is a common neighbor of x and y, where the correction adds two. Each canonical 016 supplies at least one internal opposite common neighbor. The two supplies have no shared station, so they exhaust both physical neighbors and at each S=−1. This is a genuine 230 (up to sign).
2. If the entries have opposite signs, call the positive root p and negative n. For nonadjacent p,n the output b=S−d_p+d_n is a true 022, as in the cited [shared-slot theorem](https://github.com/mxym/math/commit/0711e1ab2e6dc7ff444142cdd52860bc8efec4f4). Here b(p)=−1, b(n)=+1. For **adjacent** p,n the same expression has square 36 and exactly the two entries b(p)=−2,b(n)=+2. At every other station the adjustment is +1 for seeing p and −1 for seeing n; no source positive can neighbor p and no source negative can neighbor n. Thus no other double occurs. This is a member of X36.

In all three cases the output with its roots determines S and hence the source pair uniquely: its residue identifies the source class, and the product with S is 18 for either parent and four for every other source in that class. Fix an orientation for each physical output; simultaneous sign reversal just exchanges the roles p,n in the opposite-sign case. The same-sign case is oriented by the positive ordinary sum of b. In particular an adjacent opposite-sign output is **globally injective**: its two double sites identify the roots with the required signs.

## The true 230 inverse is one

For the same output b, let R,R' be two different possible pairs of roots, each internally nonadjacent. Source pair sums in the same bin can differ by square 28(2−t), t the number of common sources. If the two keys were disjoint, (d_R−d_R')² would be at least 84: only cross edges can occur on the four-point difference and they increase this square. If the two keys share one root, their two other stations must be adjacent, since otherwise the difference has square 42, not 0,28 or 56. But the first S=b+d_R then takes value −2 at the second key's other station (b=−1 there, it misses the shared root and sees the first key's other station). The first source pair has its only double sites at its two *positive* common roots. Both possibilities are impossible.

## The true 022 inverse is at most four, and four keys spend actual defects

Fix an orientation of the output b. Two keys cannot share p: the two other roots would have to be adjacent by the same 42/56 argument, but the first S=b+d_p−d_n would have +2 at the second other root, different from its unique positive double p. Symmetrically they cannot share n. Cross-role identification is impossible from the signs of b. For disjoint keys (p,n),(q,m), the difference of their source sums has square
~~~
84−14(A_pm+A_nq−A_pq−A_nm).
~~~
Being at most 56, it is exactly 56; both cross edges occur, neither same-shore edge occurs, and the two source pairs themselves are disjoint. For k keys, the 2k marked vertices therefore induce the complete bipartite graph minus the matching of keys. Two p's would have k−2 distinct n common neighbors, so k≤4. The eight vertices at equality form the three-cube. This argument bounds keys of real source pairs, not abstract choices.

A further useful equality condition: **four clean keys at one 022 require at least twelve opposite-sign source coincidences among their eight distinct 016s**. For each key i, the 022 has exactly four positive neighbors of p_i, and exactly four negative neighbors of n_i. For example the two sources have eight disjoint negative neighbors of p_i; of its fourteen neighbors two are the common neighbors with n_i and are in neither source; the other four have S_i=0, hence b=+1. All remaining p_i-neighbor sites have b=0. The positive far sites of S_i on b are precisely the six positive b sites other than n_i and those four neighbors; the negative side is the reverse. Comparing i≠j, both p_i and p_j see the other two marked n's and no other common neighbor. Their positive far sets share 11−2·5+(2+2)=5 stations; the negative far sets likewise share five. At any key root not in its own pair, the other source sum vanishes. Thus S_i·S_j has contribution ten on the 022, but equals eight in total. At least two opposing source coincidences occur outside its support. There are six pair choices i,j, using disjoint pairs of source labels, giving the stated twelve. It is a local price on eight sources, not a claim the same defect is unused at all other 022s. In any bin with at most one opposing source coincidence the clean 022 inverse is consequently ≤3.

Run `python3 -B verify.py` for the exact distance, key and four-crown arithmetic. This joint real-inventory inequality is not by itself a contradiction in any entire rank branch.
