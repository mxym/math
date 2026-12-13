# A four-mark root cannot have two saturated branches

Start with 44 even binary words of length 21 and minimum distance at least ten, with **exactly four** pairs at distance twenty. Remove the eight endpoints to obtain $Z$. Within $Z$ call distance sixteen an arm, distance fourteen a mark. A K-row has arm degree two, a cubic row arm degree three. Write $p_C$ for a row's mark count and $l_C$ for the number of its arm neighbours of smaller arm degree.

**Local theorem.** Let a K-row $o$ have exactly four marks and two cubic arm neighbours $A,B$. Suppose each of the four other neighbours of $A,B$ is cubic or a K-row. **Then it is impossible that both $p_A=l_A$ and $p_B=l_B$.** There is no energy or contact count assumption here. Neighbours of arm degree one are not covered.

Use the local lemma and the geometry of Sections 2–3 of **The two marked branches test and the energy-76 bound of 25 contacts** (commit 8e0ee9b; archive binary-a21-four-pair-k76-at-most-25-contacts-20261213.zip SHA-256 83278e566258a9576b0ba36eb1b3aa99752345644b4dfb9cd918628f8ab71fa0; README SHA-256 1e01394fdab4a4151c3094933739ed36119878185315ef124822d38041c558c6). Only its local, energy-independent part is used. The generators and their input hashes here are identical to that version.

## 1. The missing branch choices

For $C=A$ or $B$ let $u,v$ be the two arm neighbours other than $o$. Type I means both are cubic, type II exactly one cubic and the other a K-row, type III both K-rows. Under saturation the three types give respectively one, two and three marks of $C$. The cited lemma covers I/I and I/II. For completeness here are the details needed to extend to III.

Translate $C$ locally to zero. Its three arm neighbours agree with it on disjoint five-sets. Each mark agrees with it on a seven-set meeting each five-set at most once. Any two marks' seven-sets meet at most twice. Each seven-set uses at least four of the remaining six positions. With at least two marks each uses exactly four (else an intersection has size at least three). They meet in exactly two, and each uses one in every five-set. Hence in type III the three marks have all mutual distances ten and distance ten to each of $o,u,v$. This reasoning requires no descendant pair through a cubic vertex.

Each of $u,v$ has one other arm neighbour, the descendant through that K-row. As in the cited geometry it has distance ten to $C$, and distances ten or twelve to $o$ and the other K-row: relative to $C$ its support is its branch's five-set and five more positions meeting both other five-sets at least twice each. The two descendants differ because an arm square containing a cubic vertex is impossible. None of these five additional words is an original anchor: the same arm square and pentagon arguments and the opposite-side distance calculation as for type II apply. In detail, an opposite grandchild cannot equal a descendant by the pentagon exclusion and cannot equal a mark because its distance to $C$ is ten or twelve (view $C$ through $o$ from the opposite child). The anchors $o,A,B$ and the four marks of $o$ are excluded by distances to $o$; the two grandchildren through $C$ have distance sixteen to $C$, unlike any added word. The two lists of additional words on opposite sides may overlap.

## 2. Finite check

Use the eleven anchors $o,A,B$, four grandchildren and four marks of $o$. Regeneration gives the same 421,150 lists and 18,986 charts. The outside pool, type I and II builders, cross comparisons (equality allowed) and four-pair test in extra.cpp are as in the cited search. For III take every such triple of marks, and every pair of descendants as above, requiring minimum distance also among and across the added rows. Excluding a distance twenty in $Z$ is valid. Both assignments of distinct side types and both choices of cubic neighbour for II are taken. Type I is built only when the opposite type III list is nonempty. The program does not infer distances to the deleted pairs from a contact budget. It enumerates them as a weight-ten endpoint and its complement except for one retained bit; if both endpoints have weight ten they are ordered, and otherwise the weight-twelve mate is accepted regardless of ordering. The four retained bits need not differ.

| Mode | Types | Oriented charts with both lists | Products | Compatible |
|---:|:---|---:|---:|---:|
|0| II/II |2,414|18,449,487|548|
|1| II/III |15|1,889|0|
|2| III/III |0|0|0|
|3| I/III |31|91,888|5|

The 553 compatible branch-list pairs occur in 134 charts. Of these pairs, 108 admit at least four individual candidate deleted pairs, but **none** admits four simultaneously. This completes the local theorem.

Run **sh replay.sh** with GNU C++20, Python 3.10+, sha256sum and cmp. Both charts and the new four cases are regenerated and their actual terminal report compared. This short extension does not rerun I/I or I/II.
