# The full two-positive-edge shelf at 343

Zhang, Yongxian

Assume the Conway graph has no genuine 226. Let A_k count its actual
positive-charge unit 127s with k positive edges. Among all positive-charge
raw 343 fields H, let B_i count those with i positive edges, and define
N as the number of unoriented genuine 018 axes. The following is exact:
```
i <= 2,   B_2 = A_2+3 A_3+36 N.
```
The two summands count disjoint global physical classes: positive 2K2
(and possible extra isolate), and positive two-edge path (and possible
extra isolates), respectively. A raw 343 need not be a genuine 343.
The second, path-shaped summand has its direct rank-free bijection to
marked 018s regardless of whether 226s occur, **if counted as marked
positive two-edge paths**. The classification by edge total and
the matching inverse below are asserted on the no-226 face.

**All raw shapes in scope.** Use K for adjacency and D=3I-K. For
a charge-q integral field, sum H=-11q and KH=-4H-2q. A positive
double or larger in a raw 343, after subtracting its site column,
gives a charge-two field of squared norm <=26. Equality gives a
genuine 226 (both double signs are forbidden there by translation
and the charge-one minimum or charge-three mass); a positive coordinate
at least three would give at most 12, below mass 22. Thus on the
specified face all positives are singles. The sum of H(v)(H(v)+1)
is 10. A negative triple would leave at most two positive sites, but
would need neighbor sum six. Larger negative coordinates already
exceed the budget. Write m for the number of negative doubles; the
positive count p=5-m. A double must see at least two positives
(neighbor sum two). With m>=3 this forces exactly three doubles all
seeing the same two positives, violating codegree at most two.
Only m=0,1,2 occur.

A positive triangle would give a nonzero neutral field of squared
norm four by subtracting the three site columns from H (their squared
norm is 39 and their product with H is 39). For p=3 at most two edges
remain. For p=5 write e for the positive edge count and w for the
number of induced two-edge paths within the positives. There are 38
negative singles. Each positive v has 10+deg_P(v) negative neighbors.
Those negative sites contribute at least 50+2e-38 common-neighbor
flags over the positive pairs, since binom(d,2)>=d-1. The total supply
is 20-e, already paying w at positive middles, hence 3e+w<=8. For p=4
there are 35 negative singles and one double seeing a positives, where
2<=a<=4. The analogous demand from singles is at least
40+2e-2a-35; add binom(a,2) at the double and w at positive middles
to get 3e+w<=7+2a-binom(a,2)<=10. Three edges on four triangle-free
vertices would already have at least two wedges. Thus e<=2 in every
case.

**Matching bijection.** The positive shore of every genuine 127 in
this palette is a matching (see the [reflection lemma](https://github.com/mxym/math/commit/72cc179e6d31d60b0e9d488c10950e7f7a138149)).
Choose two positive edges and let X be their four endpoints; D_X
denotes the sum of the four site columns. Then H=D_X-Y has charge
three and squared norm 88+27-2*36=43. It takes +1 on X. Four such
singles leave only one further defect of size two in sum H(H+1):
either one negative double, or one further positive single z. In
the latter case H(z)=-deg_X(z)-Y(z)=1 forces z blind to X and
Y(z)=-1. In either case X is exactly the set of nonisolated positive
vertices of H.

Conversely in any raw 343 with matching two-edge positive shore,
let X consist of its four matched endpoints and Y=D_X-H. This has
charge one and squared norm 88+43-2*(4*13)=27, and is positive on X.
A further positive of H, if present, is blind to X so becomes -1.
Elsewhere Y<=1 except potentially at a negative double; at such a
double the neighbor sum two forces at least two positive neighbors,
all in X because the double consumes the whole remaining defect.
There too Y<=0. A negative double of Y would shift to a genuine
226, excluded; more negative entries violate the translated mass.
Thus Y really is unit. Since X is recovered literally, this is a
bijection, not a count allowing multiple sources over one H. It
counts sum binom(k,2)A_k=A_2+3A_3.

**The path shelf.** For each induced positive path x-b-y put
f=D_{x,b,y}-H. Its squared norm is 53+43-2*39=18 and its charge
is zero. The neutral cost-18 field is unit since a coordinate of
absolute value at least two yields charge one of cost at most 13,
below its minimum 21. Its signs at the path are (+1,0,+1).
Conversely, any such physical path in any oriented genuine 018 f
recovers a raw 343 with all three path stations positive. Each
genuine 018 shore is an independent nine-set. Each opposite site sees
four positives, while no positive site sees another positive. Thus
2*binom(9,2)-9*binom(4,2)=18 positive-pair/zero-middle paths per
orientation. There are two orientations per axis, so precisely 36N
marked paths. Having at most two positive edges makes this into an
unmarked field count on the no-226 face.

**True and raw prices.** In the original 221 coordinates set
T=693*344*a558 (all raw 343 positive edges),
L1=49896*344*a1841 (one-edge positive triples), and
W=8316*344*a2862 (positive two-edge paths).
The path bijection gives W=36N; in particular it is not an extra
independent demand to add to 36N. The disjoint 2K2 fields give
at least four one-edge triples each; path fields with four or five
positives can also contribute to L1. In particular
```
B_1 = T-2*(A_2+3A_3+36N) >= 0,
4*(A_2+3A_3) <= L1.
```
One more disjoint invoice comes from the triangle cap of a marked edge.
Each of the two edges in either matching shape has a negative cap:
under H=D_X-Y the cap sees two endpoints and Y>=-1.
Likewise on the path H=D_{x,b,y}-f its edge cap sees exactly two
path sites (the neighborhood at b is a matching), so is negative.
Thus each raw 343 positive edge with a zero cap belongs to a
one-positive-edge field. It accounts for at most B_1 distinct fields
and in fact counts exactly the subset of B_1 with zero cap. Its
count is 693*344*a3729 (triangles are marked at the unique zero).
One obtains the direct rank-38 original necessary row
```
2(A_2+3A_3) +72N <= 693*344*(a558-a3729).
```
No individual 343 unit/multiplicity or raw sign count is replaced
by an equality outside the stated bijections. These projections need
not eliminate any entire palette.

Run `python3 -IB verify.py [path/to/2026-12-21-rank38-six-type-convex/replay.tar.gz]`
for the exact canonical chart lookup, the full triangle-free graphs
on up to five positives, normalization of the path count and local
sign possibilities.
