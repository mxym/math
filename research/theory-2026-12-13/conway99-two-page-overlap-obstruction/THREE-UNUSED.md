# At most three unused lines at 63 grids

**Theorem.** If an SRG$(99,14,1,2)$ has $\Gamma=63$ induced three-by-three rook grids, at most three triangle lines lie in no grid. We do not rule out 63 grids or decide graph existence.

This extends the application of the [two-page obstruction](README.md) beyond degree-two lines. No additional geometry search is needed. Here a line means a triangle, its degree counts its grids, $Z=n_0$ is the number of unused lines, and $e=n_1-126$ the excess private-line count.

## 1. The two simultaneous costs

By the [four-unused-line bound](https://github.com/mxym/math/commit/6e0b087f520a360dd8f886994484a9b4cbae8222) it suffices to suppose $Z=4$. Use the [same 18,791-column system](https://github.com/mxym/math/commit/3dfd3a8fd5bdedda6f1cb98c792856fd5941aaf5) as in the two-page note. It imposes absence of marks, already proved in this domain, but here **do not prescribe $e$**, not even using the degree-two consequence in that note. The ordinary physical-line alignment of a real graph supplies simultaneous realizations of all the original columns and rows.

A degree-two line has two pages. Charge one unit in $R_2$ to a meeting column when its three common-neighbour counts have largest entry at least three and next-largest at least two. As in §4 of the two-page note, 17 columns qualify.

For a degree-three line $j$ on three pages, let $X_{p,i}$ be the perpendicular to $j$ through its point $p$ on page $i$, and define
$$
          R_p(i,k)= |N_p(X_{p,i})\cap N_p(X_{p,k})|,\qquad i\ne k.
$$
The two-page theorem applies to the pages $i,k$ themselves. In particular the remaining page need not be removed or disjoint from the additional axes in the theorem's proof: the proof calls points hidden relative just to the chosen pages. A triple of endpoint registrations is forbidden if for some two **different points** $p,q$ and the **same** two pages $i,k$ we have $R_p(i,k)\ge3$ and $R_q(i,k)\ge2$.

The existing alignment column groups more than one raw registration. To avoid overcharging, registration.py enumerates all of them again:

* The link label gives the three endpoint labels $T$ in order. The old forms table for each label contains the local possibilities $(X,R,D)$, where $X$ lists the three perpendicular degrees, $R$ is the matrix just defined (with diagonal degrees), and $D$ retains the perpendicular's endpoint word at degree-three crossings. These are constructed from the neighbourhoods in the actual seven-axis point tables in colors.py, not just the degrees. The local lists use every permutation of the three axes.
* Take their product with a common page index. As before, sort the degrees at the first endpoint and allow all tied orders and all permutations at the others. Require the resulting multiset of perpendicular triples and the multiset of three point words to give an available degree-three physical record. This does not choose separate page orders when testing different endpoint pairs.
* Recompute the exact original column key: link index, both directional-loss sums grouped by terminal degree and sorted crossing tickets. The set of generated keys is tested against all 925 original alignment keys. A column stays uncharged if **any** registration generating that key avoids the forbidden test, including ties and multiple witnesses. Only if none does, charge one unit in $R_3$. This charges 34 columns.

The ordered tests in bad consider both orders of the endpoints and one order of each page pair, since $R$ is symmetric. Repeated identical endpoint data still represent distinct positions in the permutations. Each physical line contributes one alignment through its own link, so this is a single charge, not the number of page pairs, endpoint orders or witnesses. In a real graph the assigned registration is uncharged. Thus there is a feasible count vector with $R_2+R_3=0$ if the graph exists in this domain.

## 2. Exact contradiction

Let $f$ be the 0–1 vector for the sum $R_2+R_3$. Taking the original matrix $A$ and right side $b$, check2.py verifies the 2,551 integer multipliers in charged.json. They are unrestricted in sign on the equalities, nonnegative on the upper rows and zero elsewhere. Neither row list contains the statistic $e$. We obtain
$$
 \min_j (A^\top y+10^9 f)_j=918,\qquad y^\top b=-1663320132.
$$
Consequently $-10^9(R_2+R_3)\le y^\top Aw\le -1663320132$ for any nonnegative feasible count vector $w$. This contradicts the required zero cost, ruling out $Z=4$.

As a positive control for the weaker relaxation, weak.json gives 164 positive counts with common denominator 24,926. After clearing denominators, every original row holds, and
$$
              e=0,\quad n_4=200448/24926,\quad
              R_2=0,\quad R_3=86532/24926.
$$
Thus the degree-two screen alone can leave a rationally feasible vector; the new obstruction on degree-three alignments excludes this vector. This is not a graph.

## 3. Replay

Run the original [two-page replay](README.md#5-replay) and then, in the same directory:

~~~sh
python3 -B -S check2.py > new.check2
cmp check2.out new.check2
~~~

The pure Python verification of this extension uses only the original model, registration.py and the two JSON files just named. Optional discover2.py uses NumPy, SciPy and SymPy for discovery and writes those JSON files; none of its numerical decisions enter verification.

