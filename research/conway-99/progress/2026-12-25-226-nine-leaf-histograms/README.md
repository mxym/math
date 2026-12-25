# Nine global degree patterns for the leaf set of an opposite-square 226

Zhang, Yongxian

For every genuine 226 whose positive pair H is nonadjacent and whose two common neighbors P are negative, the [three-defect theorem](https://github.com/mxym/math/commit/ca838597d814bd4bc5ba2cbeeaa4d7fa62e2af7b) leaves 35 degree histograms. **Only nine survive the complete neighbor-count test here.** No rank or short-marker absence is needed. This does not exclude any of these nine histograms nor construct an instance.

Use that theorem’s 12-site L=M∪B₋ and degree d(y)=|N(y)∩L|. On A,B₀,D₀ the following are all the remaining possibilities. A row is (number of A sites of degree 2; number of B₀ sites of degree 3; number of D₀ sites of degree 1; number of D₀ sites of degree 4):
~~~
0 0 0 3       0 0 1 2
1 0 0 2       1 0 1 1       1 1 1 0
2 0 0 1       2 0 1 0       2 1 0 0
3 0 0 0
~~~
The degree-zero counts in B₀ and D₀ are both zero. The fixed area sizes, degree sums and three-defect identity then restore every omitted degree count. In particular B₀ itself induces a triangle-free graph of maximum degree two: each B₀ site has internal degree 3−d, hence the full degree distribution is either (zero isolated, eight degree 1, four degree 2) or (one isolated, six degree 1, five degree 2). A triangle would have two vertices adjoining the same H-site; their common neighbor in the triangle would violate λ=1. Thus the induced graph is a union of paths, cycles of length at least four and possibly one isolated point.

The integral field V from the predecessor has positive sites exactly P, possibly accompanied by a **single dark** site in D₀. Besides the two fixed negative doubles H, it has precisely three exterior negative doubles if the additional positive site is absent and two if present. If an opposite 337 b has (k,ℓ)=(1,1) or (8,4), then V−b has charge three and squared norm 37 (every such labeling is a genuine unit [337](../../unpublished-neighbor-sieve/short-shell-moments.md)). Its positives lie outside the original square. This transform is injective for fixed marked g and sends the two negative hats to negative entries and the positive pair P to zero. Every such b must mark every exterior negative double of V, or the image would have an entry −2. These are actual vertex constraints; no assertion of existence or uniqueness of a 337 across different g is made.

## Exact original-graph degree test

Partition the 99 sites by P,H,M,B₋,D₋ and by d inside A,B₀,D₀. For each putative histogram and each occupied type r, enumerate the complete neighbor-count tuples (n_i). At P,H,M,B₋,D₋ respectively the numbers of neighbors in the coarse order P,H,M,A,B₋,B₀,D₋,D₀ are
~~~
0 2 2 10 0 0 0 0
2 0 2  0 4 6 0 0
1 1 0  1 0 1 0 10
0 1 0  2 1 2 0 8
0 0 0  4 0 4 0 6 .
~~~
For example a cap sees one P and one H; its remaining number of neighbors in M∪A is exactly one by counting common neighbors with P, and it cannot see any further negative site. The H calculation similarly gives one B₀ neighbor. At an ordinary A,B₀,D₀ vertex write p,h for the number of P,H neighbors. Given its d and number m of cap neighbors, the coarse tuple is
~~~
p, h, m, 4−p−2h−m, d−m, 4−h−2p−d, 4+h−p−d, remainder to 14 .
~~~
The entries for A,B₀ follow by counting two-step paths to the opposite pairs; that for D₋ uses the row equation for g. Subdivide these counts over all occupied subtypes up to their true populations, subtracting the root itself when appropriate. A_graph d=12·1_L−d+24 requires each tuple to satisfy Σ_i n_i d_i=24−d(r)+12·1_L(r).

Twenty-one of the 26 rejected histograms now have a required vertex type with no possible tuple. For the other five, let x be the multiplicities of remaining rooted tuples. Besides their type populations N_i and symmetric edge counts, each unordered type pair satisfies
~~~
Σ_{all roots} n_i n_j + Σ_{roots of i} n_j = 2 N_i N_j+12·[i=j]N_i .
~~~
This is exactly A_graph²=12I−A_graph+2J applied to the two indicator columns, including the diagonal case. The stored integer combinations score each tuple. Its score is at most the checked maximum in its root type. The graph is required to exceed the sum of these maxima times their populations by **161, 96, 86, 595 and 1,195** in the five respective cases. Thus no relaxation or floating solver is trusted.

Replay with Python 3 standard library, giving the SHA-pinned predecessor checker:
~~~
python -I verify.py /path/to/226-square-three-defects/verify.py
~~~
