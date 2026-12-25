# A used terminal 028 has at most one two-edge junction on each signed shore

Zhang, Yongxian

At every rank, let f be a physical signed-unit neutral 028 whose sign shores have the terminal number e=5 inner edges. Assume f actually realizes a same-positive 337 exchange. Then each shore is either **five disjoint edges and four isolates**, or **one open two-edge path, three disjoint edges and five isolates**. In particular J≤2, and J=2 requires one path in each shore. This replaces the previous J=3,4 multiplicity ceilings with zero. A true 028 line not used in an exchange is not claimed to have these shapes.

Apply the [physical terminal-121 transfer](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5). Use its positive-charge-in-the-sum convention: c sums to +11, is signed unit with 16 independent positive sites and 5 negatives, and satisfies Ac=2*1−4c. On each shore of f its value is 1−k, k the inner degree, so k≤2. A shore with j junctions (degree two) has 4+j isolates, and J is the sum of j on the two shores. Each isolate is a c-positive site and has exactly two c-negative neighbors by the field equation and independence. None is among the j negative junctions on its own shore. Thus each of the 4+j isolates supplies a pair from at most 5−j eligible negatives. Each such unordered pair occurs at most twice, the graph codegree bound. Hence

    4+j ≤ 2 binom(5−j,2).

This excludes j≥3. If j=2 its six isolates exhaust the six available tickets on the three eligible negatives: every pair has precisely two distinct common neighbors among those isolates. Therefore each eligible negative has four neighbors among the isolates of this shore. Since J≤4 in the terminal transfer, at least one c-negative site lies **outside both** shores, and is eligible. Its common exterior height t into each shore is consequently at least four. But the terminal integer identity gives

    sum_(71 outside sites) (t−1)(t−2)/2=4−J≤2,

since J≥j=2, whereas a single t≥4 costs at least three. This contradiction leaves at most one junction on each shore and yields the stated shore shapes.

There is also a global no-double-use constraint for each fixed f. The [fixed-point-free edge reflection](../../unpublished-neighbor-sieve/shared-norm-18/cost21-hoffman-edge.md) pairs the genuine signed 121s by their unique edge ij on the five-point sign shore. In our orientation c* = −d_i−d_j−c, with d_i=(3I−A)e_i. No such pair can both realize transfers on the same f. Indeed c and c* would be +1 on every isolated f-site, none of which is i or j (both negative in c). The formula would require every such site to be adjacent to both i and j. An adjacent pair has just one common neighbor, versus at least eight required isolates. Together with the line-plus-121 inverse, this gives at most half of the actual 121 stock G121 per unoriented terminal line across all positive pairs. This is not an upper bound across different lines and does not assume a 121 stock realizes a compatible 028.

Run `python3 -B verify.py`; no third-party package is used.
