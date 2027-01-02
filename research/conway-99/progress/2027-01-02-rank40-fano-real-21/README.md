# Rank 40: three nonleaf arms and exact real Gram tests give at most 21 Fano axes

Zhang, Yongxian

On every palette at station rank 40 there are at most **21 genuine unoriented Fano axes**. We exclude an arbitrary selected 22; no assumption on maximality or on how many other axes exist is made. This does not exclude rank 40.

Use the [finite rooted-star classification](../2027-01-02-rank40-fano-twenty-nine/), the [fiber identity](../2027-01-02-rank40-fano-26-star-cover/) and the [rank-independent four-cycle obstruction](../2027-01-02-all-ranks-fano-no-four-cycle/). As in the [24-axis inventory](../2027-01-02-rank40-fano-girth-23/), C is strong adjacency on the 150 representatives. With y=2e the number of directed strong edges, the 50 integral three-entry fibers each spend at least 2/3 in variance at n=22, so y≥22²/3−5·22+100/42; evenness gives y≥54.

**Three nonleaves.** In any finite simple graph with 2e>2n, some vertex has three neighbors of degree at least two. Otherwise every vertex of degree d≥3 needs at least d−2 distinct leaves. Each leaf can serve at most one such vertex, contradicting Σ(d−2)>0. The vertex supplied here has degree three, four or five by the previous bound on the strong graph. At each of its three designated neighbors the full star therefore has between two and five arms.

The input generator classifies all 4,12,22,11 affine rooted stars with 2,3,4,5 arms, fixing a root in the nonsplit four-space. Translations, orthogonal maps and transports to each possible satellite give 22,148 distinct affine-plane subsets. The previous 24-axis replay omitted size two, so its shorter satellite catalogue must **not** be used unchanged. Try every root orbit of sizes 3,4,5, and all choices of three of its nonleaf arms. Close their full stars; away from them impose only the necessary tests: distinct projective directions, triangle- and four-cycle-freeness, partial 3–5 stars in the rooted catalogue, degree at most five, and directed count at least 54. For the latter use as an upper bound each required vertex's number of still available neighbor directions truncated at five, plus the largest such bounds on distinct additional directions. The include/exclude search returns an entire named 22-set for each finite leaf meeting all these tests.

**A necessary real test.** The rank-40 pair result used in the first reference identifies the real scalar product of distinct oriented Fano fields uniquely from the finite product: residues 0…6 lift to 0,1,2,−4,4,−2,−1 respectively. Put 14 on each diagonal. This *oriented* Gram must be positive semidefinite. The Python verifier rebuilds the whole 22-by-22 matrix and eliminates in exact integers. A negative pivot, or any nonzero entry below a zero diagonal on the symmetric residual, contradicts positive semidefiniteness. A zero row/column is skipped. Every nonzero pivot uses fraction-free elimination with an exact-division assertion. There is no floating point, eigenvalue tolerance or time cutoff.

|Root degree|Closed-star assignments|Subset calls|Named terminal tests|Real survivors|
|---:|---:|---:|---:|---:|
|5|299439|6270600|30|0|
|4|2444134|58222460|41|0|
|3|4098785|67871740|25|0|

These are visits, not automorphism-orbit counts. A terminal visit is emitted for inspection and the finite tree continues; only after the independent Python sign test on every visit may the overall verifier pass. Run `python3 -IBu verify.py` with the twenty-nine package as sibling or supply its path. A C++17 compiler and standard-library Python suffice. As a direct application, substitute F≤21 in the fourth price of [the three-stock chart](../2027-01-02-rank40-three-ledgers-710/): the positive-charge 337 population is at most 37,781 (no 018 or 026 absence assumed).
