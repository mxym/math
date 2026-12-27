# Eight physical stations force negative cap entries in far signed-square families

Zhang, Yongxian

Let n distinct genuine 125 fields have a common signed quadrilateral key Q in a possible SRG(99,14,1,2). Their four edge caps are the unique common neighbors on the four root–gate edges. All results permit different clean gates; no common cleanliness assumption is needed. Write L for the sum of the unordered squared distances and s_i for the sum of the fields' signed entries at cap i. Let R=sum max(0,−s_i), which cannot exceed the number of actual negative cap entries. A far family has every squared distance at least 40.

**Necessary lower bounds for R; no existence at equality is claimed.**
```
 cap–cap edges e    n=5  n=6  n=7  n=8 (all ranks)  n=8 (rank 38)
   0                 0    1    2       4                4
   1                 0    2    3       5                5
   2                 1    3    4       5                6
```
In particular, with no available negative cap entries, in all ranks a far family has at most five sources for e=0,1 and at most four for e=2. At n=7 and minimum R=2+e, even without a rank assumption, L≤842,844,846 respectively. At rank 38 with e=0 equality is forced: exactly one squared distance is 42, and the other twenty are 40. The two endpoints have the same neutral residue. This means their actual difference is a neutral, residue-zero vector of squared norm 42; this argument does not identify its coordinates or a particular geometric construction.

**Four explicit exterior-energy cuts, valid at every n and for every signed cap tuple.** Label positive roots 0,1 and negative gates 2,3. For i,j=0,1, cap 4+2i+j lies on the edge from i to 2+j. The four caps are distinct: an additional incidence to a named root/gate would repeat the common neighbor of opposite roots or opposite gates. The only possible internal cap edges are (4,7),(5,6); when e=1 relabel so (4,7) is the edge. Set s=(s_4,s_5,s_6,s_7). For each of the following rows at the physical e, independently,
```
   L ≤ 21 n² − sum s_i² − (f+a n+u·s)
   e     f       a      u
   0   −160     53     (13,13,13,13)
   1   −146     53     (15,13,13,15)
   2    −52     37     (15,13,15,13)
   2   −132     53     (15,15,15,15).
```
The asymmetrical e=2 row is also valid under any automorphism of the signed panel. No averaging, residue, or support assumption occurs in these inequalities.

Here is a reproducible finite derivation. Let A be the eight-by-eight induced adjacency matrix and S the sum of the n fields. Write y=(n,n,−n,−n,s) on the panel. At any exterior station x let r be its eight-bit adjacency vector, z=S(x). Every true r satisfies Ar≤2−r, and r_i r_j≤2−A_ij−(A²)_ij for i<j, by the common-neighbor budgets. We use all such bit vectors, not an assertion that every one is realizable. Form its 46-entry column
```
 X=(1,r_0,...,r_7,(r_i r_j)_i<j,z,(zr_i)_0≤i<8)
```
with pairs in lexicographic order. Summing X over the 91 exterior stations gives the completely determined row
```
 b=(91,14−rowdegrees(A),(2−A_ij−(A²)_ij)_i<j,
    −11n−sum y,−4y−2n·1−Ay).
```
Indeed AY=−4Y−2·1 for each entire field, whose coordinate sum is −11. For each reported price w, the accompanying small sparse certificate proves w·X≤z² for every allowed r and every integer z: if w·X=h_0+h_1 z, it suffices to test the two integers bracketing h_1/2. There are 32,24,20 exterior masks at e=0,1,2. Evaluating w·b returns exactly f+a n+u·s. Now L=25 n²−||S||² and the eight named coordinates contribute exactly 4n²+sum s_i². This proves the cuts.

For the displayed bounds the checker takes their pointwise minimum with the prior [four-bucket quadratic](https://github.com/mxym/math/commit/fe61ac9d8dac6f4b7256e7da0f306b7127d05ee3), rounds **down to an even integer**, and tests every labelled signed cap tuple with entries from −n through n of the applicable mass (no orbit pruning). A far family needs L≥20n(n−1). For n=8 the [all-rank cap theorem](https://github.com/mxym/math/commit/c2e808f2a672d0b5b9587addf348e638580d0cc2) permits using max s_i≤0 and at least three strictly negative s_i. In rank 38 the [eight-field residue test](https://github.com/mxym/math/commit/fcde60912e8214a47a09d03efe9dba788c498e47) forbids all-40 and just one 42, so L≥1124; all four caps are negative. At e=2, R=5, and all four caps negative the maximum even upper bound is only 1120.

For rank-38 n=7 the normalized Gram of the field residues over F7 has diagonal 2 and off-diagonal 3+(40−d_ij)/2. All-40 gives −I+3J of rank seven and is impossible. Under L≤842 the only remaining table is one 42, twenty 40. The two 42 endpoints have identical Gram rows. Deleting one endpoint leaves the nonsingular −I+3J of order six, so those six vectors span the ambient six-dimensional nondegenerate residue space and the endpoint residues coincide.

**Whole-key ledger.** Let rho_Q count all actual negative entries at the caps among the source family, kappa_Q the number of *distinct* caps having a negative entry, and tau_Q the minimum vertex cover in the graph of distances ≤38. Set r_j(e) to the thresholds above for the relevant rank (j=5,6,7,8). In rank 38 any independent set in the short-pair graph has at most eight vertices and therefore, for the complete size n_Q,
```
 n_Q−tau_Q ≤ K_Q
 K_Q=4+[rho_Q≥r5]+[rho_Q≥r6]+[rho_Q≥r7]+[rho_Q≥r8 and kappa_Q=4].
```
This uses the actual negative-entry population, which is monotone under taking subsets even when the signed net is not. At arbitrary rank the last distinct-cap threshold is three and the all-rank r8 is used. More sharply in rank 38 take the seven-indicator to be zero when e=0, rho_Q=2 and no common-residue pair at squared distance 42 exists at this key. Taking an arbitrary seven-subset shows that a far eight cannot bypass this condition.

For the two positive-125/no-230 supports of the fourth rank-38 branch the established source stock and two-key bound give sum n_Q≥30,058. With P_old the [weighted short-pair charge](https://github.com/mxym/math/commit/559d131fd8dc0d2c3e3c271ba69559a28315a671) including **kappa_Q/4**, and P_four the prior four-bucket charge, one has
```
 sum_Q min(P_old, P_four, tau_Q+K_Q−7) ≥ 30,058−7·4,158=952.
```
In particular the simple inequality K_Q≤5+rho_Q yields sum_Q(tau_Q+rho_Q)≥9,268. Neither 9,268 nor 952 is an upper bound; a whole-support contradiction still needs a certified opposing inventory bound.

Run `python3 -IB verify.py` (Python 3.10+ standard library only) to regenerate the exact cuts and thresholds.