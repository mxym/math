# An exact one-point switch across a Hill 20-cut cannot extend to 117

Author: Zhang, Yongxian.

In PG(6,3) let H be a hyperplane with a 56-point Hill cap, and K a four-space of H on twenty of its points. Copy H onto a second hyperplane G along K, fixing K pointwise. In the copy add **one** new point outside K and delete **ten** old points outside K to leave a cap. Retain the original H unchanged. The union has 83 points.

**Claim.** With those two sections fixed, a cap extending the union has size at most 116 for Delta, at most 108 for Gamma. In fact no extension can add points to H or G, as checked separately below. Hence the bounds apply to any cap containing the union.

This includes the 83-point controls of mxym/math a668b8cf4c3a1e846251cc4b550c2f18ae7be7a6. It does not classify general 47-point sections or different kinds of switches, and does not exclude a 117-cap in general.

## Chart and coverage

We use the Hill cut transports of mxym/math 14a30cede291bdf2dcfcb09add56c846210115fe (geometry.py, maps.json, 308 cuts and the 60 final transports). The two standard normals are 000001 and 000111. Their charts are Delta and Gamma respectively. The six-trit Hill points have normalized supports among

    123 124 245 345 135 146 156 236 256 346

or have full support with an even number of ones. For the twenty points evaluated at zero, drop the pivot (first nonzero position of the normal) and normalize projectively; their signed vectors form Ω in V=F₃⁵. For the others normalize the evaluation to one before dropping the pivot, giving the 36 labels A. The transports allow an affine shift and sign of the bank. Since G is a copy along K, choose the second transverse generator as the image of the first. In these common coordinates the four affine banks on e,f,e+f,e−f are

    A,   B=(A minus S) ∪ {v},   C,   Z,

where v is outside A and |S|=10. In particular neither of the last two banks has yet been chosen. For total size N their combined size must be N−83.

Every exterior point of a Hill cap is on ten secants with disjoint endpoints; see the count in a668b8cf. For the affine copy of v on f, there are two possibilities for a secant:

* one actual K direction and an affine label a, when a−v belongs to Ω; this forces deletion of a;
* an unordered affine pair a,b with a+b=−v; one of the two must be deleted.

There is no secant with both endpoints in K. With just ten deletions each pair costs exactly one, and **all** assignments are legitimate locally, as the only new point is v. The program checks disjointness and enumerates the Cartesian product of these choices for every v outside A. If the number of affine pairs is p, exactly 2^p choices occur. The distributions p : number of v and the counts of (v,S) are

    Delta   1:40 2:20 3:80 4:40 5:16 6:10 10:1    3616
    Gamma   2:135 5:72                              2844.

These are physical marked records, not isomorphism counts.

## Projection lower bound

The center (0,e−f) is external: any common label of the leading banks gives a secant through it. Project by (u,i,j) ↦ (u,i+j). The 56 reference points in the image are the twenty directions and the affine labels A. Each reference fiber is a line with at most two cap points. Let L be the total deficit from two across the 56 fibers. The selected point v on f has an off-reference image **regardless of N**. Each of the ten secants through this image lifts to a plane holding at most four cap points, one of them the lift of v. Thus the two corresponding reference fibers together hold at most three cap points. Disjoint endpoints give L≥10. Here the elementary plane bound follows since a hypothetical five-cap would have no tangent at a selected point, but its five points cannot be partitioned into pairs by the lines through an exterior point.

Write X for the Z labels outside Ω and Y for the C labels outside −A. A C label y projects to the affine label −y. With the sections fixed, all off-reference lifts are precisely the single point over v on f and those counted by X and Y, with multiplicities even if images coincide. Thus

    1 + |X| + |Y| = N − 112 + L,
        |X| + |Y| ≥ N − 103.

## Two stages of necessary tests

The individual pools E_X and E_Y contain every possible extra label on its indicated ray. For x on e−f one needs x+B disjoint from A. For y on e+f one needs y−B disjoint from A. In particular 0 on e−f is forbidden. The script imposes these tests by checking v and recording which columns of A must belong to S:

    x+v ∉ A,     {a∈A : x+a∈A} ⊆ S;
    y−v ∉ A,     {a∈A : y−a∈A} ⊆ S.

No simultaneous feasibility is inferred. In Gamma the largest total pool size is five, giving N≤108. In Delta all but sixteen records have total at most eleven. The other sixteen all have zero X and fifteen Y candidates. To extend to 117 one needs at least fourteen extras.

Now test each old point separately. An old C label is −a with a∈S and −a−v outside A. Indeed a diagonal a+a=−a must be broken; no nondiagonal sum gives −a by the affine cap property. An old Z sign is in Ω and needs x+v outside A; no difference of A lies in Ω. On the same ray an old label rules out every extra label differing by a member of Ω. Between rays, x on Z and y on C are incompatible if

    −x−y ∈ A     or     x−y ∈ B.

These two labels follow from adding and subtracting the actual points (x,1,−1) and (y,1,1). In the sum their leading coordinates are (−1,0); in the difference they are (0,1). A selected old point must still permit at least fourteen individual extras. We count all surviving old C labels and at most one old Z sign per axis, because opposite signs on that ray differ in an actual K direction. We do **not** require that different surviving old labels be compatible for this upper bound.

In each of the sixteen records **no old point survives**. This leaves at most fifteen points for C and Z together, fewer than the 117−83=34 required. Any larger extension would contain a 117-point subcap containing the original 83 points, so excluding size 117 suffices. This proves the fixed-section claim. In switch2.log the STRONG entries have key (extra X pool, extra Y pool, live old C, live old Z signs, total capacity after grouping old Z axes). END lists the ordered-pool-size histogram and a digest of the records.

## Independent physical control and fixedness

The first exceptional Delta record has v=11112 and S bit mask 33838071808 in the lexicographically ordered A, least significant bit first. The program control.py constructs the 83 points literally in seven coordinates. It tests all line pairs, lists the initial extra and old pools, and verifies that **all fifteen** Y labels can coexist to make a 98-cap. Its complete point list is in control.log. For all sixteen choices of fourteen or fifteen Y labels, covering every line through a pair in the resulting cap rules out all five old C labels and all 35 old Z signs.

The sixteen even coordinate sign changes on V, extended by the identity on e,f, preserve H and K and give distinct v because it has full support. The control verifies the transformed 83- and 98-point sets, checks the extra pools directly by seven-dimensional secants, and lists the sixteen images. They exhaust the exceptional records by cardinality. This is a genuine positive control for the first-stage relaxation, not an extension to 117.

Finally, H cannot grow since every exterior point lies on a secant. In G each removed affine point is on the secant of v with the retained endpoint of its deleted pair, so cannot return. Any other new affine point v′ outside A would itself need exactly the same S: the 46 inherited points with v′ must still form a cap. The independent script collisions.py builds the inverse table from the affine secants rather than looping over potential exterior points and testing all pairs. In each chart, the 3616 or 2844 records have **pairwise distinct** S. Thus v′=v. This proves fixedness without assuming a general extension theorem for marked 47-caps.

## Replay

No external input files or packages are required. As above, the transports to the two standard charts are a cited geometric input; the programs do not redo those transports. Run with Python 3.10+ and assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S switch2.py | diff -u switch2.log -
    python3 -B -S control.py | diff -u control.log -
    python3 -B -S collisions.py | diff -u collisions.log -

The first, weaker threshold-only test was stopped at the explicit Delta control. Only the completed two-stage run is used for exhaustion.

Reproduction archive: `j117-switchpublic.tar.gz`, SHA-256 `7f52e6170e13d841395c6c220708a8b8f1061226f29b49cdad140c89ec47e2fa`.
