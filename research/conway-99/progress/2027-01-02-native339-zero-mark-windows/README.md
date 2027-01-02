# A nine-receipt end graph is impossible; exact four-absence windows without a mark

**Zhang, Yongxian.** At 7-rank 38 exclude ordinary 016 and genuine 026,121,230. At each endpoint considered below, positive original Hoffman count H and positive original genuine-123 count T are separately ruled out by the [existing four-absence windows](../2027-01-02-native339-multimark-windows/README.md). In the T=H=0 frame account let Q count all original 339 fields with a negative double, not only the high or locally used ones. If Q=0, the respective lower bounds for N (unoriented genuine 018 count), at F=0,…,8, are
```
713 711 708 705 702 700 697 695 693.
```
Equivalently, on any newly excluded endpoint a realization must have a genuine negative-double mark. This does **not** exclude the Q>0 domain or raise the unconditional N≥710 for L+226. No relaxation tuple at a new boundary is a graph.

**The last graph at nine weak receipts.** In the notation and complete finite graph domain of [the mirror theorem](../2027-01-02-native339-weak-star-mirrors/README.md), n=9,k=0. At 2B≥38 the sole singleton graph S attaining even the old upper score 38 is K₃,₃ plus P₃. The test constructs this graph, canonically relabels it with the pinned upstream function, and checks that every graph of score ≥38 equals it. There are eleven S edges and seven unordered distinct pairs having a common S-neighbor. Thus the full dot-four graph G must have ≥27 edges, and the subset Gram bound gives ≤⌊(90−7)/3⌋=27. Its 16 additional edges are all between the two components.

Use the centered product (r−11)/7 of two charge-three receipts with ordinary product r. It is −1 on G, at most 1 on the seven pairs at distance two in S and at most 2 elsewhere. The nine centered vectors each have square 4. Their total square is at most 4. If any of the seven distance-two products is not 1, it is −2: no product 11 in this neighborhood by the weak-star proof, and no mirror at Q=0. Such a loss of 6 would make the total square negative. All seven are therefore 1.

The sums on the bipartite component and on the three-vertex path have centered squares 18 and 10. Their cross product is −16+t₁+t₂, the last two terms being the centered products on the only cross-component nonedges of G. Cauchy–Schwarz gives t₁+t₂≥3. Each t is an integer ≤2, so either their sum is 3 or both equal 2. In either case at least one cross-component pair has centered product 2. Let z be its centered K₃,₃ endpoint, W the sum of all nine centered fields. The K₃,₃ component contributes 4+2−3=3 to ⟨z,W⟩ and the three cross terms contribute at least 2−1−1=0. Therefore
~~~
  ||W−z||² ≤ 4+4−2·3 = 2.
~~~
But √7(W−z) is an integral sum of eight charge-three fields plus the constant 8/3, and its entries sum to zero. Each entry x lies in 2/3+ℤ, so (x+1/3)(x−2/3)≥0. Summing gives 7||W−z||²≥99·2/9=22. This contradiction proves B≤18 at n=9,k=0.

**Original 221 and all endpoint inventories.** Two additional exact identities use 43 and 35 signed terms. They are replayed on the full original 221 columns, including their fixing equalities; removing those equalities gives global affine planes just as in the six-plane upstream. We do not round numerical optima, or restrict the number of native Hoffman sets generically. In the upstream integer sweep with all eight planes, retain Q=0 and apply the mirror bound and the just-proved 36 in the (9,0) position. The old three-missing-endpoint removal and all other constraints are unchanged. When a condition allows too few vertices, its bound is automatically inherited by adding unused slots (or use the exact eligible count as the sweep does). Every scalar and local endpoint tuple in the scanned range is treated. Conditional positive T floors, if needed to interpret the windows before specializing T=0, exceed all displayed numbers; the positive-H term similarly exceeds these endpoint budgets.

**Run.** Supply a C++17 compiler and Python 3. With the raw 221 zip and the same upstream directories required by `multimark-windows/replay.py`, execute
```
python3 -IB build.py ../2027-01-02-native339-multimark-windows ../2027-01-02-native339-weak-star-mirrors /absolute/path/to/rank38-four-families.zip
```
Run from this directory. The immutable published source hashes are verified. The program regenerates the (9,0) terminal graph, exact 221 identities, all scalar coefficients, and exhaustive endpoint scan. Each newly excluded endpoint has no retained tuple. The first succeeding **relaxation** tuple is printed for each F.
