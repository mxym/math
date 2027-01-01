# Global and original 137 surplus bounds for sparse isolated 028 edges

Zhang, Yongxian

At every rank let Gabc count all raw integral fields of charge a and norm
bc, counting both signs on a neutral axis. Write b=G014 (oriented Fanos),
T=G123−99−7b (genuine 123s), E for their positive edges, H=G222 for the
Hoffman sets, U=G028−12T+2E−21b for the **oriented** genuine 028 count,
and K for the genuine 236 count. Define
    
    Δg = G137−14U−129T+27E−274b−154H−K.

Indeed the disjoint deductions before K are all fields with ≥1 positive
double (14U+129T−27E+189b), all fields with a positive triple (85b),
the 77H negative triples and the 77H genuine fields with a positive
triangle, by the [full Fano-corrected 236/137 census](../2027-01-01-all236-fano-census/README.md). The final K reserves
one isolated-positive image per genuine 236; their existence follows
also from the elementary bound e≤3 on its seven positives below. This
defines a joint full-population surplus, not the native shell count C137.

At rank 38 one can instead restrict **all** sources and outputs to the
original (zero residue) lattice, closed under station shifts, signs and
differences. It has no original Fano; in that lattice use the separate
[Δnat=C137−14U_nat−129T_nat+27E_nat−154H_nat−K_nat](../2027-01-01-native137-mass/README.md).
All population symbols on this right-hand side are original only.
On taking the sign-stable *complement* one must use Δg−Δnat, not Δnat
and not Δg with only some of its terms replaced by original stocks.
Each reverse below replaces an old field by its signed translate:
it stays in either chosen region and has the corresponding region's
census and baseline. In what follows Δ denotes the chosen surplus.
For an **oriented genuine 028** f in that population and an isolated positive edge
P={a,b} (a whole K₂ component of its positive graph), let S be the set of
negative vertices of f anticomplete to P. Write c=− or 0 for the sign
of the unique cap of P. Let B(c,m) count all such flags for which m is the ordinary matching number of
the induced graph on S (the maximum number of pairwise vertex-disjoint
edges; no anticompleteness between these edges is required). We only charge m=0,1.
Then the following is a single simultaneous inventory:
    
    2Δ ≥ 8B(−,0)+2B(−,1)+6B(0,0)+B(0,1).

It is not necessary that f come from an octad or that the Hoffman stock vanish.

## Genuine and one-double reverses

Use D=3I−A and d_x=D1_x. Reverse P to Z=D1_P−f (charge two, norm 36).
Each endpoint has five negative neighbors. Their sole common neighbor
cannot be f-positive; hence |S|=5 or 4 according as the cap is negative
or zero. The positive graph of Z is exactly P disjoint union the graph on
S, with no edges between them. On the two marks Z=1; no other f-positive
sees P, and a site outside P has the value −d_P−f there. The only
possible double is the cap: for a negative cap Z is signed-unit, and
for a zero cap t it has Z(t)=−2, uniquely.

No four positive (or negative) sites of a genuine 028 span three edges.
A triangle T already gives cost 28+39−42=25 for the charge-three
translation toward zero, impossible. A four-set with four or more edges
gives cost at most 88−56=32 at charge four. A triangle-free three-edge
graph on four sites has at least two leaves (path or claw). Translating
four positives by D1_Q−f gives cost 46, charge four, with a positive
at every leaf; the available defect 46−44=2 allows only one. Swap sign
for the other shore. Thus every component of either shore is an isolate,
isolated edge or P₃. In particular at matching number one the whole
nontrivial part of S is a single edge or P₃.

For completeness the genuine 236 three-edge shape used here is rank-free.
Let g be genuine 236 with seven positive sites P. The charge-three field
D1_P−2g has norm 81−14e(P), so e(P)≤3. A positive triangle would give a
charge-one field D1_triangle−g of norm 9. A triangle-free three-edge
four-set Q would give D1_Q−g of charge two and norm 22, but with positive
singles at its leaves. Four or more edges on four positives give even
lower norm. Thus each positive component is a single site, K₂ or a
three-vertex path. If a whole P₃ and a disjoint positive K₂=uv coexisted,
reflect its three path points L to h=D1_L−g, charge one and norm 23.
The two leaves are positive in h; no positive double can occur outside
L since g is unit and D1_L≤0 there, or inside L by its degrees. A
negative double would shift up to charge two of norm 22 with a positive
pivot (or still lower for a triple); this is impossible. Hence h is true
123, with just six positives. The adjacent old positives u,v become two
negative sites of h, both missing both path leaves. In h each of u,v has
at least three positive neighbors (negative degree at least one and
d_+=2+d_-). Their common-neighbor quota one forces at least five distinct
positives between them, whereas only four are available off the two
leaves. Thus three positive edges of a true 236 really are a matching,
independently of residue, Fano stock or palette.

If Z is genuine, the old Δ ledger charges all but one of its isolated
positive flags. For m=0 it has five isolates and one edge P, so contributes
four units, with P read uniquely. For m=1 and S having one edge, it has
three isolates, giving two units for at most two possible P's (the two
isolated edges). S with a P₃ cannot occur: a genuine 236 does not have
a P₃ and a separate positive edge, by the rank-free shape proof above. Recover f=D1_P−Z. The two shapes of Z are disjoint.

If Z is nonunit, denote by t the cap as above. It sees both endpoints
of P. Every old negative seeing P is disjoint from t: a site adjacent to
t and (say) a would give their edge a second common neighbor beside b.
Since f(t)=0, t has the same number of positive and negative neighbors
in f. Hence it is adjacent to at least two of the four points in S.
For each isolate r of Z in S, the field y=Z−d_r (charge one,
cost 37) has no positive double, no negative triple, and precisely the
negative double r and, if r misses t, also the negative double t. Mark r.
If y has one negative double, the mark recovers Z uniquely by y+d_r;
if it has two, give the flag weight 1/2, since there are at most two
marked inversions in total, **across all Z and all classes**. These y
belong to Δ: none is a positive-double, positive-triple, negative-triple, or signed-unit
Hoffman-triangle field. Nor is it the isolated-positive invoice of a
genuine 236: that invoice has a unique negative double restoring a
genuine Z, whereas our one-double inverse restores a nonunit Z. In
particular these charges do not reuse the preceding genuine-Z excess.

At m=0 all four points of S are isolates, at least two touching t; their
weight is therefore at least three. P is again unique in Z. At m=1
with S an edge plus two isolates, they contribute at least one in total,
and at most two isolated edges of Z can be P. At m=1 with S=P₃+isolate,
the one isolate contributes at least 1/2 and P is the **only** isolated
edge in Z. This proves the inequality.

## Consequences at low edge counts and for octads

Count unoriented axes here. Both sign shores have the same edge count e
by summing Af=−4f over each shore. If e=1 both orientations are charged.
If e=2, except for the following two cases, at least two flags are charged:
(i) both shores have a P₃; (ii) both are two matching edges, and the four
edges themselves form a matching octad split. Indeed, if one shore is
a matching and the other a path, both edges of the matching are charged.
If both are matchings, any cross edge between their endpoints charges one
flag in each direction. With no such cross edge the signed eight-vector
s supported on their union satisfies s·f=8, D_s²=112, D_s·f=56;
therefore D_s=2f. The induced matching has even exterior contacts; these
must be zero or two since the exterior degree sum is 104 and the exterior
pair sum is 52 (all common neighbors of pairs lie outside). Thus (ii)
really is a matching octad, without a presumed native 460.

More generally suppose an axis has an original matching octad. In either
sign, an additional isolated positive edge P must touch both original
negative edges: each endpoint of P sees two old negative octad vertices,
and if both missed an entire one of the original negative edges, the two
ends of the other edge would have two common neighbors in P. Original
negative octad points have no negative neighbors outside that octad
(an outside negative sees two old positives). Thus only the residual
negative edges, not the original two, can supply a matching in S.
When e=3, both orientations' one extra edge is charged. When e=4, the
remaining two edges on each side obey the same dichotomy as for e=2:
either both residual sides have a P₃; or they form another physical matching
octad by the same zero-norm proof; otherwise at least two flags are charged.
A **five-edge double grid** has just one extra edge per shore beyond
the two original grids; each extra edge touches all four old negative
edges, and touches the fifth negative edge by the
[opposite-isolate theorem](../2026-12-22-five-edge-double-grid-price.md).
So each sign gives m=0, paying at least three units independently in
the single weighted inequality.

In particular, Δ bounds from above the **sum** of the following disjoint
unoriented counts: all axes with e=1; all e=2 axes outside (i),(ii);
all e=3 axes admitting a grid; all e=4 single-grid axes not having both
residual sides P₃; and **six times** the five-edge double-grid count.
In the original population at the earlier L+226 endpoint N=691, F=1 one has Δ=0, so all five
counts vanish. No four-edge double grid is excluded here. This does not
remove the entire N=691 face or the L+226 branch.

For an independent standard-library check of the small shore shapes,
weighted inverse tariffs, the sparse matching dichotomy and the edge-cost
arithmetic run `python3 -IB verify.py`.
