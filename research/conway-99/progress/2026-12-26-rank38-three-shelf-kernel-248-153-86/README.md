# Three rank-38 split shelves: exact kernel supplies and all-axis caps 248/153/86

Zhang, Yongxian

Allow all actual 016, 018, 026, 337 and other markings. Fix a true unoriented 020, 022, or 024 axis q, of squared norm s. Its n actual unordered 018 decompositions are q/2±w_i, as in the [physical split-support frame](../2026-12-24-true-split-support-frame/README.md). Every such q in rank 38 satisfies
| s | 20 | 22 | 24 |
|---|---:|---:|---:|
| n, at most | 248 | 153 | 86 |

No total stock bound for 020 or other axis assumption is used. For graph-wide stocks use E8,E7,E6 for the sums of n over all q respectively. Let T1,T0 be **the same physical (020,024,028) boxes**, distinguished by whether their cost-28 axis has nonzero or zero original finite residue. Let U1,U0 be the corresponding (022,022,028) stocks. Then
```
T1+8T0 ≤ 24 E6,     T1+8T0 ≤ 52 E8,     3U1+24U0 ≤ 50 E7.
```
The first two rows are alternative upper prices for exactly the same box inventory, and never added as independent receipts. The last row counts both distinct 022 axes before division by two.

**Two projections.** In the original rank-38 six-space over F7, q has nonzero norm. Let A=18−s/4 be the real squared norm of each w. On the five-space perpendicular to q divide the form by A, making each residue a point of norm one. The original determinant is square and the new determinant differs from it by 1/(s A^5), a square for all three s (sA has class 1,2,1 respectively modulo seven). Thus the model is the ordinary sum of five squares, with 2,450 norm-one points. Use oriented points; record the nine relative-position classes as t=0,…,6 for the ordinary finite product when the lines are distinct, plus 7 for equality and 8 for antipodes. Witt isometry on nonsingular finite quadratic spaces shows these classify pairs: the Gram and dependence pattern give an isometry between their spans, including for distinct points with t=±1, extended by Witt's lemma. The input rational shifts have denominators coprime to seven, so normalizing the squared product uses no noncanonical lifting.

For the basic integer kernel f the orbit values in this order are (0,1,0,0,0,0,−1,8,−8). Its matrix is symmetric. The accompanying direct finite count gives f²=112f, including diagonal 896 and opposite −896; hence f is positive semidefinite. The real Gram (w_i·w_j) is positive semidefinite too. By their tensor Gram, the sum over all ordered pairs of (f/8)(w_i,w_j) (w_i·w_j) is nonnegative. This holds with all repetitions/antipodes in the point list.

For s=24 the allowed absolute real products of different splits are 0,1,2,4: all four endpoints have products s/4±t, and genuine 018s have maximum ten and not nine. At real product +2 the normalized residue is −1. The kernel product is −2/8 for nonnative neighbors and −2 for antipodes (native neighbors); all other distinct product classes contribute zero. Ordered pairs are twice unordered. Together with diagonal 12n this gives T1(q)+8T0(q)≤24n. For s=20 the available absolute products are 0,1,2,3,5; at +1 the normalized residue again is −1, giving T1(q)+8T0(q)≤52n from diagonal 13n. For s=22 the available absolute products are 1/2,3/2,5/2,9/2; at +3/2 the normalized residue is −1, giving 3(U1(q)+8U0(q))≤100n from diagonal (25/2)n. Negating an individual lift changes both odd factors, so sign choices do not change each summand. The 020 and 024 shelves each meet the very same T box once, but a U box has two different 022 axes. This proves the three stated global inequalities.

**All n.** More exact rational kernels can be obtained without any spectral approximation: choose an integer-valued symmetric orbit function f, square its real matrix by one convolution over the 2450 points, and divide by its positive diagonal. Every resulting K is positive semidefinite. The verifier gives the seven kernels used (the last one *need not itself* be a projector), normalized at both diagonal and antipode with the stated parity. Define d_(t,h)=2 times the number of unordered distinct split pairs of real absolute product t and normalized finite relation h, divided by n>0; orient toward nonnegative real product. Then 1+Σd=n. Each kernel and matching real power p=0,1 gives
```
A^p + Σ_(t,h) K(h) t^p d_(t,h) ≥0.
```
Entrywise products are valid tensor Grams. The true common support frame gives A²−theta + Σ(t²−theta)d≥0 with theta=25/4 on 020 and 63/10 on 022,024. Also d_red≤12: a red neighbor of a split gives a distinct angle-ten neighbor at each real 018 endpoint, with [maximum degree twelve](../2026-12-24-signed-018-lift/README.md). Here the red distance is respectively 5,9/2,4. These are all measured constraints on the same q.

For each shelf the program solves a small displayed rational linear system for nonnegative weights, then directly verifies that all weighted coefficient sums are ≤−1. It therefore proves
```
20: n ≤ 2240/9 <249
22: n ≤ 35849704030680/232987669943 <154
24: n ≤ 81665746645/944057609 <87 .
```
The integrality of n gives the advertised 248/153/86. On the original 221-coordinate inventory these bounds directly give E_(18−s/2)≤cap_s L_s and 2 Σ_boxes mult_s(box) box ≤ (cap_s−1) E_(18−s/2), since each physical q contributes n(n−1) on the left of the latter. All seven measured kernel rows themselves can also be used on that inventory without first rounding n. No whole face is claimed excluded by these bounds alone.


Run `python3 -I -B verify.py`. Independent cold replay: PASS, all 2,450 directions and three exact rational certificates.
