# A compulsory B or F point at three unused lines

Let $\Gamma$ count induced $3\times3$ rook grids in an SRG$(99,14,1,2)$. A **line** is a triangle; $n_d$ counts lines belonging to $d$ grids. Set $Z=n_0$ and $e=n_1-126$.

At each point join two of its seven lines (axes) when they belong to a common grid. This is the **clean graph**; each such edge determines a unique grid. Count points, not embeddings, of the following **exact** clean graphs, up to isomorphism:

* $B$: the graph on $0,\ldots,6$ with edges $02,03,04,12,13,14,05,56$;
* $F$: $K_{3,3}$ minus one edge, together with one isolated axis.

On a physical degree-two line $j$, fix a point $p$ of $j$. Its two grids give the two clean neighbours $a,b$ of $j$ at $p$. Put $c_p(j)=|N(a)\cap N(b)|$ in this local graph, including $j$ itself. Call $j$ **red** if $c_p(j)\ge3$ somewhere, and write $R$ for the number of such physical lines. The [two-page theorem](https://github.com/mxym/math/commit/1add25f54ec7d4207cd5d68b78237f9b2d6c010d) allows at most one such point on a line and requires both other counts to be one.

**Theorem.** If $\Gamma=63,\ Z=3$, at least one point has exact type B or F. More precisely:

| $e$ | $n_4$ | Points | Red lines |
|---:|---|---|---|
|0|$5\le n_4\le11$|$B+F\ge1$|$R\ge7$|
|1|$7\le n_4\le10$|$B\ge2,\ B+F\ge3$|$R\ge16$|

If there is **no B point**, then $e=0$, $1\le F\le5$ and $7\le n_4\le9$. We have not excluded this case or either value of $e$. The proof does not reduce the grid bound to 62 or decide existence.

## 1. Actual local types and unused lines

Use the [three-page turn proof](https://github.com/mxym/math/commit/0d8d2be1ad51aac27d62c99bd82a8281473c31c8) and its inputs. We have $e=0$ or 1, no marked corner, and degrees $0,1,2,3,4$. The clean graphs are triangle-free. A line is shared if its degree is at least two, high if at least three. Each grid has at least two private (degree-one) lines; if exactly two then there is one per direction. The sum of excess private lines over two is $e$.

**Signature check.** The word $w(a)$ of an axis is the sorted list of degrees of its clean neighbours. The point records store the multiset of $(d_a,w(a))$ for shared axes, as well as the number of unused axes and other data. For B, test for both $(4,2222)$ and $(3,222)$; for F, test for $(3,233)$. The code does not infer isomorphism from a degree sequence. The function audit in profile2.py takes the complete edge sets of the two displayed graphs under all $7!$ permutations, yielding 840 and 630 different edge sets. It checks equivalence of the two tests to membership in these orbits on each of the 1,517 surviving unmarked local records before merging: four and six input records respectively, each represented by one of the 67 point summaries. These are the same B and F types used in the [earlier B definition](https://github.com/mxym/math/commit/92a692d) and [F quota](https://github.com/mxym/math/commit/ec5effe6aec386d7e668e31e077ad0330d592749). No older endpoint bounds for them are used.

An isolated axis at a point is an actual incident line belonging to no grid, since its clean degree is its line degree. An F point therefore lies on exactly one unused line. More generally each 3–3 corner has an unused axis at its point, by the [local 3–3 argument](https://github.com/mxym/math/commit/651c016bef8f82ce820c6bd5ae49490380fa7a41), §1, also checked by audit. No grid contains two points of one unused line: two such points are adjacent and the unique triangle on that edge must be a grid line. Hence occurrences of 3–3 corners at different points **of one grid** require distinct unused lines. This does not prevent two different grids using the same unused line at their respective points.

**Four high lines in one grid are impossible.** They would split two per direction, giving four high-high corners. If all degrees are three this needs four unused lines, but $Z=3$. Otherwise a degree-four line $i$ meets two high perpendiculars at distinct points. The local check verifies that 4–4 is absent and that at a 4–3 crossing the word of the four is $1113$. Thus in each of the three other grids on $i$ the perpendiculars at both points are private. These are distinct parallels, so each of the three grids needs at least three private lines by the direction rule. Their excess alone is at least three, contrary to $e\le1$.

## 2. Matching the same degree-two corner from both axes

Start with turns.branch(0), the unmarked branch of the three-page turn proof. The eight Python dependencies and cost1.json are used unchanged. Fix $e$ in the two cases separately. In domain discard grids with excess exceeding $e$ or four high lines. In each shared-line assignment the ordered grid rows have perpendicular triples $X$ and lists $H$ of other shared parallels; their private excesses are $m_1(X)-|H|$ where $m_1$ counts ones. The sum over the distinct grids of that physical line is at most $e$. Repeat one-sign deletion on zero-right-side equalities until stable. This leaves 1,520 and 4,246 columns respectively.

At a point $p$ of a degree-two line $j$, write $a,b$ as above. Consider the actual corner in the grid of $j,a$, assuming $h=d_a\ge3$. Its new label is
$$
                   \alpha=(d_b,c_p(j)).
$$
It uses the **other** perpendicular's degree on that same physical line, even if $d_a=d_b$. If $b$ is also high, the second grid has its own occurrence with label $(d_a,c_p(j))$. Let $X$ be the sorted triple of perpendicular degrees to the high line $a$ in the first grid. It includes $d_j=2$. Let $Y=w_p(a)$ be the word of $a$ at the point. We require a common accounting of $(h,X,Y,\alpha)$:

1. **Point side.** For every unmarked local graph in the old point list form all $(h,Y,\alpha)$ as just defined. Issue one ticket for every occurrence, including equal copies, choosing one whole multiset per point. To index the possibilities it suffices to retain the shared words, unused count and edge count. Even if keys merged, all their options would remain; here every key actually gives just one option.
2. **High physical line.** The original record of degree $h$ carries the multiset of page triples and the three endpoint words $V$. Place these words in a common order of pages: fix the first sorted, permute the other two in all ways, and test that the sorted page triples give the supplied multiset. For each entry two issue $(h,X,Y)$ using its **own** row and endpoint, including repeats. Choose one whole multiset per physical record. Reordering points or equal pages loses nothing: pages can always first be sorted at one endpoint, with the other two words retaining all tie orders.
3. **Join.** Each route consumes one high-line ticket $(h,X,Y)$ and a point ticket $(h,Y,\alpha)$ and produces a demand $(h,X,\alpha)$.
4. **Degree-two physical line.** Use the existing meeting record of $j$. This carries the three endpoint pairs of perpendicular degrees, each with its own $c_p(j)$. Choose an assignment with the same sorted pair of page triples. In page order let the first triple be sorted, and permute all three endpoint tickets. At each position subtract the chosen first degree from the sum of the two degrees, requiring membership in that pair and testing that the three remainders have the prescribed second multiset. Use both directions in this same arrangement. Every high entry gives $h$ and the opposite entry gives the first coordinate of $\alpha$, the second being the attached overlap. Its $X$ is the triple of lines **parallel to $j$** in its page: take $2$ for $j$, its list $H$ of shared parallels, and ones to fill three positions. These are exactly the perpendiculars to $a$. Consume the corresponding demand $(h,X,\alpha)$.

Step 4 consumes one meeting and one assignment and does not discard alternatives for ties in either list. If the two page triples coincide, first order the pages by their assignment lists as in the original model; then order their points as above. Equal emitted labels are counted with multiplicity. The new rows need not force all previous relaxations to use the same permutation choices globally: the actual orders satisfy all of them simultaneously. No charge is paid by the mere existence of a matching degree elsewhere. Finally $R$ is counted on the meeting record once, not on the two directions, point tickets or route columns.

## 3. Exact bounds

The two systems after matching have 2,530 and 6,596 columns. In the last three tests for $e=0$, assume $B=0$ by deleting its one point column, leaving 2,529. No deletion or assumption about $F$ is made.

Write $A,b$ for each system and $f$ for its signed objective. With $s=10^9$, the sparse integer multipliers $y$ in dual0.json and dual1.json are signed on equalities, nonnegative on upper rows, and zero elsewhere. The check verifies every entry of $A^\top y-sf$ and computes the exact right sides below.

| $e$ | Extra assumption | Objective | Minimum | $y^\top b$ |
|---:|---|---|---:|---:|
|0|none|$n_4$|944|11856110751|
|0|none|$-n_4$|983|−4784601177|
|0|none|$-(B+F)$|914|−494668971|
|0|none|$-R$|910|−6611824170|
|0|$B=0$|$n_4$|944|9160083594|
|0|$B=0$|$-n_4$|997|−6451553970|
|0|$B=0$|$F$|994|5195613033|
|1|none|$n_4$|945|10694830909|
|1|none|$-n_4$|985|−6067699832|
|1|none|$-(B+F)$|971|−2826945257|
|1|none|$-R$|943|−15558150308|
|1|none|$-B$|973|−1825236530|

For nonnegative record counts $z$ we have $sf^\top z\le y^\top Az\le y^\top b$. Rounding only the resulting bounds on integer counts gives the theorem.

Two rational controls satisfy all rows after clearing denominators:

| $e$ | $B$ | $F$ | $n_4$ | Positive entries | Denominator |
|---:|---:|---:|---:|---:|---:|
|0|0|1|8|179|12|
|1|2|2|8|307|948162|

The first is also a control for the no-B branch. These are relaxation points, not graphs and not evidence that the integral bounds can be attained.

Replay with standard Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

Optional discover.py uses NumPy, SciPy and SymPy. It may overwrite the JSON files and is not needed for checking.


## Archived verifier

```
printf '%s  %s\n' cc245317721353c15808589f4eb8bdfa19ddbe8005c1e6204d339e20d10aa0cd conway99-two-high-v1.tar.gz | sha256sum -c
tar -xzf conway99-two-high-v1.tar.gz
cd conway99-two-high
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
```
