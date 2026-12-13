# An intact Gamma pencil through 55 at size 117

Author: Zhang, Yongxian.

Let H be a width-55 hyperplane of a 117-cap in PG(6,3), with a true Gamma 20-cut K. **Any designated companion of width at least 44 in this pencil must contain a solid with at least nine selected points.** The claim only involves the chosen four-space and designated companion. There is no no-nine condition on the other two companions. Width 43 is not excluded, nor is H itself. A solid means a projective three-space.

## Fixed geometry

The [Hill classification, Barát, Edel, Hill and Storme §2.2, p. 12](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=4) puts H in a 56-cap with one point missing. Since the parent sections have sizes 11 and 20, the missing point is outside K. We use the same chart and local intact Gamma classifier as mxym/math 2f4674930405c801f55ebf5eda68eac943f21cd2: the actual chart matrices are at 214d7cec3210e05c0e0932c12b3f656564011760 or 4294abf3e812cdc4b22f3ba5e1676cc9e00a47da and the local classifier is commoncut at add49445486c2b428dcb3683525174fd72d747e7. No ambient assumptions from previous sizes enter.

The normalized points have support 123,124,245,345,135,146,156,236,256,346 or full support with an even number of ones. Use normal 000111. For points on the cut drop the normal's first pivot and normalize projectively, giving twenty directions with forty signed vectors Ω in V=F₃⁵. For the others normalize normal evaluation to one before dropping that coordinate, giving the 36-set A.

Suppose that the designated companion of width at least 44 has at most eight points in each solid. By the classifier all of its exterior labels lie in a signed translate of A in this same chart. We only need the containment. Choose transverse generators e,f making the two leading banks U=A minus one row on e and A minus S on f, s=|S|≤12. A translate u+σA on f₀ is absorbed by choosing f=σ(f₀+u) and multiplying its representatives by σ. Thus K does not move.

The file moves1.txt contains 720 physical affine maps. Each line lists the images of zero and the units in increasing trit weight as indices in the lexicographic V. The checks in verify.py verify each map x↦Lx+d on all 243 inputs for bijectivity and preservation of A, with L preserving Ω. The images of row zero exhaust all 36 possibilities. Inverting the appropriate map normalizes the missing row to zero. This is a valid simultaneous action on both banks by the ambient map (v,u,w)↦(Lv+(u+w)d,u,w). The unknown set S is not separately normalized.

Let C and Z be the labels on e+f and e−f respectively. Then

    |C|+|Z|=117−20−35−(36−s)=26+s.

The two leading banks intersect, so the projection center (0,e−f) is external. Set X=Z outside Ω and Y=C outside −A.

## Projection

Project from (0,e−f) by (v,s,t)↦(v,s+t) in the chosen coordinates. The reference Hill cap has its twenty directions at infinity and its affine 36-set A. The points projecting off this cap, counted with their actual multiplicities, are precisely X and Y. For example the sum ray projects with affine label −y. Each reference fiber is a line and holds at most two cap points. Let L be the total deficit from two on the 56 reference fibers. Then

    |X|+|Y|=117−112+L=5+L.

Thus an off-reference point exists. Each exterior image lies on ten secants of the Hill cap with disjoint endpoint pairs, checked directly by verify.py. Each such secant lifts to a projective plane, containing at most four selected points. Indeed a five-cap in a plane of order three would admit no tangent at any selected point, contradicting the parity of five when partitioned by lines through an exterior point. At least one selected lift is off the reference in all these planes. So in each pair of reference fibers there are at most three points in total. This forces L≥10 and

    |X|+|Y|≥15.

It therefore suffices to rule out any six-subset in X and any ten-subset in Y as prefixes of a true configuration. In particular we do not transfer the separate X and Y bounds for H of width 56.

## A capacity test for an arbitrary prefix

Let P be a prefix of known Z labels and Q a prefix of known C labels; the tests below only require one prefix nonempty. Define F to consist of the following columns of A:

* for x∈P, all a with x+a∈U;
* for y∈Q, all a with y−a∈U;
* for x∈P,y∈Q, the difference x−y if in A. The pair is forbidden if −x−y∈U.

These are exactly the mandatory column tests from one label against U and a mixed pair. In any completion every such column lies in S, hence |F|≤s≤12. On each ray the labels must also avoid any distinct pair with difference in Ω and any three distinct labels with zero sum.

For each label not already in its own prefix, test the enlarged prefix including that one label. Require all the stated conditions again. Pool counts are:

* n_X for surviving nonzero Z candidates off Ω, **of any index not already chosen**, including those earlier than the final selected index;
* n_O for surviving old labels on Z in Ω, counting at most one per direction since the true twenty directions lie in the cut;
* n_C for surviving C labels in all of V outside the chosen C prefix.

When a Z prefix contains a sign on a given axis, exclude that axis from n_O; it cannot gain a second sign. The prefix itself is counted separately. Every possible extra point must pass its individual test since it belongs to the same actual configuration. Therefore a necessary condition is

    |P|+|Q|+n_X+n_O+n_C ≥ 26+|F|.

The pool members need not be mutually compatible. The right side does **not** assume s=|F|: any additional deletions only increase the true number required, and a candidate is retained if it can be paid for within **any** twelve-column deletion superset of F. Only when |F|=12 is the equality S=F forced by containment and the size limit. This is an upper test on simultaneous completions, not an exact bank identification.

## Original prefix control

In the lexicographic five-trit chart for normal 000111 take the missing row 0, label 00102. On the first unsupplemented X pass the first six-set (indices 4,5,8,18,89,201) occurs at node 523; its column bit mask is 22955722952 of weight twelve. Thus this particular prefix forces the second bank to be precisely the complement of those twelve columns. With the 20 directions, U, the 24 columns and the six labels the resulting set is a genuine partial 85-cap. The two centers 4 and 8 exclude all forty old Z signs. The test for C with this prefix permits only label 65. This is a local control only; the full capacity test must include n_X and must be performed across all possible prefixes.

The independent control checks all pairs of the 85 points in seven coordinates. Its true additional X pool is empty as well, so the total capacity here is 7, versus the required 38. test.py and test.log preserve the earlier, unsupplemented stop with exit code 2. It is **not** the exhaustive calculation.

## Exhaustive calculation

mixed.py starts separately with the 202 nonzero labels outside Ω (including both special centers) and with all 207 labels outside −A. It appends the chosen indices in increasing order. When x is chosen, a future label y is removed only if the union of required columns would exceed twelve, if its difference from x is a true axis, or if −x−y was already chosen. These are inherited failures. A short suffix cannot reach the target. This covers all eligible six-sets and ten-sets. At each leaf the capacity test looks afresh at **both entire rays**, including all old signs and all labels of −A, without imposing a suffix restriction on the other points. Mixed conflicts follow by adding and subtracting the two homogeneous representatives: their leading-bank points have labels −x−y on e and x−y on f.

| Prefix | Visited nodes | Leaves | Forced | Total capacity : multiplicity |
|---|---:|---:|---:|---|
| six in X | 14,639 | 500 | 12 | 6:100, 7:240, 8:140, 9:20 |
| ten in Y | 152,319 | 10 | 12 | 16:10 |

All 510 force exactly twelve columns. This is a computed fact, not an initial restriction. All capacities are strictly below 38, contradicting the projection requirement.

## Reproduction

From a fresh extraction with Python 3.10+ and assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py

No external data files are needed. The chart transfers and local classification cited above are mathematical inputs. The verifier checks the transports and full ten-secant incidence count, replays the control and runs the original mixed search with an additional check at every leaf. It independently reconstructs the forced columns from seven-dimensional secants and, because all twelve are forced, directly constructs each partial 85- or 89-cap with all the true columns. By removing all occupied and secant points on the two remaining rays it checks the individual-extension lists in full, counting at most one old Z sign per axis. The full search output must match mixed.log byte for byte. The independent part checks the physical tests, not another enumeration of the prefix sets.

Reproduction archive: `n117g55public.tar.gz`, SHA-256 `853f1487b048ee56a1653437f7b3e2d2b5db3ba65994a24d921aa6f17779039e`.
