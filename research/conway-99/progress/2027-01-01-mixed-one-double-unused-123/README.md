# Doubly opposed Fano–ordinary contacts use otherwise unspent 123 fields

Zhang, Yongxian

In station rank 38, with arbitrary palette, let B count the unordered pairs of one physical Fano g and one ordinary 016 y of absolute product one whose acute orientations have **two** opposite-sign contacts. Let E be the number of genuine charge-one cost-23 fields with an edge on their six-point positive shore, and Be the graph-wide number of near light ordinary pairs. Both members of each near invoice count in E. Then

    E − 2Be ≥ 2B − 4C ≥ B,

where C counts the exceptional physical edges described below. At most one exceptional diagram occurs per edge; each uses four different mixed contacts. In the absence of a true 024 or of a physical Fano pair at absolute product two, C=0. This separates the mixed bank from the near-ordinary bank, not automatically from any other unused-123 estimate.

**Actual marked fields.** The [full-palette mixed physical inventory](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md) proves the two opposed stations a,b are adjacent, one in each sign. Order them and orient the mixed pair so D=g−y has +2 at a and −2 at b. The two distinct fields d_a−D and d_b+D, with d_x=(3I−A)e_x, are genuine 123s having the isolated positive edge ab. That edge is the only positive edge possible on a 123: indeed if its six-point shore has e edges then the 17-point shore has e+1 by cross-edge counting. A negative vertex of negative degree t sees 2+t positives. Counting positive pairs at common neighbours gives 30−e≥17+4(e+1), so e≤1. Equivalently retain the two invoices together as their reflection pair. Fields cannot repeat on a different physical edge. With a,b in this order the only two differences that can give the same reflection pair are D and L−D, L=d_a−d_b. The full mixed Sidon theorem gives at most one presentation as g−y for each. The two differences cannot coincide since L/2 is half-integral on the twelve private tips in either bank.

**Exclusion of a previous invoice.** A near ordinary invoice on this edge has oriented sources f,h both + at a and − at b, with f·h=−2, and its two differences are f+h and L−f−h. The first cannot equal D: g·D=13 whereas |g·f|+|g·h|≤8 by the [mixed bound](../2026-12-24-fano-mixed-class-excluded/) and [product-five exclusion](../2026-12-23-fano-support-and-016-signed-mass.md). In the reflected case g=L−f−h−(−y), with three ordinary axes oriented the same on ab. They are distinct: if −y were f or h the identity would give g=L−2f−h or its exchange, hence g·f=14−32+2=−16, impossible. The norm of the displayed three-axis complement is 20+2w, with w the sum of the three signed pair products. By the [near matching](../2027-01-01-ordinary-near-edge-matching/README.md), each product is −2,0,1,2,4 and at most one is negative. Hence w≥−2, so the complement cannot have Fano norm 14. This proves complete disjointness from the 2Be old fields.

**The sole form of a double inverse.** Write D=g−y and L−D=g'−y'. The Fanos g,g' are +,− at a,b and the ordinaries y,y' are −,+. From g·L=14, y·L=−14, g·D=13 and y·D=−15 obtain g·(L−D)=y·(L−D)=1. Therefore g≠g' and y≠y'. Fanos sharing an edge in this orientation have product 2 or 4. At four we would have g·y'=3; their two opposite entries on ab contradict the unit mixed cost-24 difference at that acute product. Hence

    g·g'=2,   y·y'=0,   g·y'=g'·y=1,
    g+g'−y−y'=L.

All four mixed pairs are doubly opposed: each has acute product one, opposition at a,b, and the cited signed overlap table forbids a third opposition. The diagonal and off-diagonal pairs give exactly two different reflection pairs. Equality between the two pairs would identify two different presentations of a single oriented D by mixed Sidon. Thus each such rectangle consumes four mixed contacts but produces four rather than eight distinct unused 123s. All remaining contacts each produce two.

At most [two Fano axes share a physical edge](../2027-01-01-fano-coedge-at-most-two/), so the g,g' are fixed by ab in such a diagram. Their signed orientation is fixed by the order a,b. The relation fixes y+y'; it pairs to 16 with each source, and to absolute value at most eight with any other ordinary axis. This uniquely determines y,y'. All double inverses on ab therefore come from this same rectangle. The Fanos' angle-two short difference is a genuine 024, so absence of that shell excludes C. No realizability of a rectangle is asserted.

**Endpoint arithmetic.** At T+13N=667 the [far-ticket price](../2027-01-01-one-far-ticket-per-fano-667/) with its [retained 123 slack](../2027-01-01-ordinary-light-degree-three/) gives E−2Be≤2(Bn−23), Bn=23,24,25 or 26. Thus B≤0,1,4,5 respectively. Only the last two values of Bn can accommodate an exceptional rectangle; without one the four bounds are 0,1,2,3. In particular one may replace the term 146(E−2Be) by 146(2B−4C) in the original proof, **not add both**.

Check the finite scalar and integer cases with `python3 -IB verify.py`.
