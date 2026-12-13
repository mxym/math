# A signed six-cell test for type A at a Conway vertex

## Scope and geometry

In a hypothetical SRG$(99,14,1,2)$ let $o$ be a vertex. Its neighbourhood induces seven disjoint edges, giving seven lines (triangles) through $o$. A pair of these lines is clean if it belongs to an induced $3\times3$ rook graph (a grid). Here the target is the clean graph **exactly** of type A from [the four-type test](https://github.com/mxym/math/tree/d0a358415672bccab52b1cc1d4a2c55c4c3b4665/research/conway-99):
$$\{02,03,04,12,13,14,05,16\}.$$
There are no assumptions on automorphisms or the global number of grids.

Label the two parents on each axis $i$ by $p(i,0),p(i,1)$. Each vertex outside the root and its parents is a child of precisely two parents on different axes; each such pair of parents has a unique common neighbour other than the root. Thus a cell $ij$ has four children with indices $a+2b$ for the two signs in the stated order. A child has exactly one child neighbour for each sign on either of its own axes, and two per sign on each other axis, by applying the common-neighbour conditions to the respective parent.

As shown in [the earlier type D argument, §1](https://github.com/mxym/math/tree/c51cfc413047b689e8995078aeb3a781ee467591/research/conway-99), a dirty cell has at most two internal edges. Clean cells induce the square of one-bit flips. An outsider meets the associated grid exactly once, since pairs inside already attain their common-neighbour quotas and there are 90 outgoing edges for 90 outsiders. Consequently a different cell sharing an axis with a clean cell is anticomplete to it, and each site of a disjoint cell has one contact in it. The reverse projection for a dirty cell is not presumed.

## 1. Base without W

Use the same coordinates as in that D argument:
$$T=01,\ X=06,\ Z=15,\ A=05,\ C=16,\ W=56,\quad U_j=0j,\ V_j=1j\quad (j=2,3,4).$$
Here $A,C$ are cell names. The three indices $j$ are the tips. The base comprises only five cells $T,X,Z,A,C$ in that order. **Nothing in constructing this base assumes W is clean or dirty.**

The first three cells are dirty. At an $X$ site the two axis-0 neighbours are in $T\cup X$; the four axis-1 neighbours include one in each $V_j$ and none in $C$ by shared axis 6. Thus just one is in $T\cup Z$, forcing minimum internal degree one in $X$. The dirty bound forces a matching there, one $T$ contact per $X$ and no $X$–$Z$ edges. The internal matching, being XOR by a fixed mask, forces the sign on 0 of the $T$ contact in terms of the sign at $X$. Hence at any fixed $T$ all possible $X$ neighbours have the same sign on 0; there can be only one. This proves a perfect $T$–$X$ matching. Exchanging the hubs and exchanging 5 and 6 yields a perfect $T$–$Z$ matching and an internal matching on $Z$. Axis 0 at $T$ also gives an internal matching there. Finally $A$ and $C$ are clean disjoint cells and match perfectly.

The D generator ad.py and input ad.dat are reused unchanged, with SHA-256
~~~text
efb7164217a69d3978fac78bc0d40bde98a78ffb80b929a6b854dc456095c80c  ad.py
3593af7db2dd2f032f434d00f5fcafac2a5efbe9811c1be9a5c66f3b90ace476  ad.dat
~~~
The three masks $t,x,z$ on $T,X,Z$ satisfy $t_0=x_0$ and $t_1=z_0$, subscripts denoting low and high bits. In the matched permutations $j,k$ from $T$ to $X,Z$, respectively, $j(r)_0=r_0\oplus1\oplus x_0$ and $k(r)_0=r_1\oplus1\oplus z_0$. These follow from the opposite signs of the two neighbours using the shared axis. The third permutation matches $A$ to $C$. As in §2 of D, keep the lexicographically least records under independent sign flips on the four axes and simultaneous swaps $0\leftrightarrow1$, $5\leftrightarrow6$. This gives 172 records indexed **from zero**. No extra permutation to $W$ is generated.

Site 0 is the root, 1–8 the displayed parents for axes $0,1,5,6$ and $9,13,17,21,25$ the starts of the five cells. For the resulting 29-site adjacency $D$ the 64 outside children must use each site $i$ exactly $14-\deg_D(i)-6[i=0]$ times and each distinct pair $i,j$ exactly $2-D_{ij}-(D^2)_{ij}$ times: the other six vertices are the unshown parents, whose only contact to the chart is the root. A child's *trace* $S$ is the bit mask of its contacts to the 29 sites. Exclude negative demands, occurrences at zero demand, and traces meeting any closed chart neighbourhood in more than two sites by the common-neighbour constraints. With $h$ hidden parents the $|S|+h$ known neighbours contain precisely $e(S)$ edges since hidden parents are on distinct axes and see none of $S$. Thus $|S|+h-e(S)\le7$. Two traces cannot share three sites, nor share a pair whose remaining demand is below two. Each trace has at least three sites, so no two are identical.

## 2. Joint signed geometry

A $U_j$ site projects to its displayed 0-parent, to $C$ and to $Z$, one of each. Indeed its four axis-1 contacts include two disjoint $V$ projections, one $C$ and no $T$; all other displayed cells share axis 0. A $V_j$ similarly projects once each to its 1-parent, $A$ and $X$. Each $Z$ and $C$ projects once into each $U_j$ by cleanliness of $U_j$, so a block of four $U_j$ sites matches each of $Z,C$ by a permutation. Likewise each $V_j$ block matches both $X,A$. Within each block adjacency means sharing a sign; different $U$ blocks are mutually anticomplete and so are different $V$ blocks. Opposite-side blocks $U_j,V_k$ are anticomplete for $j=k$, perfectly matched for $j\ne k$.

**V blocks first.** Order each block by its $X$ position, enumerate all $A$ permutations and assignments of the two signs on axis 1 and the hidden tip giving all four possible sign pairs. Set the first hidden sign to zero by an independent sign flip of that tip. Choose three distinct blocks in decreasing catalogue index, possible by relabeling the three tips. No blocks can coincide since that would repeat traces. Apply the two-trace tests. For each $X,A$ site its residual pair demand with site 4 (the second sign on 1) is 1 or 2 and is met exclusively by $V$ traces. Thus among three blocks this is the required second-sign count. For a partial pair exclude both second at a site requiring one or both first at a site requiring two. Require bitwise XOR of all three second-sign masks to equal the mask of positions requiring one. Under the pair tests this gives exactly the required totals.

**U blocks against this same triple.** Code renames the three tips $0,1,2$ locally in the arrays of blocks. For tip $k$ enumerate one row at each of the four $Z$ sites. Choose a $C$ site, the visible 0-sign, the hidden sign (both allowed, since the $V$ blocks already fix the sign conventions), and which one site it meets on each of the two $V$ blocks of different tips. The following tests only charge actual already designated neighbours:
* The two matched $V$ signs on axis 1 must supply exactly $2-|S_U\cap N_D(4)|$ copies of the second sign. For each matched $V$, $2-|S_V\cap N_D(2)|$ is the required number of second 0-signs among the two matched $U$ sites. After charging this one, 0 or 1 must remain.
* The two matched $V$ points already share this $U$ row, hence their traces can intersect in at most one site. Each matched $V$ and the selected $C$ point likewise share this row. For any $X$ or $A$ site touched by either matched $V$, its common-neighbour count with this $U$ site includes the common base neighbours and all such matched $V$ sites touching it; require at most two.
* For a pair of $U$ sites from different blocks, count the shared trace sites plus a common matched $V$ when the two matches into the unique third block agree. Require at most two. When matched to the same $V$, if they share their $C$ or $Z$ label then this $V$ and that $C$ or $Z$ already have two common $U$ neighbours and cannot share any base neighbour.

For one block to be complete, the four $C$ sites, four sign pairs and both lists of four matched positions in the disjoint $V$ blocks must all be permutations. Each row is encoded with a bit in each of four 4-bit fields for those four labels. Pair the first two rows with disjoint labels; the last two must have disjoint labels and their union must be the bitwise complement in 16 bits. The lists at duplicate keys retain **every** row pair, not a representative.

**Joining the three U blocks.** Use an eight-bit mask for each block recording its second 0-sign positions on $Z,C$, and four-bit masks for those on the two matched $V$ blocks. The first eight positions have demands of 1 or 2 by the same parent argument as above. For each $V$ site the two relevant blocks have demand $2-|S_V\cap N_D(2)|$ in $\{0,1,2\}$. By the one-row feasibility check, a demand of 0 or 2 already forces both individual bits. It suffices to require their XOR to be the mask of demand-one positions. Join the first two $U$ blocks by this XOR against the third $V$ block, checking $Z,C$ upper and complementary capacities. Then the required key of the third $U$ block is entirely fixed by XOR on $Z,C$ and the other two $V$ blocks. Try every block with that key. All matches and tests keep the same coordinates throughout.

For caching, a signed row is assigned a serial number within one block of one fixed $V$ triple. At most $4\cdot8\cdot4^2\cdot2=1024$ row labels are tried per block. The three block pairs 01,02,12 always enter pairOne in that order and are keyed by the unique remaining tip and the two row serials. Caches are tagged by generation, changed once per joined $V$ triple. The row-pair bucket epoch changes even more often, once per block construction. There are at most $\binom{288}3$ triples per base and fewer than $3\cdot172\binom{288}3<2^{31}$ block epochs. Cache lookups never identify two different signed rows.

## 3. Child Gram matrix and rank

Let $P$ be the full adjacency. Since $P^2+P=12I+2J$, its nonprincipal eigenvalues are 3 and $-4$ with multiplicities 54 and 44 by order and trace. Thus $3I-P+J/9$ is positive semidefinite of rank 44. Orthogonally project away the root and the fourteen parents.

Here are the details. Eliminate the positive root pivot $28/9$ first. The new child block is $3I-P_{\rm child}+3J/28$, and the cross rows to the parents are $\mathbf1/7-h_u$, where $h_u$ is the two-parent indicator. The parent block is $3I-R-J/7$ with $R$ the seven disjoint parent swaps. This has kernel the constants, eigenvalue 2 on pair-constant zero-sum vectors, and 4 on pair-antisymmetric vectors. The cross rows are orthogonal to its kernel. For two children let $c$ be their number of common parent axes, $d$ their number of equal signed parents. The inner products of their pair-constant and pair-antisymmetric components are $c/2-2/7$ and $d-c/2$ respectively. Elimination of these 13 remaining directions therefore subtracts $c/8+d/4-1/7$. Multiplying the result by 8 gives
$$
 E_{uv}=24[u=v]-8P_{uv}+2-2d-c,\qquad E\succeq0,\qquad \operatorname{rank} E\le30.
$$
In particular the diagonal is 20. The same integer formula is applied to every selected child, including the undisplayed signed parents in $c,d$ even though the chart itself omits them.

The first 16 rows are the displayed children except sites $16,20,24,28$. Call this square block $G$. The checker uses integer row elimination with positive pivots and divides each changed row by its positive gcd. Every remaining diagonal pivot is the corresponding Schur pivot times a positive row factor. A negative pivot is impossible; a zero pivot is **retained as an open base chart** for the second program. Otherwise compute $Q=qG^{-1}$, $q$ a positive integer, checking $QG=qI$ and symmetry directly. Each additional row $a$ denotes its 16 cross entries. The scaled Schur entry of two additional children is
$$K_{uv}=qE_{uv}-a_u Q a_v^\top.$$
Require $K_{uu}\ge0$. For a $V$ block first use the three sites at matched $X$ positions $0,1,2$; require positive semidefiniteness as relaxed below on these rows for each block, each pair and the triple. For subsequent tests keep eight of the nine sites, deleting in the third block the first site whose displayed axis-1 sign differs from that of position 3. This is just a selection of rows; **no rank assumption on them is necessary**.

### 3.1 Outward integer elimination

Only the modulus stage uses the rank condition. To cheaply reject indefinite matrices, set $s=2^{19}$ and use integer approximations to $sK/q$. Initially each entry has rounding error less than one, then 20 is added to each diagonal. This includes entries computed by truncating first and then applying an exact integer multiple of $s$ for a sign or an edge. At most seventeen rows are considered at once. The error including the added diagonal is positive semidefinite by diagonal dominance, so this can only relax the true PSD test.

Check a pivot $p$ for nonnegativity and require every updated cross entry $u_i$ there to satisfy $u_i^2\le pD_{ii}$. For positive $p$ replace the exact update $D-uu^\top/p$ by
$$
 D_{ij}-\left\lfloor \frac{u_i\lfloor2^{38}/p\rfloor u_j}{2^{38}}\right\rfloor+20[i=j].
$$
Reducing the reciprocal first adds a nonnegative multiple of $uu^\top$. Entrywise rounding followed by diagonal compensation then adds another positive semidefinite matrix by the same error bound. At zero pivot the cross entries must vanish, so using zero reciprocal is safe. This proves the implication at every stage, not only at the first pivot. Negative right shifts use the arithmetic convention checked by the source.

The eight fixed $V$ rows are eliminated first. Their update coefficients may be cached independently of the $U$ rows. The routine for one appended row updates its own diagonal and cross entries at each step, saving the pivot cross entry in place. For a pair, use those saved entries for the mutual update and check the final two-by-two minor. For each $U$ block and each pair and triple of such blocks, use the first three $Z$ positions per block for the corresponding joint tests on three, six and nine rows after the $V$ updates. These are the same checks as on submatrices with the corresponding rows appended; no comparison of floating-point eigenvalues is used.

For arithmetic bounds, the exact row entries in elimination are restricted by assertions to absolute value at most $2^{61}$; differences of their products fit signed 128 bits. The inverse is checked with $|Q_{ij}|<2^{44},0<q<2^{47}$. All $|a_i|\le12$, so the 256-term inverse product is bounded by $256\cdot144\cdot2^{44}<2^{60}$. Multiplication by $s$ before division uses 128 bits. For rows passing the exact diagonal test, Cauchy on $Q$ gives $|a_uQa_v^\top|\le20q$. Initial approximate off-diagonals are therefore bounded by $40s+1$. Updated diagonals never exceed $20s+20\cdot20<21s$. At a pivot $p>0$, the checked Cauchy bounds imply $|u_i\lfloor2^{38}/p\rfloor u_j|\le21s\,2^{38}<2^{62}$, also safely bounding the running products. The single-factor intermediate $|u_i|\lfloor2^{38}/p\rfloor$ is bounded by the same expression. Even summing seventeen off-diagonal corrections each bounded by $21s+1$ leaves the squares within signed 64 bits.


### 3.2 Modular ranks

With the sixteen rows of $G$ independent, the integer Schur matrix $K$ on all additional rows has rank at most 14. Modulo $p=1\,000\,003$ (prime by trial division) its rank cannot increase. A rank above 14 suffices to reject a candidate; lower ranks do not certify extension.

The fast test takes eight $V$ rows as above, then the first three $U$ rows of each of the first two blocks and the first row of the last block. If the $V$ block of $K$ inverts modulo $p$, form the seven-by-seven Schur complement there. At a nonzero pivot $v$, replace the remaining block $D$ by $vD-uu^\top$ modulo $p$, where $u$ is the pivot cross column. This is a nonzero scalar multiple of the field Schur complement. Seven successful pivots prove rank at least $8+7=15$ for $K$. Multiplications use reduced residues and lengths at most eight in the modular dot products.

On any failed inversion or pivot, compute the rank directly on the full 17-row $K$ using field row elimination with row swaps, permitting empty pivot columns. These are the eight selected $V$ rows and the first three rows of all three $U$ blocks. The edge rule for cross entries is the recorded matching, and the hidden signs agree only if both the tip label and the sign agree. Every surviving rank at most 14 is sent to the second stage; no zero-residue inference is made in either stage. The first program returns exit 4 with handoff lines on standard error if there are any such survivors or any singular base records, and exit 0 otherwise.


## 4. Relaxed exact cover for every surviving case

Each open record lists the chart ID, scale $q$, modular rank, twelve pairs (trace, hidden sign) of $V$ sites in block order, eight selected $V$ masks, then twelve quadruples (trace, hidden sign, first matched position, second matched position) of $U$ sites. The matched positions are in the two other blocks, taken in increasing order of block index. A singular base record contains only that chart ID.

Program finish.cpp retains only the 24 visible $U,V$ masks for an open record; **release every constraint on their hidden signs, internal grouping and mutual matches**. For a singular base there is not even this mask restriction. In addition to $U,V$ as in §2, the possible traces are as follows. Write $t,x,z$ for contact counts to the three cells $T,X,Z$, and $L$ for a cell on two tips.

| Class | Parent axes in base | $A$ | $C$ | $t,x,z$ |
|:--|:--|:--:|:--:|:--|
| $5j$ | 5 | 0 | 1 | $(1,1,0)$ or $(0,2,1)$ |
| $6j$ | 6 | 1 | 0 | $(1,0,1)$ or $(0,1,2)$ |
| $W$ | 5 and 6 | 0 | 0 | $(1,0,0)$ or $(0,1,1)$ |
| $L$ | none | 1 | 1 | $(t,2-t,2-t)$ for $0\le t\le2$ |

For $5j$ exactly two $U$ and two $V$ projections are disjoint; $A$ shares an axis and $C$ is disjoint. Thus axis 0 gives $t+x=2$ and axis 1 gives $t+z=1$. Interchange for $6j$. For $W$, three $U$ and three $V$ projections are disjoint and $A,C$ share axes, so $t+x=t+z=1$. For $L$, the missing tip and the cells $A,C$ supply two on each hub, leaving $t+x=t+z=2$.

Enumerate all traces satisfying the table, including either sign of displayed parents. Meet every singleton and pair demand of §1 by distinct masks satisfying the tests there. Pick an unmet demand and partition by the first still-available mask used there. Hide the chosen mask, every mask at a just-saturated demand and masks sharing at least three sites with the chosen one. Abandon only when availability falls below a remaining demand. Restore for each next trial, keeping earlier first choices unavailable. The penalty changes only visitation order. No cutoff applies. Any completion would stop the second program with exit 4. Program replay.py checks the exact number and chart IDs of handoffs, the exit statuses and absence of covers.

## 5. Coordinate controls

For chart 18 three recorded assignments at the modular stage have a positive definite 31-row minor, so are explicitly **not** Gram models of the whole graph. Their diagnostic records use the same layout as an open case except for the tag first and the lower-rank marker 15 for a successful 15-row $K$ test. In control.py, reconstruct the actual chart, 24 additional positions, their signs and their edges. On the original integer Gram matrix, not the modular Schur implementation, compute the successive minors directly with fraction-free elimination. The three determinants modulo 1,000,003 are 331429, 410277 and 433916. Replace the last row and column by the previously unused fourth point in the first $V$ block. Its four rows now sum to zero; the first thirty rows remain positive definite. The new principal block thus has rank exactly 30 on distinct labels.

Chart 148 supplies a genuinely different positive control at the full local rank boundary. Of 1,065,194 final assignments, the fast nonzero test rejects 1,065,032. Of the remaining 162, direct modular elimination rejects 96 at rank 15 and four at rank 16; all 62 others, at rank 14, pass to the second program. The separate Python code on **all 44 local children** verifies that all 62 ordinary integer matrices are positive semidefinite of rank exactly 30. It uses simultaneous row and column swaps with fraction-free elimination; at a remaining zero diagonal block, PSD requires every entry to vanish. The second program receives all 62 cases, making 249,739 visits, at most 12,481 per case, with zero covers. No modular deficiency is used as a reason for rejection.

## 6. Short replay

Python 3.10+ and GNU C++17 with assertions. Use a fresh copy. The sample controls are not a full-domain result.

~~~sh
set -eu
python3 -B -S ad.py > generator.new
cmp generator.txt generator.new
g++ -O3 -march=native -std=c++17 A.cpp -o A
g++ -O3 -march=native -std=c++17 finish.cpp -o finish
./A 18 19 3 < ad.dat > out.new 2> control.new
cmp out.new controls-run.txt
cmp control.new controls.txt
python3 -B -S control.py control.new > check.new
cmp check.new controls-check.txt
python3 -B -S replay.py case 148 149
for ext in .txt .open .exit -check.txt -check.exit; do
    cmp "case$ext" "block-148$ext"
done
python3 -B -S control.py case.open > low.new
cmp low.new low-check.txt
~~~

The two integer arguments are a zero-based half-open interval. The optional diagnostics argument is only for the controls and is omitted in ordinary runs; standard error is then solely for handing off unresolved cases.

