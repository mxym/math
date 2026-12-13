# Five marks at a two-cubic root: the contact-plus-root budget 28

**Local obstruction.** Suppose 44 even binary words of length 21 have minimum distance at least ten, and exactly four unordered pairs are at distance twenty. Delete their eight endpoints to leave 36 words $Z$. In $Z$, call edges of distances twelve, fourteen and sixteen contacts, marks and arms, respectively. Let $E$ count unordered contacts. Suppose a row $o$ has exactly two arms, both to vertices of arm degree three, and exactly five marks. If $q_o$ is its number of incident contacts, then
$$
 E+q_o\ge29 .
$$
This theorem has no column-energy hypothesis. It does not exclude an arbitrary two-arm root, or a given contact count by itself. The displayed budget counts the contacts on $o$ once in $E$ and once more in $q_o$.

## 1. Geometric coverage

Use the TT5 geometry of Four84 Section 2.2 at 3101c24304c60ec369cbfba553f5e816e3ec5ddc, and the actual chart construction of 4278f08eb78f421a7d2e6c605e4fb4837583ea97 Section 5.2. The latter local search used 26 total contacts and no root contacts. We rerun the entire domain with a different threshold and use a new independent completion check, not the earlier numerical exclusion.

A triangle has perimeter at most 42. In particular arm siblings have distance ten, and arm neighbours have disjoint five-blocks of agreement with their common parent. No vertex on an arm or mark can be in a distance-twenty pair. No vertex on an arm can be in a distance-eighteen pair. There is no four-cycle of arms through a cubic vertex: the diagonals would have distance ten and the four sign rows would sum to zero by their squared norm. Each exterior row would have total defect one to those four rows (write the sign product as $1-4D$ with $D=(d-10)/2$), precluding another incident arm. No arm triangle is possible.

Translate $o$ to zero. The twelve anchors are $o$, both cubic children, their four distinct further neighbours (grandchildren) and all five marks of $o$. The children have agreement blocks $X,Y$ in the lowest two blocks of five bits. The grandchildren have weight ten, and cannot be marks of $o$. A mark has an agreement set of size seven, meeting each of $X,Y$ at most once; two such sets meet in at most two places. Generate these sets one at a time, taking counts in each part of the partition by the three regions and preceding memberships, and using initial slots within each part. Permutations within these parts preserve the existing choices. Canonicalizing the ordered column patterns after permuting marks uses actual coordinate isometries. A grandchild through $X$ has support $X$ and five further positions, at least two of those in $Y$, with the support meeting each mark agreement set in at least three places. Siblings use disjoint outside five-sets. Use the analogous conditions through $Y$, trying all legal choices and checking cross distances. This yields 5,688 lists. To reduce, allow exchanges of the two branches, exchanges of the two siblings on either side and permutations of marks. Equal keys identify actual column multisets under such row permutations; optimizing the order of the minimizations cannot equate inequivalent lists. Keep one actual representative per key: 1,043 charts. CHARTS checks both hashes on regeneration with gen5tt.py and reduce5tt.cpp.

## 2. Why the new search covers positive root contact counts

Assume $E+q_o\le28$. Let $c$ count unordered contacts among the anchors. Temporarily discard **all** $q_o$ contact neighbours of $o$. These are exterior to the anchors. All remaining exterior rows have weight ten since all arms and marks of $o$ are already present. The number $n$ of these rows and their contact budget $Q$ (including contacts to the twelve anchors, excluding internal anchor contacts) satisfy
$$
 n=24-q_o,\qquad Q\le E-c-q_o,\qquad
 n-Q\ge c-4,\quad 2n-Q\ge20+c.
$$
The last inequality, not an assumption that $n=24$, explains the common search parameters **5 28 0**. In tt28.cpp the nominal size is 24 and nominal budget $28-c$; their difference and twice-the-size minus budget are **lower bounds** for the true retained parameters, and their size cap is an upper bound.

Choose the lexicographically first maximum subset of retained words clean to the anchors and one another, ordering by increasing integer mask. Call its size $s$. Covering contacts by one exterior endpoint each gives $s\ge n-Q\ge c-4$. Every other retained word has a contact with an anchor or a chosen word. If $j$ of them have exactly one such contact and $r$ of their contacts are internal to these $j$, then
$$
 Q\ge2(n-s)-j+r.
$$
Covering those $r$ edges gives at least $g=\max(0,20+c-2s)$ mutually clean single-contact words. In that subset at most $s$ can hit the chosen words; two hitting the same word would replace it and enlarge the clean set. Each one hitting a chosen word is later in mask order than its target, else exchanging them improves the lexicographic choice.

## 3. Enumeration and four real pairs

The main program tt28.cpp works on every actual chart:

1. Generate weight-ten exterior words at distances at least ten and not twenty from all anchors, requiring ten, twelve or fourteen to each child (its arms are complete) and at most sixteen to grandchildren (they have arms). This makes the numbers of ones in $X,Y$ each two through four, with three giving a contact. Only candidates with at most one contact to the anchors are needed for the two pools.
2. In rec, enumerate clean sets up to size 24. The branching pool of clean choices is separate from the zero- and one-contact pools used to test possible single-contact rows. Intersect the latter with the clean neighbours of each new choice and move later contact neighbours from zero to one. Test the minimum number of words hitting anchors and a mutual clean clique of size $g$ in the one-contact pool. For a required clique of size at least $b$, removing $b-1$ independent sets leaves a set on which one may branch: at least one clique member lies there. Earlier branch choices may be discarded, but those independent sets remain available as neighbours. This is also the bound for the clean enumeration; reaching the required minimum does not stop the search for larger clean sets.
3. On a pass, require the four deleted pairs to fit the **same** anchors and selected clean words. The single-contact candidates need not be fixed here. Every pair has a weight-ten endpoint: distances to any exterior row are ten or twelve and sum to at most 22. Try all such endpoints and complement all but one coordinate. For a distance-twelve comparison this coordinate must be a disagreement and this suffices; a distance-ten comparison always works. Keep both possible weights of the mate, breaking the order tie only for two weight-ten endpoints. Intersect the pair pool with the compatible neighbours at each last-pair choice, requiring all cross distances ten or twelve. Every actual quartet is reached.

The nominal program also tries a preliminary compatible completion to $19-s$ further weight-ten words. This threshold would suffice if $q_o\le5$, **but is not the proof for arbitrary** $q_o$. Each quartet is printed **before that size test**, including the selected masks and all four actual pairs; no such completion test is used to prune a quartet or the search of other charts. We use every printed record in the next section.

## 4. Independent final pools and the boundary

All eleven half-open zero-based ranges were run separately, each output kept on successful process exit only. B0.txt covers charts 1 through 100, and similarly up to B1000.txt covering 1001 through 1043. There were 128,999,440 clean enumeration calls, 190,127,253 compatible calls, 80,634 entries to the four-pair test and **49 actual quartet records**. Three of those records have enough further words by raw size for the preliminary $19-s$ test. None passes that compatibility test.

File audit.py checks every range, the record counts and the displayed literal words. It independently lists all $\binom{21}{10}$ weight-ten masks, filtering for distance at least ten but not twenty to every anchor and chosen clean word, and ten or twelve to every quartet endpoint. It verifies the preliminary program's pool sizes. Within this pool require distances at least ten but not twenty among further selected words. The exact maximum $\omega$ is computed by branching both on including the next mask (only its compatible neighbours remain) and excluding it (unless the whole remainder is already too small to improve). AUDIT.txt retains one maximizing list per record. For instance at chart 292 the first record has $s=5$, pool size eleven and maximum four.

The sizes $s=5,6,7$ occur 7, 8, 34 times. Across the 49 records the maximum $s+\omega$ is ten. A full solution must have $24-q_o\le s+\omega$, so $q_o\ge14$. Since $q_o\le E$ and $E+q_o\le28$, only $q_o=E=14$ remains. But then every contact is incident with $o$ and all ten retained exterior rows are mutually clean and clean to the anchors, giving $s=10$. No record has this size. This proves the obstruction.

## Reproduction

Run **sh replay.sh** with GNU C++20, Python 3.10+, sha256sum, assertions enabled. It regenerates the chart lists, checks the literal audit and independently reruns and compares all eleven ranges. **sh replay.sh short** does the chart and literal checks only. **sh replay.sh range 200**, for example, also runs just charts 201 through 300. In the B files a Quartet line gives the one-based chart number, $s$, the $s$ clean masks, four ordered pairs and the raw exterior pool size. The size lines after the range totals give $s$, clean sets tested and entries to the four-pair test. No case-specific profile or energy assumption enters the computation.
