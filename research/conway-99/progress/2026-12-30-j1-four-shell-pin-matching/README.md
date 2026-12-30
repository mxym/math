# Other charge-four two-pin keys form matchings, with a single mixed demand

Zhang, Yongxian

Use the rank-38 J=1 region and notation of the [two-pin 444 bound](https://github.com/mxym/math/commit/ed0479b073751e5c90c3e8a84599f534ee469eed). Fix one native Hoffman C and choose an independent unordered pair I within it. Orient every participating true 018 line positive on I. There are m_I such lines, all balanced on C. Then
~~~
Σ_I m_I = 2n₂+6n₃ ≥ 2364+2n₀+2n₃.
~~~
Here n_t counts lines with t marks on each C shore. The equality counts both shores of each line separately; the lower bound is exactly n₂+2n₃−n₀≥1182. In particular some I has at least eleven participants of **combined types 2 and 3**. This does not force eleven of either type by itself; n₃≤411 is an upper bound.

Take a source of two such lines and let τ denote their product in the stated orientation. The [quadrant translation](../2026-12-30-018-quadrant-marked-inverses/) gives the actual charge-four H=D_I−1_C−f−g of squared cost 40+2τ and C sum −16. In particular τ≥2. The allowed angles leave just τ=2,3,4,7. Each key I is on two of the at most τ+4 zeros of H in C, and the signed sum D_I−1_C−H uniquely reconstructs the splitting. If two different keys I,J intersect, write i,j for their distinct ends. Their sums have inner product 15+2τ since their difference d_i−d_j has square 42. The four source lines are distinct (cancelling a common one would give a difference of two unit fields equal to 3 at i); each source in the J splitting is +1 at j, while exactly one source in the I splitting is negative there because the sum is −1. The roles reverse at i. Thus at least three cross products have opposition and cannot equal 7, since then the difference would be nonunit norm 22. Their total is at most 4+4+4+7=19. For τ=3,4,7 this contradicts 15+2τ≥21. The key graph of any such H is a matching: its respective capacities are therefore **3,4,5**, not 21,28,55. The τ=2 case has separately proved capacity 3 (without requiring a matching when a Fano exists).

Writing R_s for the number of actually eligible charge-four fields at squared cost s with C-sum −16 (or, more weakly, the entire raw shell), this yields
~~~
3R44+3R46+4R48+5R54 ≥ Σ_I binom(m_I,2) ≥ β(2364+2n₀+2n₃,231) ≥ 10,935.
~~~
This is an actual combined two-pin bank with one fixed C, not a sum over all Hoffman sets. The number of eligible fields is not inferred from a count of the whole raw shell; no upper estimate small enough to close J=1 is asserted.

Run python3 -IB verify.py.
