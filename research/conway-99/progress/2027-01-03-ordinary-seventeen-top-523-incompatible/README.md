# Two perpendicular coherent seventeens cannot have cuts (1,27) and (5,23)

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), let two families of seventeen ordinary 016 axes be perpendicular across families, each oriented to have all internal off-diagonal products +2. **The two completed sign cuts cannot be (1,27) and (5,23).** This excludes a further cut pair in the rank-42, 34-ordinary case, not that endpoint or the graph. No rank, Fano or missing-field hypothesis enters the proof.

The obstruction is that the first cut would force all four roots of the second cut to pass through the same physical neighborhood pattern. Four distinct repeated labels would then have to be paid for on a set of six sites with at most three available positive positions.

## The two marked sets

Write A for graph adjacency. In the first family use m for load, e for completed sign, d for opposite-sign degree, q=9−d, S=em for the signed sum, and
~~~
δ=S+(A−2I)e/2=e(m+6−d),      Aδ=1−3δ+(3−m)e.
~~~
Use n,f,D,Q=9−D,T=fn,δ' for the second family, with constant 5 in place of 1 in the adjacency identity. These are the [coherent cuts](../2027-01-02-ordinary-seventeen-peak-pair/).

For the first family, δ is +1 on a set C of seven, −1 at a center z, zero elsewhere. The center has type (m,d,e)=(a,7+a,+) with a=0 or 1. Only z can be missed in this family. Exactly 7−a of C neighbor z, including both negative-sign members of C. If a=1, the unique remaining member t has first type (1,6,+) and carries the unique field through z. For each second-family field g, the [perpendicular center theorem](../2027-01-02-ordinary-seventeen-peak-perpendicular/) gives
~~~
g(z)=0,     e·g=0,     Σ_{y in C} g(y)=0.
~~~
The last equality follows also from δ·g=0 and g(z)=0.

For the second family δ' is the indicator of C'. By [the four marked five-sites](../2027-01-02-ordinary-seventeen-four-marked-fives/) and [the missed-site theorem](../2027-01-02-ordinary-seventeen-523-empty-square/), only z is missed, its second type is (0,6,+), and it misses all four roots (the sites of second type (5,10,+)). The roots are isolated within C'. Their shared-label graph is a square, each of its four edges representing a different repeated label belonging to exactly its two endpoints among the roots. Of the fourteen neighbors of z, eight are in C'. The other six all see a root: two are positive and each sees a different diagonal pair of the square, the other four each see a single root. The roots are independent in the physical graph.

## Only one joint type can support a root

Here is the finite part. Record each site Y other than z by its two types, its adjacency h to z, and the number b of first labels shared with z (0 or 1, at most a). Use the single-site sets and the ordinary adjacency/overlap flags of the [marked-site ledger](../2027-01-02-ordinary-seventeen-triply-covered/). Require the flags at z as well. The number of neighbors of Y in C is
~~~
1−3δ(Y)+(3−m)e+h,     between 0 and 2−h+a.
~~~
Indeed all but a of C are in the neighborhood of z. A member of C not adjacent to z must be t as above. These restrictions and the preceding marked-set conclusions are applied as necessary conditions only.

Let P=(27I−9A+J)/63 be the minus-four projector, and P₀ the projector after removing both field spans. Each block of seventeen has Gram inverse (I−J/24)/14. Use the inner product scaled by 1008 on the residual space. The projection of e there is Pe−S/3: its products with the first fields are all 16 before subtraction, with the second fields zero. Its scaled squared length is 640, since 63‖Pe‖²=63·99−18·27+1 and ‖S/3‖²=816/9.

For a site Y, the scaled diagonal of its projected coordinate vector and the product with the projected e are
~~~
448−72(m+n)+3(m²+n²),     16[e(63−18q−21m)+1].
~~~
For distinct sites X,Y with adjacency r and label overlaps i,j in the respective families, the scaled product is
~~~
16−144r−72(e_X e_Y i+f_X f_Y j)+3(S_X S_Y+T_X T_Y).
~~~
Apply the Gram test to e,z,Y and then to e,z,X,Y. The first two pivots are strictly positive; the checker eliminates them by integer multiplication and tests the residual two-by-two minors including zero diagonals. The two overlap flags for X,Y must use the same adjacency, and the first overlap must count their common z label exactly once if both have it, with the rest bounded by their other loads.

Fix a root X. The following sums determine the demand on the remaining 97 sites after removing z and X.

* Take the ten global totals for each cut from the marked-site ledger. Append the number of roots, the number of members of C off N(z), the number of negative first signs on C in N(z), and the number of positive first signs on N(z) outside C. These are 4,a,2,2 (z has 7−a positive first neighbors).
* On the neighbors of z sum (1,e,S,eq,f,T,fQ,δ',b). The totals are (14,−2a,−4a,3(2−a)+1,2,0,14,8,4a) from the opposite degrees, the two field sums, the equations for eq and fQ, and the four opposite neighbors of the first field when a=1.
* Use the ordinary twelve rooted moments at X separately for each family, exactly row and tar in the cited geometry.py. Their totals already exclude X. Finally sum ef times (ij,j,mj,ni). These four totals, including X and z, are zero. Indeed ei and fj as functions of Y are sums of the respective signed fields occurring at X, and e is perpendicular to the whole second family. Subtract the appropriate diagonal contributions (i=m_X,j=n_X) and the actual z column.

The checker supplies a nonnegative integer-priced value on **every** allowed column, with strictly negative demand, for the following five possibilities. Only the prices are stored, not site lists or optimization decisions.

| a | First type at the second root | b | Columns | Demand value |
|---:|:---|---:|---:|---:|
| 0 | (2,8,+) | 0 | 475 | −5994 |
| 0 | (2,8,−) | 0 | 475 | −5994 |
| 1 | (1,6,+) | 1 | 435 | −72 |
| 1 | (2,8,+) | 0 | 1004 | −126 |
| 1 | (2,8,−) | 0 | 964 | −162 |

The exhaustive remaining possibility is **a=1 and every root has first type (1,7,+), b=0**. No simultaneous realization of those four flags is presumed.

## The last case by counting

Each root has δ=0 and is nonadjacent to z. Thus it sees exactly three sites of C. At most two can be in N(z), so every root sees t, and both its common neighbors with z lie in C. Since the six neighbors of z outside C' all see roots, these are exactly the six sites of C other than t.

The common neighbor t of all four roots must be negative in the second family. A positive common neighbor of two roots sharing a label is impossible: both of those roots' common neighbors are negative on the shared label by the [repeated-label lemma](../2027-01-02-ordinary-seventeen-marked-label-square/). Thus t carries all four repeated labels negatively. In fact n(t)=4, since the second-family negative load is at most four by the ledger.

For each repeated label, the signed balance on C requires a positive occurrence among the six sites other than t. The two diagonal witnesses carry no repeated label: each edge of the label square meets each diagonal, and same-sign neighbors cannot share a label. Each of the other four sites, if positive, can carry at most one repeated label. Indeed it cannot use either edge incident to its neighboring root, and the other two edges share the opposite root; using both would make two labels meet twice on the positive shore. Thus **all four** must be positive. The six sites now all have positive second signs and none is missed. Their total signed load is at least six, but summing the second-family balances on C requires exactly four to cancel t. This contradiction excludes the cut pair.

Run `python3 -IB verify.py` with Python 3.10+ and the sibling marked-site ledger (or supply its path as the first argument). The verifier checks both input hashes, lists all admissible joint root types and tests all 3,353 station columns in integer arithmetic. The last section uses no computation.
