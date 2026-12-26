# If there is no clean matching 028 with at most one edge on each shore, 121 and 016 are nearly full

Zhang, Yongxian

Use the rank-38 fourth face without genuine 125 (no genuine 018,026,125); the exact eight-color +230 and nine-color +228,+230 cases are both included. Let X be the number of actual unoriented original 028 directions with no extreme original 123 and with both shores matchings of e<=1 edge each. **The following are conditional on X=0.** They do not assert X=0, prove such an axis exists, or rule out either support.

| Forced on X=0 | Result |
|---|---:|
| Original genuine charge-one cost-23 fields N | 0 |
| Actual charge-one cost-21 fields g | >=2728 |
| Actual unoriented 016 fields D | >=427 |
| Joint | g+16D>=9597 |
| Saturated original 236s (positive shore 3K2 plus an isolate, three negative caps) | >=466 |
| All other genuine original 236s | <=32 |
| Independent-positive genuine original 339s I | <=16 |

Thus at least 55 of the 99 vertices have all 14 incident edges carrying their full two principal 121 rays: the sum of missing ray incidences over vertices is 99*28-g<=44 (each ray has two principal vertices and two 121 orientations). These are distinct actual vertices, not 55 additional fields. Also at least 475 edges are simultaneously full for the 016 through-edge capacity 20 and two principal 121 rays: the summed deficits on the 693 edges are 13860-32D<=196 and 1386-g/2<=22 respectively, using the [rank-38 016-edge cap](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca) and the two-ray theorem. This last count is a necessary condition, not exclusion of a double-full edge.

## Actual populations and the three rows used before N=0

Use U,N,E,I,J,Q0,W,XA,ZA,T as in the [prior saturated-or-low proof](https://github.com/mxym/math/commit/e0cd3e6b1ddc5c55f9221db4499265425ed914ae). The original raw edge count is R=693 a486, equivalently counting the positive-single edges of all oriented raw 028s or all positive-charge raw 236s by translation. Let B=C236-693-17N-3I-J-2Q0 be the **genuine** original 236 count. This is the [nonunit classification](../2026-12-21-last-six-native339-Hoffman-prices/edge-prices.md): the first term removed is the two-station edge class, the second is the positive-double lifts from 123, and the last three are the negative-double-only classes from 339. Denote by Y=C137-28U-129N+27E the pool of raw original 137 having no positive double, using [the exact positive-double census](../2026-12-21-six337-97958-108381/README.md). The geometric original-class counts used here assume absence of original 014, already true on the whole face, and H=0; no terminal six-color numerical bounds or composition are used. C137 is recovered by summing over the seven possible signed values -3..3 at a fixed site and reducing by ordinary station translation and sign. The corresponding canonical single-site keys are listed in verify.py and are identical to the full original station-orbit recursion of [the native137 ledger](../2026-12-21-last-six-H0-101856/verify.py). C236 uses the corresponding five keys. The old H0 verifier pins the canonical original-coordinate inputs.

Every genuine original 236 F has seven positive sites P. With d_x=(3I-A)1_x, the field D_P-2F has charge 3 and square 81-14m for m=e(P). Absolute mass 33 forces m<=3, so there is at least one positive isolate. Subtracting its station from F gives a 137 with that marked vertex its unique negative double, and no positive double; the inverse is unique. If n denotes all such marked isolates then n>=B and Y>=n (row Ylo).

A second upper for n follows directly from two counts in [the native137 exact singleton/double ledger, Section 3](../2026-12-21-last-six-H0-101856/native137-complete-double-ledger.md). The whole raw 137 negative-double incidence count is 7B+66N-2E+18I+6J+12Q0. Indeed shifting the marked site gives a positive-single flag in raw 236: genuine fields have seven, adjacent literal stations none, a 123 negative-root lift contributes a total 66N-2E, and each negative-double-only 236 has six positive singles. Raw 137s *also* having a positive double account for 2R+57N-5E of those negative-double incidences. For this latter count the positive-double-marked tally is 2R+66N-2E; pairs of positive doubles produced from a nonadjacent 123-positive pair duplicate exactly 9N+3E negative-double flags, as proved in the referenced ledger. These and the n genuine-isolate lifts are disjoint, hence

    n <= Z = 7B+9N+3E+18I+6J+12Q0-2R.

This proves upperIso=Z-B>=0 independently of 339 pair-type flags. Finally every clean line has e>=2 under X=0 (a nonmatching line already has e>=2), while at most 5N are dirty. Hence XA+ZA>=4(U-5N) as usual (no0). These three new rows, and only these, are used by the first standard-library original-coordinate certificate. It gives -N>=-799688/963759, forcing N=0. Now E=0, and also J=0 because J<=N+E by the original 339 positive-edge inverse. The latter need not be introduced as a signed coordinate relation in the checker.

## Original 236 degree and 137 stock after N=0

Every original 028 is now genuine: a nonunit original neutral 028 has a marked double yielding a true original 123. Thus R=2 sum e over the U directions, and 4U<=R (no0R). Also *no original raw 236 has a positive-single induced three-vertex path*: if P' is its three vertices, D_{P'}-F would have charge 1, square 23 and values (1,0,1), hence would be a nonordinary original 123. Three positive singles forming a triangle are equally impossible (charge one, square 9). Thus the positive singles of every genuine or nongenuine 236 form a matching.

Let M be the total number of positive edges in the B genuine fields. Each genuine F with m positive edges has 35-5m independent positive-single triples and exactly 7-2m isolates. Besides the 693 literal two-station fields (no positive singles), the remaining nongenuine 236s are B0=3I+J+2Q0 fields, each with six positive singles. Those with m edges have 20-4m independent positive-single triples. These are all the nonunits since N=0. Therefore by counting T=98406a910, the exact total number of original raw 236 independent positive-single triples,

    T=35B-5M+20B0-4(R-M),     M=35B+20B0-4R-T.

The checker extends the row M by terms proportional to N,E when storing coordinates, but invokes it **only after proving N=E=0**. We have n=7B-2M exactly, so both Y>=7B-2M and Z>=7B-2M (Ylo2, upperIso2). The [whole-face ordinary isolated-edge tariff](../2026-12-21-last-six-native339-Hoffman-prices/edge-prices.md) gives R<=3(C236-693)-21N-8E-J (oldedge). On N=0 it follows even more directly: the B genuine positive matchings have <=3B edges, and the 3I+J+2Q0 six-positive nonunits have <=3 each, while the 693 literal fields have none. This gives R<=3(C236-693), the needed expression because J=N=E=0.

A genuine F with m=3 is saturated: at an edge ab its cap cannot be positive; were it zero, d_a+d_b-F would be a raw original 028 with a negative double, impossible now. Thus M>=3S, S>=M-2B, and the genuine nonsaturated count is <=3B-M. Here S is the count of distinct saturated fields. The [preceding saturated-stock certificate](https://github.com/mxym/math/commit/e0cd3e6b1ddc5c55f9221db4499265425ed914ae) establishes 4X+S>=A, with A=4(U-5N)-ZA-T_u/10-2W (T_u and W exactly as in that proof). On X=0 substitute B>=S>=A and M>=3S>=3A in satpos and sat3cap.

The six second-stage signed-coordinate certificates test precisely the following: g>=6114863/2242, D>=7774535/18228, M-3B>=-399844/12495, M-2B>=1052244/2261, g+16D>=43730144/4557, and -I>=-399844/24745. Integer rounding now proves the table. In particular the negative bound on M-3B rounds to -32, not -33.

## Cold replay

Run `python -IB verify.py SOURCE.zip BASE.py REPLAY.tar.gz JOINT.b64 H0_FOLDER` with the same public inputs as e0cd3e6b. The standard-library verifier first recomputes four prior prices, then enforces first-stage row scope, N=0, and six second-stage prices. All 221 coordinates including all angular columns have exactly zero residual; nothing is inferred from a floating solver.

Independent cold replay: four upstream H0 certificates and all seven current 221-coordinate receipts PASS, exact zero residual, including first-stage -N>-1 before N=0 is used. Exit status 0.
