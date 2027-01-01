# Cross contacts of sibling matching octads: at most eight, or seven with a shared cap

Zhang, Yongxian

In any SRG(99,14,1,2), suppose two different matching octads O₁,O₂ partner
the same O₀ (two alternative physical representations of signed native
028 axes). Let k=|O₁∩O₂|, E=1_{O₁}ᵀAdj 1_{O₂}, and Pᵢ=(3I−Adj)1_{Oᵢ}/2.
Then

* k=0 implies E∈{0,4,8} and P₁·P₂≥18.
* k=1 implies E∈{3,7} and P₁·P₂≥25.

These lists are necessary, not constructions. The [preceding full-cross
theorem for sibling octads](../2027-01-01-octad-two-partner-cross-cap/) supplies k≤1, E<16 in the disjoint case
and 4P₁·P₂=128+21k−7E. With a shared root, E≥2 since each mate
meets that root; E≡3 modulo 4 and E≤15. We remove (k,E)=(0,12),(1,11)
and (1,15) simultaneously, without a third partner or a palette
restriction. In particular, for three partners of one physical
octad, the sum of their three mutual 460-field products is at least 54
plus 7 for each intersecting pair. The mass −77 field Y=1+Σ_{i=0}³Pᵢ
therefore has cost at least 119 plus 14 per such pair. This replaces
a condition on a three-partner total by pairwise geometric exclusions.

## Exact extension argument, with overlap permitted

Use the full 732 sign-colored 16-root charts for O₀ and O₁ from the
preceding full-cross theorem (the same charts.cpp is included here).
In each, the projections of all 99 neighborhoods onto the old 16 roots
are known: the old graph itself, 20 sites with four contacts, 48 with
two, and 15 with zero. Identical profiles remain distinct actual sites
when selecting a new root. Either old octad can be the center. Modulo
global sign there are two possible other splits O₀=A∪B. If O₂=X∪Y
takes signs positive on X, negative on Y, the equality is
D(1_X−1_Y)=D(1_A−1_B). The four points of X each meet B twice,
and together cover every element of B twice. Likewise Y covers A.
There are exactly ten exterior points available for each four-set;
eligible **old O₁ sites are retained**, not discarded.

Choose the two four-sets, retain exactly the prescribed k,E, and
impose the signed equation on each old O₁ root w. In particular its
left side is 3([w∈X]−[w∈Y])−d_X(w)+d_Y(w), not just the two degrees;
if w belongs to O₂ it must have exactly one O₂ neighbor, and otherwise
zero or two. Pair the four sites on each new shore by every matching.
The adjacency of a shared vertex to every other named root is already
fixed by that root's old 16-profile: demand exact agreement and
one neighbor per matched site. Retain only if all newly named pairs
obey their common-neighbor quota. This constructs the full induced graph
on 24−k roots. Repeated identical root profiles can produce identical
systems: keep all frames in the count, sharing a witness only for the
identical induced graph, residual profile multiset and all four sign masks.

There are 75+k remaining sites, with their old profiles retained exactly.
The appended O₂ mask has size 0 or 2. Its old bits at the shared site,
if any, must agree exactly with its old 16-root profile (OR is taken only
after that agreement). On the combined mask impose the signed equation,
all per-root codegree upper bounds, and count it once toward its old
profile total. The remaining rows require degree and codegree deficits
of every pair involving at least one newly named root. Every supplied
integer row certificate has nonnegative value on **every** possible
column, and strictly negative value on the required target. No numerical
infeasibility or timing assertion is used.

Run `python3 -IB verify.py` (Python standard library and C++17).
The (1,15) case leaves zero frames before pricing. At (1,11) the 56
frames use 28 different certificates and 16,958 columns counted over
frames. At (0,12), 858 frames use 338 different certificates and
345,430 columns; in both cases the minimum strict margin is 1.
The checker asserts all ten root-chart counts, each surviving frame
count by class, complete certificate usage, and all margins.
