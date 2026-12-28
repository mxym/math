# A whole-fourth nonedge price paid by single-root 230s and actual Fanos

Zhang, Yongxian

Work on the rank-38 fourth entry, with no genuine 018 or 026, allowing genuine
125, 230, and either choice of 228. Let D be the number of unoriented 016 lines,
F the number of unoriented neutral weight-14 Fanos (=G014/2), V the number of
genuine positive-charge 230s, T the number with two disjoint physical roots,
and J the sum of the numbers of physical positive edges of these 230s. Let P
count actual rooted 230s with a positive edge. For EVERY integer k>=0,

    32kD - 4158k(k+1) <= P+21F <= min(V-T,J)+21F.            (1)

As a consequence, a solution at D=433 needs at least **4,364 distinct
single-root 230s with positive edges**, not just 4,364 support contacts.
Without such a 230 one must have D<=296. An exact original-221 price, using
only the J part of (1), now gives **V<=19,323** throughout both supports
(previous cap 19,676). No graph or remaining support is excluded by the
interval alone.

## Opposite pencils force conflicts

For an unordered physical nonedge pq, orient its t lines positive at p and
negative at q; take all 016s that can be so oriented. Their signed C8 cores
have eight vertices on each shore, each with four neighbours on the other
shore, hence each line belongs to 32 nonedge pencils. The 99-vertex graph has
4,158 nonedges. For an unordered pair of 016s choose acute signs; call it red
if its absolute product is two and two common same-sign entries are both plus
(or both minus). This definition is independent of simultaneous reversal. A
subcollection in the pencil having no such pair has at most two elements:
the [opposite-cap-two proof](../2026-12-27-rank38-no230-opposite-cap-two/)
requires only that every magnitude-two pair in that collection is pure with
two agreeing sites on different shores; 230 elsewhere does not affect it.
Indeed a nonred two-pair cannot have an opposition: that would require three
agreements in just two sign cells. These hereditary hypotheses were also
spelled out in the [station-deletion proof](../2026-12-28-rank38-double-root-local-deletion/).
Accordingly nonred pairs form a triangle-free graph on the t lines. By
Mantel their number is at most floor(t^2/4). There are at least
floor((t-1)^2/4) red pairs, at least kt-k(k+1) for every k
(the exact values at both t=2k+1 and t=2k+2). Thus the left of (1)
lower-bounds the total number of red-pair/actual-opposite-nonedge incidences.

## The two physically different payments

Fix one acute red pair f,g (signed up to simultaneous reversal and swap).
Its q oppositions and 2+q agreements obey q=0,1,2: each agreement sign
cell has size at most two, by the [three-same-mark budget](../2026-12-26-all-rank-016-angle-five-independent-339/).
The two opposite-pencil sites must be either *both* agreements or *both*
oppositions. One of each would give opposite ratios of the two fields at
the two sites, so they cannot form a pencil with these two lines.

**Agreement payments.** Make a two-site agreement cell positive, on a,b.
It is a nonedge. The [global inverse](../2026-12-26-230-roots-global/)
gives the actual positive-charge 230 w=d_a+d_b-f-g, with physical root ab,
where d_x=(3I-Adj)e_x. For any agreement z on the opposite shore, the actual
unit coordinate is w(z)=2-[za]-[zb], so z sees at least one of a,b.
If z sees exactly one, the other pair is the sole opposite nonedge in
that column, and z is a positive of w adjacent to the seen positive root
endpoint. Thus w has a positive edge. This is an actual-edge test, not an
unoriented support charge.

* q=0: both agreements lie on the repeated shore, hence no payment.
* q=1: the agreements have sizes two and one. Their one possible nonedge
  consumes at most one copy of this rooted w, necessarily with a positive edge.
* q=2: the agreements have sizes two and two. Both shores now give a genuine
  230, the second by simultaneous reversal. In the two-by-two physical
  adjacency table the unit coordinate rule costs at most one missing cell
  in each column AND in each row. Consequently at most two incidences must
  be paid. If any cell is missing, each of the two 230s has a positive edge
  (use its column or its row). There are two distinct actual rooted fields
  available, each worth **one**: if there is one nonedge use one, if there
  are two assign one to each. They cannot be the same field, since the
  distinct roots would constitute a disjoint double, whose four positives
  are independent.

Across different parent pairs a paying field cannot repeat: shared double
roots were [excluded](https://github.com/mxym/math/commit/a2a1bc12abf267e9205eeed47b2d6f940a3dd27f);
a disjoint double root has [four independent positives](../2026-12-28-230-disjoint-tricolour-bridge/).
Thus any payer has just one actual root, which fixes the signed parent sum.
[016 Sidon](../2026-12-24-all-016-sidon/) fixes the unordered pair of signed
parents, up to the harmless simultaneous sign choices already removed.
Agreement payments are at most P, and P<=V-T and P<=J separately.

**Opposition payments.** They occur only at q=2. If the two opposed stations
have the same sign in f they cannot belong to its opposite-nonedge pencil;
otherwise choose order/signs so (f-g)(r)=2, (f-g)(s)=-2. Only a physical
nonedge rs incurs a payment. Set h=d_r-d_s-(f-g). It is neutral and integral
in the real -4 eigenspace. Its norm is 42+28-2*28=14: d_r.d_s=2 on
nonedges and (d_r-d_s).(f-g)=7*4. Hence it is the ordinary signed Fano;
in particular h(r)=+1, h(s)=-1. Up to overall sign its plus/minus shores
have seven sites each, four opposite neighbours per site. Its opposite
nonedges comprise just 49-28=21 unoriented pairs. A Fano axis and such
an unordered nonedge uniquely recover, up to sign, f-g=d_r-d_s-h:
orient h once and take r positive. The nonzero signed 016 sum f+(-g)
again has a unique unordered split by Sidon; its absolute parent pair
is consequently unique. This gives at most **21F** opposition incidences.
The argument need not assume that all 21 charges are realized. No charge
is claimed once per orientation. Adding these two disjoint types proves
(1). Other valid inequalities may reuse F for their own prices; we do
not assume their sets of Fano flags are disjoint.

## Global specialization and exact certificate

The rank-38 full stock has F<=56. Taking k=1 in (1), at D=433 this gives
32*433-8316-1176=4364; if P=0 use floor((8316+1176)/32)=296.
On the original 221-coordinate stock V=344*U230, J=693*344*atom471.
The new row is J+21*G014/2-32D+8316>=0. Also used is the previous physical
[actual-square price](https://github.com/mxym/math/commit/870d1f230efca132d8bd50f3271b85d1ce7ceccb):
H2 <= E123+21F and H4 <= min(b4,E024/2); for all k,
H2+H4>=20kD-2079*C(k+1,2). These are separate true inequalities on the
same graph, not additive claims of extra Fano capacity. The cone and 042
prices use the same whole-fourth rows, physical +3-stock and multiplicities
as that publication; neither U nor V is set to zero. The exact receipt
in price.json proves -V - v = sum(nonnegative prices)+sum(equalities)
with -19324<v<-19323 and a strictly positive multiplier on the new row.
The integer ceiling on V follows. Root counts, existing local theorems
and Mantel are mathematical inputs, not conclusions of the LP.

Run `python3 -IB verify.py` in a full repository checkout. The checker first
checks the finite red-cell tables, convex tangents and endpoint arithmetic.
It reconstructs the original published stock; it checks every coefficient
on all 221 coordinates (70 positive and 52 signed rows) with exact fractions.
It uses the standard library only. Optional paths for a split checkout:
source verify.py, four-family ZIP, small-shelf verifier, six-type replay.tar.gz,
fourth-angle-five joint.b64, as in the preceding stock publication.
