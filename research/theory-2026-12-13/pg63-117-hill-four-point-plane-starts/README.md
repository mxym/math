# Four-point plane flags: a small orbit bound and a limitation of initial clique covers

Author: Zhang, Yongxian.

These are two separate observations for a Hill 56-section H with an intact 20-cut K. A solid J on the companion G meets K in a plane T with four selected points; we consider J of width k=9 or 10. Nothing here rules out a 117-cap. We neither enumerate orbit representatives nor search for subsequent points.

## 1. Delta: at most 44 marked starts

For any Hill 20-cut there are 195 planes on four points by mxym/math ab362062f3b7834c13ac4009b7f1dd2d09840f99. For context, the numbers of planes on j=0,1,2,3,4 points are 135,300,220,360,195. Indeed their total and first three binomial moments are 1210, 20·130, binom(20,2)·13, binom(20,3), using the projective plane incidence numbers in PG(4,3) and no collinear triple.

For Delta take the Hill coordinates of 14a30cede291bdf2dcfcb09add56c846210115fe with last coordinate zero on K. Its twenty points are the four signed directions on each triple 123,124,245,345,135. Their complementary edges 45,35,13,12,24 form the cycle 1,3,5,4,2,1. The affine bank A at last coordinate one comes from 146,156,236,256,346 and the full-support points. It consists of twenty labels supported on edges of the **other** cycle 1,4,3,2,5,1 and sixteen full-support labels of product +1. The two edge sets are complementary in the complete graph; both are preserved by the same cyclic group, since the first cycle follows every second step of the second. Thus the sixteen even coordinate sign changes and five cyclic rotations act as a group of order 80 preserving both K and A. Act trivially on the two transverse coordinates, so these are actual ambient transformations preserving the first Hill cap.

For any nonzero rotation power composed with an even sign change the fifth power is the identity: each coordinate picks up the product of the five signs, which is +1. No K point is fixed as its support is a proper nonempty subset of a five-cycle. Thus all its cycles on K have length five, and no selected four-point set is invariant.

For a pure nonidentity sign change let f be the number of projectively fixed K points and s=(20−f)/2. The five weight-four flips have f=8: two support triples avoid the exceptional coordinate. The ten weight-two flips have f=4 or 0 according as the complementary triple occurs or does not. All fixed selected points are in the **same** eigenspace E, since the smaller eigenspace has dimension one or two and selected points require three nonzero coordinates.

Every invariant plane with four selected points has an invariant four-set, and the set determines the plane. There are three cases.

* All fixed: at most binom(f,3)/4 planes, since a selected triple spans its plane and each four-set uses four triples.
* One exchanged pair and two fixed points: the joining line of the pair meets E in one exterior point. Indeed the exchanged vectors can be represented as u+v and u−v in the two eigenspaces, with both components nonzero, and the joining line is a secant. For coplanarity the two fixed points must give a secant through that same intersection. Such pairs are disjoint, giving at most sf/2 choices.
* Two exchanged pairs: at most binom(s,2) choices.

These upper bounds sum to 53 for f=8, at most 45 for either f=4 or f=0. Burnside's lemma gives at most

    floor((195 + 5·53 + 10·45)/80) = 11

orbits of four-point planes. This is an upper bound, not an asserted orbit count.

Send the whole configuration to a chosen plane in its orbit **before** normalizing the labels on J. By fb1afff9236a47059ee66ce36e47f3b4b8bc12ca use a chart on T in which the four points are the full-support directions. Choose a generator of G outside K in J. Its change by a T-vector translates all the outside labels on J together, and its negation reverses their signs together. In this fixed chart the outside labels P are all six signed units, or all except one signed unit with three choices of missing axis up to global sign. In particular coordinate permutations and signs used in deriving this form carry the set of signed units to itself; no independent change of any of the other banks is used. The normalizations can be made by an ambient map fixing H pointwise. There are therefore at most 11·4=44 normalized starts for Delta. This does not assign actual representatives or transport data to any specific search.

## 2. The first conflict graph cannot suffice, for either chart

Use coordinates (a,i,j) with a in V=F₃⁵, and basis e,f for the last two coordinates. The prescribed cap W consists of the twenty K directions, the bank A on e and P on f. Write Ω for the forty signed K vectors. Mark three candidate pools U,C,Z on f,e+f,e−f respectively. They consist of individual additional points, not already in W, which lie on no secant of W. Put an edge between two candidates when their joining line meets W. A feasible extension is an independent set, although this pair condition misses collinear triples entirely among candidates.

We show that **every** independent-set upper bound obtained just by covering these vertices with conflict cliques (one unit per clique) is strictly greater than 117−|W|. This includes fractional covers. It concerns only the initial W, not later prefixes, and does not apply to more general inequalities.

Within any one pool a pair with difference in Ω gives an edge of type D. Within C or Z these are the only edges. In U the other possibility is type S: −u−u′ belongs to P. Across C and Z with labels y and x respectively the edge conditions are

    −x−y in A    or    x−y in P,

by adding and subtracting the actual representatives (x,1,−1),(y,1,1). An edge between U and C requires y−u in A, and one between U and Z requires x+u in A. The other point on each such line is in an unoccupied transverse bank.

Here are the relevant clique bounds.

1. A D triangle lies on a single affine line along a K direction; otherwise its three differences give three collinear projective points in K. No point outside that affine line has two D adjacencies to it, by the same argument. A clique in C or Z alone has size at most three. If the clique contains such a triple then no vertex of the opposite pool can join it: for fixed opposite label the two displayed tests hold at most once each along the line, since neither A nor P contains a difference in Ω. Thus any clique uses at most four vertices of C and Z in total.
2. An S clique has at most four vertices. If it had five, for each u the four distinct labels p_i=−u−u_i in P would contain an opposite pair (three axes). That pair gives −u_i−u_j=−u in P. Since u itself is outside P, this forces u to be the unique missing signed unit, if there is one, and cannot hold for five vertices.
3. A clique inside U has at most eight vertices. A D triangle in it precludes a fourth vertex, since an outside vertex can have at most one D and one S adjacency to that line. Otherwise at each vertex the D neighbors form an S clique. Its S neighbors together with the vertex also form an S clique, since the differences between the neighbors are differences up to sign of labels of P and cannot be in Ω. Thus the size is at most 1+4+3.
4. In a mixed clique with U and another pool, every pair of U labels must be an S edge: translating them against a common vertex in C or Z gives two A labels, ruling out D. Likewise each of C,Z contributes at most one vertex in this case.

Thus assigning weight 1/4 to each C,Z vertex and 1/8 to each U vertex gives weight at most one in every clique.

It remains to count the available vertices. Use the thirteen direction groups over T as in fb1afff9. The four groups of K outside T contribute to U; the other nine contribute to C,Z together. For a group i the two pools are the labels over ±w_i with transverse f coefficient normalized to one. Reversing the second representative is exactly the second bank convention of that reference. Their sizes are its two **dom** values: a secant through an individual candidate must either join two points of P (then it is over the zero quotient, not in these groups), or join a point of P to one of the four points in the corresponding group. We may ignore additional U candidates over the zero quotient.

For convenience here are the sums of those two domain sizes, read directly from qc.log there, or by subtracting the cardinalities of Q_i+P and Q_i−P from 54. For k=9 the three columns use the actual missing axis in the same coordinates as the representative Q_i.

    type       k=10       k=9, missing x,y,z
     A           22          22 22 30
     B           20          22 22 28
     C           20          22 22 28
     D           22          25 25 25
     E           22          24 26 26
     F           22          26 26 26

For k=9 the total vertex weight is at least 22(9/4+4/8)=60.5>56. For k=10 the baseline 20(9/4+4/8)=55 is strictly exceeded, because D+2E+4F=16 in the classification guarantees a group beyond types B and C. Since |W|=56+k−4 these bounds strictly exceed the respective extension targets 56 and 55. Summing the vertex weights proves the stated limitation. The candidate counts come from the completed Hill section; the same table is not assumed after a deletion in H.
