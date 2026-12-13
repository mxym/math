# Completing the mates of a large H-anchor: at most 28 contacts at energy 68

**Local theorem.** Take 36 even binary words $Z$ of length 21, at mutual distances at least ten, with no distance twenty and with a distance-eighteen mate for every word (all H). Let $E$ count the unordered pairs at distance twelve, called contacts, and call pairs at distance fourteen marks. Suppose $E\le29$ and the contact graph has independence number at most sixteen. No H-pair has nine or more marks between its two endpoints.

**Application.** Consider a length-21 even binary code of 44 words with minimum distance at least ten and exactly four pairs at distance twenty. Append a positive constant column to its sign matrix to form $U$, write $U^\top U=44I+2P$, and suppose $K=\sum_{j<l}P_{jl}^2=68$. Delete the eight endpoints $Y$ of the four pairs and call the remaining 36 words $Z$. Then $E\le28$ in $Z$. This is not an exclusion of the energy, the four-pair case or the 44-word code.

## 1. Application and scope of the inputs

The previous results give the following chain, under the assumptions of the application:

* 62a282b667dc22527490b071b19e378a16a69440 gives $E\le29$.
* At $E=29$, 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc gives all H, total mark degree 150 and repeated-difference dimension $d\in\{1,2,3\}$ for the binary contact matrix $M=I+\operatorname{Adj}(G)$. Here $d$ is the dimension spanned by word differences from identical rows of $M$.
* 3c7965d6d637b2711775325263e7d0da44451862, **Eleven independent repeated contact pairs**, rules out $d=1$ at this contact count. Therefore $d\ge2$ and $\alpha(G)\le16$ by the independent-set sign argument of 62a282b…, Section 3, recalled below. In particular we do **not** require all contact degrees even.

There are eighteen H-pairs in $Z$. If all have at most eight marks between their endpoints then the mark degree sum is at most $18\cdot8=144$. Thus at least one pair qualifies for the local theorem, a contradiction. No compatibility search on $Y$ is needed once the 36 rows themselves have been excluded. The original common $Y$ matters to the cited earlier results, especially the dimension-one exclusion; no alternative choices of four removed pairs are combined in this argument.

For clarity on the independence argument, take the binary labels $(1,|x|/2,x)$ with middle coordinate read modulo two and $x$ of even weight. The quadratic form $Q(b,c,x)=bc+|x|/2$ has nonsingular polar form; adding $bb'$ to that polar form gives the Gram entries of $M$. Label differences from identical rows span a totally singular subspace of dimension $d$ with first coordinate zero, polar-orthogonal to every label. Indeed their projection to word differences is injective, since $(0,1,0)$ is not perpendicular to a label. Sixteen independent contact vertices give a nonsingular polar matrix $I+J$ with sign sum $\sum_j\binom{16}j(-1)^{\binom j2}=2^8$. The ambient sign sum $2\operatorname{Re}(1+\mathrm i)^{21}=-2^{11}$ therefore leaves a six-dimensional polar complement of negative sign. It cannot contain a totally singular three-space, since such a space would be its own perpendicular there and summing over cosets would leave a positive sign sum. A seventeenth independent vertex would supply an extra singular vector there, perpendicular to the difference subspace and independent of it: take the sum of all seventeen labels, with first coordinate one. This proves the assertion for $d\ge2$.

The proof of the local theorem below uses none of the complete-code hypotheses, no marked-plane classification, and no contact-degree parity restriction.

## 2. The anchors

Since a triangle has perimeter at most 42, the H-pairs are disjoint, and no word in the all-H case can have another neighbour at distance sixteen or eighteen. All cross distances between distinct H-pairs are ten, twelve or fourteen. Fix a central H-pair with $p\ge9$ marks. Each mark has distance fourteen to just one endpoint, ten to the other. Its signs on the three common positions are opposite those of the pair. With $g$ the signed half-sum of the central pair and $r$ the sum of its mark rows plus $pg$, one has
$$
 0\le\|r\|^2=20p-2p^2-8\sum D_{ij},\qquad D_{ij}=(d(i,j)-10)/2,
$$
where the sum runs over unordered pairs of marks. Indeed the sum has squared norm at most $p(p+20)$ before subtracting $3p^2$ on the common positions. Thus $p\le10$. At $p=10$ equality holds, and at $p=9$ the other eighteen column sums are odd so their squared norm is at least eighteen. In either case all marks have mutual distance ten. The **anchor** consists of the two endpoints and the $p$ marks, with no contacts.

Use the eighteen-position head normalization of the earlier design generators (Four92 Section 3 at abd63f2778a88ced18a538cff535ec18a175ae85). We include their sources and recall the coverage to specify which rows are present. The remaining three positions form the tail. On the head the marked rows have squared norm eighteen and pairwise product $-2$. With nine marks, append an auxiliary head equal to the negative of their sum; it is a sign row by the equality above, with product $-2$ to each original. With ten marks the actual heads already sum to zero. Take identical tails for all ten. Translate one of the ten (the auxiliary when present) to zero. This is an even translation since it is at distance ten from an actual mark. The central pair has complementary heads, with tails 111. The other rows have tails 000.

Each head column gives a block of four zeros among nine nonzero marks. Each mark occurs in eight blocks, each pair in three. For a block, intersection sizes $j$ with the seventeen others have sum 28 and sum of $\binom j2$ equal to 12. Thus $\sum (j-1)(j-2)/2=1$. There are no repeated blocks and each has exactly one partner of intersection zero or three. In design.cpp normalize such a partner pair to masks 15 and either 240 or 23. Branch on a still deficient pair of marks and take its first used available block, requiring three coverings for every pair. No block can acquire a second partner. Reduce by actual permutations preserving the initial unordered pair.

In pointed.cpp a central head has distance seven or eleven to every nonzero mark head, giving products $\pm4$. The central head product with the zero word in sign notation is the negative sum of nine such values, of magnitude at most eighteen and hence $\pm4$ or $\pm12$. Swap central endpoints to take weight seven or three. Enumerate all such heads, permuting nonzero marks within the two distance classes and sorting columns. For $p=10$ retain weight seven (distance ten or fourteen to the actual zero mark), and in unpointed.cpp allow every mark to be the translated zero, swapping the central endpoints as needed. These are genuine row and column isometries.

The resulting 303 nine-mark and 33 ten-mark charts give one eighteen-bit central head and the nine nonzero mark heads per line. In mates29.cpp add the tails above, with the head in the low eighteen bits. For nine marks the auxiliary zero is **not present**. For ten marks an actual zero word **is included**.

## 3. Complete the mates and count exterior contacts

Every one of the $p$ marks must have its own H-mate off the anchor: the marks have mutual distance ten and both central endpoints are taken. All these mates are distinct. Adjoin them to give a **base** of $2p+2$ rows. Write $c$ for unordered contacts inside the base. The remaining $r=34-2p$ rows are $k=17-p$ H-pairs.

Consider contacts from these $r$ rows to the **anchor**, and among these $r$ rows. Each is outside the base, so there are at most $E-c$ of them. Omit one exterior endpoint per such contact. The remaining exterior rows together with the original anchor form an independent set of size at least
$$
 p+2+r-(E-c).
$$
No contact into the anchor is missed. Contacts from the $r$ rows to the adjoined mates are not needed for this lower bound since those mates are not included in this independent set. Thus at $E\le29$, independence at most sixteen gives $c\le18$ for $p=9$ and $c\le19$ for $p=10$. The actual tests use the **relaxed common cutoff $c\le19$**.

There is a second way to apply these numeric tests with four deleted pairs. If the original boundaries of Four92 Section 3 are used, seven mutually clean exterior rows at nine marks or four at ten marks, all clean to the anchor, cannot occur in the full code with the same four pairs. Consequently $r-(E-c)$ is at most six or three respectively, so $c\le19$ or $c\le18$. This optional version rules out the large all-H anchor for $E\le29$ with four deleted pairs even without an independence hypothesis. These earlier long searches are not needed in the proof of the stated local theorem.

## 4. Finite search in mates29.cpp

For each mark try all weight-eighteen masks for its mate difference, enforcing distances ten, twelve or fourteen to the other marks and ten or twelve to the central pair (their marks have been exhausted). In go choose the smallest remaining mate list, try every member, and filter every other list by the three allowed cross distances. Lists may be reordered, but each list refers to one distinct original mark. Candidate costs initially count contacts to the anchor, and gain one on contact with each mate already chosen. Summing their costs on selection counts all $c$ contacts exactly once.

For any base passing the cutoff, the pool of outside rows is obtained from **all** even 21-bit masks, requiring distances ten or twelve to the central endpoints and ten, twelve or fourteen to every other base row. Take every unordered distance-eighteen pair in that pool. Each pair's price counts its two endpoints' contacts to the base. Test the sum of the $k$ lowest prices against $29-c$. These must be $k$ different candidate pairs, but the lower bound may ignore shared endpoints and all mutual restrictions. For an actual extension, distinct selected endpoints would give disjoint edges into the base. Thus summing the cheapest $k$ prices is a relaxation; it does not charge shared points twice to an actual extension.

When that test passes, extend must still find $k$ compatible pairs. At every node:

* A pair's current price includes contacts to the base and the already selected pairs. The remaining budget deducts the fully accounted contacts inside this enlarged set.
* Sort the remaining pairs by price and the two masks. Reject if too few or if the sum of the needed cheapest prices exceeds budget. Branch on the first used pair in the current order, retaining only later pairs. It is safe to break if the chosen price times the number still needed exceeds budget.
* Require all four cross distances to a retained pair to be ten, twelve or fourteen, rejecting shared endpoints in particular. Add these new contacts to its price and discard any pair that cannot fit along with the chosen price. Recurse after deducting the chosen price. Each contact between chosen pairs is paid once, when its later pair is selected. Re-sorting does not discard any compatible extension.

| Marks | Charts | Completed bases | $c\le18$ | $c\le19$ | Maximum pair pool at $c\le19$ | Lowest-price test passed | Full extensions |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 303 | 50,421,171 | 42,381 | 90,759 | 4,636 | 933 | 0 |
| 10 | 33 | 785,457 | 27 | 567 | 1,919 | 27 | 0 |

There are no symmetry claims about these counts. The calls by number of already adjoined exterior pairs are respectively $(933,14091,10231,483,0,\ldots)$ and $(27,405,0,\ldots)$. A depth count is not an assertion that deeper compatible subsets cannot occur without the remaining-budget and size tests. It is the zero full-extension count which proves the theorem.

## 5. Controls and reproduction

The first pool and first ten passing bases for each anchor size are retained in H9.txt and H10.txt. Each base gives all its masks: first the $p$ marks, then the central pair, then the mates in discovery order. The program literal.cpp independently reconstructs each such pool by scanning **all** 21-bit masks (the distances force even parity) and all pairs of the resulting words. It checks every base word has a unique mate, recomputes prices and uses fixed-order reverse branching rather than the cost-sorted extension order. For example a nine-mark case on chart 121 has eight internal contacts and 2,078 possible exterior pairs, with an initial lower bound of 24 including the eight. It fails on the compatible search. The 22 checks in CONTROL.txt are controls only; the primary program covers every base.

Run **sh replay.sh** with GNU C++20 (no Python required), sha256sum and cmp, assertions enabled. It regenerates all charts and the full two computations, with terminal files compared exactly. **sh replay.sh literal** repeats the independent controls only. Hashes of the chart intermediates are in INTERMEDIATES. Each chart line records the cumulative number of complete bases, then counts at cutoff 19, enough exterior words, enough pairs, price pass, cutoff 18, enough pairs there, full extensions at cutoff 19, price pass at cutoff 18, then the cumulative maximum pair pool. The hist line counts full bases at each internal contact count, before any cutoff. The earlier long Four92 clean searches and the earlier conditional theorems are not rerun.
