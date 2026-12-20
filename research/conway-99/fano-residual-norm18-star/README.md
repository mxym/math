# A forced common low contact at residual norm 18

Zhang, Yongxian · 20 December 2026

**Conditional theorem.** Use the setup of the [rank-free residual norm-18 note](../progress/2026-12-20-fano-residual-norm18.md). Suppose the two distinguished pairs of signed Fano sites have exactly two edges between them, and the two edges have a common endpoint. Then the two exceptional sites $B$ in the 70-set have a common neighbor in $Z_1$. Equivalently their total incidence with $Z_1$ is at least four.

This is a computer-assisted local exclusion for a hypothetical SRG$(99,14,1,2)$. It uses no symmetry assumption on the graph and no finite-field rank. It does not exclude a residual norm-18 vector in general.

**Further consequences in both two-edge orbits.** The exceptional sites share [at most one low contact](star-five.md) and in fact [at most one contact in the entire zero set](shared-mixed.md). In the common-endpoint case that one contact is forced and is low. Also both exceptional sites [avoid all four distinguished signed labels](high-labels.md).

## Notation and counts

The two signed Fano shores are $P,N$. Their incidence is $F(p,n)$, the binary dot product in three coordinates with the zero label omitted. Write $Z=Z_1\sqcup Z_2$ for the 15 sites with no signed neighbors, of exterior heights one and two respectively. They have sizes 3 and 12. Let $H=P_2\cup N_2$ be the four height-two sites of the signed shores. Write $T$ for the union of the two nine-sets of the residual field. The other members of $Y$ split into $B,O,W$ of exterior heights $2,1,0$ and sizes $2,41,9$, respectively.

For $y\in Y$ write $a_y,\ell_y,v_y$ for its numbers of neighbors in $H,Z_1,B$. For a signed vertex $i$ put $k_i=|N(i)\cap H|$, using $N(i)$ for a neighborhood. For $y$ with signed labels $p,n$ put $k_y=k_p+k_n$. Set $b=1_T+2\cdot1_W-2\cdot1_B$ and $d_y=\ell_y-a_y+b_y$. The linked note gives

$$
\sum_Y\binom{d_y}2=3,\qquad d_y\in\{-1,0,1,2\},\qquad
\sum_{u\in Y\cap N(y)}d_u=4-3d_y+k_y-b_y,\qquad d_t=v_t\ (t\in T).
$$

The symbol $\binom{j}2$ means $j(j-1)/2$, including for negative $j$. On a signed fiber $i$ one has

$$\sum_{y\in Y\cap N(i)}d_y=2+3k_i-2[i\in H].$$

Indeed that sum has a low-$Z$ contribution of 6 and a signed subtraction of $10[i\in H]+4-k_i$. The contribution of $b$ is $2h_i+2w_i-2v_i$, where $w_i=|N(i)\cap W|$.

For $x\notin T$, summing the exterior heights at its exterior neighbors gives $18-5h_x$ by the same note. Subtracting $14-2h_x$ shows

$$w_x=|N(x)\cap(H\cup Z_2\cup B)|+3h_x-4.$$

Consequently $w_i=3[i\in H]+k_i-1+v_i$ on signed vertices. Every low $z$ sees at least one $B$ and has $w_z=v_z-1$. A high $z$ has $w_z=v_z+2$. On $B,O,W$ the counts $w_x$ are respectively $3-d_x+v_x,2-d_x+v_x,1-d_x+v_x$. No $W$ sees $T$. Every $t\in T$ sees exactly four members of $H\cup Z_2\cup B$.

## Exact screening with the residual projection

Write $L$ for the integral positive semidefinite matrix from the [residual lattice calculation](../progress/2026-12-20-fano-rank16-residual-lattice.md). Its $(i,j)$ entry is

$$63[i=j]-21[i\sim j]+12-7t_{ij}-9q_{ij}-3\big(F(p_i,n_j)+F(p_j,n_i)\big),$$

where $t_{ij}$ is their common $Z$ count and $q_{ij}$ is their common signed label count. Thus the diagonal is $36-6F(p_i,n_i)$. Summing over $j\in T$ gives

$$\omega_i=(L1_T)_i=6+14d_i-4a_i-6k_i+7b_i.$$

Indeed the sums of $t_{ij},q_{ij}$ and the two $F$ terms are $12-2\ell_i,4+2a_i,16+2k_i$ respectively. The adjacency term counts $4,4,2,0$ on $T,B,O,W$, respectively. Summing once more uses $\sum_T d=8$, $\sum_T a=16$, $\sum_T k=32+4e$ with $e=2$, so $1_T^TL1_T=42$.

Therefore $42L-\omega\omega^T$ is positive semidefinite. The generator tests its two-by-two principal block on $B$. The search tests the diagonal on $W$. Its early test with $\ell=0$ is safe since increasing $\ell$ increases $\omega$ and the lower endpoint is at least $-12$, too small in absolute value to violate the diagonal bound when negative.

## The 28 known sites

Choose $P_2=\{1,2\}$. In the common-endpoint case take $N_2=\{1,5\}$. The generator enumerates the 168 invertible binary maps acting dually on the two shores, also permitting interchange of the shores. It checks that each ordered pair of distinguished pairs with $e=2$ belongs to exactly one of the two orbits, represented by $N_2=\{1,2\}$ and $\{1,5\}$. These changes of labels need not extend to automorphisms of the sought graph.

A signature specifies the two signed labels and low-$Z$ count for each member of $B$, their common high-$Z$ count, and their adjacency. The low-$Z$ sets cover all three low sites. Their intersection size is thus the sum of their sizes minus three. These data fix their $Z$ contacts up to permutations inside $Z_1,Z_2$. The generator uses the stabilizer of the distinguished pairs and interchange of $B$. It checks the counts above, nonnegative remaining degrees, cell multiplicities $2-F(p,n)$, and that the two $B$ sites have at most $2-[B_0\sim B_1]$ assigned common neighbors.

To contradict the theorem suppose the low counts sum to three. Define

$$K=P\cup N\cup Z_1\cup B\cup W,\qquad C=H\cup B,\qquad D=Z_1\cup W.$$

First enumerate the nine members of $W$ by their ordered label pairs with the $w_i$ margins, using cell capacities after $B$. Then assign their two $B$ contact bits. Order by the two labels and the two-bit mask. Two $W$ with identical labels cannot also share one $B$, since that gives three common neighbors. Here all low sites have $w_z=0$. Enumerate simple graphs on $W$ of the specified degrees, processing the first unfinished vertex and its later neighbors in increasing order. At every addition check affected off-diagonal entries of $X^2+X$ are at most two, where $X$ is the adjacency already specified.

The following extra tests only remove impossible choices.

* If the unspent $\binom d2$ budget after $W,B$ is $E$, any remaining $r$ terms sum to a number between $-E$ and $r+E$. For each $B$ subtract the known $B,W$ contributions from its $Y$-neighbor sum. Four neighbors in $T$ have $d\ge1$, so the result is at least $4-E$ and at most $4+|N(B_i)\cap O|+E$. For a $W$, only $O$ remains after subtracting $B,W$. Before $W$ edges are inserted, the missing $W$ contributions are nonnegative. For a signed fiber $i$, the $T$ contribution is the number of paths from $i$ through $T$ to $B$. This is bounded by the outstanding common-neighbor counts for the two $B$ sites. Also $i$ has exactly $2h_i$ neighbors in $T$.
* For known distinct $i,j$ set $Q_{ij}=2-X_{ij}-(X^2)_{ij}$. This counts their still missing common neighbors. For $w\in W$ and signed $i$, the missing neighbors all lie in $O$, so $0\le Q_{wi}\le o_i=|N(i)\cap O|$. For $b\in B$, $Q_{wb}\le o_b+3-\ell_b$ as its high-$Z$ neighbors could also contribute.
* Two distinct $w,w'\in W$ must have at least $\sum_{i\in P}\max(0,Q_{wi}+Q_{w'i}-o_i)$ common neighbors through $O$, by intersection in the disjoint signed fibers. Compare to $Q_{ww'}$ and do the same on $N$.

The code keeps the high-$Z$ contacts of $B$ available during the first steps. When passing to $K$, it restores their common high-$Z$ count in the $B_0,B_1$ entry of $Q$.

## Covering the remaining pair counts

The following reduction avoids constructing the graph on the remaining 71 sites. For each of these sites $u$, record only $M_u=N(u)\cap(C\cup D)$ and put $k=|M_u\cap C|$. The preceding counts imply

| Type of $u$ | Number in $D$ | Additional restrictions |
|---|---|---|
| $T$ | $k-1$ | All in $Z_1$ |
| $O$ | $k+2$ | $d_u=\ell_u-a_u$ |
| $Z_2$ | $k+2$ | All in $W$, no contact in $H$ |

For each generated $T$ or $O$ row, the program checks that at least one pair of signed labels agrees with its $H$ part. Append the proposed labels to the row to obtain its full contact set $R$ in $K$. All pairs in $R$ must have positive $Q$. In addition $|R\cap(\{i\}\cup N_K(i))|\le2$ for every $i\in K$, by the common-neighbor equation at $u,i$. Apply the latter test also to each $Z_2$ row. The labels can then be forgotten. No consistency of these extra labels between distinct rows is needed for this exclusion.

The target multiplicity of each unordered pair of $C\cup D$ in the rows is exactly $Q_{ij}$. At every $c\in C$ the row counts by type are fixed. There are four $T$, the previously computed $o_c$ members of $O$, and either zero high $Z$ if $c\in H$ or $3-\ell_c$ if $c\in B$. The number of high $Z$ rows containing both $B$ is specified. Each low $z$ belongs to two $T$ rows. The cost of each $T,O$ row is $\binom{d_u}2$. Any two rows intersect in at most two sites.

1. Branch on an outstanding pair in $C$. This generates every row with $k\ge2$ that is needed in a cover. If the pair needs two rows, enumerate their masks in strict order. Each such mask has size at least three and so cannot repeat. The remaining $T$ incidences on $Z_1$ cannot exceed the remaining pair multiplicity inside $C$, since $k-1\le\binom{k}2$. At equality every row covering a remaining pair must be a $T$ row with $k=2$.
2. With no such pairs left, all remaining $T$ rows consist of a single $c\in C$. Test for their availability. The other remaining rows meeting $C$ have one $c$ and three sites in $D$, so the remaining multiplicity from $c$ to $D$ must be three times their number. Choose a required pair $c,d$ and branch on these triples, again ordering the two rows if the pair has multiplicity two.
3. Every residual pair in $D$ now needs one row with $k=0$. Such rows spend one unit of the budget exactly on pairs wholly in $Z_1$. Compare their count with the unspent budget. No further tests are necessary here.

All submitted tests are necessary. Allowing extra completions by dropping constraints is safe because the final number of covers is zero.

## Replay

Use Python 3.10 or later with its standard library and a GCC or Clang C++17 compiler.

~~~sh
python3 signatures.py
c++ -std=c++17 -O3 search.cpp -o search
./search
./search --reverse
~~~

The generator outputs all 368 screened two-edge signatures. The checker selects the 42 signatures in the scope of this theorem. Both orders reach 172,830 charts and zero covers. Their first-stage pair searches visit 211,500,268 and 202,766,549 nodes respectively. The two orders change pivot tie-breaking and reverse the order of candidate masks. They share all mathematical tests.

Columns of the replay files count signed-label assignments, assignments including $B$, low-$Z$ and degree checks, graphs on $W$, surviving charts, completions of the $C,C$ pair stage before the last checks, charts admitting a cover, and first-stage recursive calls. These intermediate counts refer to branches of the given enumeration. They make no claim that all charts are nonisomorphic.

The default checker stops at this necessary cover. The optional C++ library interface (`C99_STAR_LIBRARY`) records the types of chosen rows and permits a further predicate at a complete cover. It has no effect on the standalone search. The cover stack and demand indices have explicit bounds checks. A failure aborts the check.

The [disjoint-pair extension](matching-five.md) treats signatures 108 through 144. It completes all the missing signed labels before testing the remaining adjacency equations.
