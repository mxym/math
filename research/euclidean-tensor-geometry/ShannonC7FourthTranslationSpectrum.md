# Translation symmetry in the fourth strong power of the seven-cycle

**Result.** An independent set in `C₇ ⊠ C₇ ⊠ C₇ ⊠ C₇` invariant under a nonzero translation has at most **105 vertices**. This is sharp. There are **1,098 equivalence classes** attaining it, or **143,697,792 labelled sets**. The bound is not the independence number of the unrestricted fourth power: the 108-point construction of [Vesel and Žerovnik](https://doi.org/10.1016/S0020-0190(01)00229-0) already exceeds it. It gives no asymptotic upper bound for Shannon capacity.

## Complete direction spectrum

Write a vertex as a word in the four-dimensional seven-element vector space. Two distinct words conflict if every coordinate of their difference is 0 or ±1. A direction means a line through zero, not a particular generator. In the table the digits give one generator; counts include all labelled directions with that normal form. Equivalence of sets is under translations, coordinate permutations and independent sign changes.

| Generator | Number of directions | Largest invariant set | Classes attaining **105** |
|---|---:|---:|---:|
| 0001, 0011, 0111, 1111 | 4, 12, 16, 8 | 0 in each case | 0 |
| 0012 | 24 | 70 | 0 |
| 0112 | 48 | 98 | 0 |
| 0113 | 48 | 98 | 0 |
| 0123 | 32 | 98 | 0 |
| 1112 | 32 | 105 | 1,076 |
| 1113 | 32 | 105 | 1 |
| 1122 | 48 | 98 | 0 |
| 1123 | 96 | 105 | 21 |

To obtain the direction representatives, multiply by each nonzero scalar, replace every entry by its smaller unsigned residue (between 0 and 3), sort, and keep the lexicographically smallest tuple. This enumerates all (7⁴−1)/6 = 400 directions. In the first row some nonzero multiple of the generator is itself a conflict, making each entire orbit unusable. For every other line an orbit is independent. A code invariant under that line is exactly a union of seven-point orbits, and two quotient vertices conflict exactly when some pair of representatives conflict upstairs.

These ambient equivalences are in fact the full graph automorphisms. Among adjacent words differing in $r$ coordinates, their closed neighborhoods have intersection size $2^r3^{4-r}$, which identifies the single-coordinate edges intrinsically. The latter give the Cartesian seven-torus. Its four edge directions can be recovered by joining opposite edges of each square and joining incident edges lying in no common square; the resulting equivalence classes are exactly the four coordinate directions. After permuting the directions, an automorphism preserving all four changes each coordinate only by an automorphism of its individual seven-cycle. In particular any stabilizer of order divisible by seven contains a nonzero translation, since the quotient of this ambient group by its translations has order 384. No unrestricted code of size 106 or more has such a stabilizer.

## Exhaustive finite proof

All arithmetic below is integral. For a full-support representative write $v=(1,1,a,b)$. Every coset has one representative $(0,i,y,z)$. A confusable difference $(m,n,r,s)$ upstairs gives quotient difference
$$
 (n-m,\ r-am,\ s-bm),\qquad m,n,r,s\in\{-1,0,1\}
$$
modulo 7. Thus the seven layers indexed by $i$ have edges only at signed layer distances 0, 1, 2. For a zero-leading admissible representative write $v=(0,u,w,t)$ with $t\ne0$. Use representatives $(i,y,z,0)$. Its projected difference is $(m,n-us/t,r-ws/t)$, so only distances 0 and 1 interact. The verifier independently compares the resulting neighbor tables to direct four-dimensional membership for every one of the 343 possible offsets, in every direction.

A layer is a 49-bit planar mask. Enumerate each size-$k$ independent mask by taking the least selected point and removing its neighbors from the later candidates. No direction has a five-point layer (the checker verifies this); hence every size tuple lies in $\{0,1,2,3,4\}^7$. For a target $s$, retain every tuple summing to $s$, up to cyclic shifts and reversal: these are induced by translations and simultaneous sign reversal. An optional necessary test asks whether each pair of prescribed layer sizes at distance one or two occurs in at least one compatible pair of masks.

For each remaining tuple choose a nonempty anchor layer and one representative of each of its planar translation classes. Every other layer starts with its complete collection of masks of the prescribed size. Choose a layer with the fewest remaining possibilities, branch over **all** of them, and remove from other domains precisely the masks conflicting with the chosen one. Once all seven layers are assigned, every pair is checked, and conversely a compatible completion follows one branch. To exclude an invariant set larger than the stated maximum, it suffices to exclude exactly one more complete orbit, since whole orbits may be deleted.

| Direction | Excluded orbit count | Profiles after pair test | Search nodes |
|---|---:|---:|---:|
| 0012 | 11 | 0 | 0 |
| 0112, 0113, 0123 | 15 | 0 for each | 0 |
| 1112 | 16 | 149 | 19,190 |
| 1113 | 16 | 149 | 5,389 |
| 1122 | 15 | 92 | 28,204 |
| 1123 | 16 | 149 | 6,062 |

Explicit lower witnesses for all eight admissible directions are the seven masks in each line of `WITNESSES` in the verifier. It expands them back into four coordinates and tests every unordered pair, independently of the layer search.

## Equality census

For each of the three winning directions we repeat the search at 15 orbits and retain all leaves. Translation by the line itself is trivial in the quotient. Each 15-subset of the quotient has trivial translation stabilizer (otherwise seven would divide 15). The signed-permutation normalizers on the quotient have orders 12, 12 and 4, respectively: permutations of the equal entries of the generator followed by a common sign, with no further scalar symmetry. The checker also enumerates all 384 signed permutations to test the normalizer orders.

For each linear image of a leaf, translate each of its 15 points in turn to zero, take the minimum resulting bitmask, then minimize over the linear images. This gives a canonical representative. The number of linear images reaching that minimum is its quotient stabilizer order, since no nonzero translation stabilizes the set. Independently count labelled solutions by multiplying each anchored leaf by 49 (the nonempty anchor, of size at most four, has no translation stabilizer in its plane), and by the dihedral orbit size of its layer-size tuple. This agrees exactly with the sum of the canonical orbit sizes in every row.

| Direction | Normalized search leaves | Labelled sets for one fixed line | Orbit counts by quotient stabilizer order |
|---|---:|---:|---|
| 1112 | 10,334 | 4,410,294 | 1,067 of order 1; 9 of order 2 |
| 1113 | 6 | 2,058 | 1 of order 2 |
| 1123 | 76 | 26,068 | 17 of order 1; 4 of order 2 |

No 105-set can have two independent translation directions: their group of order 49 acts freely, but 49 does not divide 105. The totals across different lines therefore add without duplication. This proves the two census totals given at the outset.

## What this forces without assuming symmetry

Let $C$ be any code of size $N>105$ and let $v\ne0$. Define its defect in direction $v$ by $D_v=|C\setminus(C+v)|$, which counts the number of occupied runs across the nonfull translation cycles. Then
$$
 D_v\ \ge\ 2+\left\lceil\frac{N-105}{3}\right\rceil .
$$
In particular a hypothetical 112- or 113-word code has at least five broken runs in **every** nonzero translation direction (symmetric difference at least ten). This does not rule out either size.

For an admissible direction, let $\kappa$ be the largest orbit count in the table. Write $c$ for the number of complete orbits, $m$ for the number of nonempty partial orbits, and $x_1\ge\cdots\ge x_m$ for their occupancies. A partial orbit is compatible with every full orbit: a conflict between the two cosets would block each point of the partial coset. Likewise two cosets with occupancies summing to at least eight cannot conflict in the quotient: the seven-translated matching of any conflict would force the two occupied subsets of a seven-cycle to be disjoint after a shift. Put $t=\kappa-c$. Necessarily $1\le t<m$ because $N>7\kappa$ and an individual partial coset can be added (as a whole) to the full ones. Moreover $x_t+x_{t+1}\le7$, or else the first $t+1$ cosets would all coexist in the quotient. In particular $x_{t+1}\le3$. Hence
$$
 N\le7c+6(t-1)+7+3(m-t-1)
 =7\kappa+3m-4t-2\le7\kappa+3(m-2).
$$
Each partial orbit contributes at least one to $D_v$. For an inadmissible direction, some step $hv$ produces adjacent points, so each occupied orbit is an independent subset of a seven-cycle of step $h$, of size at most three. There are at least $\lceil N/3\rceil$ partial orbits; this is stronger than claimed. The definition of a run uses step $v$, not step $hv$.

There is also a fifth-power consequence. If a code in $C_7^{\boxtimes5}$ is invariant under a nonzero translation with a zero coordinate, the union of each adjacent pair of layers in that coordinate projects to a translation-invariant fourth-power code of size at most 105. Thus $2N\le7\cdot105$ and $7\mid N$, giving $N\le364$. In particular a code of order at least 365 in the fifth power cannot have two independent translation periods (a two-dimensional period subspace contains a nonzero vector with a zero coordinate). The [367-point construction of Polak and Schrijver](https://arxiv.org/abs/1808.07438) shows that this restriction applies at the known lower bound; 364 is not asserted sharp for the restricted class.

## Reproduction and prior work

Run `python3 verify_shannon_c7_fourth_periods.py` without optimization. It needs only the standard library. The default checks all lower witnesses and obstructions, regenerates the equality census and compares the label and orbit counts and sorted-class SHA-256 fingerprints. `--bounds-only` omits only the equality census.

[Mathew and Östergård](https://arxiv.org/abs/1504.01472) prescribed stabilizers and searched for independent sets as unions of orbits. Their five-dimensional 350-word construction uses a translation having one zero coordinate; the orbit idea and that lower bound are prior work. Our result is an exhaustive maximization and equality census in the fourth power and the stated defect and slicing consequences. The repository's [earlier unrestricted fourth-power certificate](https://github.com/mxym/math/tree/14670d63b771e931ec911010cc4a2495a6ae32a4/research/odd-cycle-shannon-capacity/finite-fourth-power-2026-11) instead gives 108–113, using a classification of 33-point three-dimensional slabs. Neither it nor that catalogue is required by the verifier here. We do not claim an improvement to the unrestricted interval or to the current lower bound on the asymptotic capacity.
