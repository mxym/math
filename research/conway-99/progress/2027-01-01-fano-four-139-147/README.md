# Weak four-axis pencils have unique unmarked receipts at every rank

Zhang, Yongxian

In an SRG(99,14,1,2), choose a vertex p and an unordered family of four distinct unoriented Fano axes through p. Orient them positive at p. Each pair is required to meet only at p (red) or on an edge from p (blue), and no edge from p may be in three of the axes. We call this a weak four-axis pencil. The edge multiplicity condition holds automatically at [station rank 38](../2027-01-01-fano-coedge-at-most-two/README.md); **the theorem requires no rank assumption**.

**Theorem.** Let b count the blue pairs. The pencil, including p, is uniquely determined by the actual unmarked charge-one unit field

    Y = d_p − S,      d_p = (3I−A)e_p,      S = f₁+f₂+f₃+f₄.

Thus for b=2,3,4,5,6 the number of these pencils in the whole graph is bounded by the number of genuine 139, 141, 143, 145, 147 fields, respectively. We do not assert any of these pencils exist. Combined with the [three-axis theorem](../2027-01-01-fano-triple-129-135/README.md), all nine maps have disjoint cost ranges and no repetitions, even after forgetting the common vertex.

## The receipt

Use the Fano geometry and signed contact facts of the linked three-axis proof. Each support has two independent seven-shores, with four neighbours on the opposite shore and exactly two common neighbours there for any two on one shore. A vertex outside a support sees either no member or one of each sign. A pair of distinct Fano lines has absolute product at most four; if their product is four they meet on an aligned square. The following observation will be used: if two weak parents with positive product both have product +4 with a third Fano, the two contact squares on that Fano meet. This is the rank-free positive square obstruction proved in the three-axis paper.

On the fourteen neighbours of p there are sixteen negative incidences, b tips used twice, 16−2b used once and b−2 unused. Thus b≥2. The field Y is −1 at p, and +1, 0, −1 on those three classes of tips, respectively. The remaining 24 private positives and 12 far negatives of the four supports are distinct and contribute −1 and +1 respectively. Thus Y is unit with 12+b positives, 23+b negatives and squared norm 35+2b. We have S²=68+2b. For a parent f with internal blue degree d,

    f·S = 17+d,

strictly larger than the absolute bound 16 for a nonparent. Hence p would recover the parents, signs included.

## Two marks would have to be adjacent

Suppose another pencil at q≠p gives the same Y, with sum T. It has the same b. Since d_v·f=7f(v), for any first parent f

    f·T = 10+d+7f(q).

If p,q were nonadjacent, then S(q)=1, because Y(q)=−1. The summands have no cancellations and q is a private positive of exactly one parent f. Now f·T≥17 forces f to be a shared parent, with the same orientation. Deleting it from both pencils gives two admissible triples with the same receipt Y+f but different marks. This contradicts the [all-rank injection](../2027-01-01-fano-triple-129-135/README.md).

Thus p and q are adjacent. Here S(q)=T(p)=0, so neither mark belongs to any opposite parent. All eight parents are distinct. At all other sites the two sums can never have opposite nonzero signs, since d_p,d_q take values 0 or −1 there and Y is unit. All shared sites in a cross pair are therefore aligned.

## A single row of the projected support Gram rules out adjacency

Write the four first axes as rows and the four second axes as columns. Each row f has six private positives. Each such vertex is nonadjacent to q, because q is exterior to f and already sees the positive p. At this vertex S=1 and d_p=d_q=0, hence T=1. So the private positives of the two pencils are exactly the same 24 vertices, once each in each pencil.

Write u_f=|f| for the unsigned support indicator, and put x=e_p−e_q. Twice the positive indicator of f is u_f+f. The difference between the two sums of positive indicators is 4x, so the difference H of the two sums of unsigned supports satisfies

    H = 8x − (S−T) = (5I+A)x.

Use M = 27I−9A+J, where J is the all-ones matrix. The SRG equation gives M(A+4I)=0. Consequently MH=Mx. Counting at p and q (four versus two neighbours on f) gives the exact row value

    u_fᵀ M H = u_fᵀ M x = 27 − 9(4−2) = 9.

But for any two Fano axes f,g the [support and blind table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) gives

    M u_f = −4·1 + 9u_f + 18·1_{W_f},
    u_gᵀ M u_f = −56 + 9·|supp(g)∩supp(f)| + 18·|supp(g)∩W_f|,

where W_f is the blind set. These entries are 70 on the diagonal, 7 on a red pair, −2 on a blue pair and **at most 16** on a square. The last bound allows either blind count zero or two. The sum on f's own side is therefore 70+7(3−d)−2d = 91−9d.

Fix this same row f and call a column strong if its product with f is +4. A strong column contains two of the six private positives of f. Every other column contains at most one, by the [angle-two edge theorem](../2026-12-26-all-rank-fano-light-edge/README.md) and the physical pair list. Thus at least two columns are strong.

In fact **exactly two** are strong. Any two strong columns in the row meet on f by the [positive-square observation](../2027-01-01-fano-triple-129-135/README.md). They cannot meet on q, since q is outside f. Accordingly they must be a blue pair and their common negative tip at q lies on f. Three strong columns would give three different such tips, by the no-triple-use hypothesis. Yet q is exterior to f and has only one negative neighbour on it. This rules out three or more.

The two other columns must now supply one private positive each. In particular a single-point intersection cannot be negative here. If β of those two cells are blue, the cross products in the row consequently sum to 8+2β+(2−β)=10+β. Since f(q)=0, the previous identity for f·T says β=d. Thus the opposite M-row sum is at most 2·16−2d+7(2−d)=46−9d, and

    u_fᵀ M H ≥ (91−9d) − (46−9d) = 45.

This contradicts the exact value 9. No catalogue of eight-axis configurations is required.

**Replay.** Run `python3 -IB verify.py` with the standard Python library. It checks the translation, the projection arithmetic and all labelled row inventories, allowing negative singleton contacts before the positive coverage test.

