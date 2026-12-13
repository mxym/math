# One 14-row arm graph: two forced marks leave an exact segment

Let $Z$ consist of 36 even binary words of length 21, minimum distance at least ten, whose ordinary sign rows sum to zero. Count pairs at distances twelve, fourteen and sixteen as contacts, marks and arms. Assume $Z$ consists of eleven disjoint pairs at distance eighteen with endpoints $H$, and fourteen further rows $W$, where each row of $W$ has an arm.

**Local theorem.** Suppose the arms on $W$ are exactly
~~~
(0,6) (6,7) (7,1) (0,8) (8,2) (0,9) (9,3)
(1,10) (10,4) (1,11) (11,5) (2,12) (12,3) (2,4) (3,5) (4,13) (13,5)
~~~
and $(10,9),(11,8)$ are marks. Then **at least 34 contacts** run between $H$ and $W$. Thus these hypotheses are impossible with at most 25 unordered contacts in $Z$.

The graph is referred to as graph 2 (zero-based). The list above, not any assumed graph numbering, defines it. No classification of other graphs is an input or a conclusion. There is no claim that the fourteen rows by themselves are impossible; two literal examples are given below. The theorem applies after deleting exactly four distance-twenty pairs from a 44-word code when the remaining rows satisfy these assumptions.

Run **sh replay.sh** with Python 3.10+ and assertions enabled, sha256sum and cmp. It verifies all certificates by integer arithmetic, constructs both endpoint lists and scans the entire 21-bit domain for each. No earlier archives or numerical solvers are required.

## 1. From two marks to a segment

Translate row zero to zero by complementing columns; the row is even, so parity is preserved. In each column the agreeing arms must be a matching. Indeed the five agreement positions for each of two adjacent arms cannot intersect since the two outer rows have distance at least ten. The script tries all $2^{13}$ normalized columns and finds 99 meeting this test. A column is identified by the integer whose bit $i$ gives the bit at row $i$.

For each normalized column $x$ use the vector $b(x)$ with first entry one, followed by the indicators of equal bits on the 91 pairs $(i,j)$ in increasing nested order $0\le j<i<14$, outer index $i$. The target $b$ is 21 followed by five for each arm, seven for the two specified marks, eleven otherwise. Include a unit column on each of the 72 latter pair entries, called a slack column. Thus a realization gives $Mz=b$, with $M$ the 99 cut columns and 72 slack columns, $z$ nonnegative integral. The slack at an unprescribed pair is its distance minus ten. No assumption that the slacks count only contacts is made.

The array **price** in proof.py has 92 signed integer entries. Direct products verify $y^\top M\ge0$ entrywise and $y^\top b=0$, so all columns with a strictly positive price have zero multiplicity. Exactly 23 cut columns followed by the two slack columns at $(12,7),(13,6)$ remain. Write this reduced matrix as $B$. The script checks rank 24 modulo 101, so the real rank is at least 24. Here are two distinct exact solutions in the indicated order (cut masks increasing):
~~~
1 1 1 1 0 1 1 0 3 1 1 1 0 1 0 1 1 1 1 1 1 1 1   4 4
1 1 1 1 1 0 0 1 3 1 1 0 1 1 1 0 1 1 1 1 1 1 1   4 4
~~~
These force real rank at most 24. The entire solution set of $Bz=b$ is therefore the line $(1-t)z_0+tz_1$. The fifth and sixth entries are $t,1-t$, so $t=0,1$ exhaust the **nonnegative integer** choices. In particular all four marks are forced and all other nonarms are at distance ten. This proof did not prescribe the third and fourth mark, omit a potential contact, or impose a contact budget.

## 2. Realizations and extensions

Taking columns in increasing mask order gives these W lists, each integer interpreted as 21 bits:
~~~
0 65472 586269 318503 134638 74715 1888223 1257519 1539571 1817596 1917491 1999932 2033600 2095104
0 65472 580141 324631 140766 68587 1888223 1257519 1539571 1817596 1917491 1999932 2033600 2095104
~~~
All distances are verified: 70 tens, four fourteens, 17 sixteens, with each pair at the required distance. The ordinary sign half-sum on $W$ is zero on the first twenty positions and $-1$ at the last. A zero-sum completion would have to cancel that vector. These are controls for the fourteen-row subproblem only. Distinct labelled lists need not be inequivalent under further isometries.

An H-endpoint has distance at most fourteen to every row in $W$ by the perimeter bound 42 using its mate. In either normalized list the counts of possible rows at distances 10, 12 or 14 throughout, before considering the mate or the other rows in $H$, are
~~~
marks  contacts  count
  0       3       362
  0       4       958
  1       1        36
  1       2       284
~~~
Indeed proof.py scans all $2^{21}$ words. Reordering the coordinates preserves these counts. Each H-endpoint therefore sends at most one mark to $W$, so there are at most 22 cross marks.

Let $p_v,q_v$ be mark and contact degrees in $Z$ and $\delta_v$ the arm degree. For $v\in W$ a direct dot product with the zero sum gives $2p_v+q_v=14-3\delta_v$, since no H-endpoint can send an arm into $W$. Summing on $W$ gives $6\cdot5+8\cdot8=94$. The four internal marks and no internal contacts account for 16; the cross marks account for at most $2\cdot22$. Hence at least **34** cross contacts are required.

## 3. The 17 particular inputs

PROFILES preserves 17 candidate descriptions for this graph as JSON arrays: mark degree sum on H-endpoints, mark degrees on $W$ in row order, prescribed marks on $W$, possible contact positions on $W$. The script checks that all include the two specified marks. They are therefore ruled out without using any of their other restrictions. They are not an assertion of exhaustive coverage of this graph, nor a proof of any earlier numerical screening that suggested them. The exact two-mark theorem above also applies if more possible contact positions are allowed.

Reproduction archive: `binary-a21-fourteen-row-two-mark-segment-20261213.zip`, SHA-256 `990ef97237956ae29747a5169d1a5fdd8219106d1567dacfd3f539d756832883`.
