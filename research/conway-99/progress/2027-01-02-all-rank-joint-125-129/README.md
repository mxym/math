# The simultaneous Fano and ordinary charges at 125 and 129 need no rank assumption

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2), let b₁ count unordered pairs of distinct ordinary 016 axes of absolute product one, and O those with an opposition in the acute orientation. Let m₁ count absolute-one Fano pairs and L₀ the all-red Fano triples through a common site (each pair meets only there). Let A₂ and A₄ count perpendicular Fano/ordinary pairs sharing two and four sites, respectively. All axes are unoriented. For genuine signed-unit inventories G125 and G129 of sum −11 and norm squared 25 and 29, respectively, one has at **every station rank**:

    m₁ + O + 2A₂ + 4A₄ ≤ G125,
    L₀ + b₁ − O ≤ G129.

In particular

    m₁ + L₀ + b₁ + 2A₂ + 4A₄ ≤ G125 + G129.

These statements also hold for selected subfamilies. The ordinary 125 and 129 contributions always have an isolated positive site. The two inequalities, not their sum and its summands separately, are the usable budgets. No rank-38 transfer or assumption that the ordinary private diagonal exception vanishes is required.

## Why every opposed pair has the required shape

Use the **same-shore exception** in the [all-rank ordinary theorem](../2027-01-02-all-rank-ordinary-no-light-pair/README.md), not just its exclusion of a light square. For two distinct ordinary axes, the occurrence of any two sites in the same sign cell, after reorientation, permits only a four-contact heavy square or a pure two-site same-shore intersection. Their absolute products are four and two respectively. Thus for absolute product one every cell contains at most one site. In acute orientation the number of agreements is one larger than the number of oppositions. The possibilities are exactly (1,0) or (2,1), and in the latter case there is one agreement on each shore.

This supplies at every rank the full hypothesis needed for the [ordinary angle-one invoices](../2027-01-02-125-acute-fan-cost/README.md). In particular O here is **all** opposed pairs, not just a subpopulation defined by an additional sign test. We record the remaining steps to make the scope explicit.

## Recovering the ordinary pair without a marked site

Write c_z=(3I−A)e_z. For the opposed case take z the sole opposition and orient the two parents a,b positive there. For the single-site case take z the sole intersection and again orient both positively. Put ε=a·b, equal to −1 or +1 respectively. Then

    Y=c_z−a−b,   Y²=27+2ε,   Y·a=Y·b=−9−ε.

Indeed c_z²=23 and c_z·a=c_z·b=7. The only same-sign site is z, where Y(z)=1. At a neighbor of z neither parent is positive and they are not both negative, so Y is 0 or −1. Elsewhere the sum of the two parents is 0 or ±1. Thus the resulting 125 or 129 is genuine and z is isolated on its positive shore.

At a fixed z the two parents are recovered: their products with c_z−Y are 16+ε, whereas an unrelated ordinary axis gives magnitude at most eight. Suppose another representation at s≠z has parents a′,b′. Since the two positive marks are isolated, a(s)+b(s)=−1 and a′(z)+b′(z)=−1. In the single-site case the parent vanishing at s has product ten with c_s−Y. A distinct axis gives magnitude at most eight, and a repeated axis gives magnitude seventeen. In the opposed case the two products with c_s−Y are 8 and 1, so neither parent recurs, even up to sign (a recurrent one would give magnitude fifteen). The two-by-two cross-product matrix therefore has row and column sums 8,1 in some order. Its entries have absolute value at most four. This forces three +4 entries and one −3, contradicting the [all-rank ordinary product-three exclusion](../2026-12-28-all-rank-016-product-three-excluded/README.md). This proves injectivity in both cases.

## Keeping the other stocks disjoint

The [unmarked Fano pair and mixed invoices](../2027-01-02-mixed-zero-four-125/README.md) already give m₁+2A₂+4A₄ at every rank. Their disjointness checks against an opposed ordinary pair use only its shape above, the isolated mark and the all-rank product bounds. Explicitly, for a mixed invoice in the form Y=c_s−f−d with f Fano and d ordinary perpendicular, both positive at s, s=z is excluded by f·(a+b)=14. Otherwise z is isolated, so f(z)+d(z)=−1. If d(z)=0, d·(a+b)=9, impossible since the bounds are eight or exactly fifteen in absolute value for a repeated parent. If f(z)=0, f·(a+b)=7 forces products three and four, with no opposition by the [mixed short-difference rule](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md). But f(s)=1 and (a+b)(s)=−1.

For a Fano-pair invoice Y=c_s−f−g the parents have product +1 and are positive at s. If z=s then a·(f+g)=15 is impossible. Otherwise each row and each column of the ordinary/Fano cross-product matrix again has sums 8 and 1 in some order, since all four parents have product −8 with Y. The Fano parent whose column sums to eight has product four with both ordinary parents, including the one negative at s. This contradicts absence of opposition at mixed product four. Here and above we use the mixed absolute cap four (the [angle-six exclusion](../2026-12-24-fano-mixed-class-excluded/) and the preceding angle table).

Finally a [red Fano triple](../2027-01-01-fano-triple-129-135/README.md) yields a genuine 129 of the form Y=c_s−f₁−f₂−f₃, with Y(s)=0. If it coincided with a single-site ordinary invoice, z≠s, and at least two of the Fanos vanish at z. Either has product −9 with Y and therefore product nine with a+b, contradicting the same mixed cap. Red triple injectivity at all ranks is part of the cited theorem. This proves both simultaneous bounds.

Run `python3 -IB verify.py` for a small independent check of the sign populations, translation arithmetic and cross-product impossibilities. The geometric results used above are separate inputs, not conclusions of the script.
