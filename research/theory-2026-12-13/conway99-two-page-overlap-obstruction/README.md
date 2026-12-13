# A two-page obstruction, and exactly 126 private lines when four lines are unused

Let $\Gamma$ count induced $3\times3$ rook grids in a hypothetical SRG$(99,14,1,2)$. A **line** is a triangle; its degree counts its grids. At a point $x$ the seven incident lines are axes of the clean graph; two are joined if some grid contains both.

**Two-page theorem.** Take any two distinct grids $G_0,G_1$ on a line $L=xyz$. Write $X_i,Y_i,Z_i$ for the lines perpendicular to $L$ in $G_i$ at $x,y,z$. Put
$$
              c_x=|N_x(X_0)\cap N_x(X_1)|,
$$
where $N_x$ is the clean neighbourhood, and define $c_y,c_z$ similarly. These counts include $L$. It is impossible that $c_x\ge3$ and $c_y\ge2$. The order of the three points is arbitrary. There is no restriction on $\Gamma$, marks, or additional grids through $L$ in this theorem.

**Application.** If $\Gamma=63$ and $Z=n_0=4$ lines are unused, then the number $n_1$ of private lines (degree one) is exactly 126. Thus each grid has exactly two private lines, one per direction. Previously the options were 126 and 127. This is not an exclusion of $Z=4$, of 63 grids, or of the underlying graph.

## 1. The eight grids

We use the elementary facts in [exact D, §1](https://github.com/mxym/math/commit/c51cfc413047b689e8995078aeb3a781ee467591). An exterior point has exactly one neighbour in a grid, its **projection**. Indeed adjacent and nonadjacent pairs in a grid already have all their common neighbours there; the $9(14-4)=90$ outgoing edges then give existence too. Two distinct axes at a point determine at most one grid, since each pair of nonroot vertices on different axes has a unique other common neighbour. Two grids sharing a line meet just on that line and their remaining parts are anticomplete: any second common point off the line would give two common axes at its projection on the line, and an exterior point already projects on the shared line.

Name the nonroot points on each of $X_i,Y_i,Z_i$ by signs 0 and 1 so that equal signs match across lines in the page $G_i$. Signs can be interchanged independently for each page, simultaneously on its three lines.

Suppose $c_x\ge3,c_y\ge2$. Apart from $L$ choose two common neighbours $U_0,U_1$ at $x$ and one $V$ at $y$. Their nonroot points $u_{a,h},v_h$ ($a,h=0,1$) are **hidden**: they are outside the two chosen pages and project to their own end in each. In fact the chosen axes differ from both visible axes there, since the clean graph has no loops. A point on both hidden sides is impossible by $\lambda=1$. The six other grids are
$$
 H_{a,i}=(U_a,X_i)\quad(a,i=0,1),\qquad J_i=(V,Y_i)\quad(i=0,1).
$$
Within each side these are distinct by their two axes at the root. A grid on the $x$ side does not contain $y$ (its two axes there exclude $L$), and similarly on the other side. This construction only designates two pages; a hidden axis might belong to an undesignated page.

In each of the six grids call the four sites off the two named axes **children**. A child of $H_{a,i}$ has parents $u_{a,h}$ and the visible sign $s$ on $X_i$, and similarly for $J_i$. Its projection to $G_i$ is the visible parent, so it sees no point of $L$. Distinct children on the same side are distinct sites: their two subsets of root neighbours have size two and must be identical in a coincidence, which determines the child. Children are not visible or hidden parents, as the latter have a neighbour on $L$. The two sides can meet only in children, and only across opposite pages by projection. For fixed $a,i$, $H_{a,i}$ and $J_{1-i}$ have at most one common site. An adjacent common pair would put its whole line in both, including a nonchild. A nonadjacent common pair forces the two common neighbours into both, hence also an adjacent pair.

## 2. Exact identifications and signs

Direct edges between the four $u$ sites and the two $v$ sites form a partial matching. For instance $y$ and a $u$ already have $x$ as one common neighbour and have at most one other; similarly with $x$ and a $v$. By renaming the $U$ axes, the signs on each, and the signs on $V$, all possibilities are:

| kind | direct edges |
|---|---|
| 0 | none |
| 2 | $u_{0,0}v_0,\ u_{0,1}v_1$ |
| 1 | $u_{0,0}v_0$ |
| 3 | $u_{0,0}v_0,\ u_{1,0}v_1$ |

A **mixed site** common to $H_{a,i}$ and $J_{1-i}$ with hidden parents $u_{a,h},v_b$ forces
$$
                      u_{a,1-h}\sim v_{1-b}.
$$
Here is the opposite-sign argument of the [covered-ends proof](https://github.com/mxym/math/commit/cce669ec6b6682e89c27d3b674f384032365a01d), applied just to this pair of grids. The four nonneighbours of the mixed site in one grid project bijectively onto the corresponding four in the other. Indeed projecting to a neighbour of the site would give that neighbour two projections back. The roots $x,y$ are matched. The remaining three on each side are the opposite hidden sign, opposite visible sign and diagonally opposite child. Among the two nonchildren on each side only the opposite hidden signs can match, since hidden sites project to the root in each page and opposite pages have no cross-edges off $L$. Both nonchildren cannot project to the one remaining child, proving the claim. Also $u_{a,h}$ cannot be matched to **either** $v$ if it sees the mixed site, by unique projection to $J_{1-i}$; likewise $v_b$ cannot match either sign on $U_a$.

Hence kinds 0 and 2 have no mixed sites. In kind 1 only $a=0$ is eligible; in kind 3 both $a$ are. For each eligible $(a,i)$ the options are no identification, or a shared site with hidden parents $u_{a,1},v_{1-a}$ and any of the four ordered visible sign pairs $(s,t)$. If two identifications occur in a single $J$ they use opposite $v$ signs. Thus we register $1+1+5^2+5^4=652$ labelled diagrams, allowing superfluous choices.

In register.py, points $0,1,2$ are $x,y,z$. Visible signs are $3+6i+2r+s$ with $r=0,1,2$; hidden signs are $15+2a+h$ for $a=0,1,2$, with $a=2$ denoting $V$. The $H$ children have IDs $21+8a+4i+2h+s$. The $J$ children use the specified identifications and otherwise get fresh IDs. Diagrams have 41 to 45 sites. Grids in order are the two pages, four $H$ in $(a,i)$ order, and two $J$.

The reduction in canon.py uses a page swap $\sigma$, the two simultaneous page sign flips $b_i$, and, only in kind 3, a simultaneous $U$-exchange and $V$-sign interchange $\tau$. On the list of identifications these give
$$
  (a,i,s,t)\mapsto (a\oplus\tau,i\oplus\sigma,s\oplus b_i,t\oplus b_{1-i}).
$$
All preserve the four-case convention and each extends by renaming the named axes and their children. Keep the first representative at each minimum list: 59 registrations. No symmetry of the full graph is assumed.

There are two further normalizations in full.cpp (reduce). Whenever $v_0$ is not directly matched to either point of $U_a$, its projection on $H_{a,i}$ is a child: it projects to $y$ on the page and cannot see $x$ or any $X_i$ sign.
* With no identifications ($n=45$), take $a=0$ in kind 0 and $a=1$ otherwise. For this choice $v_0$ is not matched to $U_a$. Independently for each page normalize the visible sign of this projection to 0.
* For each $U_a$ having no direct match on either sign, normalize the hidden sign of the projection of $v_0$ on $H_{a,0}$ to 0. No identification uses that $U_a$, so its hidden signs are interchangeable even when the other axis is involved in identifications.

These choices act on distinct coordinates; they are realized by forbidding the corresponding sign-one edges. The registered direct edges are present at initialization and no new direct edges can be inserted.

## 3. Internal completion and exterior quotas

For a registered union $I$, begin with the grid edges and the specified direct matching. Every two sites sharing a grid have known adjacency and already have their full common-neighbour count within that grid. All other edges incident with a site of $I$ and staying in $I$ must supply a projection into a grid not containing the site, because every other site belongs to a grid. Thus the following procedure determines a complete induced graph on $I$ whenever it reaches a leaf.

* For a site $p$ maintain its grid membership mask $M_p$ and the needed grids $R_p$: those not containing $p$ and still lacking its projection. Initially remove from the complement of $M_p$ the grids outside $M_p$ already hit by neighbours of $p$, rejecting duplicate hits.
* For distinct sites maintain $c(p,q)=[p\sim q]+|N_I(p)\cap N_I(q)|$, necessarily at most two by $\lambda=1,\mu=2$. Its saturation mask full contains the pairs already at two. To supply a required grid of $p$, enumerate its members $q$ with $M_q\subseteq R_p,\ M_p\subseteq R_q$, observing the forbidden edges above. Adding $pq$ increases by one exactly $c(p,q)$, $c(w,q)$ for each current neighbour $w$ of $p$, and $c(w,p)$ for each current neighbour $w$ of $q$. Reject if any of these was two. These are the three saturation tests in dfs; inc and dec update and undo these entries symmetrically.
* Insert $pq$, clear the indicated required masks at both ends, recurse, and undo. Choose one required grid per unresolved site (its lowest bit), branching on a short candidate list; an early choice of a singleton is allowed. Every real completion contains one of the tested edges. All $R_p$ empty implies no further pair can be added within $I$.

At a leaf an exterior vertex must meet each of the eight grids once. Hence its **trace** $T$ on $I$ has disjoint membership masks with union 255. Over all exterior vertices the traces must have the following singleton and unordered pair quotas:
$$
 D_{pp}=14-\deg_I(p),\qquad D_{pq}=2-c(p,q)\quad(p\ne q).
$$
A trace uses one unit of every quota indexed by a singleton or pair it contains.

1. **Fast screen.** For each positive pair quota with lower index below 21, test whether any trace containing the prescribed pair avoids all saturated pairs. The pair cannot share a grid. Start with its two masks removed and forbid the union of their saturation masks. At each step pick the lowest remaining grid, try every nonforbidden site in it whose whole mask lies among the remaining grids, remove its mask and forbid its saturated partners. This is testcover. It ignores singleton quotas and all competition between traces, so a negative answer is sufficient for rejection.
2. **Full support.** Reject negative demands. Enumerate all traces by the same mask recursion, excluding zero singleton demands as well as saturated pairs. Reject if some positive demand is unsupported. The min, max and total trace counts in main.log are only over leaves reaching this step; 100000 is the unused minimum sentinel for an empty set of such leaves.
3. **Joint quotas.** At each call of exact, remove from consideration traces meeting a currently exhausted quota. Choose a positive quota of minimum remaining support. No support rejects the node; otherwise recurse with each supporting trace, debiting all of its singletons and pairs once. Reuse of a trace is allowed whenever the residual demands permit. The two orders of a pair are held separately, so the nested update debits each stored entry once. Demand zero throughout would be a surviving relaxation, not a graph. There is no need to impose the number of exterior vertices or any adjacencies among them.

All 59 registrations terminated normally with no survivors. Counts are labelled search occurrences, not different isomorphism types.

| stage | count |
|---|---:|
| Internal DFS nodes | 392,172,143 |
| Completed internal diagrams | 8,850,368 |
| Rejected by fast screen | 8,695,399 |
| Rejected by negative demands | 0 |
| Rejected by full support | 15,444 |
| Passed full support | 139,525 |
| Joint quota calls, including initial calls | 550,602 |
| Joint calls branching over more than one choice | 8,681 |
| Completed quota fills | 0 |

This proves the two-page theorem. The witnesses are controls, not a substitute for full coverage: witness.log records the first fast-screen rejection and the first full-support survivor whenever present in each registration. Independent Python code audit.py checks the registered incidences and induced adjacencies, projection rules, demands and trace enumeration on these actual diagrams. It uses a set recursion in reverse grid order to verify the 14 unsupported pairs, and confirms all 13 positive support checks and subsequent joint failures. The exit table separately covers every registration.

## 4. Integer consequence at four unused lines

Use the [127-private-line proof](https://github.com/mxym/math/commit/3dfd3a8fd5bdedda6f1cb98c792856fd5941aaf5) in its exact domain $\Gamma=63$, $Z=4$. It gives no marked corners and $e=n_1-126\in\{0,1\}$. The files pairs.py, target.py, priced.py, extra.py, position.py, link.py and colors.py are unchanged from that proof. In particular its 18,791-column model still permits excess private lines; no one-per-direction assumption is now imposed on a three-private grid.

For each physical degree-two line take its two grids in the two-page theorem. The meeting columns in position.py encode the three pairs of perpendicular degrees and the corresponding $c$ values. At a point, for every degree-two axis the two clean neighbours are precisely the two perpendiculars, and their common-neighbour count is recorded in a price ticket. Every meeting column is charged one line by the linefill equality, and consumes three such point tickets, in all possible orders compatible with the two actual perpendicular triples and the three point words. The pairing of like tickets need not be uniquely recoverable from totals. In a real graph choose its true alignment; this gives an admissible vector with the actual common-neighbour counts.

Let $R$ sum the multiplicities of meeting columns for which the largest $c$ is at least three and the second-largest at least two. There are 17 such columns; each physical line contributes at most one, not once per choice of distinguished ends or witnesses. The two-page theorem forces $R=0$ in the actual vector. As a check, if $e=1$, precisely one grid has three private lines. An event on it would require at least two shared perpendiculars (the two distinguished points), thus is impossible in the $3+0$ distribution and could use only its unique shared parallel in the $2+1$ distribution. This observation is not needed to discard any columns.

Suppose $e=1$. Append that equality to the previous system. In check.py, event.json provides 2,555 integer multipliers $y$ signed on the equality rows, nonnegative on upper rows and zero elsewhere. For column matrix $A$, right hand side $b$ and the 0–1 coefficient vector $f$ of $R$, direct evaluation gives
$$
        \min_j (A^\top y+10^9 f)_j=935,\qquad y^\top b=-6235533618.
$$
For a nonnegative feasible vector $w$ we therefore have $-10^9R\le y^\top Aw\le-6235533618$, requiring at least seven event lines for integer counts. This contradicts $R=0$.

The two **old** controls still satisfy all previous rows: at $e=1$ the 200-term rational control has $R=24230275/1269384$, and at $e=0$ the 209-term integral control has $R=18$. Neither survives the two-page theorem. They test the necessity of new input, not the existence or nonexistence of a feasible $e=0$ model with $R=0$.

## 5. Replay

Use Python 3.10+ with assertions and a C++17 compiler supporting the GNU bits header. A full run is single-threaded and took about two minutes on the reference host. There is no program cutoff in full.cpp.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S canon.py > new.subset
cmp subset new.subset
g++ -O3 -std=c++17 full.cpp -o full
./full < new.subset > new.witness 2> new.main
cmp witness.log new.witness
cmp main.log new.main
python3 -B -S audit.py > new.audit
cmp audit.out new.audit
python3 -B -S check.py > new.check
cmp check.out new.check
~~~

The author ran the same program on single rows in order via run.py, preserving individual exits. This optional wrapper overwrites the original logs and enforces machine-specific external time limits (60 seconds per row, 180 total); any timeout or unstarted row fails the wrapper, and no such row occurred. Prefer the unrestricted replay above. For a quick control-only check the two Python verification steps read the frozen logs and coefficients and do not rerun the C++ search. Optional discover.py uses NumPy/SciPy to rediscover coefficients and writes event.json; verification depends on no floating-point output.

