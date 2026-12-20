# Rank 38 and arbitrary Fano fields via two stars

Research progress, 2026-12-20. Zhang, Yongxian.

**Update.** The [$m=6$ exclusion](m6.md) and [$m=3$ exclusion](m3.md) together give $4\le m\le5$. The four singleton positions must span one or two edges.

**Theorem for $m=7$.** Suppose $\Gamma$ is strongly regular with parameters $(99,14,1,2)$ and $\operatorname{rank}_{\mathbb F_7}(I+2A-J)=38$. For every norm-14 integral $(-4)$-eigenfield and every signed center, the cubic diagram has at most **six** edges on the six double positions. Equivalently the cut to the four singleton positions has at least six edges. This applies also to fields without the divisibility hypothesis of the [original-field exclusion](../2026-12-20-rank38-original-fano/README.md).

The [unconditional $m\le7$ bound](../2026-12-20-rank-free-m7-bound.md) leaves 242 diagrams at $m=7$. Two individual diagrams were previously closed at rank 38, [33279](../2026-12-20-rank38-m7-33279-closed.md) and [33287](../2026-12-20-rank38-m7-33287-closed.md). Those two are inputs to the conclusion and are explicitly skipped by the new enumeration. Here we exclude the other 240. No graph symmetry is used. The remaining $m$ values and Seidel rank 38 itself are not excluded by this theorem.

## Setup

We use the [Fano geometry and two-star ordering](../2026-12-20-rank38-original-fano/README.md) and the determinant argument of [Beckmann v1.0.1, §3](https://github.com/ibenarb/conway99-research/blob/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/rank36.pdf) specialized there to 38. In particular $M=3I-A+J/9$ has real rank 44 and is positive semidefinite. Its nonsingular quotient over $\mathbb F_7$ has dimension 38 and **square** determinant. A field is $f=\mathbf1_P-\mathbf1_N$ for independent seven-sets with incidence $B(p,n)=p\cdot n$ under nonzero binary three-vector labels. A site in $Y$ sees one of each sign and three of the 15 sites $Z$ seeing neither sign. The multiplicity of labels $(p,n)$ is $2-B(p,n)$.

Take $p=1$ positive, reversing signs if necessary. The old sites are $P,N,Z,Y_p$ at 0–6, 7–13, 14–28 and 29–38. The order of the ten $Y_p$ sites, their mates, the 39 possible diagram edges and the order-24 action are fixed as in the linked setup. Each $z$ determines an edge on its two $Y_p$ contacts. The number $m$ counts those edges with both endpoints among positions 0–5 within $Y_p$. The program regenerates the 800,427 labeled cubic diagrams and their 33,508 minimum masks. Throughout the search the first Gram block is the actual **39-site** block. No marker is appended.

After normalization select negative $n=2$, which is not adjacent to $p$. Complete its ten unsigned neighbors $Y_n$. Two are already at sites 29 and 30. Each remaining row sees $q,n$, three $Z$ sites and two $Y_p$ sites. The local matching forces rows $I,J$ mated to 29,30 with positive labels 4,5 in either order. Then $U,V$ have labels 4,5 respectively, mated to each other. The final four singleton labels are 2,3,6,7. The only internal edge of the eight rows is $UV$. This star is required at every normalized diagram.

## Residual forms without a marker

Let $G=M_{\rm old}\bmod7$ and let $R$ denote the inverse of a maximal nonsingular principal block padded by zeros. Write $r=\operatorname{rank}G$ and $\epsilon\in\{1,-1\}$ for the determinant character of that block. Its complement in the global quotient has the same determinant character. Over $\mathbb F_7$ we use the following forms.

| $r$ | Form on the complement | Image of the old radical | Mode |
|---:|---|---|---|
|36|$a^2+\epsilon c^2$|zero|2 for $+1$, 3 for $-1$|
|35|$2ac-\epsilon t^2$|zero|5|
|35|$2ac-\epsilon t^2$|nonzero null line|4|

Here and below, the old radical refers to the kernel of $G$ on the space of formal coefficients. Its image in the complement is totally isotropic. The three independent relations $f,4\mathbf1_{P\cup N}+\mathbf1_Z,4e_p+\mathbf1_{N(p)}$ vanish in the global quotient, as proved in the linked setup. Thus for $r=36$ they exhaust the radical even when the plane is split. For $r=35$ at most one independent residual direction remains. If it occurs, choose its direction as the first null axis. This is an allowed choice of basis since a nonzero null vector admits a null partner pairing to 1, after which the third coefficient is determined up to a square.

More explicitly the nonpivot $j$ gives the radical vector $l_j=e_j-RGe_j$. The images of the $l_j$ in mode 4 are $\lambda_j(1,0,0)$. To find $\lambda$ impose orthogonality to the three relations restricted to the nonpivot positions, normalizing its first nonzero entry to 1. The code requires a unique normalized solution. For a proposed contact row $C$ put $v=4\mathbf1-C^T$. Require $l_j^Tv=c\lambda_j$ in mode 4, and zero in every other mode. Enumerate every residual vector of norm $-v^TRv$ subject to that constraint. For a pair require residual pairing $4-A_{ij}-v_i^TRv_j$.

To reduce equivalent lifts of $I,J$, the plane case uses all two-by-two matrices preserving the displayed form. The ternary case uses the simultaneous actions generated by
$$
(a,c,t)\longmapsto(a+\epsilon(t+4c),c,t+c),\qquad
(a,c,t)\longmapsto(a,c,-t).
$$
These preserve the form since $2\cdot4=1$ modulo seven, and both fix $(1,0,0)$. In mode 5 we also swap $a,c$ and use $(3a,5c,t)$. Retain the first ordered pair in each orbit. Completeness of a full orthogonal group presentation is unnecessary since every action used preserves all tests and fixes the old residual data.

## Search and terminal certificate

As in the linked two-star setup, the remaining common-neighbor counts with $n$ are exact quotas on the rows. Test closed-neighborhood counts and already saturated old pairs. New rows share $n$, so a nonedge may share at most one other old contact. The edge $UV$ may share none and neither endpoint may create a third closed-neighborhood hit for the other. After fixing $I,J$ filter the six remaining lists, then select $U,V$. Require a nonempty list for each singleton. Integer Schur elimination for the real projection tests positive semidefiniteness on the four-row prefix and again at each further depth. Skipping earlier pair or triple tests only enlarges the lists. No cutoff is used.

For $m=7$ the 240 new diagrams comprise 163 of rank 36 with square determinant and 77 of rank 35. There are 317 mode records.

| Mode | Lifts of individual rows | $I,J$ pairs | Depth 7 | Depth 8 | Passing lifts |
|---:|---:|---:|---:|---:|---:|
|2|21,635,367|24,895,970|377|49|49|
|4|10,251,808|12,709,157|80|3|3|
|5|10,941,007|419,653|31|2|2|
|Total|42,828,182|38,024,780|488|54|54|

The 54 lifts give **19 distinct labeled 47-site matrices** on 15 diagrams after dropping repeated residual coordinates. The [terminal file](leaves-m7.txt) gives every record, with multiplicities. Here is an exact check independent of the finite-field search.

Put $D=9M=27I-9A+J$. Any nonsingular principal submatrix of $D$ of size 44 has positive square determinant by the [rational discriminant argument](../2026-12-20-fano-projector-early-discriminants.md). Indeed $D$ is 63 times the rational projection, and the integral eigenspace has determinant $9\cdot7^{38}$. A rational basis change and the factor $63^{44}$ preserve square class. For a nonsingular block of size $k$ we report the determinant divided by $9^{k-1}$, also a square scaling. Divisibility follows by subtracting the first row from the others.

Fifteen records fail by a nonsquare determinant. Four have rank 43. Each needs a new site of labels $(2,1)$, since the fiber has size two and neither label belongs to the chosen centers. It must see one member of $Y_p$ and one of $Y_n$, by the common-neighbor count with each center. There are two coincident choices on their intersection, or $8\cdot8$ distinct choices away from it. Choose three $Z$ sites as well, giving $66\binom{15}3=30030$ choices. Discard old pair or closed-neighborhood excess and require each relation of the singular block to pair to zero with the new column. This follows from positive semidefiniteness. On adjoining the new site to a 43-site basis the determinant must be zero or a positive square.

| Diagram | Scaled determinant at rank 43 | Pair tests | Null relations | Nonnegative extension | Square or zero |
|---:|---:|---:|---:|---:|---:|
|33472|11,213,327,874|3,206|2,610|154|0|
|33472|35,596,352,036|3,078|2,498|265|0|
|33474|759,676,400|3,273|2,809|37|0|
|33497|13,080,417,504|3,181|1,548|170|0|

Thus every printed terminal fails. The rank-38 assumption enters the enumeration of the required stars. The determinant obstruction on a specified matrix also applies whenever the full eigenspace determinant is a square, as in the linked argument.

## Reproduction

Use Python 3.10 or later. The first command checks the terminal records using only the standard library. The second builds the C++17 program and repeats the full search for the 240 diagrams. A compiler with GCC/Clang bit builtins and signed 128-bit integers is required.

```sh
python3 terminal.py leaves-m7.txt
python3 verify.py --m 7 --jobs 6
```

On little-endian AArch64 the default filter handles 16 rows per batch. The modular sum before reduction is between 0 and 144. Multiplication by 183 modulo 256 maps multiples of seven into 0 through 20 and every other input to at least 37. This follows from $7\cdot183=1281$. Packed contact masks omit the common negative site and all other negative positions. In the $UV$ test neither row has an additional hit at $n$, because its positive label misses $n$ and it avoids both old duplicates. The fallback scalar filter computes the dot product and intersections directly. Add `--scalar` to use it on Arm as well. Scalar and vector counts were compared on diagram 33261 in both ternary modes and on the split-plane control 25634.

For manual partitioning, run `./stars START STOP STRIDE M` with zero-based indices, exclusive stop and desired internal edge count. Save stdout as `j.log` and stderr as `j.info` for each worker. The checker accepts a complete directory via `--input DIR`. Use `./stars --catalog` for the full index, mask and $m$ list. [The search table](proof-m7.txt) gives the counters after sorting by diagram and mode. Columns $U,V$ count candidates reached at the corresponding loops. The `core4` column counts retained four-row choices before the real four-row test and `dep4` counts those that passed. The remaining depth counters precede their respective real tests. Each terminal record names the index, mask, mode, multiplicity and eight old-contact masks, followed by the outcome and its exact integer data.
