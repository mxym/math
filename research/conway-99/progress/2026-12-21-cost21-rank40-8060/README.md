# Rank 40: the same 8,060 cost-21 cap

Zhang, Yongxian

The preceding pure-dark norm-24 contradiction never used the rank once a signed relation on four same-parity wing words was found: **if four same-parity directions have a signed wing sum zero, they cannot coexist with two directions of opposite parity**. Their signed sum is a true integral norm-24 dark field; the 15 forced zero stations would form a 2-regular graph, contradicted by the signed crossing sum of the opposite pair.

At rank 40 the 7-local Gram rank is at most four. Suppose there are eight directions on one physical edge. Six-bit projective words can be represented by integers 0,…,31 (top coordinate zero). Flip one common coordinate throughout if necessary to make the larger parity shore even; this preserves all winding dot products and the existence of a signed zero relation. Enumerate each larger even a-subset, a=4,…,8, then choose the 8−a odd words among those at Hamming distance three from all its words. By the proved disjointness theorem every dark cycle is disjoint and opposite parities are orthogonal. The whole Gram is block diagonal; each same-parity block has diagonal 12 and off-diagonals 6−2d_H. Check rank mod 7 ≤4.

For all these disjoint dark cycles the existing wing projection proof gives WᵀW ≤15I on the 8×6 matrix W of oriented wing words. Its diagonal is eight, so |(WᵀW)_ij|≤7 for each distinct i,j by a two-by-two principal minor. The attached exact standard-library checker, using only this weak integer consequence and modular elimination, leaves 120 labeled choices with (a,Gram-rank)=(6,4), and 60 with (4,2). Every one of the 180 has four words on its larger shore with signed sum identically zero, and two or more on its other shore. Thus the pure-dark norm-24 contradiction excludes them all; larger families contain an eight-member subfamily. This is not an exclusion of rank 40.

With ≤7 directions at every edge, ≤6 when the rung count θ=4 (the strengthened tied-axis seven-word test), and ≤4 when θ≤3, we have m≤4+θ/2 for every θ. Sum over the 693 edges using Σθ=3P, P≤839, and evenness of U121, to obtain U121≤8060 at rank 40 as well as rank 42.


Run `python3 check.py`. The pure-dark obstruction and baseline cap calculation are in the [rank-42 note](../2026-12-21-cost21-rank42-8060.md). An independent shortcut is the [four-crossing theorem](../2026-12-21-dark-four-crossings/README.md): eight directions would have to be mono-parity.
