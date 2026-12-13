# Zero exterior sum: forced 44-companions of 18-cuts

Author: Zhang, Yongxian.

## Hypotheses and conclusion

Use the seven marked 46-point sections H at infinity of mxym/math 54327b674f07d0fec0295313ab3e830462b330ca, with the same a,b and four-row quotient projection R. Suppose that a 118-cap in PG(6,3) has such a section. Its 72 other points are (x,1). Assume:

* T=Σx=0 in F₃⁶.
* Each of the eight 19-point four-spaces in H has all three companions of size 43.
* For every 18-point four-space in H, its three companion hyperplanes each have size at most 46. In particular a global width bound of 46 suffices.

Write Q_X(p)=Σ_x(p·x)² and q(h)=Q_X(Rᵀh), over F₃. Count only the hyperplanes G of width 44 for which H∩G is an 18-point four-space, and denote this number by b₄₄. No assumption is made that a suggested histogram actually occurs.

1. **If q≠0 then b₄₄≥8 in groups 0,1,6,12,13 and b₄₄≥6 in groups 7,8.**
2. If q=0 but its exterior form Q_X has a nonzero cross term between one of the two dual fibre coordinates and the four projected coordinates, then b₄₄≥7.
3. In particular, if b₄₄≤6 in groups 0,1,6,12,13 or b₄₄≤5 in groups 7,8, then

       Q_X(p) = α p(a)² + γ p(a)p(b) + β p(b)²,   α,β∈{0,2}, γ∈F₃.

This is a restriction, not a classification of actual lifts. It does not force any V₀ balancing, cubic moments, or an improved global bound.

## Why each hit forces a distinct companion

Orient an 18-cut by a normal p on H. If n_j counts the x with p·x=j then its companions have sizes 18+n_j. Thus n_j≤28. Also

    n₀+n₁+n₂=72,   n₁−n₂≡0,   n₁+n₂≡Q_X(p)  (mod 3 for the last two).

If Q_X(p)=1, each n_j is 2 modulo three. The only possible sorted triples are (20,26,26) and (23,23,26), each giving at least one 44-companion. Conversely a 26 entry forces Q_X(p)=1. A companion G of an 18-cut is different from H, so the four-space for which it counts is uniquely H∩G. Different projective normal directions on H therefore cannot count the same G. Counting one per direction is safe; some directions could supply two.

## Exhaustion of the restrictions of Q_X

The same marked transports as in 54327b6 are checked on all 24 presentations. In the seven representatives Q_H(p)=(p·a)²+(p·b)². An 18-cut satisfies Q_H(p)=46−18=1 in F₃. Thus it has exactly one orientation with (p·a,p·b) equal to (1,0) or (0,1). There are 36 of each. The four rows of R are an actual basis from the 19-cut normals W, and ker R=〈a,b〉. For each side choose p₀ with the designated evaluations on a,b and zero on the fixed linear section of R. Write p=p₀+Rᵀs. All eight W histograms equal 24,24,24; hence the homogeneous quadratic q vanishes on W. The evaluations on the ten degree-two reduced monomials have rank eight, leaving exactly the nine combinations in the printed kernel basis.

For fixed q and side one has exactly the following form of restriction, without translating any labels:

    Q_X(p₀+Rᵀs) = q(s) + l·s + c.

Try all 81 linear terms and all three constants. For each of these 243 possibilities count actual normals among the 36 with value one. The program records the minimum, a minimizing choice and its list of physical normals, and the complete histogram. The sides share the **same** q. Adding the two separate minima with that q gives a lower bound without requiring the two minima to be simultaneously geometrically realizable.

| Group | 00 | 01 | 02 | 10 | 11 | 12 | 20 | 21 | 22 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 or 1 | 0 | 10 | 10 | 10 | 8 | 8 | 10 | 8 | 8 |
| 6 | 0 | 8 | 8 | 10 | 8 | 10 | 10 | 10 | 8 |
| 7 or 8 | 0 | 11 | 11 | 8 | 11 | 6 | 8 | 6 | 11 |
| 12 | 0 | 11 | 11 | 8 | 12 | 11 | 8 | 11 | 12 |
| 13 | 0 | 10 | 10 | 8 | 12 | 10 | 8 | 10 | 12 |

The column labels are coefficient pairs in each group's printed basis. In 7a and 8b, one side by itself permits nonzero forms with zero hits; the other side matters. For q=0 and any nonzero linear term the single-side minimum is seven in every model. A constant one has 36 hits on that side. The two p₀ together with the rows of R form a dual basis; with q and both linear terms zero this gives the displayed binary expression for Q_X. The mixed coefficient γ between the two fibre coordinates never appears in these evaluations.

## Reproduction

With standard Python 3.10+ and assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B verify.py > recomputed && cmp recomputed verify.log

The 30,618 tested rows are seven representatives × two sides × nine projected forms × 243 affine terms. No earlier lift search is repeated or assumed.
