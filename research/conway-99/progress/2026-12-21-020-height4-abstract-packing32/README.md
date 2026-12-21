# The seven-axis signed triple packing has at most 32 antipodal blocks

Zhang, Yongxian

This continues the [33-block upper bound](../2026-12-21-020-height4-abstract-packing33/README.md) for the abstract height-four 020 packing: choose signed four-subsets of seven axes with signs considered up to total reversal, and never repeat a signed triple. That argument excluded sizes 34 and 35. The present argument excludes 33. It gives a **graph-wide bound of 6,336 oriented independent 020s with H4** (64 at one root), hence **at least 5,594 without H4** on the last six-type rank-38 face with the exact 11,930 floor and no 228. There is no claim that 32 abstract blocks, or any of these physical populations, are attained.

## Classify the 33-block unsigned deficits

Suppose there are 33 sign blocks. The multiset d of unsigned missing triples has size eight, with each multiplicity at most four. If x_B counts the signed patterns on a four-set B, the preceding inverse incidence calculation gives
\[
  1-x_B=\frac1{12}\sum_Td_T\,a_{|B^c\cap T|},\qquad
  (a_0,a_1,a_2,a_3)=(3,-1,1,-3).
\]
In particular every numerator is divisible by 12.

Modulo 3, a_j is −j, so the sum of the three vertex degrees in d on every triple is zero mod 3. Comparing two triples differing in one vertex shows that all degrees have the same residue, and their total is 24, so that residue is zero (seven vertices). Thus every vertex has degree 0,3, or 6. Modulo 4, a_j is −1 plus 2·[j≥2], so the number of missing triples meeting any chosen vertex triple in at least two vertices is even. Let p_ij be the parity of the d-multiplicity at a pair i,j. Summing p over the three pairs of a triple gives the preceding even count, since overlap three is counted three times and overlap two once. Thus p is a cut (fix one axis and use the vanishing triangle sums). All of its vertex degrees are even, because each missing triple containing a given vertex contributes two incident pairs. A nontrivial cut on seven vertices cannot have all degrees even (one part has odd size and the other has a vertex). Thus all pair multiplicities in d are even.

There is at least one degree-six vertex x: the total degree is 24. Expose its six incident missing triples as a six-edge multigraph L on the other active axes, deleting x from each triple. There are just two remaining triples. The degree of each vertex in L is even by the pair parity at x, and the edge parity in L agrees with that of the pair multigraph of the two remaining triples (all pair multiplicities in d are even). The only active degree sequences, including x, are (6,3,3,3,3,3,3), (6,6,3,3,3,3), (6,6,6,3,3), and (6,6,6,6). Analyze them as follows.

- One degree six: all six other vertices have L-degree two. Their remaining degree is one, so the remaining two triples partition them. The needed pair parity takes six edges of L by itself, prescribing exactly those two triangles.
- Two degree six: the other degree-six vertex must have L-degree four or six, since the two remaining triples can use it at most twice. If it had degree six, among the four low vertices three would have L-degree two and one zero, leaving degree three for that last vertex in just two triples. Thus its L-degree is four and the four others have L-degree two. The two remaining triples each use the other degree-six vertex and partition the remaining four vertices into two pairs. Their edge parity takes six edges of L, prescribing exactly both of their triangles.
- Three degree six: both other high vertices must have L-degree at least four, and both low vertices degree at least two, so the degrees are exactly 4,4,2,2. The two remaining triples contain both high vertices and one low vertex each. Their edge parity prescribes the four edges from the two highs to the two lows; the remaining two edges of L are a double edge between the highs.
- Four degree six: all three other vertices have L-degree four and the two remaining triples coincide. Thus L is an even multigraph on three points, of degree four at each, i.e. every pair doubled.

In every case d consists of the four triples of each of two four-sets B,C (with multiplicity): their intersection sizes in order are 1,2,3,4. By the invertible incidence identity, x is one at every four-set except for subtracting one occurrence from each of B,C. The last case makes x negative and is impossible. In the first three cases there is one selected pattern on every four-set except the two different holes B,C.

If |B∩C|=1, each pair of axes in a hole occurs in no other hole. The degree-parity argument from the 34-block proof applies to that pair, so the missing triple signs agree on all their pair intersections in each hole; both holes can be filled, contradiction. For |B∩C|=2 the same argument applies to all pairs except their common pair {i,j}. In each missing block {i,j,k,l}, the signs from its missing triples ikl and jkl already agree on kl. Hence, using relative signs multiplicatively, the prescribed signs on ik and jk determine the same sign on ij as the signs on il and jl, since s_ik s_il=s_kl=s_jk s_jl. Therefore the missing triples agree on ij inside each block as well, and again both can be filled. Thus it remains only to test **two missing four-sets with three common axes**.

## Exact final test

Relabel the two holes as 0123 and 0124. The triple 056 lies in neither hole, so all four signed classes of that triple are used in its four extensions, at axes 1,2,3,4. In each extension independently flip the extra axis, if needed, to agree with the sign at axis 0. These flips do not fix or prescribe any signs on other blocks. Enumerate all 24 assignments of the four signed triple classes to the four extensions.

For each such assignment use exact cover. The ordinary columns are the 140 signed triples and the 33 occupied four-sets. Introduce eight additional columns, one for each missing occurrence of an unsigned triple (list the four triples of each missing block, with their common triple listed twice). A dummy row covers one such additional column and the corresponding candidate missing signed-triple slot. Ordinary rows are signed four-sets of the 33 supports. A cover chooses one pattern on every occupied support and one sign for each missing occurrence, while never repeating a signed triple. Two repeated unsigned occurrences of the same triple cannot choose the same signed slot. The search is exhaustive.


Run `python3 verify.py` using Python 3.10 or newer. The independent exact replay visited all **37,664** search states without finding a cover.

## Forced same-seed pairs with no height-four site in either field

On the last six-type support under discussion, count the oriented independent 020s without height four. Their lower bound 5,594 produces at least 55,940 root flags: a flag consists of one such oriented field and one of its ten physical positive roots p. The positive neighborhood row determines four negative seats T in the seven matched axes of N(p), one per chosen axis because the negative shore is independent. All other neighboring seats are zero. Thus the possible seeds (p,T) number at most 99·C(7,4)·2⁴=55,440. Each rooted flag goes to exactly one seed, and the flags at any fixed seed correspond to distinct oriented fields (each field has that root only once).

If m_s counts only the height-four-free oriented fields at seed s, then the number of unordered rooted same-seed field pairs, both height-four-free, is Σ_s C(m_s,2), at least Σ_s(m_s−1)_+≥55,940−55,440=**500**. Different roots on one unordered field pair are counted as different rooted flags; no claim of 500 unrelated locations is made. The [previous exact star calculation](../2026-12-21-rank38-020-triple-closed-star/README.md) restricts the physical pair products to {5,6,9,10,12,13}, so at least 84 rooted pairs lie in one of these six angle classes, without determining which class. Both members in every counted pair are height-four-free.

