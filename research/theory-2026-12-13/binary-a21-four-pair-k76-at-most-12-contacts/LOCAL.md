# Two local tests for a degree-two root

## 1. Scope

Use 44 even binary words of length 21 and minimum distance at least ten, with exactly four pairs at distance twenty. Remove the eight endpoints to obtain $Z$ of size 36. Within $Z$, call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. Degrees here are arm degrees unless specified. A K-row has degree two, a cubic row degree three. Write $E$ for the number of **unordered contacts** in $Z$.

The finite assertions below assume **$E\le19$**, not any particular value of column energy. The excluded configurations are:

1. a K-row with exactly five marks and one K-row and one cubic as its neighbours (mode 5);
2. a K-row with exactly six marks and both neighbours of degrees at least two (mode 6).

In particular mode 5 **does not** cover two cubic neighbours, for which the separate TT bounds are used in ARITHMETIC.md. Neither mode claims anything with a leaf neighbour. The old low tests at 79704e48c0362e6cb909b9407c01e3787bf8878d sufficed up to $E=15$. We supply new terminal runs, including all 10,240 and 1,175 charts, with additional ordering and budget checks.

## 2. Anchor coverage

The two chart generators and input hashes are those at 3101c24304c60ec369cbfba553f5e816e3ec5ddc (Four84, Section 2.2). We include gen.py and reduce.cpp unchanged. No old terminal search is assumed for the two assertions. Here is the coverage argument.

In the binary triangle inequality in perimeter form, the sum of three distances is at most 42. Express distinct distances as $10+2D$; the three defects $D$ then sum to at most six. Translate the root to binary zero. Its arm neighbours have disjoint five-sets of agreement with zero; choose slots 0 through 4 and 5 through 9, called $X,Y$, respectively. A mark of the root has an agreement seven-set meeting each of $X,Y$ at most once and any other mark agreement seven-set at most twice, by the minimum distance. When adjoining a new agreement set, slots with the same previous incidences inside each of the three parts $X,Y,(X\cup Y)^c$ can be permuted freely. Try each count in each cell and take the initial positions there. Reduce unordered sets by permuting the rows and sorting columns in the three parts. This covers all choices of marks.

A further neighbour of the child on $X$ has distance ten to the root by the triangle rule. Its support contains $X$ in full, and five more positions. Indeed its distance to the weight-sixteen child is sixteen. Minimum distance to the other child requires at least two positions from $Y$, and to every mark requires at least three in that mark's agreement seven-set. Siblings use disjoint additional positions. The other side is symmetric. For mode 5 take the two grandchildren on $X$ through the cubic child and the one through the K-child on $Y$. For mode 6 take just one through each child. The grandchildren are distinct (an arm square would force at least 32 contacts by Four84 Section 1). Test minimum distance across sides.

This gives eleven ordered anchors: root, two children, three or two grandchildren, five or six marks. The second reducer takes keys from the column multisets after permuting the marks and, where appropriate, exchanging the two siblings (mode 5), or exchanging branches and their grandchildren (mode 6). Minimizing the child-and-mark key first does not identify unrelated inputs, since the **complete** key itself is realized by one of the allowed maps. Retain a literal original representative. The raw and final counts are 23,498 to 10,240, and 2,940 to 1,175.

## 3. An exact necessary subconfiguration

Let $c$ count contacts internal to the anchors. There are 25 exterior words and at most $Q=19-c$ further contacts including contacts to anchors. Every additional exterior row has weight ten or twelve relative to the zero root, since it has used all its marks and arms and an H-pair endpoint cannot have an arm. Require at least ten and at most eighteen to the other anchors. Forbid eighteen to any child or grandchild since each has an arm. In mode 5 also forbid sixteen to either child: their degrees are exhausted. The program does not use this extra restriction in mode 6.

A set of exterior words is clean if it has no contact to the anchors or internally. Select a largest clean set of size $s$ **inside the actual code**, taking the lexicographically first increasing list of pool indices among ties. We need
$$
 s\ge25-Q,\qquad g=\max(0,50-2s-Q)
$$
with $g$ further mutually clean words making exactly one contact apiece to the anchors and clean set together. The size bound follows by removing one exterior endpoint of each contact. For the second claim, every omitted exterior row touches the union. If $j$ of the omitted rows have just one such contact and there are $v$ contacts between those $j$, then $Q\ge j+2(25-s-j)+v$. Removing at most $v$ of the $j$ rows leaves the required set.

Of these single-contact words, at most $s$ touch a chosen clean member instead of an anchor. Two touching the same clean member could replace it and increase the size. Moreover each touching such a member has larger index than that member, since a smaller one could be exchanged for a lexicographic improvement.

### 3.1. Recursion and pruning

In local.cpp keep the zero-anchor-contact candidates at indices below $n$, then those with one anchor contact. Other candidates cannot be among the specified words. The matrix ad joins compatible noncontacting pairs, blue joins contacting pairs, requiring distance ten through eighteen throughout. The matrix adj on all these candidates is the first relation without restriction to a zero-contact first argument.

At a partial clean set of size $s_0$, the bitset q is the ordered branch pool for adding more clean members; z is the unrestricted compatible clean pool; one the current single-contact pool. Keep a single-contact word on adding a new clean member if compatible at a noncontact distance. Also admit from the unrestricted pool the rows touching the new member, restricted to larger indices by the exchange rule. Using unrestricted z for this transfer is important even when the next clean choice is taken from a restricted branch pool.

Write $a_0=|\mathrm q|$, $t_0=|\mathrm z|+|\mathrm{one}|$, and $k_0$ for the number of current single-contact rows whose contact is to an anchor (index at least $n$). Let $r$ count the clean additions still to come. Since $2r+g\ge G=50-2s_0-Q$, one needs
$$
 a_0+t_0\ge G,\qquad 3a_0+s_0+k_0\ge G,\qquad
 r\ge \left\lceil(G-s_0-k_0)/3\right\rceil .
$$
Indeed $r+g\le t_0$ because all selected future words are in the two unrestricted pools already. Also $g\le s_0+r+k_0$ by the exchange rule and monotonicity of the candidates touching anchors. These are the additional cuts at depth at least three. The C++ division for negative numerators can only affect a nonpositive lower bound, with no effect on the zero test or branching. Also use $r\ge25-Q-s_0$.

If zero further additions are allowed, test for $g$ compatible single-contact words using the full one pool, checking that at most $s_0$ need come from indices below $n$. Also try all larger clean sets. If at least $d>0$ more choices are needed, remove $d-1$ independent sets in the current compatibility graph to obtain a remainder. Every qualifying clique must meet the remainder. Branch on its first used member, leaving the removed independent sets in the possible neighbour pool. For the one-contact clique apply the same argument, returning on the first witness: the subsequent tests use only the anchors and the clean set. The branch order need not be increasing pool index; the exchange rule uses the pool indices of the actual words.

### 3.2. Four original pairs

At a successful local pattern ignore the single-contact set and require the original four deleted pairs to fit the eleven anchors and the selected clean set. Every endpoint must have distance ten or twelve to all these fixed rows, by the triangle rule. At least one endpoint has weight ten. From each such word, obtain a second by complementing all but one slot. At distance $d$ of the first endpoint to a fixed row the second distance is $20-d+2b$, with $b$ indicating disagreement in the preserved slot. Thus, after checking distances of the first endpoint, require the preserved slot to be a disagreement with every anchor at distance twelve. Keep **all** ten-plus-twelve pairs and one order of ten-plus-ten pairs. Filter both endpoints against the clean set. Require four pairs with all interpair distances ten or twelve, by recursion on the last chosen list position.

If reached, the final completion stage generates the full set of weight-ten and weight-twelve rows compatible with the anchors, not just the earlier zero- and one-contact pools. Check both endpoints of all four pairs and compatibility with the fixed clean rows; demand $25-s$ mutually compatible additional rows, ignoring contact counts. This relaxation would still contain the actual remaining rows. A hit aborts the batch with a literal solution on standard error rather than producing a negative receipt.

## 4. Controls

Files control5 and control6 contain literal decimal words. A line begins with mode, one-based chart index, clean count and single-contact count. Then come the eleven anchors, selected clean words and single-contact words. File controls.py checks all distances, the stated sizes and each anchor list against the actual chart. It independently tries every weight-ten word and all 21 positions of the preserved slot for the deleted pairs.

* Mode 5, chart 4,491, attains the actual budget-19 test with fifteen clean and one single-contact word. Exactly 4,821 candidate pairs fit the anchors, none the anchors and clean set.
* Mode 6, chart 2, is a **relaxed** budget-23 positive control with twelve clean and three single-contact words, not a survivor asserted for budget 19. Exactly 3,929 pairs fit its anchors and none survive the clean set.

Neither is an example of 36 rows or 44 words. Their role is to test real nonempty intermediate patterns and the direct pair filter.
