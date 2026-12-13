# A disjoint-support obstruction in the positive chart

Let S be a binary Sidon set of size 76 in dimension twelve, of affine hyperplane width at most 45, sum g nonzero. Assume the polar rank of the second weight bit on g⊥ is ten, with q(a)=0 at the nonzero radical element, split 36+40 by a and projected 40-side second-moment rank two in X=ker(a)/⟨g⟩. In the notation of the [positive-chart parity result](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md) assume

    λ=1/8,       Z empty,       L identically zero.

**Conclusion.** The cell sizes **(12,12,8,8)** are impossible under these hypotheses. Neither other size profiles nor other values of the affine function L or the signed mean are excluded here.

Use the linear splittings X=Y⊕W and Y=K⊕B of that result. The four cell labels lie in B. Their common direction in X is E=K⊕W, with dim K=6 and W={0,u,v,w=u+v} marked by ξ(u)=ξ(v)=−1. Use actual entries in E, with multiplicities. By the [repeat and occupancy result](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) each cell has sum zero, and at most three pairs on the whole 40-side are identified by the projection killing W. Within X each nonzero direction has capacity two and the zero direction has capacity one.

## 1. Two sheets, one polar form

For a cell C of size n put, writing each of its entries as (y,z)∈K⊕W,

    v_C^0(t) = ∑ χ_t(y),        v_C^ξ(t) = ∑ ξ(z)χ_t(y),          t∈K*.
    g_C^η(t) = v_C^η(t)/4 modulo two,       η=0 or ξ.

The zero superscript denotes the trivial character. Both exponents are quadratic. Indeed the evaluation has an even weight b by zero sum in E, and v_C^η/4=n/4−b/2 has parity n/4+binom(b,2). The fixed offset from ξ alters only affine terms. Both polar forms have the **same** matrix

    M_C = ∑_{(y,z)∈C} yyᵗ

on K*. Write A_C≤K for its image, the polar support, distinct from the set of ones of a Boolean function. If d is the affine dimension in K of the projected list, the augmented matrix D with columns (1,y) has rank d+1. The first row and column of DDᵗ are zero by even cardinality and zero projected sum. Its other block is M_C. Hence

    rank M_C ≥ 2(d+1)−n,                                             (1)

by the rank inequality for a product. This uses columns with multiplicities throughout.

At any **nonzero** t on the trivial sheet, the four full Walsh values on the 40-side extending t across B are 0 or ±8. Indeed they are outside the marked negative sheet and none is principal. By four-character inversion each |v_C^0(t)|≤8 and

    ∑_C v_C^0(t)² ≤ 64.                                             (2)

Consequently a twelve-cell projects to affine dimension six in K: a smaller span would have a nonzero annihilator of its directions, giving magnitude twelve. By (1) it has polar rank at least two, so g_C^ξ is not identically zero.

## 2. The eight-cell cannot have zero exponent

Let I be an eight-cell. Let U≤E be the span of its differences in X and s=dim U, so d=s−dim(U∩W). First s≥5, including the case of a repeated X entry.

* For eight distinct entries the augmented dependency code has dimension 7−s and contains the all-ones word. Apart from zero and the all-ones word, its only possible weight is four: two is impossible and six is excluded by complementation. Each weight-four word gives a plane using three directions twice each. Different planes have disjoint direction sets since a twice-used direction determines its two pairs. Thus there are at most floor(28/6)=4 such words, implying s≥5. When s=5 there are exactly two complementary planes and when s=6 none.
* For a repeated X entry x the six remaining entries are distinct with sum zero. They have no four-point plane (its complement would repeat), so their only nonzero augmented dependency is the all-ones word. They span an affine four-space and their fifteen directions are precisely the nonzero vectors of its direction space. The point x cannot belong to this affine span since then its two copies paired with any of the six would use one of these directions twice more. Thus s=5.

Write ℓ_I(t) for the number of unordered pairs in I with X sum t. Define

    ρ_I = ℓ_I(0)+ℓ_I(w)+ℓ_I(u)+ℓ_I(v) ≤ 3,
    m_I = ℓ_I(0)+ℓ_I(w)−ℓ_I(u)−ℓ_I(v),
    h_I = #{t : |v_I^ξ(t)|=8},       b_I = wt(g_I^ξ).

Since the signed values can only have magnitudes 0,4,8, Parseval gives

    16 b_I + 64 h_I = 64(8+2m_I),      b_I=32+8m_I−4h_I.              (3)

The term m_I counts signed projected coincidences, not only repeated X entries. To have signed magnitude eight the frequency (t,ξ) must annihilate U. This is possible exactly when ξ is trivial on U∩W: sufficiency follows by extending the prescribed functional on U+W which vanishes on U and restricts to ξ on W. All solutions then form a coset of the annihilator in K* of the projected directions, of size 2^(6−d).

If h_I>0, then U∩W⊆⟨w⟩, so **in this case** d≥4 and m_I≥0. Thus h_I≤4 and b_I≥16. If h_I=0 then m_I≥−3 gives b_I≥8, in particular nonzero. A nonzero quadratic Boolean function on a six-space has weight at least 16: a nonconstant affine one is balanced and a nonzero polar rank gives sign bias of absolute value at most one half by the quadratic Walsh formula. This proves b_I≥16 also in the empty case.

## 3. Main contradiction

Under L=0 the parity result says that at each t exactly **one** of the four g_C^ξ equals one. The four supports partition K*. All four functions are nonzero by §§1–2. As the least possible nonzero weight is sixteen, every one has weight sixteen. This is equality in the quadratic sign bound, forcing rank two and constancy on the polar radical. Thus each A_C has dimension two and the one-set of g_C^ξ is a single affine coset of A_C⊥.

Choose one twelve-cell P and one eight-cell I. Since their one-sets are disjoint,

    A_P ∩ A_I ≠ 0.                                                   (4)

Otherwise the four independent linear equations defining the two affine cosets could be solved simultaneously. By (1) applied to I, 2≥2(d+1)−8, so d≤4. Let H≤K* be the annihilator of the directions of the projection of I into K. It has dimension at least two. It annihilates A_I as well: evaluating any t∈H on the projected points gives a constant, so M_I t is a constant times their zero sum.

On the **trivial sheet**, each t∈H has |v_I^0(t)|=8 since all terms have the same sign. By (2) v_P^0(t)=0 for every nonzero t∈H. Yet g_P^0(0)=12/4 mod 2=1. Choosing independent a,b in H gives

    aᵗ M_P b = g_P^0(0)+g_P^0(a)+g_P^0(b)+g_P^0(a+b)=1.

On the other hand, by (4) write the rank-two alternating matrix M_P as xyᵗ+yxᵗ with 0≠x in A_P∩A_I and y completing a basis of A_P. This expression holds because the only nonsingular alternating two-by-two matrix over the binary field has both off-diagonal entries one. Every element of H kills x, so the same polar pairing is zero. This contradiction proves the result. The argument does not require the cells to project injectively, and at no point uses the old bound eight on an entire two-cell cut.

## 4. Additional direction information at equality in §2

Independently of §3, an individual eight-cell with b_I=16 under the stated capacity and occupancy restrictions has exactly the following alternatives.

1. If h_I=0 then m_I=−2. Since ρ_I≤3 and ρ_I≡m_I modulo two, necessarily ρ_I=2. Both pairs are ξ-negative, so no repeated X entry occurs. If s=6, no direction can occur twice in I, since that would give a plane. Thus u and v each occur once, W⊆U and d=4. If s=5, there are two complementary planes; U meets W in at least one dimension, giving d=3 or 4.
2. If h_I>0 then (3) and h_I≤4, m_I≥0 force h_I=4 and m_I=0. Therefore d=4, s=5, U∩W=⟨w⟩, and ρ_I=0 since every pair counted by ρ_I would contribute positively to m_I. Again the entries are distinct, and the two complementary planes occur.

In particular two six-dimensional cells satisfying this equality would consume four projected coincidences, already forbidden. This direction classification is not used in place of (1).

## 5. Local checks

Run `python3 -BS controls.py` with assertions. The program fixes actual W directions for a six-dimensional cell, three two-plane examples and one list with an X repeat. It checks both transforms, common polar entries, signed pair counts, high sizes and weights. The first four examples have weight sixteen. The repeat has multiplicities (1,2,0,0) in the order 0,u,v,w, so h_I=0, m_I=−1 and weight 24. For each equality example it also checks all 91 two-dimensional supports meeting A_I nontrivially, verifying their restriction to H has dimension at most one. These are single-cell controls, not full configurations satisfying L=0.
