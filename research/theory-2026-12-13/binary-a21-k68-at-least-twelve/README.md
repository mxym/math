# A single leaf at a three-mark cubic, and at least twelve contacts at energy 68

Let 44 even binary words of length 21 have minimum distance at least ten and exactly four pairs at distance twenty. Delete the eight endpoints to obtain $Z$ of size 36. In $Z$ call edges at distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. Unless specified, degrees are in the arm graph. Let $E$ be the **unordered** contact count.

**Local theorem.** If $E\le11$, a cubic vertex with exactly three marks cannot have exactly one leaf neighbour. No energy hypothesis is needed. This is **not** an obstruction to a 16-word clean clique by itself: the first two charts do have such cliques. They fail the required distance-twenty extension.

**Separate application.** With $U$ the sign rows of the original 44 words and one constant positive column, set $U^\top U=44I+2P$ and $K=\sum_{i<j}P_{ij}^2$. When **$K=68$**, the local theorem and the separate eleven-contact five-mark test imply $E\ge12$. This does not decide the case of four pairs or the maximum code size. Section 1 does not use that five-mark test or its search.

## 1. Three actual charts and a new extension test

Use the chart argument in Section 2 at 4c035ccd25a66d6062e38ec267134a21cc063512 and the chart data in Section 1 at 17cb39758713f4a03def9b1b847674b9b5b26c5b (archive b02051a89f08b7fc6ad37ba777245507e8304beb71cf04ee49412925b48fdcf3). We do not transfer their clean clique exclusions at sizes 20 or 18.

Translate the root to zero. The three arm agreement five-sets are disjoint. Mark agreement seven-sets meet each five-set at most once and each other in at most two slots, by minimum distance. Thus each uses four of the six remaining slots, omitting pairwise disjoint pairs there and giving distinct marked slots in each five-set. As in Four108 Section 2 at d4bf565dc8279714fbfb5506d689b38e16950fa1, all three neighbours have lower degree: a cubic neighbour would have two further neighbours whose supports use a common five-block and two disjoint outside five-sets. These outside sets must each meet the two other blocks in at least two slots each and each mark in at least two. Hence their two residual slots would have to lie in all three marks, impossible.

There is therefore one leaf and two degree-two children. Use the root, three children, three marks and the other arm neighbour through each of the last two children. Each grandchild has weight ten by the triangle perimeter bound. The grandchildren must differ: a square has sign sum zero, so every exterior row has total defect one to it and a further arm is impossible. The nine anchors are now specified. File charts.py constructs the 84 ordered grandchild choices after normalizing the three marks, then represents them by three charts. File maps.py independently checks all 84 by literal distances and gives row and column permutations in MAPS.txt, with multiplicities 12, 48 and 24. Each chart has zero internal contacts.

Discard one exterior endpoint for each contact. Among the 27 exterior rows there are at least **16** clean words, meaning contact-free to the anchors and to each other. Their weights are ten since the root has exhausted its arms and marks. Their distances to the children are ten or fourteen since all children's arms are specified; they cannot be at eighteen to either grandchild since that grandchild has an arm. Elsewhere allow ten, fourteen, sixteen and eighteen. A distance of twenty is not allowed in $Z$.

File cubic.cpp branches over all such 16-cliques. If $b$ more vertices are needed, remove $b-1$ greedy independent sets from a temporary copy. Any qualifying clique contains a vertex in the remainder. Branch on its first such vertex, keeping all its neighbours from the original pool except earlier tried remainder vertices. At a leaf **do not stop at the first clique**; count and test it, then continue the enumeration.

Independently form the distance-twenty pairs eligible on the nine anchors. Both endpoints of such a pair must have distance ten or twelve to each anchor, by minimum distance and the binary perimeter bound. At least one has weight ten since their weights sum to at most 22. Try every weight-ten first endpoint and every retained slot, complementing the other twenty. Keep both possible weight patterns ten-ten and ten-twelve, ordering the endpoints only for ten-ten. Filter the pairs at each 16-clique, requiring ten or twelve to every member from both ends. The program also allows a search for four mutually compatible pairs, but in fact **not even one remains at any leaf**.

| Chart | Pool | Calls | Pairs before clean words | Clean 16-cliques | Max remaining pair count |
|---:|---:|---:|---:|---:|---:|
|1|925|9,615,283|24,964|1,024|0|
|2|945|11,785,499|24,813|1,040|0|
|3|896|3,827,039|24,494|0|0|

The numeric field after calls in CUBIC.txt is the recursion's return flag, deliberately false after each tested clique in full mode. The actual evidence is the **leaves, maxY, quartets** fields. File first16.txt records the first real leaf of the first two charts. For each, first.py independently tests the clique and enumerates both possible endpoint weights, checking every retained slot against the eligible endpoint set. The ten-word positive controls also remain valid on all three charts. This proves the local theorem.

## 2. Independent application to the four-pair energy-68 case

Use the previous lower bound $E\ge8$, 8f1456975433c5e978f6df768f03bfa2b45e3a86, archive SHA-256 4fde69ee8361a8ff69e1f102657f243b25f5e2b53e6aab37b2decea244892e76. Use Sections 1–3 there and their references, with the changed hypotheses below. We try every $E=8,9,10,11$ separately; $q=2E$ is the ordered count.

* As before $h$ is the number of H-endpoints, $w=36-h$, $(i,j,k,t,f)$ the counts at degrees zero through four on the other rows. Write $a$ for half the sum of sign rows in $Z$, $e=\|a\|^2$, $b=3i+2j+k-f$. Then $e=96-3b-h-q$, and $P_*=42+3b+3h$ is the total mark degree. These constants are at $K=68$, not the previously studied 76. The H-pair mark cap of eight applies by Four108 Section 3.4 for $q\le24$, independently of energy. Arm girth is at least six as before; a square would cost at least 32 contacts.
* **New five-mark input:** Two degree-two neighbours at a five-mark root: the eleven-contact budget, archive binary-a21-two-k-children-five-marks-budget11-20261213.zip, SHA-256 800dec91d99abba41b1346f7942cef0908189187d22d20d69337524eafdf214e. This is the actual k52 **11** search on all 30,818 charts, not the old parameter 7. Together with low at 79704e48c0362e6cb909b9407c01e3787bf8878d, Section 2.2, it forces every K-row (degree-two row) with at least five marks to touch a leaf: low rules out six marks with both neighbours of degree at least two and five with one cubic and the other degree at least two, at $E\le15$. The degree-four stars are separate.
* A K-row with four marks cannot have two cubic neighbours, still by Four84 Section 2.2 at 3101c24304c60ec369cbfba553f5e816e3ec5ddc. For $z'$ temporarily omitted root contacts exterior to the eleven anchors, with $c'$ contacts internal to the anchors, $n=25-z', Q'=E-z'-c'$ give $n-Q'\ge5+c'$ and $2n-Q'\ge28+c'$ since $z'\le E\le11$. The same truncation and restoration of exterior rows apply. This inequality does not assert the same at $E=12$.
* For each cubic, let $l_v$ count lower neighbours and $s_v$ leaf neighbours. Use the local tests only at 79704e4, archive 52061eefdd5d97ad3fe88d70c1c4d371dfb8e6e41d2b8ca0aa30fe6c4c2096f5, Sections 2.1–2.3. Mode 0 and the no-marked-full test there give $l_v\ge1$; a marked cubic has $l_v\ge2$ by mode 1 and the basic agreement bounds. Without a leaf it has at most one mark by star84 and mode 3 ($q\le22$). For $E\le9$ only, it then needs $l_v=3$ if marked, by Four92 Section 2.1 (abd63f2778a88ced18a538cff535ec18a175ae85). With a leaf, $p_v\le l_v$ and by Section 1 above $p_v\le1+s_v$.

Consequently for the cubic mark sum $x$, $l=\sum l_v$, $J=\sum s_v$, apply
$$
 x\le C=\min\left\{t+J,\ l-t+J,\
 \begin{cases}
 \lfloor(l+4J)/3\rfloor&E=8,9,\\
 \lfloor(l+3J)/2\rfloor&E=10,11.
 \end{cases}\right\}.
$$
Indeed with zero leaves the new last bound requires $3p_v\le l_v$ or $2p_v\le l_v$, respectively. With one leaf $p_v\le2$, and two marks require $l_v\ge2$; with at least two leaves $p_v\le3$. This proves both versions.

Use all remaining tests of the $E\ge8$ proof unchanged: the class norm and joint norm inequalities, closed-star bounds, and the two-sided rank estimate on chains. In particular the counting variables are still $N=j+2k-4f,\ R=N-l$, $z$ K-leaf and $d$ leaf-leaf arms, $J=j-4f-z-2d$. With $r$ H-internal contacts and $v$ contacts off H, binary nullity on arms off H alone must reach $D_0=14-E-v+\min(2,\lceil r/3\rceil)$. The upper bound there needs only $p_v\le1+s_v$ and $p_v\le l_v$ at cubics for the incidence count, and both K-row conclusions just justified. Thus the change at $E=10,11$ does not change its proof. Each assignment here actually has $i=f=d=z=0$.

| $E$ | Assignments | Survivors without the two-sided rank subtraction | Maximum upper value minus $D_0$ |
|---:|---:|---:|---:|
|8|221|187|−2|
|9|60|44|−2|
|10|177|177|−1|
|11|31|31|−1|

This exhausts the stated range and proves $E\ge12$. No claim is made for $E=12$.

## Replay

Use Python 3.10+, GNU C++20, sha256sum and cmp. Run **sh replay.sh** in a fresh directory with assertions enabled to regenerate charts, check all mappings and literal controls, rerun the three searches and the full new integer screen. **sh replay.sh short** skips only the three native searches. Neither mode repeats the separate k52 eleven-contact search used by Section 2.
