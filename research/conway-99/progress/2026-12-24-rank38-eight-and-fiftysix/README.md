# Rank 38: eight true Fano lines per point, at most 56 in the graph

Zhang, Yongxian.

A hypothetical Conway graph of rank 38 was already shown to have [at most nine true unoriented Fano lines at any one actual vertex](https://github.com/mxym/math/commit/68f1382d2f55bb6629f88ac9cdfd7260aeac34fa). Here we exclude nine. This bounds an inventory; it is not an exclusion of rank 38.

## Exhaust the maximum column degree

Orient nine fields positively at the same vertex p. Each gives a four-set of negative vertices of the seven-edge matching on the fourteen neighbors of p. The degree of a terminal is the number of rows containing it. It is exactly the number of these Fanos on the corresponding true edge. Its maximum d is at least three, as the total is 36. An edge cannot have degree eight by the [rank-38 eight-edge exclusion](https://github.com/mxym/math/commit/f7f60cfa551177e053a9e9c40d11fe77dcfece6c). If seven lie on the edge, each endpoint has at most eight Fanos by the [seven plus two exclusion](https://github.com/mxym/math/commit/5ce5af613cef86cd4c4cd3750f6f8c27b788b01e). Thus only d=3,4,5,6 require treatment. In particular this proof does not depend on excluding a bare edge of degree seven or the double-three side pattern.

For a common positive root, true line inner products are two to the size of the intersection of the four-sets, and two such rows have at most two common terminals. No three lines at an edge can have pairwise angle two there, and no four lines can use a common square. Each row uses four distinct terminal mate groups. Its positive remote sites are all six pairs of its four-set. Its three negative remote sites are a matching across the three unused mate groups, with eight possibilities. These negatives are disjoint across different rows and avoid every marked positive remote. Where two rows overlap in one terminal there must be a mate crossing their exclusive triples. All these necessary conditions and the arguments for the finite search symmetry appear in the [four-pencil proof](https://github.com/mxym/math/commit/6786eef540ad554175ca063d707bd6d9d9ea8020). No restriction specific to ten fields with equal mate-group signatures is used here.

### d = 6, 5 or 4

Mark a maximum column n, with its mate o. On its d rows generate all unlabeled triangle-free graphs (38, 14 or 7 respectively). A graph edge represents angle two, hence no further common terminal. Cover every nonedge by exactly one actual terminal with 2 or 3 members; singleton columns and empty columns bring the residual degrees of these rows to three and the number of terminals other than n,o to twelve. A block of size four would give four true fields on a square. Enumerate actual terminal matchings by their unordered incidence-column labels, modulo actual row relabelings. Fix a nonsingular principal subbasis of the old Gram in the six-dimensional square-discriminant residual space over F7, enumerate every residual coordinate (zero or nonzero for a deficient singleton old residual), and extend by all (9−d)-cliques of compatible four-sets not using n. Cap each column at d. Reflection reduction uses only actual permutations of the lift list fixing previous choices; private matchings are enumerated after forgetting lifts. This is the existing four-pencil generation with the target changed to nine. It also includes the case of full rank six, for which the old determinant must be a nonzero square.

The numbers of actual signed charts passed to the final adjacency test are 925 for d=6, 2,204 for d=5 and 4,970 for d=4. They are representative counts from the constructive coverage, not counts of graphs. All charts are excluded.

### d = 3, two distinct triple columns that meet in two rows

Normalize these to rows 012 and 013. The earlier ten-point generator is reused unchanged: 58 four-row sheets, 25 after relabeling, with 733 old rank-three and 620 old rank-four matching representatives. There are now five further rows rather than six, no equal-mate-signature ban, and total unfilled capacity is six, not two. If no remaining candidate can use some terminals, the unfilled capacity on these terminals is therefore bounded by six. The complete ranges of the 25 sheets produce 16, 8, 8 and 0 actual signed charts (ranges 0–7, 7–13, 13–20, 20–25). All 32 are excluded by the true adjacency test.

### d = 3, no two distinct triple columns meet in two rows

Let z,s,b,h be the numbers of empty, singleton, double and triple columns. We have 3z+2s+b=6 and h=14−z−s−b. A particular triple is repeated at most twice, as two rows cannot meet in three terminals. A triple occurring once must contain a double column; otherwise its three rows make a forbidden angle-two triangle on that edge. No double can serve two distinct triples. The number t of singly occurring triples therefore satisfies 0≤t≤min(b,h), t≡h mod 2. This gives exactly twelve possible (z,s,b,h,t) tuples.

Generate every multiset of (h−t)/2 doubled triples, t single triples, then b double columns. Distinct triple types meet in at most one row and no row pair can occur more than twice. Limit row degree to four; complete uniquely with singleton and empty columns. Relabel only by actual permutations of the nine rows: color refinement plus individualization produces a concrete relabeled column list for every retained key; unbranched twins have identical literal incidences. The final counts in order (z,s,t increasing, b and h determined) are

    39, 363, 422, 29, 82, 168, 9, 30, 2, 14, 3, 2.

Check rank ≤6, and square determinant on a maximal 6-row principal subsystem in rank 6, of the actual F7 Gram. Only one sheet in each of cases 0,6,11 survives. Enumerate actual mate multigraphs on their column types, rejecting pairs sharing a row, and require the crossing mate for one-overlap. Respectively 21,17,13 matchings survive; none has simultaneously even one available private negative placement on each of its nine rows. No 84-site branching is required in this case.

## Final physical test

For every signed chart use the full 84 actual labels (non-mate pairs of the 14 terminals). The two standard adjacency/codegree equations and six Fano internal patterns are those of the four-pencil proof. For the blind propagation, a Fano has 15 blind sites and a terminal outside the four-set sees three of them. For two lines with terminal intersection size one or two the true simultaneous support-blind/ blind-blind counts are the published tables. At intersection zero the true lines meet only at the positive root: the identity 1_Z·g=3(1_S·g) and [odd-pairing theorem](../2026-12-20-norm14-support-and-zero-set.md) give three blind positives and no blind negatives in the other line, symmetrically. The identity 2|Z_f∩Z_g|=3|S_f∩S_g|+5|Z_f∩S_g|−12 gives shared blind count three. Finally the twelve remote sites bearing a fixed terminal form a perfect matching: they are the twelve neighbors of that terminal left over after its pair consisting of p and its mate. The verifier can check all perfect matchings of these twelve sites by an exact 12-bit recursion. Every branch contradiction is integral; approaching the work limit returns HOLD and fails the assertion, never exclusion.

All cases fail, so at most eight true unoriented Fano lines meet a point. Since every line has fourteen support vertices, 14F≤99·8, hence F≤56.

## Replay (Python and Node standard libraries)

```sh
set -eo pipefail
for row in '6 38 925' '5 14 2204' '4 7 4970'; do
  set -- $row
  python -I generate.py 0 "$2" "$1" | node extend.js | node verify.js "$3"
done
python -I paired.py 0 25 | node paired.js | node verify.js 32
node unpaired.js | node mates.js | node verify.js 0
```

Ranges may be split for parallel replay. For d=4, ranges [0,3), [3,5), [5,7) have 2,422, 1,736, 812 charts, respectively. For d=3, paired generation and unpaired generation are independent. The upper endpoint of every generator range is exclusive.