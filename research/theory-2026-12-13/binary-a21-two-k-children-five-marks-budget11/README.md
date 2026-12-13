# Two degree-two neighbours at a five-mark root: the eleven-contact budget

**Local theorem.** Suppose a set of 44 even binary words of length 21 with minimum distance at least ten has exactly four pairs at distance twenty. Delete their eight endpoints, leaving 36 words $Z$. In $Z$ call distances twelve, fourteen and sixteen contacts, marks and arms. Suppose that $Z$ has at most **eleven unordered contacts**. No vertex with exactly two arms and exactly five marks has two arm neighbours both of arm degree two.

There is no column-energy hypothesis. This is one local obstruction, not an exclusion of eleven contacts in general. Its application to a particular energy is separate.

## 1. Original source, new parameter and full chart coverage

Use the local k52 setup in **Four distance-20 pairs at energy 84: the remaining words need at least 19 contacts**, 79704e48c0362e6cb909b9407c01e3787bf8878d, archive SHA-256 52061eefdd5d97ad3fe88d70c1c4d371dfb8e6e41d2b8ca0aa30fe6c4c2096f5, Section 2.1. We use the chart construction, not its numerical conclusion or energy. The earlier parameter was **7**. Here **./kk 11** is run from the same k52.cpp in 16 batches covering every one of the regenerated charts. In particular an old zero of the larger-clean-set test is not used to infer a zero here.

| File | SHA-256 |
|---|---|
| g52.py | 3f301fe34346e2e240cc3e6bc38269cb247ace1c3b6016fcb2b150784a65c6a4 |
| red52.cpp | 0742c5e1d3a50a2d270d791cce7953d85ee764ffb7c5850f1bda1cd016b668c1 |
| k52.cpp | 946f127717db711d18d7376aa1d8279cb4e653307704e9b7c234545e90fc7f90 |
| g52.txt | a65cc099643b6f3a4e881fed26b42cf2f2f43909c52fbe50f796abbdd67ce0bf |
| red52.txt | afa3d1717e3b8c37b0f213a61c448af82cbaf057de615419ba91bbeb8b86714c |

Write $D=(d-10)/2$ on distinct words. Three defects on a triangle sum to at most six, by the binary perimeter bound. A four-cycle of arms would have both diagonals at distance ten, hence the four sign rows sum to zero by squared norm. Every other word has total defect exactly one to the four, by the ordinary inner products $1-4D$. This forces at least 32 contacts in $Z$ and is impossible.

Translate the root to zero. Its two arm neighbours agree with it in disjoint five-blocks $X,Y$; take the lowest five and next five bits. Each of the five marks agrees with zero in seven positions meeting each block at most once, and any two of these seven-sets meet at most twice, by minimum distance. For an ordered partial list, slots in each of the three parts having identical incidence patterns may still be permuted. In g52.py take each count of new slots within each cell, using initial representatives there; for a canonical choice permute marks and sort full column patterns within each part. This gives successively 4, 30, 35, 135 and 214 lists, allowing repetitions up to further isometries.

Each child has one further arm neighbour, a grandchild. These have weight ten by the triangle bound and are distinct by the four-cycle argument. The one on the $X$ side has support the entire block $X$ plus five further positions; meeting the other child and all marks at distance at least ten forces at least two slots in $Y$ and at least three positions in each mark seven-set. Similarly for the other side. Try all such choices and impose the mutual minimum distance. The ten anchors, in file order, are root, children, grandchildren and five marks. There are 127,611 raw lists. In red52.cpp exchange the branches together with their respective grandchildren and permute the marks. Equal keys are sorted multisets of 21 actual column patterns of all nonzero rows after such a permutation. Restricting the orders tried by first minimizing the child-and-mark key cannot merge inequivalent lists. Keep a genuine representative, obtaining **30,818** charts.

## 2. Contact budget and clean-row search

For $c$ unordered contacts within the ten anchors, discard one **exterior** endpoint from each further contact. There are at least
$$
 26-(11-c)=15+c
$$
mutually contact-free exterior rows free of contacts to the anchors. In k52.cpp, $Q=11-c$ and low is $26-Q$. The internal-contact statistics $(c,\#\text{charts})$ are $(0,1221),(1,6629),(2,13207),(3,9761)$.

A clean row has weight ten: all marks and arms of the root are present, and arm incidence excludes distance eighteen. Its distances to the two children are ten or fourteen since their arms are also exhausted. Thus its support meets each of their agreement blocks in two or four places. Forbid distance eighteen also to a grandchild (it has an arm). To the marks and among clean rows require just distances ten, fourteen, sixteen or eighteen. In the clean-clique recursion, if $b$ more rows are needed, remove $b-1$ independent sets greedily from a copy of the candidate graph. Every valid choice must use at least one remaining vertex. Branch by its first such vertex, intersecting with the **original** candidate set minus earlier tried remainder vertices. The earlier removed independent sets are not lost. If there are more clean rows, choosing any $15+c$ of them suffices.

## 3. Testing the four distant pairs

Every endpoint of a distance-twenty pair is at distance ten or twelve to any other row outside that pair by the triangle bound. Such a pair has at least one weight-ten endpoint since the two weights sum to at most 22. Enumerate weight-ten masks $a$ and every single retained slot $j$ to give $b=\overline a\oplus 2^j$ on 21 bits. For an anchor at distance twelve to $a$, $j$ must be a disagreement, while at distance ten either choice works. The condition **a < b or popcount(b) != 10** keeps one ordering in the ten-ten case and every ten-twelve case. There is no requirement that different pairs retain different slots.

Filter by both endpoint distances to each selected clean word and require four distinct surviving pairs with all six interpair comparisons valid (each checks all four endpoint combinations). Such pairs are also disjoint. File k52.cpp has a completion routine for any successful choice of four: its remaining count is $36-10-(15+c)$, and it allows weights ten, twelve and fourteen, checking anchor and clean distances, the four pairs, and mutual minimum distance excluding twenty. This step would not require the discarded rows themselves to be clean. **It was never reached**: every individual batch has pairs4 zero before completion.

| Charts | Clean pool maximum | Calls | Clean sets reached | Max individual pair pool | Pair pools of size at least four | Compatible quartets |
|---:|---:|---:|---:|---:|---:|---:|
|30,818|868|776,396,438|440,060|12|50|0|

This proves the local theorem.

## 4. Exact receipts and a literal nonempty control

The original batchrun.sh writes logs/0.out through logs/15.out, interval endpoints **one-based inclusive**, with source and slice SHA-256, full stdout and EXIT0 only on successful return. The first fifteen intervals each have 2,000 charts; the last is 30,001–30,818. Progress on stderr is supplied as separate .err files and is not used to decide termination. The ledger verifies the entire regenerated input, individual slices, dimensions and coverage. LEDGER.txt contains every batch summary.

The first search leaf with at least four individual pairs in the first thousand charts is on chart **372**. It has zero internal contacts and 15 clean rows. The seven candidate pairs all contain the endpoint **1,672,617** and the largest mutually compatible family has size one. File control.txt lists the anchors, the clean rows, and all seven pairs. In literal.py enumerate the $\binom{21}{10}$ masks directly and flip all but one bit at every slot, forming a set of unordered pairs; check the full pool and compatibility from literal distances. This is an independent positive check on the single-pair step, not a code of 44 words. File diagnostic.py generates a separate diagnostic executable by replacing the first filtered-leaf action with a print and exit. This does not alter the source of the full run.

## 5. Replay

Use Python 3.10+, GNU C++20, sha256sum, cmp and standard shell tools. Keep assertions enabled. In a fresh extracted directory:

* **sh replay.sh** verifies the manifest, regenerates the entire input and representatives, checks the ledger and all receipts, and independently tests control.txt. It does not repeat the 16 heavy searches.
* **sh replay.sh batch 0 5 9 15** also reruns those four example batches (each argument is a zero-based batch number) and compares every stdout field to the original.
* **sh replay.sh diagnostic** additionally recovers the first filtered leaf directly and compares the control.
* **sh replay.sh all** does the above with all 16 batches and the diagnostic.

The original 16-batch search by itself took about 10.5 minutes on one cloud core, not an execution-time guarantee. Regeneration is performed once per invocation. The code never takes $K$ as an argument.
