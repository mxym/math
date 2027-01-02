# Two perpendicular coherent seventeens cannot share the top cut with an empty site

Zhang, Yongxian

In an SRG(99,14,1,2), let two mutually perpendicular families of seventeen ordinary 016 fields each be individually oriented with all within-family products +2. If both have coherent cut (L,K)=(1,27), neither can have an unoccupied site. No station rank or Fano hypothesis is used. This excludes the empty-site part of this pair of cut classes, not all two-family configurations.

Use the cut notation and two-site flags of [the seventeen-site theorem](../2027-01-02-ordinary-seventeen-site-load/README.md). On unused sites the completed sign e can be chosen; L=Σe, m is site multiplicity, d its opposite-sign degree and K=Σ(9−d). Let S be the sum of the 17 signed fields, V their span, P=(27I−9A+J)/63 the real −4 orthogonal projection. The local auxiliary integer function is
```
δ=S+(A−2I)e/2=(m+6−d)e.
```
Every selected f has ⟨e,f⟩=16 and ⟨S,f⟩=48. Hence δ⊥V. Using A²=12I−A+2J gives Aδ=L1−3δ+(3−m)e. The cut moments Σq²=(7K+L²)/2, Σmq=0, Σm²=816 and Σem=Σem²=0, for q=9−d, give Σδ=6L, Σeδ=K−25, ‖δ‖²=75+(L²−5K)/2 and δᵀAδ=(9L²+21K−600)/2. For fixed (1,27) the four numbers are 6,2,8,−12.

## The unique central site and the seven positives

Either δ has a +2 and otherwise only zeros and ones, impossible by the negative adjacency form, or it has seven +1's, on a set C, and one −1 at z. Write k=|C∩N(z)|. The edge count inside C is k−6. If e(z)=−1 then k=1+m(z); the two cut diagonals already imply m(z)≤2 for this sign and δ(z)=−1, contradicting k≥6. Thus e(z)=+1, k=7−m(z), and m(z)∈{0,1}. The identity Σeδ=2 shows that C has two old negative signs and five old positive signs.

If m(z)=0, all seven lie in N(z) and induce just one edge. At v in C the equation for Aδ gives m(v)=3−e(v)(1+deg_C(v)), strictly positive. If m(z)=1, the seven are independent; denote by t the unique one outside N(z). At its six neighbors of z one has m=3−e, and at t one has m=3−2e. In fact the unique old field through z must have its positive sign at t: its scalar product with δ is zero, and no site in N(z) can have the same sign as z in that field.

There is no other unoccupied site. If m(y)=δ(y)=0 and y≠z, the number of positive δ-neighbors minus the negative neighbors equals 1+3e(y). The value −2 is impossible since there is only one negative; +4 is impossible since at most two neighbors of y are common with z, and at most one of C is outside N(z). Thus a bucket with an unoccupied site must have m(z)=0 and all other sites occupied.

For an arbitrary true ordinary g perpendicular to the whole family, δ·g=−3 e·g is a multiple of six. If m(z)=0, no such g can contain z: orient g(z)=+1 and its product with δ lies between −5 and −1, since all members of C lie in N(z), with only four g-negative neighbors there. When g(z)=0, at most four sites in N(z) carry g, by the ordinary height-two bound; hence δ·g=e·g=0. In particular all members of a perpendicular family avoid z. If the second family also has the specified cut, its unique negative δ-site must therefore be the very same z with m(z)=0.

## A necessary intersection of the two seven-subsets

For the two families write e,e′, C,C′, and j=⟨e,e′⟩, w=Σ ee′q=Σ ee′q′ (by symmetry of A), r=|C∩C′|. The two cuts have L=L′=1. Their signs correlate with each other's selected fields by zero. Let P₊=(A+4I)/7−2J/77. Then
```
(77/2)⟨P₊e,P₊e′⟩=11w−1,  (77/2)‖P₊e‖²=296.
63⟨Pe−S/3,Pe′−S′/3⟩=63j−18w+1,  63‖Pe−S/3‖²=40.
2⟨δ,δ′⟩=18j−5w+1=2(1+r).
```
The last formula uses (A−2I)²=16I−5A+2J. The other two follow from the projection matrices, S/3 being the V-projection of e. Cauchy, j≡3 (mod 4) from the cut sizes, and w≡27 (mod 2), restrict the triples (j,w,r). Flip the sign e at z and then reverse the orientation of the family. This again has L=1 and K=27 (d(z)=7), and its seven is N(z) minus C, because its δ is −δ+(A−2I)1_z. This takes the triple to (2−j,4−w,7−r). Imposing both sets of necessary inequalities gives r∈{2,3,4,5}.

## Finite audit in a single 14-neighborhood

In each seven of the first bucket, the two high sites have one coherent sign and the five low sites the other; the two signs are reversed on going from C to its complement in N(z). For a field, the selected high and low label counts on that seven balance. To generate a panel, choose the unique induced edge's end types (high/high, high/low, low/low). Label the high sites' incident fields consecutively allowing an overlap of zero or one. Add the five low sites by enumerating subsets of the still required incidences. The checker tests the cited physical two-site cut flags, including pairs with z, and uses only swaps of identically typed low sites. Each seven and its complementary seven is authorized by its own completed cut; both are checked in the convention L=1. The 336 ordered survivors have exactly three label-isomorphism types. In each, every participating field occupies exactly one high and one low site in that half.

Each half has five tips not on its internal edge. The physical pairing on N(z) matches these five to the five in the other half. The checker runs the ten double-coset representatives of permutations of the five, under actual half automorphisms found by comparing the entire multiset of 17 label columns. Swapping the two halves is allowed by flipping at z and reorienting, as above.

Choose the candidate seven C′ of the second family. It also induces exactly one mate edge, and its intersection with the first seven has size 2,3,4 or 5. Every A-field must sum to zero on C′, since it avoids z and is perpendicular to δ′. Each field label occupying one half may either be private or be matched to one label of the other half. At least s+t−17 identifications are needed for panels using s,t labels. An unmatched half-label must balance on C′, and matched labels must have opposite defects. For a label using both halves the four tips comprise two from each ordinary shore. They must contain a mate edge with opposite signs: each same-shore pair already has the external common neighbor z and hence exactly one internal common neighbor (the ordinary core supplies at least one). Testing the true 8-by-8 ordinary matrix under these two pair restrictions and maximum tip degree one gives 16 placements with one edge and 32 with two, none with zero. The masks of the canonical ordinary core come from [the ordinary pencil](../2027-01-01-ordinary-height-three-single-pencil/ordinary.py).

Finally the matching is exhaustive, rejecting two distinct completed fields if they already share two tips of the same coherent sign. For the preliminary maximum matching test, positive and negative defect classes each match only their opposite class on the other panel, and have equal sizes; a maximum matching can saturate all nonzero defects iff it does so in each such component. The exhaustive stage also checks this explicitly. All 218 sign-balanced subsets drop to 38 after the matching-size/defect test and to zero after actual label reuse is checked. It is harmless not to test further restrictions on private labels.

Run `python3 -IB verify.py` with the standard library. No external input, solver, or floating-point approximation is used.
