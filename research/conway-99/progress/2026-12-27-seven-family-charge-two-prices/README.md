# Six charge-two images per rooted neutral repeat; exact rank-38 prices at costs 45 and 47

Zhang, Yongxian

Keep all strictly eligible neutral tickets of the [joint seven-family ledger](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2), without an absence assumption. Let R_c count actual rooted neutral repeats whose W has squared norm c. Let E_t be the full number of integral charge-two fields of squared norm t in one orientation (sum −22). At every rank,

    6R_45 ≤ E_44,             6R_47 ≤ 3E_46.

At rank 38 both right sides are exact, explicitly computable **global populations** in the published station atlas. They are new alternatives to the [charge-three/four caps](https://github.com/mxym/math/commit/7db931ce74bd2e1a120bc4089f923abb3c5b5cb1) on the same tickets; take the minimum, not a sum. They do not exclude rank 38 and do not supply numerical values for the actual shell of a hypothetical graph.

## Six rooted invoices

At (p,Q), f and g are +1 at p, −1 on the independent four-set Q, zero at the other ten neighbors. For each of the six 2-subsets T of Q form E=f+g+D1_T with D=3I−A. The previously established ||f+g||²=c+5, together with ||D1_T||²=50 and 2(f+g)·D1_T=−56, gives squared norm t=c−1. At p the value is zero; in the link the two T are +1, the other two Q are −2, the two matching mates of T are −1, and the other eight positions are zero. The only positive entries outside T are at most two: f+g≤2 and D1_T≤0 there. Thus every positive coordinate of E is at most two.

The pair (E,p) recovers T (the two +1) and Q (these and the two −2), whence the fixed founder f and g=E−D1_T−f. This gives six different pairs per actual ticket and no collision at a fixed marked root. At a paying root the two negative double sites z,z′ and the two positive unit sites are all pairwise nonadjacent.

## Each actual E can pay at most one or three roots

Write b for its total number of entries exactly −2, ℓ its number of +2 entries, and s its positive mass. Since its coordinate sum is −22 we have

    s + b + ℓ ≤ (t−22)/2.

Indeed ||E||²=22+2s+∑_i |E_i|(|E_i|−1); higher negative entries only strengthen the budget. Every paying E has b≥2. Since AE=−4E−4, each negative double needs positive neighboring mass at least four. For a paying pair z,z′ their positive-neighbor sets have combined mass at least eight counting multiplicity, overlap mass at most two (they already share the zero p and have at most one other common neighbor) and do not contain the two marked positive units. Thus s≥8, and s≥9 when ℓ=0.

If the same unordered pair z,z′ occurs at two different paying roots p,p′, those roots exhaust the two common positions. No positive site neighbors both z,z′. The two positive-unit sets at p,p′ are mutually disjoint as well, since p,p′ already share both z,z′. All four positive units are outside both positive-neighbor sets of z,z′ by the independence of Q at each paying root. Consequently s≥8+4=12.

For t=44 the budget is 11: s≥8 (or 9 with ℓ=0) forces b=2; the only pair cannot be used twice, since s≤9. For t=46 the budget is 12: b≤3, and each of at most three pairs can pay only once, since s≤10. This proves the two all-rank inequalities.

## Calibration, not a site count mistaken for an entire physical shell

Use the [original graph-site normalization](../../unpublished-neighbor-sieve/shared-norm-18/original-site-populations.md) and its [reversible station switch](../../unpublished-neighbor-sieve/shared-norm-18/site-degree-ten.md). Denote the original averaged station form with exactly the canonical signed label by w(a,t,k). For t in {44,46}, the actual *complete* inventory is

    E_t = (344·99)/(396−t) · [4w(−2,t,0) + 3w(−2,t,−1) + 3w(−2,t,+1) − 5w(−3,t−11,0)].

Proof: actual (and extension-eligible) charge-two fields with these costs have no entry at least +3: subtracting that station gives charge one and cost t+23−2(7·3+4)≤19, below 21. Nor can an entry be at most −4: adding its station gives charge three and cost t+23+2(−28+4)≤21, below 33. Negation exchanges ± charge/sign. An entry −3 is reversibly equivalent by adding its station to a zero of a charge-three field at t−11. Hence the range is −3,…,2 and the only contribution below zero when summing 4−k² is −5 at −3. At all 99 sites of an actual field this sum equals 396−t. Summing all fields gives the displayed identity because the original quadratic value 9t−44 is 2 or 6 modulo seven (respectively). It is anisotropic, so the conversion from the site-averaged forms to the physical site totals is exactly 344·99, not 99 or 344 alone. The translated zero-station signature has the same quadratic value. Both w(−2,t,1) and w(−2,t,−1) are required; a charged field has no equality of these two sign masses.

Run `python3 -IB verify.py [atlas.json.gz]`. The optional input is the unmodified `atlas.json.gz` in the [original four-family public archive](../2026-12-23-rank38-four-family-overlap-2986/README.md). Integer sign/cost checks need no file; with the atlas supplied it verifies the pinned decompressed SHA, instantiates and hashes all 138 exact rational coordinates of both full-shell price forms. The extra 83 coordinates of the 221-coordinate extension are zero. The program does not solve for an actual graph or assume any values for these forms.
