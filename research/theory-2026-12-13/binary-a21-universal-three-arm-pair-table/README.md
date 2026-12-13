# Every 18-pair meets a closed three-arm star: exact local table

**Theorem.** Take any even binary words of length 21 with minimum distance at least ten. Pick a vertex $v$ with three distinct neighbours at distance sixteen, called arms. Let $S$ consist of $v$ and those three neighbours. Pick any pair of words at distance eighteen, called an H-pair. Then among the eight distances from $S$ to this pair:

* At most one is fourteen (a mark).
* At least one is twelve (a contact) or fourteen.
* If there is no contact, there is exactly one mark, and the three agreement positions of the H-pair meet the three arm agreement blocks in exactly one position each.
* If the centre is marked, no neighbour has either a mark or a contact to this pair.

This applies to **every** H-pair, not just pairs with nine marks. It does not require exactly 44 words, deletion of any distance-twenty pairs, a condition on either energy, a contact budget, or even that the centre have no further arm.

## 1. Three positions

A triangle of binary words has perimeter at most 42. Thus the H-pair cannot share an endpoint with an arm. The three agreement blocks, the five-sets on which the respective neighbours agree with $v$, are pairwise disjoint: the distance between two neighbours is the size of the symmetric difference of their five-sets, at least ten.

Write $J$ for the three places on which the H-pair agrees. For a row in the star let $m$ be its mismatch count on $J$ with that common pattern. Its two distances to the H-pair sum to $18+2m$: each of the other eighteen places contributes one. By evenness and minimum distance the complete list, without order, is

| $m$ | distances | number $p$ of marks | number $q$ of contacts | $f=2p+q=m-1$ |
|---|---|---:|---:|---:|
|0|impossible| | | |
|1|10, 10|0|0|0|
|2|10, 12|0|1|1|
|3|10, 14 or 12, 12|1 or 0|0 or 2|2|

In particular **one mismatch is not a contact**; two force exactly one, and three do not force a mark.

If the centre has three mismatches, every neighbour must obtain at least one mismatch. Since the centre is everywhere opposite on $J$, each such mismatch must come from that neighbour's agreement block. The three blocks are disjoint. Hence each uses exactly one of the three places and every neighbour has just one mismatch. Conversely two neighbours cannot both have three mismatches, since any centre mismatch would belong to both their blocks. Thus at most one row has $m=3$.

If the star has no contacts to this pair, all four mismatch counts are odd. The centre and any neighbour then differ on an even number of the three places, so their agreement block uses an odd number. Thus each block uses exactly one place of $J$. If the centre has $m=1$, the neighbour whose block contains that mismatch has $m=3$; otherwise the centre itself has $m=3$. In either case absence of contacts gives exactly one mark.

## 2. All patterns and a weighted bound

For the full local table write $f_0$ at the centre, and sort the three neighbouring values. Exactly the following patterns occur:

| $f_0$ | possible sorted strings |
|---|---|
|0|001, 002, 011, 012, 111, 112|
|1|000, 001, 002, 011|
|2|000|

In each occurrence of 2 either of the distance choices in the first table is possible. The upper coverage follows by the three-position test: choose the nonempty subset $Y$ on which the centre mismatches, independently place each of the three positions in one of the three blocks or in none, and on neighbour $i$ the mismatch set is $(J\setminus Y)\triangle (J\cap B_i)$ for agreement block $B_i$. Omit empty neighbour sets. Of $7\cdot4^3=448$ choices, 282 remain. File check.py checks these. Conversely examples gives sixteen literal H-pairs, one for every alternative, in decimal with the low 21 bits used. In each case take the centre zero and its three neighbours zero on their respective successive blocks of five low bits, one elsewhere. File check.py verifies all the distances to this fixed star and all sixteen alternatives. These are six-word realizations only.

For completeness, the weighted inequality in the table has a direct proof. If $m_0$ is the centre mismatch count, let $\alpha,\beta$ be the numbers of mismatch and match places of the centre in $J$ covered by the union of the blocks. Then
$$
 2f_0+f_1+f_2+f_3=4-m_0+\alpha-\beta\le4.
$$
This follows by starting with all three neighbours opposite the centre and correcting exactly the places in the disjoint blocks.

In an application taking any $s$ H-pairs, let $p_H(w),q_H(w)$ denote numbers of marks and contacts from $w$ to their endpoints. The pairs are disjoint by the perimeter bound. Put $f_H=2p_H+q_H$. Then
$$
 \sum_{w\in S}p_H(w)\le s\le\sum_{w\in S}(p_H(w)+q_H(w)),\qquad
 f_H(v)+\sum_{w\in S}f_H(w)\le4s .
$$
In particular for the set $T$ of all vertices with exactly three arms, put $b_w=1_{w\in T}+\#\{\text{arm neighbours of }w\text{ in }T\}$. Summation gives
$$
 \sum_w b_wp_H(w)\le s|T|\le\sum_w b_w(p_H(w)+q_H(w)).
$$

Run **sh replay.sh** with Python 3.10+ (assertions on), sha256sum and cmp. No external input is needed.
