# Two 016s per opposite nonedge throughout the fourth rank-38 branch

Zhang, Yongxian

Assume rank 38, no genuine 018 and no genuine 026. Genuine 230s are **allowed**.
In fact we prove the physical pencil cap below using the indicated actual angular
spectrum, Fano theorem and local square exclusion; the number 259 then follows
without an optimization.

* On each physical nonedge p,q at most **two** unoriented ordinary 016s put
  its ends on opposite shores. Consequently **D=G016/2 <=259**, down from
  339 on the two genuine-230 supports. The no-230 sector already had this
  cap; extending it to the surviving +230 sectors is the new point.
* On both remaining supports, with or without genuine 228, the original-221
  prices now give **V<=10,597, A>=7,352, A+V>=15,514** for genuine
  positive-charge 230s (V) and 125s (A). In particular 260,...,339 are
  excluded as whole-graph D values. These statements do not exclude either
  entire support or settle the Conway problem.

## Why product four cannot occur at this nonedge, including with genuine 230

The angular inputs for different physical 016 lines have |product|<=4;
see the [global root paper for both high-angle references](../2026-12-26-230-roots-global/).
An absolute product three would give true 026. Orient a four-contact
acutely. Its difference has norm 24 and is signed-unit (translating a
double by its station gives an absolute-charge-one field of norm at most
19, below the floor 21). Thus the two lines intersect in precisely four
agreements, two on either shore by the same-sign cell bound. We use here
the **local four-contact classification**, not any no-230 global ledger:

1. The [four-site neutral shift](../2026-12-27-opposite-cap-three/) treats
   the four sites themselves. For a cross nonedge p,q, shift
   d_p-d_q-f-g, of cost 26. A three-edge path or disjoint two-edge matching
   makes this an actual unit neutral 026; the empty case produces a
   forbidden double on a norm-21 charge-one field. The published local
   result explicitly assumes only genuine 026 absence, not 230 absence.
   The only possible graphs left are one edge, a two-star, or a square.
2. In the [common two-star lemma](../2026-12-27-016-no-star-edge/), at
   the two leaves p,q at least one of the 016s has a single common
   negative cap, the center. Its other common negative is blind to both.
   The C8 nucleus makes that blind site and center have two common positive
   neighbors outside p,q. The other core must supply another, since it
   shares neither of those positives. This violates codegree two. This
   uses only the two actual C8s, not what other lines occur.
3. The [one-edge exclusion](../2026-12-27-angle4-square-only/) uses exactly
   the two specified cores and two forced actual norm-21 fields. Both are
   signed-unit by the universal charge/neutral floors; their positive-edge
   structure is deduced from SRG codegrees. There are no 228/230 inventory
   variables in its local proof. Concretely the two-core [blind-edge
   enumeration](../2026-12-27-016-no-star-edge/BLIND.md) rejects the
   (3,3) and (2,3) edge square-count pairs, leaving exactly 3,600 rooted
   (2,2) boards. The one-edge checker filters by the two 121s, physical
   external height-two independence of each 016, graph degrees/codegrees,
   and exact local exterior counts. It dispatches 2,095+1,307+195 boards
   directly; three expand to 40 completions on 32 vertices, with
   33 empty-row contradictions and seven exact integer separations.
   It has no test for absence of 230. Only the separate older *scalar
   corollaries* were conditional on that absence; none are inputs here.
   To cold-replay run `python3 -IB blind_edge.py --full` in
   2026-12-27-016-no-star-edge and `python3 -IB verify.py shallow.b64 deep.b64`
   in 2026-12-27-angle4-square-only.

Therefore the acute four-contact is an entire square. All four opposite-
shore pairs in it are actual **edges**. A signed +4 in a nonedge pencil
is impossible. A signed -4 after orienting both lines positive at p is
also impossible because in acute orientation every common site agrees.

## The three-source obstruction

At a fixed physical nonedge p,q orient every line by x(p)=+1,x(q)=-1 and
put delta=d_p-d_q. Then delta²=42, delta.x=14. Two sources x,y of signed
product j give neutral delta-x-y of norm 18+2j. Thus zero is impossible
(no genuine 018; such a short neutral is automatically signed-unit).
For j=-1 one obtains a true 016 which together with x,y sums to delta;
all mutual products are -1, so the three lines are distinct. Such a
[nonedge 016 tricolour has already been excluded at all ranks](../2026-12-27-no-pure016-root-tricolour/).
In light of Section 1 only signed -2, +1, +2 are available.

Suppose first two of three sources, x,y, have product -2; then
h=delta-x-y is a true Fano of cost 14. The third source z has
h.z=14-x.z-y.z >=10. But (h-z)² <=30-20=10, below the ordinary
nonzero neutral minimum 14; h-z cannot vanish since the two norms differ.
So **no negative-two edge can have a third source**.

If all three products a,b,c are positive, let W=x+y+z-delta. It is an
ordinary integral neutral of norm 6+2(a+b+c). Its three products against
the sources are 2+a+b,2+a+c,2+b+c. The four unordered cases:
```
(1,1,1):  norm 12, below the nonzero neutral minimum.
(1,1,2):  norm 14, a Fano of absolute product 5 with an end source.
(1,2,2):  norm 16, another 016 of product 5 or 6 with a source.
(2,2,2):  norm 18, a genuine forbidden 018.
```
The (1,2,2) case uses the distinct-line bound four; the products 5/6 rule
out equal or opposite lines. For (1,1,2) use the separate [all-rank
Fano x 016 absolute-five prohibition](../2026-12-23-fano-support-and-016-signed-mass.md),
not a conclusion for one terminal palette. Briefly, their norm-20 difference
is a signed-unit field, so the five common sites agree. The Fano-support
signed-mass bound forces a 3+2 split. On the three-site shore there are 12
required internal 016 contacts. At most six come from the outside negatives
(each sees at most one of these three Fano points); at most five from the
two inside negatives (their common-neighbor cap is two). Eleven do not
suffice. No absence of 125,228 or 230 is used there. This exhausts the
pencil and proves the pointwise cap. Every 016 has 32 opposite nonedges,
and the graph has 4,158 nonedges, proving 32D<=8316.

## Exact new stock on both supports

We substitute **only the newly proved** 259-D>=0 in the original-coordinate
stock. All three certificates have a positive multiplier on it; none needs
a no-230, no-125 or no-228 assumption. A=344U125,V=344U230 are genuine.
In the lower bound on A the genuine N=G123-99-7G014 is used, with its valid
positive-edge bound E=693(344a769-343a770)<=N; the other two prices do
not need that extra row. Local 042, Fano, color and other source rows are
the [published unrestricted original 221 inventories](https://github.com/mxym/math/commit/7c0df399a84cfdd0f50989c4565c2e98bfd6f91c).
Only non-color equalities are the two absent genuine shelves.

The certificate for -V uses 49 positive and 36 signed rows, for A 48+37,
and for A+V 48+52. Exact rational floors are -10,598, 7,351, and 15,513
respectively. In particular the last price, close to an integer, is checked
strictly with fractions, not by tolerance. No attempt is made to add
separately optimized endpoints as if one graph attained all of them.
Replay `python3 -IB verify.py` from a full checkout, stock Python. For a
split checkout give five paths in order: the pinned 15029 source loader,
four-family ZIP, small-shelf verifier, six-type replay and fourth-angle
joint.b64. Every one of the 221 entries is reconstructed.
