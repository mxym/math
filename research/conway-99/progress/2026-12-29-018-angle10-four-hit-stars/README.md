# Exact four-hit neighborhoods bound crossing-eleven splits by twelve

Zhang, Yongxian. In an SRG(99,14,1,2), each ordinary 016 axis has at most **12** crossing-eleven decompositions into two true 018 axes. This holds at every rank and for every palette. Thus if D counts ordinary unoriented 016s and a10 counts unordered pairs of distinct unoriented true 018s of absolute ordinary product 10,
```
a10 ≤ 12D + min(3D, D + 3 A26,16) ≤ 15D ;
without a signed-unit 026, a10 ≤ 13D.
```
A26,16 counts unordered pairs of distinct actual unoriented unit 026s of absolute product 16. The crossing-twelve term is unchanged. Neither the entire rank-38 first branch nor an individual angle-ten pair is ruled out.

**Native and exterior census.** Use the oriented native 016, notation, every-rank prerequisites and crossing-eleven private-block matrix proof of the [previous fifteen bound](../2026-12-29-018-angle10-repeated-inventory/README.md), in particular the references there to the unrooted classification, disjoint same-half supports, two-per-half theorem and crossing-twelve invoice. The ordinary 016 has 8+8 core stations, 8 independent four-hit exterior stations H2, 64 two-hit stations H1, and 11 blind stations. Here a footprint is the actual subset of native neighbors, not a finite-field color. The eight native positive/negative deficient pairs on each side must match at the eight four-hit vertices, and the two-hit multiplicities are then fixed. The 40320 possible matches, restricted by nonnegative multiplicities and known single-site codegrees, give 1820 labeled possibilities, 243 modulo the eight shore-preserving native symmetries. Each repeated two-hit footprint has distinct physical copies in the census.

The previous checker considered repetitions on just one half of each of five potentially saturated decks. Here block243.cpp repeats its native and private matrix tests on *all* eight crossing-eleven halves of *all* 243 decks. A surviving prospective repetition has four disjoint private five-sets C1,D1,C2,D2; each traverses the same native half and its complement A,B and A',B'. For each of the four private incidence matrices the degrees and named codegrees are enforced, including a common 0/1 internal-edge count of the true 020 difference; imposing matrices separately can only enlarge the list. After checking actual disjoint copies, within each five-set sort the footprints and optionally swap the two pairs simultaneously. This yields 200456 records. The first two lines of deck.py output are unrelated to this proof and are ignored.

**One four-hit station.** Write G for the induced graph on the native 16 vertices, and m for the four-bit footprint of an external four-hit vertex t. For every native vertex v, the exact number of common neighbors of v,t *outside* the core is
```
q(v) = 2 - [v in m] - |N_G(v) intersect m|.
```
Summing over v gives 32−5|m|=12, since the native graph is four-regular. Exactly 10 neighbors of t lie outside, and none lies in H2 (its independence is unconditional). Each two-hit neighbor contributes two to that sum and each blind contributes zero. Hence t has exactly six H1 and four blind neighbors.

stars.cpp enumerates all possible sets of six distinct H1 neighbors with the given q(v) at all 16 sites. A two-hit neighbor cannot already share two sites with t, nor can a shared native site v already have a neighboring station of either footprint in that footprint union: otherwise in the induced matching N(v), t or this neighbor would have two mates. Together selected two-hit sites cannot have identical footprints (two native neighbors and t would give three common neighbors). The recursion chooses q(v) distinct eligible neighbors at each positive native site v and checks all eight negative quotas. The positive quotas are always 0, 1, or 2. No constraint from other four-hit stations is needed.

For a prospective repetition give its twenty different private stations fixed identities. Permuting equal two-hit footprints leaves every test unchanged, so assigning the first unused copy loses nothing. Allocate every occurring zero footprint to a fresh one of the 11 physical blind sites. The code enumerates all subsets of these marked blind sites supplemented by enough *unmarked* blinds to supply precisely four, without assigning further edges. Let c1,d1,c2,d2 be the numbers of neighbors of t in those four private blocks on a candidate star; add the known native numbers. For each k, the signed fields are precisely
```
x_k=(A+Ck)−(B+Dk),      y_k=(A'+Dk)−(B'+Ck).
```
At t each must have positive-minus-negative neighbor count −4 times its signed value. If that value is positive (respectively negative), same-sign degree is zero and opposite degree four by independence of both 018 shores. At a zero the equal neighbor counts are at most three, by the true-018 height bound. This checks four actual equations, including when t itself belongs to one of the private blocks. H2 stars may be chosen independently; their mutual consistency is *not* needed, so this is only a necessary list.

Exactly 59346 repeated supports remain. The numbers of the 243 decks having respectively 0,1,2,3,4 possible repeatable halves are **191,43,6,1,2**; no deck has five. The first occurrence per half costs at most eight; the existing unconditional two-per-half bound charges at most one further occurrence per repeatable half. Hence the total is at most 8+4=12, without asserting that twelve splits or any listed deck is realized.

**Reproduce** with Python standard library and GNU-compatible C++17:
```sh
python3 -B deck.py
g++ -O3 -std=gnu++17 block243.cpp -o blocks
g++ -O3 -std=gnu++17 stars.cpp -o stars
./blocks < deckinput_full.txt > blocks.txt 2>counts.txt
./stars < blocks.txt > possible.txt
python3 -B verify.py
```
