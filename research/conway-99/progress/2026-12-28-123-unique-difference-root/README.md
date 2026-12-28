# A genuine 123 has at most one two-016 difference root

Zhang, Yongxian

Assume no genuine 026; in particular this applies throughout the whole rank-38 fourth branch, whether 228 is present or not. For a genuine charge-one signed-unit field Y of squared norm 23 call a positive station p a **root** if d_p-Y splits into two signed ordinary 016s (d_p=(3I-A)e_p). Then **Y has at most one root**. This means actual two-source decompositions, not every 123 of the same residue or every marked positive station. No global nonexistence or rank-38 branch closure follows.

## From a second root to four physical decks

We use the [genuine 123 root-clique argument and the Fano tariff](https://github.com/mxym/math/commit/7c0df399), the [rank-free 016 core](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701), the [no shared endpoints for genuine 230](https://github.com/mxym/math/commit/a2a1bc12abf267e9205eeed47b2d6f940a3dd27f) and the [unique-root 228 theorem](https://github.com/mxym/math/commit/0870c0841863ffec1b4dc9b813b26b06c21f8c72). Two distinct 016 lines have absolute angle at most four; three is excluded by absence of genuine 026, four has unit near difference, a zero product cannot have a repeated sign cell, and no sign cell has size three. The two-common-positive tariff forbids nonpositive product for an agreeing positive pair. These are ordinary, not native-only, statements.

Suppose Y has roots p,t. Write a+b=d_p-Y and -c-d=d_t-Y. For the first pair a.b=-2. Distinct roots have four different underlying lines by the 123 root-clique proof: the same signed summand would make a difference of two 016s equal d_p-d_t (norm 42 or 56); an oppositely shared term would force a nonnegative cross-row sum to be at most -12. At nonadjacent p,t a member u of the first pair vanishes at t and would have u.(d_t-Y)=14+7(u(t)-1)=7, not a sum of two allowed products. Hence p~t. Now all four oriented parents a,b,c,d equal +1 at p and -1 at t, and
```
a+b+c+d=d_p-d_t;                 a.b=c.d=-2.
```
Each has product 14 with the right side, so every cross row and column has sum zero. None of the cross products is -4, since negating one member would produce a +4 pair opposing at both p,t. Hence none is +4 either. Within either matched pair the only equal-sign sites are p,t: any further one would give a repeated same-shore cell at product -2. Thus each pair has four opposed sites, exactly two in each orientation by the three-mark prohibition.

**The two four-sets of opposed sites are disjoint.** Otherwise swap names inside each pair so at the common site x we have a(x)=c(x)=1 and b(x)=d(x)=-1. Then x is nonadjacent to p and t, by shore independence. Put j=a.c. The double positive p,x forces j>0, hence j=1 or 2 by the preceding cross restrictions. The single physical field
```
W=d_p+d_x-a-c=d_t+d_x+b+d
```
has charge two and norm 26+2j (the two nonadjacent station sum has norm 50, pair sum norm 32+2j and mixed product 28). W is respectively a genuine 228 or 230 by the ordinary short-shell classification: a +2 would translate below the charge-one minimum 21, and a -2 would translate to charge three of norm at most 33, with positive pivot even in the equality case. W carries roots px and tx supported by the displayed actual parental pairs, contradicting the cited theorems.

## Exhaustive local board

Let h be the unique common neighbor of p,t. Each of the four fields vanishes at h by shore independence. The twelve private neighbors of p (respectively t) are partitioned into four negative (positive) triples: all four summands have fixed weak sign there and their sum is the unit entry of d_p-d_t. Each parent has four positive and four negative sites outside the closed neighborhoods of p,t. Wherever any parent is used remotely, the sum is zero, and by the disjoint opposite-sets and no extra equal signs inside a matched pair, exactly two parents are used there with opposite signs. Thus there are exactly sixteen remote sites, for a board of 2+1+12+12+16=43; all four fields vanish at every one of the 56 omitted stations. No unlisted edge of these 43 sites is presumed absent.

The checker uses the 8-by-8 binary incidence of the genuine canonical 016 (row bitmasks 53,77,83,106,154,166,169,212). A sign-preserving permutation calculation gives four orbits of oriented support edges, all of size eight. Independently assign the chart of each parent at the edge p,t. Inside a matched pair solve for the complete two-positive/two-negative opposed-outer identification. Only **after all four sites** are identified test the induced graph and union of common neighbours of each pair on the overlap. This gives **327** ordered panels, 178 after exchanging the two parents. Take every unordered pair of these panels, including repetition. The still unmatched four positive remote occurrences on panel one match the four negatives on panel two in every bijection, and likewise for the other four sites; this covers all 9,176,256 gluings. If two cross parents share exactly two remote sites, their product is zero (two agreements p,t and two oppositions); both orientations must occur by the zero-product sign-cell bound.

First fix precisely the edges and nonedges lying inside some parent deck, and p-h-t. Reject inconsistent induced graphs or already excessive common-neighbour counts. For each remaining vertex v enumerate its full adjacency row **inside the 43 stations**, not its outside neighbors. Every full graph completion obeys the following:
* For a remote v, its two parents already determine its row on their support. Decide independently whether it joins h. The exact two common neighbors with each of p,t fix the number of extra contacts on each wing. There are already one or two in the positive source on p's wing and in the negative source on t's wing (checked on the entire deck); thus each additional wing list is empty or a singleton. Allow every subset of remote sites in neither of its parents. Enforce the two remaining parent equations sum over neighbors of f = -4 f(v). The newly optional remote sites carry opposite signs on these remaining parents, so testing one sum and their combined sum is sufficient.
* For v on a private wing, there is exactly one neighbor in its wing (the neighborhood of the root is a matching) and one on the other wing: the opposite root is nonadjacent to v, already has the first root as one common neighbor, and h cannot contribute as it has the triangle p,t,h. The eight remote sites of v's parent are fixed; test every subset of the other eight. Enforce all four parent equations. The only other named neighbor outside these groups is its root.
* In either row never put two vertices in v's neighborhood if their common-neighbor capacity **excluding v** was already exhausted. An unknown pair with two known common neighbors cannot become an edge. Propagate reciprocity, and prune a full selected row against the compulsory common-neighbor incidences of every other row. Branch on every surviving choice, then test maximum degree, all physical codegree bounds and the four parent equations at h. The tests make no presumption that known codegrees are complete unless an entire root neighborhood was explicitly present.

The counts are 703,013 induced mothers, 328,108 surviving remote domains, 120,808 surviving wing domains, 466 surviving initial reciprocity propagation, and 3,744 complete labeled 43-point boards. All indices are zero-based. Some isomorphic boards may be checked more than once.

## Exact external obstruction

For any physical induced adjacency B on these stations, K=27I+J-9B must be positive semidefinite: it is a principal submatrix of the graph matrix with eigenvalues 0 on the all-one and +3 eigenspaces and 63 on the -4 eigenspace. Fraction-free symmetric Schur elimination with positive pivots excludes 3,742 results. A zero diagonal with nonzero offdiagonal also contradicts PSD by its two-by-two minor; an entirely zero remaining row can just be skipped. No floating eigenvalues or rank-mod-seven assumption is used.

For either of the two remaining boards the exterior-incidence matrix X must have
```
XX^T = G = 12I + 2J - B - B^2.
```
This is the (99,14,1,2) adjacency identity on the principal block. Specifically G[6,8]=1, so some exterior column z has z_6=z_8=1. Let p,t be the two saturated board vertices, h their common cap. An exterior column cannot meet p or t. It needs 2-z_h neighbors on each private wing. No pair with G_ij=0 can both occur in z. Conditioning on 6 and 8 already leaves just seven possible p-wing stations, eight t-wing stations and seven remote stations. Try all remaining wing choices and remote subsets, allowing both values at h. Keep the forced 6,8, pair compatibility and (Bz)_i<=2-z_i. There are precisely **87** candidates on each board. Every integer vector r with Gr=0 also satisfies X^T r=0. Two explicitly checked kernel vectors per board, given in final.py, eliminate **all 87** on each: no available exterior vertex can pay the one required common neighbor. This disposes of all boards.

## Inventory consequence and scope

In the [actual-123 charging notation](https://github.com/mxym/math/commit/7c0df399) C1 counts red pairs at angle two with one opposition, B_e those with two adjacent oppositions, and B_n those with two nonadjacent oppositions. Each C1 emits one genuine 123 receipt. Each B_e emits **two distinct** genuine 123 receipts with unique positive edge (reflection has no fixed field, and the labeled roots here are different). A single receipt cannot pay twice: its now unique root and ordinary 016 Sidon recover the pair. For N actual true 123s and E those with a positive edge this gives
```
C1+2B_e <= N,                  2B_e <= E.
```
In the fourth branch H2<=B_e+B_n for repeated physical squares at angle two; B_n<=3F by the actual Fano induced-matching tariff. Hence 2H2<=E+6F, and the earlier d_k+2H2<=N+min(N,E)+9F improves to d_k+2H2<=N+9F, before any further Fano discount. No realization or final nonexistence result is claimed.

**Reproduce:** Python 3 and a standard C++17 compiler (GCC or Clang), no downloaded data or solver. Run `python3 -IB verify.py`; all intermediates are in a temporary directory. Standalone stages and optional panel ranges are in the sources. Do not build with assertions disabled.

