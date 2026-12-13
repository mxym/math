# A width-47 marked companion on every four-point plane of a Hill 20-cut

Author: Zhang, Yongxian.

Let H be a hyperplane of PG(6,3) equipped with a Hill 56-cap. Fix **any** four-space K of H containing twenty of its points and **any** plane T of K containing four. There exists an 83-cap with the given H-section and a companion hyperplane G meeting H along K such that

* G contains 47 points;
* a solid J of G meets H in T and contains exactly nine points.

The statement realizes at least one choice of the missing unit axis in the marked-solid chart for each specified plane. It does **not** prescribe which axis, and does not say that all axes work. Deletion also gives the 82-point variants below. These are local positive controls, not a 117-cap or a claim of extendibility.

## A group off the specified line

Use the full-parent plane and six-type classification in mxym/math fb1afff9236a47059ee66ce36e47f3b4b8bc12ca. Its structural argument applies to a Hill 56-cap and a four-point plane alone: the thirteen solids through T each have eight points. In the quotient plane of H modulo T the chosen K corresponds to a four-point line ℓ.

Recall the type counts A,B,C,D,E,F for the thirteen groups Q_i, and the six indexed lines from the weight-two forms on T. Only the following facts of that paper are needed:

    4A+2B+3D=12,    B+2C+E=12,    2A+B+C=3+3r,

where r counts coincident pairs of lines from the same coordinate. Lines from different coordinates cannot coincide. Each point of the quotient plane has line multiplicity 4,3,2,3,1,0 according to type A,B,C,D,E,F respectively, counting all six indexed lines.

In fact **C+E≥5**. Otherwise B+C≥8 while B≤6, so 2≤C≤4. The first equation gives D even and 2A+B divisible by three, hence the third gives C divisible by three. Thus C=3 and B≥5. The first equation rules out B=5 and forces B=6, A=D=0. Now r=2. The two doubled lines are different because they come from different coordinates. Their intersection has multiplicity at least four and therefore must be type A, a contradiction.

There is consequently a group of type C or E **outside** ℓ, whatever the choice of K.

## Adding one point in that actual solid

First work within H. Let S be the solid over the chosen outside group; S meets K in T. Write V for the vector space of T. In the chart of the classification, the four points of T are its four full-support directions. The other four points in S lie on one affine bank. Normalize their labels in V by translation and a signed coordinate permutation.

* Type C has labels 100,200,010,020. Add 001.
* Type E has labels 000,100,210,201. Subtracting 200 gives 100,200,010,001. Add 020 **in the translated chart**.

In either case the enlarged bank consists of five of the six signed units. It is an affine cap: any three distinct such labels have nonzero sum, and no difference has full support. Together with T this gives a nine-cap. Undo the same normalization to obtain a single new point u in the original S outside T. This does not move any of the prescribed Hill points or choose different missing units for other groups. Since S meets K in T, the point u is outside K.

Every exterior point of the Hill cap lies on ten secants. For a direct count, among the 121 hyperplanes of H through u, their section sizes sum to 40·56; since those sizes are 11 or 20, the multiplicities are 20 and 101. Count pairs of selected points in those hyperplanes. If c secants pass through u, then

    20·55 + 101·190 = 13·binom(56,2) + (40−13)c,

so c=10. The ten endpoint pairs are disjoint. None of the endpoints is in S: otherwise the whole line would be in S, contradicting the nine-cap just constructed. No pair has both endpoints in K, since u is outside K. **For each pair remove one endpoint outside K.** The modified 56−10+1=47 points are a cap, keep all twenty points on K and have the specified nine points on S.

## Gluing without losing the original section

Keep the original 56-cap unchanged in H. Map the modified 47-cap linearly onto a distinct companion G through K, using a vector isomorphism fixing K pointwise. Such a map is obtained by extending a basis of K separately in the two hyperplanes. The image J of S has intersection T with H.

The two caps agree on all of K. Therefore their union intersects each hyperplane H,G exactly in its assigned cap. A line in either hyperplane cannot contain three selected points, and a line contained in neither meets each in just one point and likewise cannot contain three. The size of the union is 56+47−20=83.

For a prescribed missing parent point of H outside T, remove this point **from the union**. If it is outside K the widths (H,G,K) become (55,47,20); if it belongs to K outside T they become (55,46,19). In both cases the size is 82 and J still has its nine points. In the second variant T must have been chosen to retain four points, as in the 156-plane count at ab362062f3b7834c13ac4009b7f1dd2d09840f99.

## Explicit seven-coordinate check

In the six-coordinate Hill chart, take K given by the sixth coordinate zero and T by the last three coordinates zero. Take S with fourth coordinate equal to the sixth and fifth coordinate zero. The type C bank uses the first and third unit axes. Add 010101 in six trits before gluing. The script prints all ten individual choices of removed endpoints, all 83 projective points after embedding H and G respectively at seventh and sixth coordinate zero, and all nine points of J. It checks every secant of the union and every eligible single-point deletion (36 outside K, 16 in K outside T).

Run with Python 3 and assertions enabled in a fresh extraction:

    sha256sum -c SHA256SUMS
    python3 -B -S control.py | diff -u control.log -

The explicit example is an independent positive control for one chart. The universal assertion comes from the structural proof, not an enumeration of planes.

Reproduction archive: `j117-control83.tar.gz`, SHA-256 `ac8abb01cd8c1a48562a057d304b6341d12dd83962830d6b25b12741557b41a4`.
