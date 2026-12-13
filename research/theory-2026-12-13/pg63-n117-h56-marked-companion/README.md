# An intact Gamma pencil through 56 at size 117

Author: Zhang, Yongxian.

Suppose a 117-cap in PG(6,3) contains a hyperplane H of width 56, and K is a 20-point four-space of Gamma type in H. Then **every** companion of width at least 44 in the pencil on K contains a solid with at least nine cap points. More locally, regardless of marking, such a companion cannot have **all** its exterior labels in a signed translate of the 36-set of H in the same K chart. There is no hypothesis on the other two companions. This does not exclude cases with a marked companion, or exclude H by itself.

Width is the number of selected points. A solid is a projective three-space. Commit references refer to mxym/math.

## 1. Fixed physical geometry

The 56-cap in PG(5,3) is projectively unique; see [Barát, Edel, Hill and Storme, §2.2, p. 12](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=4). Use the actual matrices at 214d7cec3210e05c0e0932c12b3f656564011760 or 4294abf3e812cdc4b22f3ba5e1676cc9e00a47da to place the Gamma cut in the standard model. The normalized points have support 123,124,245,345,135,146,156,236,256,346 or full support with an even number of ones. Use normal 000111. For points on the cut drop the normal's first pivot and normalize projectively, giving twenty directions with forty signed vectors Ω in V=F₃⁵. For the others normalize normal evaluation to one before dropping that coordinate, giving the 36-set A.

For a companion of width at least 44 having the internal solid bound eight, its entire exterior bank is contained in a signed translate of A by the local intact Gamma classifier of commoncut at add49445486c2b428dcb3683525174fd72d747e7. We import no ambient restrictions from any larger size. Suppose more generally just this containment. Choose transverse generators e,f so H has bank A on e and the companion has bank A minus S on f, b=|S|≤12. One may indeed absorb a parent u+σA on an initial generator f₀ by representing each lifted point with sign σ and taking f=σ(f₀+u). The common cut does not move.

Let C,Z be the labels of the two other members on e+f and e−f respectively. A shared leading label forces (0,e−f) to be external, since the difference of its two lifts is this point. Put

    X=Z outside Ω,    Y=C outside −A.

## 2. Projection

Project from (0,e−f) by (v,s,t)↦(v,s+t) in the chosen coordinates. The reference Hill cap has its twenty directions at infinity and its affine 36-set A. The points projecting off this cap, counted with their actual multiplicities, are precisely X and Y. For example the sum ray projects with affine label −y. Each reference fiber is a line and holds at most two cap points. Let L be the total deficit from two on the 56 reference fibers. Then

    |X|+|Y|=117−112+L=5+L.

Thus an off-reference point exists. Each exterior image lies on ten secants of the Hill cap with disjoint endpoint pairs, checked directly by verify.py. Each such secant lifts to a projective plane, containing at most four selected points. Indeed a five-cap in a plane of order three would admit no tangent at any selected point, contradicting the parity of five when partitioned by lines through an exterior point. At least one selected lift is off the reference in all these planes. So in each pair of reference fibers there are at most three points in total. This forces L≥10 and

    |X|+|Y|≥15.

## 3. Two short, separate tests

A label x∈X forces deletion of each column a∈A with x+a∈A, since (x+a,e) minus (a,f) would give its lift. A label y∈Y forces deletion of each a∈A with y−a∈A by the analogous sum. In either set, differences along Ω are forbidden, and no three distinct labels may sum to zero. Within each search, the union of all forced columns must have size at most twelve. No constraints between the two searches are used.

* gamma6.py considers **all 202** nonzero labels outside Ω. Two force zero columns, 180 force six and 20 force nine. The two special centers are explicitly present, not treated as old signs. The 7,246 visited nodes have depth counts 1,175,1689,3369,2012,0,0. In particular **no six-set reaches the leaf test**, as recorded also by the empty histogram. There is code for an additional old-sign condition at a six-set, but it is never used. By passing to any six-subset, |X|≤5.
* gamma10.py considers all 207 labels outside −A. At 135 labels the mandatory set has size four, at 72 it has size ten. Among 73,375 nodes no ten-set is reached. Hence |Y|≤9.

The exact ordered recursion starts with every possible label and selects in increasing order. When appending x, discard any future label y if adding it would overflow the column budget, if y−x is in Ω or if −x−y was previously chosen. All restrictions are inherited. The only other deletion of a subtree is for a suffix too short to reach the required size. Reaching the node budget or finding a surviving terminal would be a nonzero exit. Both searches finished normally and show |X|+|Y|≤14, a contradiction to §2.

## 4. Ancillary checks and scope

The original gammaC.py also checked that eleven Y cannot occur (65,313 nodes). Either Y check implies |C|≤22 for the eleven-threshold test or ≤21 for the ten-threshold test: an old label −a on C needs a∈S, so there are at most twelve. No bound on Z is necessary in §3. If needed independently, |Z|≤22 follows from the difference test at 755c829993ed4fc792414babeb6aa0f1f904a45c, section “Difference-ray normalization”: any 23-subset would obey the intact-axis differences and zero-triple rules and its ordered difference edges are hit by ≤12 columns, hence within that test's total budget twenty, with no separate side requirement. No application of the original width pattern or any assumption on a third member is made.

Run in a fresh extraction with Python 3, assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py

The verifier compares all three native Python outputs with the supplied logs. It rechecks all ten-secant incidences and recovers both types of mandatory columns by evaluating actual secants in seven coordinates. For each type it checks an 81-point local control consisting of K, all A, 24 retained columns and one chosen extra label. The finite calculations use only the Python standard library. The chart and classifier theorems in §1 are mathematical inputs; the earlier difference test of §4 is not required.

[Combined forcing result for a 56-point member](ENERGY.md). Reproduction archive: `g117wide.tar.gz`, SHA-256 `245f7a26ef9162b2762bfb33dc3a409c33e1f0dd39b7b185adcef6fe4d496d29`.
