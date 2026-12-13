# A 14-row arm graph forces at least 32 contacts with eleven H-pairs

Let $Z$ consist of 36 even binary words of length 21 and minimum distance at least ten, partitioned into eleven pairs at distance eighteen with endpoints $H$, and fourteen further rows $W$. Call distances twelve, fourteen, sixteen contacts, marks and arms.

**Local theorem.** Suppose the arms on $W$ are exactly
~~~
(0,1) (0,2) (0,8) (8,9) (9,3) (1,10) (10,4) (1,5) (2,11)
(11,6) (2,7) (3,4) (3,6) (4,7) (5,12) (12,13) (13,7) (5,6)
~~~
Then there are **at least 32 unordered contacts** in $Z$. In particular this graph is excluded at 25 contacts.

This is graph 10 (zero-based) of af00762cddee21a3a46ffb9e8ba3449a57455060 Section 4. Only the literal list above matters. The new proof uses no column energy, no zero-sum condition, no assumption that a heavy vertex is free of contacts, and not even the four deleted pairs. It is not an exclusion of other graphs or of the entire nonzero-sum case.

Run **sh replay.sh** with Python 3.10+ (assertions enabled), sha256sum and cmp. File COUNTS records every forced-zero step, all six normalized W representatives, their full pair-extension counts by cost, all low-cost pairs, all compatibility edges and an example of a largest clique in each low-cost graph. All arithmetic is exact.

## 1. The 43 cut columns and 43 slacks

The perimeter of three binary words is at most 42. Thus a row on an arm can have no distance eighteen or twenty to another row; every vertex of $W$ is on an arm. Also, at any vertex its arm-neighbours have disjoint five-sets of agreement with it: their symmetric difference has size at least ten. Thus siblings have distance ten and the agreeing arms in any single column form a matching.

Translate W row 0 to zero by flipping columns, preserving even parity and all distances. In each column encode the bits of the fourteen rows by an integer, bit $i$ for row $i$. File check.py tests all $2^{13}$ columns with row 0 zero. Exactly 43 have their agreeing arms a matching. Take one variable for the nonnegative multiplicity of each in increasing mask order. Use the 92 equations:

* The multiplicities sum to 21.
* For the 18 arms in the displayed order the agreement count is five.
* For all other pairs $(i,j)$ in increasing outer index $i$ then increasing $j<i$, the agreement count plus slack equals eleven. At siblings the slack is fixed zero. There are 43 remaining pairs. Append their slacks as variables in pair order; each is a distance minus ten, in $\{0,2,4\}$.

In particular **no three-edge path equality is imposed**. The only 86 unknowns are these 43 multiplicities and 43 slacks.

## 2. Six exact integer cases

Reduce the augmented system to reduced row echelon form over the rationals, pivoting in increasing variable index. It is consistent of rank 62. The following step operates on all 86 variables, including the pivot variables: whenever the right side of a row is zero, ignore variables already proved zero; if all surviving nonzero coefficients have one sign, every variable there must be zero by nonnegativity. Iterate to stability. The printed row and variable indices use zero-based numbering.

This forces 55 zeros, including **39 of the 43 slacks**. All nonpivot variables not yet fixed are precisely
$$
 (s_{12,8},s_{12,9},s_{13,8},s_{13,9})
$$
at variable indices 74, 75, 82 and 83. Assign them all $3^4$ possible values and recover the pivots from their equations. Check nonnegativity, integrality, all forced zeros and the original equations. The allowed tuples are exactly
~~~
0 2 2 0
0 2 2 2
2 0 0 2
2 0 2 2
2 2 0 2
2 2 2 0
~~~
So **on this graph**, there are no internal marks and exactly two or three contacts in $W$. The program builds each W by repeating the columns according to the recovered multiplicities, then directly verifies parity, each arm, each free-pair distance and the distance histogram. The first tuple gives the old positive control, whose literal mask multiset is also checked. These six lists are genuine fourteen-row realizations; we do not require them to be inequivalent under further symmetries. Assigning columns in increasing order loses nothing because any column permutation can be applied to the whole code.

## 3. The eleven remaining pairs

For each of the six W lists, enumerate every 21-bit word with distances to all of $W$ in $\{10,12,14\}$. This restriction is necessary for an H-endpoint by the perimeter bound using its mate. For each unordered pair of distinct surviving words at mutual distance eighteen, let the **cost** be its two endpoints' total number of contacts with $W$. Call a pair cheap if the cost is at most two.

Build the graph on cheap pairs. Two vertices are joined only if their endpoint sets are disjoint and all **four** cross distances are in $\{10,12,14\}$. These tests are necessary for simultaneous use: besides minimum distance and parity, each endpoint has its own distance-eighteen mate to give the upper bound. Same-endpoint reuse is explicitly forbidden. Actual cheap pairs must form a clique.

| contacts within W | W lists | endpoints per list | pairs per list | minimum cost | cheap pairs | compatibility edges | maximum clique |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 3,268 | 21,508 | 2 | 12 | 8 | 2 |
| 3 | 4 | 2,948 | 20,047 | 1 | 10 | 4 | 2 |

For clarity, edge counts alone bound the number used by **four** and **three** respectively, since five vertices need ten edges and four need six. Counting internal W contacts and W-to-H contacts only already gives
$$
 2+4\cdot2+7\cdot3=31,\qquad
 3+3\cdot1+8\cdot3=30 .
$$
These are coarse bounds. The actual clique numbers follow by checking all subsets of the cheap lists ($2^{12}$ or $2^{10}$, skipping subsets no larger than a known clique). Each graph has an edge and no triangle. Using at most two cheap pairs gives the stronger lower bounds
$$
 2+2\cdot2+9\cdot3=33,\qquad
 3+2\cdot1+9\cdot3=32 .
$$
The eleven pairs are disjoint, so no W-to-H contact is counted twice. Contacts inside $H$ have not been charged. This proves the theorem.

Reproduction archive: `binary-a21-graph10-eleven-h-pairs-20261213.zip`, SHA-256 `010bae12478126099ad0ba5cbb4cd5c08ee7e866fd443291c32389b1edf83e69`.
