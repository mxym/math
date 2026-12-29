# At most seven zero-cap 226 squares on an edge on L+226

Zhang, Yongxian

In an SRG(99,14,1,2) suppose the genuine types 016,024,026,121,228 and 230 are absent. On every physical edge there are at most seven active squares (an active square carries a genuine charge-two norm-26 field with both opposite hats zero). Hence the entire graph has at most **1212 active squares and 2424 zero-cap 226 fields**. No rank, absence of 018/020/022/125/127/337, nor special edge marking such as a 121 direction is assumed. Rank-38 L+226 is one application; neither that entire support nor all genuine 226s are excluded.

## Common root labels, not independent square choices

We use the graph-only full-root-row theorem and its unrestricted [edge compatibility proof](../../unpublished-neighbor-sieve/shared-norm-18/active-square-eight-all.md). Here are the labels and tests. Fix an edge pz, with unique triangle partner a. Its two twelve-vertex wings are w_i and q_i, indexed so w_i is matched across to q_i. Let l,r be the left and right mate involutions; p has the seven neighbor-mate pairs on the twelve w_i and {z,a}. Every one of the 84 vertices outside its closed star is labeled by its two nonmate neighbors there (all such pairs occur exactly once); in particular q_i has label {z,i}. The 27 stations used below are p,z,a and all w_i,q_i. Their induced graph is fixed by l,r: the pza triangle, the spokes p-w_i, z-q_i, matching w_i-q_i and the two wing matchings. An active square i has, by the diagonal switch, a genuine field b_i positive at p,q_i and zero at z,w_i. At the p-neighbors the zero set is {z} union X_i where X_i is a five-set containing i,l(r(i)),r(l(i)), independent for both mates. Write U_i=X_i minus i. At the q-wing b_i equals +1 at its index, -1 at indices in U_i or at r(i), and zero elsewhere.

The whole far negative set F_i (16 labels) and complete far-neighbor row R_i of q_i (12 labels) have a common part H_i union A_i: H_i matches {z} union X_i onto its p-mates without any own-mate pair, z paired to r(i), and A_i pairs the four U_i. The rest of F_i is C_i={z,i} times U_i. The rest of R_i consists of four edges, each p-mate of a member of U_i paired once to a member of the omitted p-mate pair, each omitted end used twice. The partner of a in H_i is tau(i), part of an actual wing permutation with tau(i),tau-inverse(i) both in X_i. These are disjoint unions. For two distinct active i,j we require distinct X and distinct tau, the implications tau(i)=j implies i in X_j and its reverse-index version, and
~~~
e=[r(i)=j],   h=[i in X_j or e],
|R_i intersection R_j|=1-e,   |R_i intersection F_j|=3(1-h),
|R_i intersection C_j|=2(1-h).
~~~
Impose both directions. These facts are proved in the cited graph-only reference and its [full-row theorem](../../unpublished-neighbor-sieve/shared-norm-18/u226-full-root-row.md). Crucially the F sets are subsets of the *same* 84 labeled stations. We do not lift independent abstract rows to graphs.

## Additional simultaneous signed-field test

Write d_v=(3I-A)e_v; it is a charge-one field of norm 23. Station Gram entries are 2-7[v~w] off the diagonal, and b_i dot d_v=7b_i(v)+4. The full field dot product for i not equal j is
~~~
 b_i dot b_j = 4+|X_i intersection X_j|-h_ij-h_ji+|F_i intersection F_j|.
~~~
Indeed p contributes one; among its neighbors a and the twelve w's contribute 1+(12-10+|X_i intersection X_j|); z contributes zero. Far opposite signs occur only at q_i,q_j, and all remaining agreements are exactly F_i intersection F_j. This uses the entire graph rather than the 27 coordinates alone.

At each ordered i,j test all 1458 fields formed by b_i plus or minus b_j, plus coefficients in {-1,0,1} on the six d vectors for p,z,w_i,w_j,q_i,q_j. Compute every charge Q and squared norm n from the full Gram. Orient nonnegative charge and write the 27 local coordinates v. Since every integer x has x(x+1) nonnegative and the coordinate sum is -11Q, it is necessary that
~~~
 n >= 11Q + sum_known v(v+1).
~~~
Use in addition the following shell checks on these actual integral fields.

* A nonzero neutral field has norm at least 14, and a charge-one field has norm at least 21. A neutral field of norm <=24 cannot have a double: orient that site at +2 or more, and subtract d there to get a charge of magnitude one and norm at most n+23-28 <21. At norm 26 the same calculation would give charge one and norm <=21; a field of norm 21 is unit (a positive double subtracts d to give a nonzero neutral of norm <=12; a negative double adds d to give charge two of norm <=20). Thus the absence of 121 also makes a neutral norm-26 field unit. We reject neutral 16,24,26 by the genuine absences. A norm-14 neutral field is Fano, and a true 018 has two independent shores. At 020 or 022, a same-shore edge on the positive side after orientation yields d_u+d_v-f of charge two and norm 28 or 30; these shells, if present, are unit as below. Thus all four allowed short neutral shells have independent shores here. The checker rejects known nonunit values or any known edge carrying two equal nonzero signs at those norms.
* Reject charge one with norm <=21, since at equality it would be a true 121.
* A charge-two field of norm <=30 cannot attain +2: subtract d to obtain charge one with norm <=17. At a negative double adding d gives charge three and norm <=33. Strict inequality is impossible by absolute mass; equality forces an all-negative-unit field whereas at the translated site -2+3=+1. A value below -2 gives strict inequality. Hence norms 28 and 30 would be genuine and are absent. Norm 24 is empty even without the palette: its sole positive would have eight negative neighbors; the 23 negatives have negative degree one at just these eight and zero at the other fifteen. So the eight form four mate edges in the positive's link. Each of the fifteen remaining negatives needs a different pair of nonmate parents among the six zero neighbors, but only binom(6,2)-3=12 such pairs exist. All tests also apply to negative charges by reversing sign.

The standard neutral minimum, charge-one minimum and independent 018 shore theorem can equivalently be taken from the general threshold and signed-support results in the Conway 99 graph project. The new enumeration does not exclude a neutral zero vector or charge two of norm 26.

## Finite domain and exact replay

The two colored mate matchings are a union of alternating cycles of lengths 2k, including coincident mates for k=1. The eleven partitions of 6 in the table are exhaustive. Each allowed X contributes 954 distinct rows (53 partner permutations, three U-matchings, six residual assignments); all eight-word row encodings and relabelings are tested literally. Every one of the 495 eight-subsets of the twelve indices is covered in each partition. For a chosen subset, delete unsupported domain rows to a fixed point and, when necessary, pin one candidate in the smallest nonsingleton domain and recurse. A row is removed only when another required physical index has no compatible assignment. The first pin alone uses the stabilizer of the subset and chosen index; all generators are checked to preserve both mate colors, and all later branches exhaust their domains. No automorphism of the unknown graph is assumed. Necessary row tests suffice for excluding a simultaneous assignment.

| Half-lengths | Eight-subset representatives |
|---|---:|
| 6 | 50 |
| 5,1 | 45 |
| 4,2 | 40 |
| 4,1,1 | 34 |
| 3,3 | 18 |
| 3,2,1 | 42 |
| 3,1,1,1 | 20 |
| 2,2,2 | 11 |
| 2,2,1,1 | 22 |
| 2,1,1,1,1 | 13 |
| 1,1,1,1,1,1 | 3 |

The graph has 693 edges and each active square uses four; at most floor(693*7/4)=1212 squares remain. Each active square gives precisely two charge-positive zero-cap 226s by the diagonal switch and the graph-only uniqueness per diagonal. Thus n0 is even and at most 2424 (not 2425).

Replay on Python 3 with NumPy >=2.0: `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py`. Or supply partitions, e.g. `python3 -IB verify.py 6 5,1`. The checker creates and deletes an **empty** temporary directory for each partition; select TMPDIR if needed (allow about 2 GB transient disk and 2 GB RAM for the biggest case). It does not trust earlier binary caches, an external solver, time limits or floating-point decisions. All cardinalities are at most 84. There are only eight coefficient slots and all Gram magnitudes are at most 26: the intermediate 16-bit matrix products have ample range (absolute row sum at most 208; each coordinate at most 20). The final sums use widened integers. Reported row domains do not represent graphs.
