# At 63 grids at most four lines can be unused

Let $\Gamma$ count induced three-by-three rook grids of an SRG$(99,14,1,2)$. A line is a triangle; its degree counts the grids on it. Let $Z$ count the lines in no grid.

**Theorem.** If $\Gamma=63$, then $Z\le4$.

Two additional pieces of information are kept on the **same** line. At crossings of two degree-three lines, the two line records must agree on both endpoint words, in reverse order. In addition, the three grids on the middle line of certain two-turn paths give unavoidable unused slots in the old capacity count. We apply both restrictions before pooling any counts. The result does not exclude 63 grids or decide graph existence.

## 1. Earlier inputs and the precise reduction

By the [weighted bound](https://github.com/mxym/math/commit/3e46b7dd73efc6d6c801f97b8644a284219c4851), $e+3Z\le17$ for $e=n_1-126\ge0$, where $n_1$ counts private (degree-one) lines. Suppose $Z=5$. By the [private-line theorem](https://github.com/mxym/math/commit/d18b5ac7c4f543fe0a849dc5953658cb475693d3), $e=0$. Each grid has one private line per direction, as recalled in the [source-target proof](https://github.com/mxym/math/commit/8a5f2a2365bd743b32057b4f74fd21d6380671da), §1. The clean graph on the seven axes at each point, joining lines occurring together in a grid, is triangle-free. Each edge determines a unique grid. Line degrees are among $0,1,2,3,4$. We **do not** require degree-four lines to be disjoint.

Use the 3,821-column system of that source-target proof through §3, not its three lower bounds. The earlier files pairs.py, target.py, priced.py and position.py are unchanged. In link.py the only modification adds a command-line switch to weaken one check for a control. The normal run retains the following facts.

* For each end $p$ of a degree-three line $j$, its word $w_p(j)$ lists in sorted order the degrees of its three clean neighbours, equivalently the perpendicular degrees at $p$ on the three grids on $j$. The label also records the maximum clean-neighbour overlap of $j$ with another non-neighbour axis (values below two pooled as zero), the number of axes giving overlap at least two, and the sorted degrees of witnesses attaining the maximum when it is at least two.
* On each actual degree-three line, gather the three labels, with multiplicity, as a **link**. Its three words must be the words of the physical line record. There is at most one overlap-three end by the [covered-ends theorem](https://github.com/mxym/math/commit/cce669ec6b6682e89c27d3b674f384032365a01d). In the presence of such an end any overlap-two end has a unique witness by [the direct-match theorem](https://github.com/mxym/math/commit/970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc) and the argument of the source-target proof, §1. Counting nonprivate entries across the three words also shows there is at most one such overlap-two end in this case.
* The 237 permitted link columns match the point-side axis labels and the physical line-side word multisets. The present proof uses these matching equations, not a supposition that any particular link occurs. In particular, there is **no** exclusion of the remaining perfect matching of hidden pairs and no additional ten-grid search.

## 2. Isolated starts with a degree-three middle line

Use the unmarked path arguments stated for 63 grids in the [six-unused-line analysis](https://github.com/mxym/math/commit/8dc9df24792f470fd6defdbe47abf2def954e0c7), §1, and the [private-line theorem](https://github.com/mxym/math/commit/d18b5ac7c4f543fe0a849dc5953658cb475693d3), §§1–3. We explain why the [reversal lemma](https://github.com/mxym/math/commit/92a692d), §§1–2, applies with a different middle degree. We use only the geometry of that lemma, including its earlier overlap and fold inputs, **not** an endpoint restriction from 64 grids.

For a high line $K$ (degree three or four), $T(K)$ counts old charges at pairs $(G,K)$ over starting grids $G$: meetings, parallel first steps, and terminal paths with successive turns parallel-parallel, parallel-perpendicular or perpendicular-parallel. There is at most one old charge at such a pair. A C* path
$$
                 G,i,E,j,P,K
$$
uses seams $i$ on $G,E$ and $j$ on $E,P$, with $K$ on $P$. Consecutive grids are distinct, and the two turns are perpendicular at **different** points $x=i\cap j$ and $y=j\cap K$. There is at most one conflict per such path, meaning another charge (old or C*) at the same pair. For the ordered core $(i,E,j,P,K)$ require both $i,K$ high. Let $i'$ be the perpendicular to $j$ at $x$ in $P$ and $k$ the perpendicular to $j$ at $y$ in $E$. With neighbourhoods in the respective clean graphs put
$$
 a=d_i-|N_x(i)\cap N_x(i')|,\qquad
 b=d_K-|N_y(K)\cap N_y(k)|.
$$
These are precisely the retained C+ choices in the forward and reverse directions. Indeed a grid on $i$ is specified by its perpendicular at $x$; remove the common neighbours with $i'$, which include $j$ and remove $E$. The opposite direction is identical with $y,k$ in place of $x,i'$.

A retained path having a conflict and its partner reverse as
$$
\begin{array}{lll}
G,i,E,j,P,K &\longrightarrow& Q,K,P,j,E,i,\\
G,i_0,R,a_0,Q,K &\longrightarrow& Q,a_0,R,i_0,G,i .
\end{array}
$$
Here the second arm has seams $i_0,a_0$, unrelated to the auxiliary perpendicular $i'$ above. The overlap lemmas give different starts and last grids for a retained conflict, and the unaligned five-grid cycle with at least four hinges. The turn table of the reversal lemma uses only these facts and leaves the second arm a terminal charge. Retention in reverse follows by the same argument: if $k$ and the other line at $y$ in $Q$ were clean neighbours, their grid would supply a second old charge or the forbidden fold with two C* paths and one old charge. The original reversal is recovered by reversing the unique conflict. Thus at most $b$ of the $a$ choices can have a conflict. This reasoning used existence of the two distinct grids $E,P$ on $j$, **not** that they exhaust its grids. The restriction to $d_j=2$ in the earlier numerical sum is not a hypothesis of the matching lemma.

Write $U_2(K)$ for the old sum of $(a-b)_+$ over ordered cores having middle degree two. For degree-three terminals $K$ now add the analogous sum $U_3(K)$ over cores of middle degree three. Isolated starts are counted only toward their **forward** terminal. Two different isolated paths cannot occupy the same $(G,K)$ since then each would have a conflict. A path determines its ordered core, in particular its middle line, so this is also true across the two sums. No isolated start can be an old charge. Therefore
$$
             \mathrm{single3}=
             3\sum_{d_K=3}\big(T(K)-63+U_2(K)+U_3(K)\big)\le0.       \tag{1}
$$
The only other upper row used by the final multiplier is the original **same4**, unchanged. That row uses $U_2$ only and concerns terminal degree four. In particular no new isolated path is charged in both rows.

## 3. A common order of the three grids

The following extension is implemented by colors.py. Fix a physical degree-three line $j$. Name its points $p=0,1,2$ ordered by their labels in the link, breaking ties arbitrarily. Name its three grids $E_0,E_1,E_2$ in **one order for the entire line**. At point $p$, let $i_{pa}$ be the perpendicular to $j$ in $E_a$. Record
$$
 X_{pa}=d_{i_{pa}},\qquad R_{pab}=|N_p(i_{pa})\cap N_p(i_{pb})|,\qquad
 D_{pa}=\begin{cases}w_p(i_{pa})&X_{pa}=3,\\
                       ()&\text{otherwise}.\end{cases}
$$
Here $N_p$ means the clean graph at the actual point of $j$, not the adjacency graph on 99 vertices. In particular $D_{pa}$ is the **whole word of the crossing line** at that point, not merely its degree in this grid.

For every retained clean graph and each degree-three axis, enumerate all six orders of its clean neighbours, keeping its entire $(X,R,D)$ together for that end label. Take the product of the three lists for a link. Sort the first point's degrees by permuting the grids; all its tied orders and all orders at the other two points are still tried. Every column $a$ must have one private perpendicular. For this single alignment define
$$
 H_3=\sum_{\substack{p\ne q,\ a\ne b\\X_{pa}\ge3,\ X_{qb}=3}}
        (X_{pa}-R_{pab}-X_{qb}+R_{qab})_+ .
$$
Each term is the difference from §2 for $i=i_{pa}$, $E=E_a$, $P=E_b$, $K=i_{qb}$. Both the point pair and grid pair are **ordered**. Equal local data do not identify two physical positions. This enumerates the cores at $j$ exactly once. Add $3H_3$ to (1); a diagnostic $H_4$ with $X_{qb}=4$ is not used in any row.

Let $z_a$ be the sorted triple of $X_{pa}$ down column $a$, and write $W$ for the multiset of the three endpoint words. The alignment consumes its link and one physical degree-three line record with sorted perpendicular triples $\{z_a\}$ and endpoint words $W$. Each such record supplies one ticket; line records with a nonstandard number of private perpendiculars cannot occur and need not supply one. The alignment also issues a ticket for each $a$ with a degree-three crossing. The key is
$$
 \Big(z_a,\ \operatorname{sort}\{(w_p(j),D_{pa}): X_{pa}=3\}\Big).       \tag{2}
$$
Here and below braces denote multisets. Repeated entries are retained, including equal tickets from different grids on the same line. Only after these computations may alignments of the same link with identical totals and sorted ticket lists (including empty lists for the physical-line triples) be merged. We obtain 298 alignment columns.

## 4. Matching the two descriptions of a crossing

A grid having degree-three lines in both directions has sorted row degrees $Y$ and sorted column degrees $X$, say. The script recovers those from one of its shared-line slots: $X$ is the perpendicular triple and $Y$ consists of the chosen degree, its shared parallel and the private line. This fixes a coordinate direction without constraining the graph.

Put $a=m_3(Y)$ and $b=m_3(X)$. Each degree-three row supplies a ticket (2) with key beginning $X$ and containing $b$ ordered word pairs. The $a$ rows thus give an $a$-by-$b$ matrix of ordered word pairs. At a cell if the row contribution reads $(u,v)$, then the column contribution is necessarily $(v,u)$, because the actual row and column meet at **the same point of the same grid**. Thus the column tickets begin with $Y$ and are obtained by transposing the matrix, swapping each pair, and sorting within each column. Every degree-three crossing is handled once from each side, not paired independently with a crossing in another grid.

Enumerate every multiset of $a$ available row tickets for $X$, with repetitions. List the rows in sorted order, trying **all** permutations of the $b$ entries of each. Retain the derived column tickets whenever each is available for $Y$. A grid column consumes one original grid and both lists of tickets, counting two identical tickets twice. The sorting loses only the names of the degree-three rows and columns; even when degrees or words repeat, a real grid has a registration in this enumeration. No grid having no such crossing needs a ticket. The relevant original grid indices and numbers of columns are $84:6$, $88:11$, $91:3$, $99:42$, giving 62 additional columns.

## 5. Exact proof and control

There are $3821+298+62=4181$ nonnegative columns and 5,576 equalities. For the system $Aw=b$ on equality rows and $Aw\le b$ on upper rows, dual.json gives 1,181 nonzero integer multipliers $y$, signed on equalities and zero on unused rows. The two upper multipliers are $100000000$ on (1) and $235135268$ on same4. Direct integer arithmetic gives
$$
 \min_j(A^\top y)_j=909,\qquad y^\top b=-7199211891.
$$
This contradicts $0\le y^\top Aw\le y^\top b$. Removing the new isolation terms gives 44 negative column sums with these multipliers. Dropping the crossing-ticket and grid-color multipliers gives three. These diagnostics concern the given certificate only.

With **only** the target-witness uniqueness check of link.py disabled, the same generator gives 4,309 columns and 5,596 equalities. A positive control on 180 columns has integral counts, four F points, eight degree-four lines, and zero residual on both capacity rows. It passes all 15 upper bounds of that weakened model and uses six links violating the actual uniqueness condition. This is a control of a counting relaxation, not a graph.

Replay with Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp strict.out actual.out
python3 -B -S check.py weak > control.out
cmp weak.out control.out
~~~

The optional discover.py uses SciPy and overwrites files. Its bounded search for a control need not return the same vector. Neither the integer proof nor the control checker requires an optimizer.
