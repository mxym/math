# A binary polar incidence obstruction on the whole rank-38 inventory

Zhang, Yongxian

In the rank-38 field chart use **actual graph populations** and set

    S = G020/2 + G024/2 + G026/2 + G335 + G337.

The three neutral counts are raw and antipodal; the two positive-charge counts have no factor two. Write F* for the number of antipodal 014 lines with **nonzero original** discriminant class. These are counts of physical markings, not counts of different projective directions. Let s and f, respectively, be the numbers of nonsingular and singular projective directions with **odd** multiplicity in these two stocks. Thus s≤S, f≤F*, and S−s and F*−f are even. The following are graph-wide:

* S+F* is even, 400s+350f≥2752, and **400s+1750f≥13760**.
* If s>0 then **s≥26**. If s=0 then **f≥12**. In particular S+F*≥12.
* If F*=0 then **s≥36** (and even). In particular the whole face G014=G020=G024=G026=G335=G337=0 is impossible, whatever the 016, 018 or remaining inventories. If the only possible payer in S is raw 024 and F*=0, then G024≥72.

The last exclusion is strictly narrower than the face G016=G026=G337=0, which can still contain Fano, 020, 024, or 335. It is not a global nonexistence proof.

## The pointwise odd identity and the even line identity

Use projective notation: K is a singular **point** (vector dimension one) and H is a maximal singular **line** (vector dimension two) of the six-dimensional nonsplit discriminant space over F7. The point-line geometry is the elliptic generalized quadrangle of order (7,49). There are 2752 points; each point is on 50 lines; each line contains eight points. For a source with nonzero discriminant norm, eligibility at H is membership in H-perp, not membership in H. Let a,b,c,d,s0,u,v denote at H the 018 lines, 016 lines, 026 lines, 337 fields, 020 lines, (022 lines plus 333 fields), and (024 lines plus 335 fields), respectively. Write F_H for all actual eligible Fano lines in this extension, including any original ones. The [published exact harmonic row and integral normalization](https://github.com/mxym/math/commit/3542e3881037be8b1a91bf3b42c10a8f62100815) give

    16a+2b+c+d = 1316 + 56 F_H + 7s0 + 2u + v.

In particular S_H=c+d+s0+v is even **separately at every H**. All types except the Fano term here have nonzero discriminant norm. Summing the equality over the 50 H containing a fixed K and dividing by eight, each such source perpendicular to K occurs eight times (the conic in the four-dimensional minus quotient), each other zero times. Therefore

    16a_K+2b_K+c_K+d_K = 8225 + 7 Σ_(H⊃K) F_H + 7s0_K + 2u_K + v_K.

An original Fano or one whose original direction is K occurs in all 50 terms, hence vanishes modulo two. A nonoriginal Fano of direction e different from K can occur in just one term if e is perpendicular to K (the span of e,K), or zero otherwise: an isotropic class in H-perp belongs to H. Write Y for the **set** of the f odd Fano directions and X for the set of the s odd nonsingular payer directions, and put

    n(K)=#{x∈X : x⊥K},        m(K)=#{e∈Y : e≠K and e⊥K}.

Then **n(K)+m(K) is odd at every K; #{x∈X:x⊥H} is even at every H**. Cancellation is performed by original projective direction, across all five S types; there is no assumption that distinct physical markings have distinct classes.

For each x, exactly 400 K are perpendicular to x. Each e has 350 different collinear K. This proves the basic coverage. Sum the odd relation along any singular H: its eight K contribute zero modulo two. A nonsingular x is perpendicular to one of its K if x is not perpendicular to H, or all eight otherwise. A singular e on H covers seven, and one off H covers exactly one because H is maximal. Thus s−#{x∈X:x⊥H}+f is even, proving the asserted parity.

## The five-circle local price and the 26-direction global price

In K-perp/K the 50 lines H over K become the points of an elliptic quadric in projective 3-space. A perpendicular x∈X projects to a nonsingular direction whose orthogonal plane meets this quadric in an eight-point conic (circle). Distinct projected directions give different circles; two such planes intersect in a line which contains at most two points of an elliptic quadric. Different original x may give identical circles, so reduce their multiplicities modulo two *again* in this quotient. The XOR of the surviving circles is empty, by the even H identity. If m(K) is even, the number of surviving circles is odd, since cancellation in pairs preserves the oddness of n(K). Take any one. Its eight points must be covered by distinct other circles, each hitting at most two; hence at least five circles survive and n(K)≥5. At most 350f points can have odd m(K). Summing yields 400s≥5(2752−350f), and with f=0, s is even and at least 36. This is an odd-family bound, not an assertion about every nonempty local circuit. In fact five is attainable in the projected four-space even with all directions of the same square type: the exact checker finds 98 such five-circle sets through a specified circle of each type. This is not a physical graph witness.

If s>0, fix one x∈X. The 400 maximal singular H perpendicular to x must each be perpendicular to at least one *other* x'∈X, since S_H is even. For x' different as a projective point, their span is a 2-plane of rank two or one. A nonsingular span has a four-dimensional perpendicular section of plus or minus type, with 16 or zero singular lines. A rank-one span has perpendicular space with one-dimensional radical and a nondegenerate ternary quotient: every singular line contains this radical (the quotient has Witt index one), giving eight. Thus each x' accounts for at most 16 of the 400, and s≥1+400/16=26. Identically repeated directions were already removed.

## When all nonsingular payer directions cancel: at least twelve Fano directions

Here every K must have an odd number of neighbors in Y, in the collinearity graph on the singular points; a point is not its own neighbor. Each singular line contains at most four Y points, by the [physical four Fano root-pair cap in each maximal extension](../../marked-coset-shells/README.md). This cap counts actual Fano lines; odd directions choose distinct actual lines. The basic coverage forces f≥8 and f even. If f=8, write h(K)=m(K), odd and ≤7. Then Σ(h−1)=8·350−2752=48 and

    Σ C(h,2) ≤ (7/2)·48=168.

Two distinct selected singular directions have six common neighbors when collinear and fifty otherwise. The lower bound is therefore 6·C(8,2)=168; equality forces all eight pairwise collinear and hence on one line, violating the four-Fano cap.

If f=10, fix e∈Y, let d be its odd number of neighbors in Y, and let Z be the 9−d selected points noncollinear to it. At least 50−d lines through e contain no other member of Y. On each such line the projection of Z onto each of the other seven points has even multiplicity: e covers all seven once, and selected neighbors of e on other lines cover none of those seven, by the generalized quadrangle axiom. Two different members y,z∈Z project to a common point on at most eight lines through e. If they are collinear, the unique point of their line collinear to e gives just one center. Otherwise the three pairwise noncollinear singular vectors e,y,z span a nondegenerate ternary space (Gram determinant twice the product of three nonzero pairings), whose ternary perpendicular has just eight singular projective points. If Z is nonempty and d≥3 then for each y∈Z at most 8(8−d)<50−d lines can have a partner z with the same projection, contradiction. The case Z empty is impossible too: take an occupied line through e with still at least one unselected point by the four-Fano cap. One selected and one unselected point other than e have neighbor counts there differing by one, with the remaining selected points, all on other lines through e, contributing zero to both. Hence d=1 for every e; the ten directions form five pairs with no other adjacency.

Write e' for the sole partner of e. For any of the eight y in Z, one of the other seven z is its selected collinear partner, and the remaining six are noncollinear. All partners together can account for at most 1+6·8=49 occurrences of a coincident projection. All 49 lines through e other than ee' require at least one such occurrence for y. Therefore no two points of Z have the same projection on ee'. Yet no point of Z is collinear with e or e' and the line has only six other points, so eight distinct projections are impossible. This excludes ten and proves f≥12.

## Scope and replay

On the real 138-coordinate relaxation on G016=G026=B=0, the new cuts exclude its previously feasible minimum of 7073.5 with G014,G020,G024,G335 all zero. If only raw 024 is permitted to pay and F*=0, a *continuous relaxation* with these new necessary rows permits G024=72; it also still permits N018=7224, e.g. with G024=2408. These are separate diagnostic objectives, not realizable graph constructions or proof of an all-K minimum. The point at approximately N018=7398.869 and G024=5205.905 is not excluded by the cover alone.

The companion standard-Python checker verifies the rank-38 six-dimensional incidence counts, singular triad centers, all 350 distinct quotient circles, their sharp five-circle controls, and the 16 common-H ceiling for a split four-space. The signed-form and angle identities are not assumed invariant under automorphisms of an unknown 99-graph; only the finite discriminant geometry uses its isometries.
