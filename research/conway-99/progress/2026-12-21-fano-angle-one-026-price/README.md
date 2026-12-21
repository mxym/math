# The universal cost of angle-one Fano pairs

Zhang, Yongxian

Let n=N014/2 denote the number of absolute Fano lines, and let N026 count oriented *signed-unit* neutral fields, not the full raw norm-26 theta shell. At every rank,

    156816 N026 >= 153707 n^2 - 21344499 n,
    19924344 N026 >= 32575603 n^2 - 4950567171 n.

In particular **no true 026 implies at most 138 Fano lines or 276 oriented fields**. The first inequality tends to be stronger at smaller Fano populations; the second near its unrestricted maximum. The elementary rank-free count is the main claim. There is also a graph-wide rank-38 application B<=167046 without any family absence.

The [six physical Fano intersection types](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) are indexed by (k,t,u) where k is absolute product, t support intersection and u a support/invisible overlap. Write x_j for the number of ordered distinct pairs of type j divided by n. Thus sum x_j=n-1 and x_1 below refers to the unique type k=1. In this type t=1, so orient to positive dot one and there are **no** opposite common sites. The difference is therefore a *unit* neutral field, not a potential doubled norm26 vector. The precise sign convention of the [Fano difference injection](../../unpublished-neighbor-sieve/shared-norm-18/fano-difference-packing.md) gives n x_1<=N026: each unordered pair emits both oriented differences, with different line pairs having distinct outputs.

Use the normalized projected supports p=(9t+18u−56)/70 and q=(11/120)(t−196/99−(10/9)p), as well as the established kernels d,e of [the 207-line paper](../2026-12-20-norm14-universal-at-most-207/README.md). Here d=42 diagonally and −1 on distinct angle-four pairs, zero on others; e is the projected square-incidence kernel, e=E−7/33−40p/39−1080q/319 with E=21 diagonally, otherwise the angle-four indicator. Both have nonnegative total sum. The other kernels are C54(q²)=(54q²−1)/53, the traceless quadratic Gram; p, a Gram; and pq, a tensor Gram.

Use (d,e,C54(q²),p) with the positive weights (276573,276573,4674600,4820200/13)/153707 for the first bound. For the second, use (d,e,C54(q²),pq) with (57688917,57688917,1116487400,433818000)/32575603. In both cases the weighted sum on the diagonal is C/A−1 and on distinct pairs it is −1+(U/A)[k=1], for (A,C,U) respectively (153707,21344499,156816) or (32575603,4950567171,19924344). geometry.py verifies all fourteen values with rational arithmetic. Nonnegative sum divided by n, followed by the injection, gives A n²−C n<=U N026. The case n=0 is trivial. For each integer k, n²>=(2k+1)n−k(k+1) supplies a linear chart row.

## Exact application at rank 38

These cuts supplement the prior public Fano/016 and endpoint occupancy rows. The maximum for the unrestricted original-site relaxation is not asserted; the nonnegative rational dual on 86 source inequalities and its signed equalities proves **G337<=167046**, including configurations with true 018 and/or 026. This is a necessary total bound, not nonexistence. Use geometry.py, then the stdlib three-source verify.py command of the previous Fano/337 counting package. Every coefficient is drawn afresh from the named public data, including unconditioned original-site counting rows only; no user-supplied proof or private archive is distributed.
