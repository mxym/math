# A clean four-clique is impossible; at most twelve grids pass through any vertex

Let $G$ be a hypothetical strongly regular graph with parameters $(99,14,1,2)$. A **grid** is an induced $3$-by-$3$ rook graph. Fix an arbitrary **root** $o$. Its neighbourhood is a matching of seven edges, called **axes**, since each neighbour has precisely one common neighbour with $o$. Use the two signs on an axis to label its endpoints. Each of the 84 vertices off the closed neighbourhood has two signed parents in that neighbourhood. They lie on distinct axes since a matched pair already has $o$ as its one common neighbour. Conversely, signed parents on distinct axes have precisely one further common neighbour besides $o$. Thus each pair of axes $e$ gives a cell $C_e$ with four sites, labeled by their two signs.

Call $e$ **clean** if $S_e$, consisting of $C_e$, its four parents and $o$, induces a grid; otherwise call $e$ dirty. Clean pairs are exactly grids at $o$: in a grid the two lines through $o$ specify the two axes and the four remaining sites are forced. A clean cell has the square edges flipping one sign. The clean graph has the seven axes as vertices and the clean pairs as edges.

**Theorem.** At every root the clean graph contains no $K_4$, and it has at most **twelve** edges. No automorphism, Seidel-rank, prism-coverage or wing-size condition is imposed. The second conclusion uses more than the first: an extra Gram argument rules out the remaining dense $K_4$-free possibilities. This improves the [thirteen-grid bound](triangle-wing-thirteen-grid-bound.md) but is not a proof of nonexistence.

## 1. Cell identities

We include the facts from [the split-axis chart](big-triangle-wing.md) needed here. Each outside vertex sees any given grid exactly once. Indeed each pair in the grid already has all its allowed common neighbours inside it, and there are $9(14-4)=90$ outgoing edges to 90 sites. Thus a site in another cell sharing an axis with a clean cell has no neighbour in that clean cell (it sees a parent). A site in a cell disjoint in axes has exactly one neighbour in that clean cell. Between two disjoint clean cells this is a perfect matching.

A site $x$ on an axis $a$ (that is, in a cell involving $a$) has exactly two neighbours among cell sites on $a$, one of each $a$-sign. The same sign comes from the triangle on its parent edge. For the other sign, its own parent is already one common neighbour with the opposite parent. Consequently own-cell degree is at most two. Degree two requires both single-sign flips: the double flip would use both opposite-sign slots, and a second neighbour could not agree on both signs. In particular the own-edge count $m_e$ is at most four, with four equivalent to cleanness.

Write $A$ for adjacency, $J$ for the all-ones matrix, and set
$$
M=3I-A+J/9,\qquad v_e=-M{\bf1}_{S_e}.
$$
The identity $A^2+A=12I+2J$ gives $M^2=7M$, $M{\bf1}=0$, $Av_e=-4v_e$. These integral fields vanish on the root and all parents. With $d_e(x)=|N(x)\cap C_e|$ their values at a cell site $x\in C_s$ are
$$
v_e(x)=
\begin{cases}
d_e(x)-2 & e=s,\\
d_e(x) & |e\cap s|=1,\\
d_e(x)-1 & e\cap s=\varnothing .
\end{cases}
$$
In particular
$$
v_e\cdot v_f=-7\sum_{x\in C_e}v_f(x),\qquad
\|v_e\|^2=14(4-m_e).
$$
For each axis $a$, $\sum_{e\ni a}v_e=0$. At a site on $a$ this uses the two contacts above. A site not on $a$ has two common neighbours with each signed parent on $a$, all four among cells on $a$; the four disjoint-axis corrections cancel them.

We recall why $m_e=3$ is impossible. The resulting norm-14 field $v$ would have only unit nonzero entries. Otherwise orient it to have $v_i\ge2$ and subtract $(3I-A){\bf e}_i$; the result has coordinate sum 11 but squared norm $14+23-14v_i\le9$, impossible for integral entries. Thus there are seven sites of each sign. Each positive site has at least four negative neighbours, so these positive sites already account for $7\binom42=42$ common-neighbour incidences of negative pairs, their full allowance. The own cell has no isolated sites, since that would give value $-2$. Its three edges must form a path; the two degree-two sites have both flips, so the endpoints of the missing flip are negative and have a common parent outside the positive sites, a contradiction.

## 2. A complementary twelve-site graph

Suppose four axes $U$ form a clean $K_4$. Write $V=\{c,d,h\}$ for the other three axes. Denote by $L$ the 24 sites in the six $U$-cells, by $B$ the twelve sites in $C_{cd},C_{ch},C_{dh}$, and call the other 48 cell sites cross sites. Summing the zero field sums on the axes of $U$ and subtracting those on the axes of $V$ cancels every cross pair. Hence
$$
\sum_{e\subseteq V}v_e=\sum_{e\subseteq U}v_e=0
$$
where only pairs are summed. Evaluating this identity shows:

* each site in $B$ has exactly two neighbours in $B$;
* each site in $L$ has exactly three neighbours in $B$;
* each cross site has exactly one neighbour in $B$.

Also each $y\in B$ sees exactly one site in each of the six clean $U$-cells. Thus the four neighbourhoods in $B$ of the sites of any one $U$-cell partition $B$ into four triples.

There cannot be exactly two clean $V$-cells: their two fields vanish, so the last field vanishes too and its own-edge count is four. This leaves all three clean, just $C_{dh}$ clean up to relabeling, or none clean.

The [finite verifier](clean_k4.cpp) enumerates the labeled 2-regular graphs on $B$ as follows. Put in the prescribed clean squares, and complete each remaining site in order by larger neighbours, chosen in increasing order and respecting both degree limits. Cap each dirty cell at two internal edges. Whenever both neighbours of a site are now known, require opposite signs if both involve the same axis of the site, and both flips if both are in its own cell. These are necessary by Section 1. Retain lexicographically minimal adjacency-row masks under permutations of $V$ and independent flips of its three signs, preserving the distinguished clean cell in the one-clean case. For distinct $y,z\in B$, let
$$
c(y,z)=2-{\bf1}_{y\sim z}-|N_B(y)\cap N_B(z)|-|\operatorname{par}(y)\cap\operatorname{par}(z)|.
$$
Reject negative values. This is precisely the required number of triples containing $y,z$ among the 24 triples of $L$: cross sites cannot supply two contacts into $B$.

## 3. Pairing opposite cells

The six $U$-cells split naturally into three pairs on disjoint axes. In one such pair label the sites $p_0,\ldots,p_3$ and their respective matched neighbours $q_0,\ldots,q_3$. Write $P_t,Q_t$ for their triples in $B$. On these four labels the antipodal maps of the two squares have the form $t\mapsto t\mathbin{\rm xor}D$ and $t\mapsto t\mathbin{\rm xor}E$ with $D,E\in\{1,2,3\}$, since these are the three fixed-point-free involutions. Below write $t\oplus D$ for xor.

The following is the principal reduction:
$$
|P_t\cap Q_s|={\bf1}_{s=t}+{\bf1}_{s=t\oplus D}+{\bf1}_{s=t\oplus E}.
$$
Indeed $p_t,q_s$ have no common parent. No other $U$-cell is disjoint from both of their axis pairs, and a cross cell touches at least one of the two. Their only possible common neighbours outside $B$ are $p_s$ when adjacent to $p_t$, and $q_t$ when adjacent to $q_s$. Subtract these contributions from $2-{\bf1}_{s=t}$ to obtain the formula.

For a fixed graph on $B$ the enumeration is as follows.

1. Allow a triple only if all its pairs have positive $c$, if it contains at most two sites with any given signed parent, and if it spans at most one edge of $B$. Three sites with the same parent would give three common neighbours of that parent and the triple's site. Two edges in a triple would give a site adjacent to two others in the triple, contradicting the one-common-neighbour limit on its edge to the triple's site.
2. Enumerate all partitions $(P_t)$ into allowed triples by always taking the least uncovered site in the next triple. This only numbers the first square; the matching then fixes the numbering of the second. Try all $D,E$. Distribute the three sites of $P_t$ to $Q$-indices by all distinct permutations of the multiset $(t,t\oplus D,t\oplus E)$. This gives all candidates for the displayed intersection table, with three sites in every $Q_s$.
3. Require each $Q_s$ to be allowed, and every pair used in both partitions to have capacity two. For the pair $p_t,y$ with $y\in B$, impose
$$
{\bf1}_{y\in P_t}+|N_B(y)\cap P_t|+
{\bf1}_{y\notin P_t\cup P_{t\oplus D}}+{\bf1}_{y\in Q_t}\le2.
$$
The first term debits adjacency; the rest count common neighbours in $B$, in the first square, and at $q_t$. The first three terms determine the available indices for $y$ before distributing the triples. Apply the same test with $P,D$ and $Q,E$ exchanged.
4. Record each surviving pair of packets by its vector of 66 pair-use counts in $B$. Look for three such records summing exactly to $c$. The code packs 17 base-eight digits per unsigned word (the last word is shorter); no digit exceeds six in a three-record sum. Complement lookup is exact including comparison of all four words, not a comparison of hashes. Valid sums never require underflow. Records may repeat. Order them nondecreasingly: distinguish one axis in $U$ and call its three incident cells the $P$ cells. Permuting the remaining three axes permutes the three records arbitrarily. Both orientations of a record are covered by the independent first-partition enumeration.

## 4. Signing and the final support test

For a surviving triple of records label the $P$ edges $01,02,03$ and their opposite $Q$ edges $23,13,12$, respectively. At each axis of $U$ choose signs on each of the three incident squares, opposite on antipodal vertices. Flip the whole axis if necessary to fix the sign of site zero at the first incident square. Two sites in cells sharing this axis are nonadjacent; their triple overlap plus one for equal signs cannot exceed two. For every $y\in B$ its three neighbours in these squares cannot all have the same sign: otherwise $y$ and that signed parent would have three common neighbours. This is the separate star test. When joining choices for the four axes, each square must use all four sign pairs, tested by Hamming distance two between its two sign columns. This enumerates every consistent labeling because opposite signs on antipodes already give two pluses and two minuses in each column.

Finally take the three $U$-cells $X,Y,Z$ on any three axes, and let $i$ be the omitted axis of $U$. For $x,y$ in two different cells let $r(x,y)$ be two minus the overlap of their triples minus the indicator of shared sign on their common axis. These sites are nonadjacent. No $U$-cell can supply an additional common neighbour: a cell disjoint from both would need two omitted axes. The only remaining common neighbours are cross sites on $i$, each of which sees one point in each of $X,Y,Z$. Distinct such sites supplying $x,y$ must have different contacts in $Z$, since otherwise they would have three common neighbours. Hence
$$
r(x,y)\le \#\{z\in Z:r(x,z)>0,\ r(y,z)>0\}.
$$
Test all choices of omitted axis and all three choices of the paired cells. This extends the [earlier support obstruction](clean-k4-k3-disjoint.md) without requiring all three complementary cells to be clean.

## 5. First enumeration results

Use `g++ -O3 -std=c++17 clean_k4.cpp -o clean_k4 && ./clean_k4`. The raw column counts completions before symmetry and the $c\ge0$ test. The canonical column counts representatives passing both. Partitions and opposite pairs are summed over these representatives. A star pass counts a three-record join admitting at least one local choice at each of the four axes. Sign and support passes count simultaneous signed charts, not isomorphism types.

| Clean cells in $V$ | Raw | Canonical | First partitions | Opposite pairs | Complete joins | Star pass | Sign pass | Support pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All (class 0) | 1 | 1 | 576 | 7,776 | 2,240 | 1,024 | 768 | 0 |
| One (class 1) | 132 | 23 | 16,788 | 61,856 | 832 | 32 | 0 | 0 |
| None (class 2) | 579,408 | 10,415 | 14,148,447 | 4,805,842 | 0 | 0 | 0 | 0 |

Thus the all-dirty complement fails already at the pair-use equation. The one-clean complement fails by consistent signing. The all-clean complement reaches the support test but never passes. This proves the $K_4$ exclusion.

## 6. From the forbidden clique to twelve grids

The [second verifier](grid_bound_12.py) is independent of the first code except for the proved $K_4$ exclusion. Suppose at least thirteen pairs are clean and write $F$ for the dirty pairs, with $d=|F|\le8$. Each four-set of axes must contain a pair from $F$. No axis has dirty degree one by the zero field sum and nonzero dirty fields. We take all such $d$-edge graphs, sorting degrees nonincreasingly and removing duplicates by all seven-axis permutations.

Every cell site $x\in C_s$ has an integral row $z=(v_e(x))_{e\in F}$ in the kernel of the unsigned axis-edge incidence matrix of $F$. The following coordinate ranges suffice:
$$
\begin{array}{c|c}
\text{position of } e &z_e\\ \hline
e=s & -2,\ldots,0\\
|e\cap s|=1,\ s\in F & 0,\ldots,2\\
|e\cap s|=1,\ s\notin F & 0\\
e\cap s=\varnothing & -1,\ldots,3
\end{array}
$$
The second row uses the two contacts on a shared axis; the third uses cleanness of the source cell. The program takes rational reduced row echelon form, tries all values from $-2$ to 3 on each free coordinate, and retains integral rows satisfying the table.

For each $s$ group all unordered multisets of four such rows by their negative sum $t_s$. By Section 1, $t_s=0$ on clean cells, while on dirty cells these vectors must be the rows of the symmetric matrix $H=(v_e\cdot v_f/7)_{e,f\in F}$. Its diagonal entries are $4,6,8$. Reject the own-column list $(-2,-2,0,0)$, which would give the impossible simple degree list $(0,0,2,2)$ on four sites. Join the row keys under symmetry. Finally for each column $e$ require
$$
7H_{ee}\le \sum_s \max_{\text{four rows with prescribed key at }s}\sum_{x\in C_s}z_e(x)^2.
$$
The left side is the actual squared norm, supported on cell sites, so the independent local maxima can only overestimate the available sum.

Run `python3 grid_bound_12.py`. There are no candidate dirty graphs for $d\le5$, and $1,3,10$ representatives for $d=6,7,8$ respectively. Only two symmetric tables occur, both at $d=8$. Their failures are:

| Dirty edges | Column | Required squared norm | Upper estimate |
|---|---|---:|---:|
| 01 02 03 12 13 24 35 45 | 01 | 28 | 26 |
| 01 02 04 13 14 23 25 35 | 02 | 56 | 52 |

This proves the claimed local bound. Both programs use only integer or rational calculations. See the [terminal counts](grid-bound-12-run.txt). The argument does not decide whether any surviving local pattern extends to a graph.
