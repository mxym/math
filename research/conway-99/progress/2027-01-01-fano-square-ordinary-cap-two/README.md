# Marked ordinary squares: one Fano leaves at most two ordinary occupants without 026

Zhang, Yongxian

A physical induced square carrying a Fano axis carries **at most three ordinary 016 axes at any rank and on any palette**. At station rank at most 38, if there is no genuine 026 it carries **at most two**. In particular, at a site of a Fano, for any two of its four opposite-sign neighbors the full-square multiplicity in the ordinary through-star is at most two on the first entrance. The statement concerns genuine 026, not the entire raw shell.

## Short square and intersection facts

Fix a square S. Orient every field in the argument alike on S, and write s for its alternating sign indicator. The vector P=(3I−A)s has norm squared 140, equals 5s on S, has value minus the unique incident square-root sign on the 40 singly adjacent sites, and vanishes elsewhere. Its inner product with each aligned field is 28. See the [fivefold ordinary pencil](../2026-12-31-ordinary-fivefold-square-all-dark/). Neither Fano nor ordinary field uses any of the four caps: if it did, two adjacent square sites of opposite signs would both neighbor it, contrary to independent shores. Both types use exactly eight singleton wing sites (two at every root), and all their other sites are far from S.

Any two aligned Fanos on S have product four and intersect only in S by the [physical Fano intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). An aligned Fano and ordinary 016 on S likewise have product four and intersect exactly in S. Indeed the [mixed signed overlap table](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md) and [exclusion of six](../2026-12-24-fano-mixed-class-excluded/) leave products of magnitude at most four. A perpendicular pair has at most one point per sign cell; at absolute angle one there are at most three same-sign agreements and two oppositions under acute orientation. [Absolute angle two has no acute opposition](../2026-12-28-genuine-fano016-angle-two/). At three and four the acute difference is signed-unit, so the full overlap consists of respectively three and four agreements. The four actual aligned square sites determine the result, including its sign. Distinct ordinary-ordinary occupants have product four or two, all agreements confined to S, and oppositions only at sites far from S by the [all-rank square rules](../2026-12-29-all-rank-fivefold-square-dichotomy/). In particular the eight wings of every occupant are disjoint from those of every other.

## Five cannot include a Fano

Take five distinct aligned axes, exactly t of them Fano (1≤t≤5); let ℓ count positive-two ordinary pairs. Their forty wings exactly fill the available forty. Let W be their sum minus P. It vanishes on S, on every singleton and cap, hence S is blind to W. On each far site there is at most one agreement of either sign among the occupants, so W is a signed-unit field or zero. Squaring gives W²=20−2t−4ℓ. A positive value is at most eighteen, so the neutral floor and [the all-rank absence of any 014/016/018 blind square](../2026-12-26-all-rank-020-blind-squares/) forbid it. A zero could only occur at (t,ℓ)=(2,4) or (4,3); both exceed the number of pairs of the remaining ordinary axes. A negative value is impossible. This argument does not use a finite-rank condition or any absent shell.

## The four-occupant inverse

Take one Fano f and three ordinary axes d1,d2,d3 on S. Write ℓ for the number of light pairs (product two) among the latter, and ℓ_i for the light degree of d_i. Now U=P−f−d1−d2−d3 is signed-unit: it agrees with s on S, has the P sign on the eight remaining singleton sites, vanishes on caps, and far sites have at most one occupant of each sign. Direct squaring and pairing give
~~~
U² = 26−4ℓ,       f·U = 2,       d_i·U = 2ℓ_i.
~~~
At ℓ=0 this is already a genuine 026. At ℓ=3 it would be a Fano of product two with f sharing the four points of S; there is no such pair. At ℓ=2 its norm is 18 and the ordinary axis at the shared endpoint of the two light edges has product four with U. The [real mixed angle-four theorem](../2026-12-29-mixed-016-018-angle4-forces-unit026/) forces a genuine 026 at rank at most 38.

At ℓ=1 let x,y be the unique positive and negative points of f lying far from S. They are nonadjacent, as checked for all 21 squares in the literal Fano core below. Neither belongs to any of the three d_i (otherwise f and d_i meet outside S). Thus U(x)=−1, U(y)=+1, and (f−U)(x)=2, (f−U)(y)=−2. With d_x=(3I−A)e_x and similarly for y put
~~~
 v=f−U−d_x+d_y.
~~~
Here (f−U)²=14+22−4=32, (d_x−d_y)²=42 as x,y are nonadjacent, and (f−U)·(d_x−d_y)=28; consequently v²=18. This neutral integral field is genuine: a double of a norm-18 neutral field would shift to a charge-one field of cost at most 18+23−28=13<21. The unique isolated ordinary axis d_i of the light graph satisfies d_i·v=4−0−0=4. Apply the same mixed angle-four theorem to d_i and v. Hence a square with three ordinary occupants and a Fano always forces a genuine 026 in rank at most 38.

Actually ℓ=2 is impossible even without the rank assumption: the same private-point translation there produces norm 14 instead of 18, and v·f=−2 with v(x)=−1,v(y)=+1. These two common points are nonadjacent, whereas a product-two Fano pair meets on just a positive-negative edge. This last observation is not needed for the entrance bound.

Run python3 -IB verify.py for the full 21-square private-point and integer case checks. No solver or external input.

