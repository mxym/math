# Eleven outer-mask exclusions for exchange-twelve co-positive unit 127s

Zhang, Yongxian

**Scope.** The published [fixed-positive classification](../../unpublished-neighbor-sieve/shared-norm-18/u127-same-positive-matching.md) reduces an actual pair of genuine unit127s with the same eight positive vertices and negative exchange twelve (squared difference 24) to 32 rooted cores. Eleven of those 32 are now excluded by exact integer certificates. No rank or other marking absence is used. This does not yet exclude exchange twelve everywhere and does not remove the surviving rank38 five-type support.

## Forced cells and rows

Use the notation of that theorem: P=H3 is the common eight-site positive set, C=H0 the common seven-site negative set, X,Y the two exclusive twelve-site negative shores, H1 of size 24, and H2 of size 36. The common negative graph is P3 disjoint union P4. Its five edges in the reference labeling are 01,02,34,35,46. Number C first (0..6), then the eight P singleton vertices (7..14) in the order of their triples returned by the published core generator. The four aggregate cells are X,Y,H1,H2. The two 127 markings are +1 on P and −1 on C∪X, respectively C∪Y. The height-two Hoffmann complement S=P∪H2 of size 44 is a genuine charge-four all-negative field after sign orientation. Thus sites in S see four S sites, and outside sites see eight S sites.

Each p∈P has three neighbors in each of C,X,Y, four in H2 (P independent, p inside S), so exactly one in H1. For c∈C with internal degree d it sees 2+d in P by the 127 row, zero in both X,Y by the height theorem, and 6−d in each of H1,H2. Any X or Y site sees exactly two P sites (the old moving shore was isolated in its 127 negative graph), no C sites, no site of its own shore and four sites of the opposite shore. Its eight contacts into S give six H2 neighbors, leaving two H1 neighbors.

For a zero site in H_i with i=1 or 2, write c,p for its number of singleton neighbors in C,P. It sees i neighbors in each of X,Y. The individual 127 zero row gives c+i=p+2, so c=p+1 on H1 and c=p on H2. The local vectors into X,Y,H1,H2 are consequently (1,1,4−c,8−p) on H1 and (2,2,6−c,4−p) on H2. The resulting ordered aggregate edge matrix is
```
      X  Y  H1  H2
 X    0 48  24  72
 Y   48  0  24  72
 H1  24 24  64 184
 H2  72 72 184 112
```
including doubled internal-edge counts on its diagonal.

For an outside vertex, enumerate its subset of the 15 singleton neighbors. A pair of singletons with its old codegree quota already exhausted cannot both occur. A singleton sees at most 2−[adjacent to the outside vertex] shared old neighbors with that vertex. The permitted C/P counts are applied **separately by outer type**: X,Y retain (c,p)=(0,2); H1 retains c=p+1; H2 retains c=p, including the empty singleton mask. Every actual outer vertex contributes one allowed column. The generator checks that both moving-shore types and the empty H2 mask have been retained.

Let n_i be cell sizes and E_ij their ordered edge counts. The first rows are each outer population and its first moments by neighbor cell (80 rows). Then index all cell pairs i≤j in lexicographic order. For each outer vertex the pair entry is d_i d_j, including the square at i=j. Since A²=12I−A+2J, the sum of the pair entries over *all* vertices is 12n_i[i=j]−E_ij+2n_i n_j. Subtract the fifteen known singleton rows to obtain the outer right side. No extra integrality is used: each certificate is nonnegative on every individual permitted mask column and strictly negative on the required sum of columns.


Use `python3 -B verify_127_outer_mask.py` in this directory to replay the eleven first-stage certificates.
