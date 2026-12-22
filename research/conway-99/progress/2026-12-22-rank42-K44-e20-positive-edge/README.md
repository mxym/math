# Twenty grid edges are impossible in the positive-edge pure K4,4 layout

Zhang, Yongxian

Assume an actual K4,4 eight-label Hoffman binary relation in one
maximal extension with no eligible Fano line. Use the remaining
pure three-plus-three layout, with its genuine 123 field h
having one positive edge. Then the sixteen-site W grid cannot
have exactly twenty edges. Together with c479b72b (the independent
positive case), the admissible pure-grid edge counts are 8,12,16
under either positive-edge count. This does not exclude the
remaining pure K4,4 layout, the full M52 branch, or rank42.

## Correct positive-edge populations

The two pure positive triples are P_A and P_B. An actual
positive edge goes between them; label its endpoints a0,b0.
Every positive has six negative neighbors except the endpoints
which have seven. The seventeen negatives have d_P=d_N+2,
hence two negative edges, disjoint by the general true123
[negative matching lemma](../2026-12-22-rank-free-true-unit123-matchings.md). The four exceptional negative
endpoints have three positive neighbors, while the thirteen
ordinary negatives have two.

A cross positive pair has two common negative neighbors, or
one if it is a0,b0: no common zero can see both, as the two
pure manners of positive contact are disjoint, and the
positive graph is only an edge. At a fixed A-positive a the
number of ordinary negative footprints confined to A and
containing a is thus
    2[a=a0] + sum of (#B-positive neighbors of x minus 1)
             over exceptional negatives x adjacent to a.
The corresponding formula holds on B.

No exceptional negative can have three positives in just one
part. If one were pure A, the two nondistinguished A positives
would each need a distinct B-majority exceptional endpoint
with it as its minority neighbor. Only one other exceptional
endpoint remains. It cannot be another pure A (the needed
compensations would be too numerous), or pure B (would itself
need two A-majority compensations). If it has B majority,
the ordinary within-B degrees are 2 at b0 and 0 elsewhere,
impossible. If it has A majority, the ordinary within-B
degree sum is three, also impossible. The argument is symmetric.

With all exceptional endpoints mixed, let m be the number
with B majority. The ordinary within-A degree sum is 2+m
and is even. Values zero and four of m would lead to the
ordinary within-part degrees (2,0,0) in one part. Thus m=2.
In each part there are two ordinary same-part footprints
and all others are mixed: nine ordinary negatives have one
positive in each part, two see two A, two see two B, and
the four exceptional negatives split equally between their
two mixed types. In each part the three positive pairs have six total common
neighbor incidences in its three pairs, of which four are
already occupied by negatives (two ordinary same-part and
two exceptional majority). Thus their exterior two-label
sites contribute exactly two common-positive-pair incidences.
No exterior site can see three positives. The aggregate
positive contacts from either opposite pure side are 22
(the positive-edge endpoint has six zero neighbors instead of
eight), so the exterior VA and VB histograms for 0,1,2 positive
contacts are both 10,18,2. The positive-edge endpoints have
three two-label neighbor quotas per opposite-side old label;
other positives still have four.

## Individual W-degree caps and exact moment replay

W is the 16-site binary kernel word of cross two-label sites.
All W degrees are even. At an ordinary negative with two
A contacts and no B contact, the sum of common-neighbor
counts against the three B positives is six. At most one is
consumed by the positive edge a0,b0, and there is no other
old contribution, so at least five are exterior VA contacts.
Since each such site sees at most two positives, this requires
at least three distinct VA neighbors. The A-label quota is
2d_VA+d_W=8, hence d_W≤2. Reverse the parts for the other
same-part ordinary type.

At an exceptional negative with two A contacts and one B,
five common-neighbor incidences are required against the
three B positives. At most one comes from the positive edge
and at most two from its unique negative mate (the mate is
mixed). Thus at least two exterior incidences require at
least one VA site, and the same A-label quota gives d_W≤6.
The opposite exceptional type is symmetric.

The exterior label-profile construction, the half-field
exterior height cap, the same-shore degree cap, and the
doubled strongly regular moment rows are exactly as in the
[independent-positive e20 checker](../2026-12-22-rank42-K44-e20-independent/README.md). In particular
each profile lists contacts to individual compatible
two-label exterior stations; the only quotient is permutation
of old labels within A,B, not a physical symmetry. Cross
label populations are one, within-part populations five.
A V site sees p positive and p+2 negative neighbors, and
the endpoint positives use degree three in each opposite
old label. At a zero station of an actual 028 half-field
we require height at most five; at a support station the
same-shore degree into its complementary two-label class
is at most two. For distinct classes j,k the doubled moment
identity is 2 sum d_j d_k+2E(j,k)=4n_j n_k; repeated
classes use sum d_j(d_j−1)=4 binom(n_j,2). All profile
counts and caps are independent of an optimizer.

Run python verify.py. It rebuilds the 368 profile columns
in 44 coordinates and checks twenty-five rational source
coefficients, a nonnegative value on each physical column,
and value −1 on the fixed right-hand side. The extra global
forest and aggregate edge-cap rows have zero coefficient.
