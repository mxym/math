# At most six unused lines at the 63-grid endpoint

In a strongly regular graph with parameters $(99,14,1,2)$ a **line** is a triangle, and its degree counts induced three-by-three rook grids containing it. Let $n_d$ count lines of degree $d$. Fix exactly 63 grids. Write $Z=n_0$ and $e=n_1-126$. Then
$$
                             e+3Z\le19.
$$
In particular at most six lines are unused. If six are unused, then $e\le1$ and no corner is marked.

**Proof.** Use the [physical line and payment proof](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1), §§1–4 and its cited inputs only. The three source files for the original model are unchanged. Do not carry out the column deletions in §5. All 126,390 columns are available, including marked and unused-line types. There is no use of a third path family, a restriction on degree-four intersections or an assumption that a point has at most one clean triangle.

Let $Aw=r$ on the 4,392 equality rows and $Aw\le r$ on the three upper-bound rows. The counts $w$ are nonnegative. Let $q$ be the **sum** of the original statistics e and Z3: the former is total excess private lines over two per grid and the latter is the number of unused axes at points, three per unused line. Thus $q^\top w=e+3Z$; in particular the weight on e is one, not the previous three.

The supplied integer multipliers $y$ are signed on equality rows, zero on inactive statistics and respectively $2888199,16510568,49532704$ on the load3, load4, paid upper bounds. The exact check gives
$$
 \min_j ((A^\top y)_j-10^9q_j)=992,\qquad y^\top r=19896396813.
$$
Consequently $10^9(e+3Z)\le y^\top Aw\le y^\top r<20\cdot10^9$. Integrality gives the claim, and $e\ge0$ gives $Z\le6$.

When $Z=6$, we get $e\le1$. Every marked grid has at least three private lines, so there can be at most one. Yet a marked corner belongs to a clean triangle on the seven axes at its point, whose three edges specify **three distinct grids**, each marked at that point: a grid has only two lines through a point and cannot supply two edges there. No such corner exists. Thus in this case all clean graphs are triangle-free. Either every grid has two private lines or exactly one has three and the rest two. We do not exclude either arrangement here, lower the grid bound or decide existence.

**Verification** with standard Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

Optional discover.py uses SciPy and overwrites cost.json and a numerical trial vector in the current directory. No optimizer, rounding or numerical trial vector is involved in verification.
