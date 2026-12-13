# A size-55 member versus a second Hill bank through an actual 19-cut

Author: Zhang, Yongxian.

Let X be a 118-cap in PG(6,3). A solid and a cut have projective dimensions three and four. The width of a subspace is its number of points from X. Suppose H has width 55 and K is any actual cut of width 19 inside H. We prove here:

1. In the Hill chart for H on K, **no other member of this pencil can have 24 or more affine labels contained in a signed translate of the same 36-set, if these are its entire bank**.
2. Each companion has width at most 43. A companion of width exactly 43 must contain a cut of width 20.

Only full containment of the other bank is excluded at this step. No premise that the 43-member has no other 20-cut is imposed on the cap; this note does not by itself exclude width 55.

## Entry and coordinates

Use mxym/math 6bdf9d318cfc8b77e4abdde30f68d61b268818d6 for the solid bound eight. At add49445486c2b428dcb3683525174fd72d747e7 use the local one-member Hill containment at width ≥44 (hill44), unique solid-bound-eight completion of a 19-cut to 20, the cut bound twenty, and the **intact** 20-cut classifiers in commoncut. H is a 56-point Hill parent minus one point. Its parent cut has width 20, as the only parent widths are 11 and 20. Its deleted point q is in that cut, since 19 points remain. The 308-cut and 60-flag changes of coordinates checked at 214d7cec3210e05c0e0932c12b3f656564011760 put this actual puncture in either the Delta or Gamma chart as the first coordinate label of the sorted projective list. They preserve the affine 36-set up to a sign and a shift. This is a change of coordinates on H extended by a transverse generator.

Write V=F₃⁵ and use coordinates (v,s,t). The twenty projective reference directions in V are k₀=q,k₁,…,k₁₉, with representatives normalized to first nonzero coordinate one; only the last nineteen are points of X in K. Write Ω for the forty signed representatives. With transverse rays e=(1,0), f=(0,1), the other points on H are exactly (a,e), a∈A, for the 36-set A. Suppose the second bank lies in a signed translate of A and has size ≥24. Absorb the shift and sign by choosing the generator on f, preserving H; its labels are A minus a set S with s₀=|S|≤12. Write C and Z for the banks on e+f and e−f; these need no classification. Then |C|+|Z|=27+s₀. The point (0,e−f) is external because any retained common affine label gives a secant through it.

## Two tests for the number of exterior labels

Project from (0,e−f) via (v,s,t) ↦ (v,s+t). Reference points in the image are the full Hill model: the twenty directions and the affine A. Let Y=C outside −A and D=Z outside Ω. The number of points projecting off the reference, counted with multiplicities, is t₀=|Y|+|D|. Each reference fiber holds at most two cap points (a line). Thus t₀=118−112+L=6+L where L is the total deficit from two in the reference fibers. In particular t₀ cannot be zero.

Use any one off-reference point. Its image lies on ten secants of the Hill model, as checked by verify.py; the ten pairs are disjoint since the model is a cap. Each secant lifts to a plane, containing at most four points of X. Indeed, if a projective plane over F₃ had a five-cap, each of its points would already have four secants, so there would be no tangent; counting the five points on lines through an external point then gives an even sum. Each secant therefore charges at least one unit of L to its two reference points. Hence

    t₀ ≥ 16.

An old label −a in C requires a∈S because otherwise (a,e),(a,f),(−a,e+f) are collinear. Thus at most s₀ old labels occur in C. If the possible number of old Z labels is at most R then

    t₀ + R ≥ 27.

For R count both signs independently at q and at most one sign at each actual k_j, j>0, from the same-ray forbidden difference. This gives 21 before filtering. After filtering count an actual axis only if a sign remains possible.

## Prefix proof

The argument is a relaxation: the same set S must accommodate all forced deletions in a prefix. For x∈D force deletion of each column a with x+a∈A; for y∈Y force every a with y−a∈A. These come from collinearity with the two leading banks. On one ray forbid pairs differing by a signed actual cut point. For x,y on the two different rays forbid −x−y∈A, and if x−y∈A force that column deleted. Indeed the sum of the two representatives lands on e after reversal, and their difference on f. Also drop from possible old Z signs the ones with a same-ray forbidden difference from a chosen x or with −x_old−y∈A for a chosen y. This is a necessary restriction; not all possible restrictions are needed.

probe.cpp encodes V in lexicographic trit order. It tags D by 0…242 and Y by 243…485 (excluding zero in D). The initial 409 choices shrink by testing each forced set against the budget 12. Branch on the largest selected tag, recursing only on lower tags. Each retained candidate carries its forced-column mask including interactions with earlier choices. Reject forbidden edges and masks whose union with the chosen set exceeds 12. R is computed from a forty-bit old-Z mask (q uses the low two bits). When the number chosen plus the number left cannot reach max(16,27−R), this branch is impossible; every descendant's R can only decrease. Reaching the target even in the relaxation would print OPEN and exit 2. Neither chart reached it. The tests include both signs of the auxiliary direction and never forbid a difference on that axis.

## Applying the result

If the companion had width ≥44, it would lie in a Hill parent by hill44. In that parent its cut is the same twenty directions, by the two parent widths and uniqueness of the completion. Apply the intact-cut transfer to **the parent** in our fixed chart: its 36 labels form a signed translate of the same A. This gives the forbidden containment for the actual bank. At width 43 with no internal 20-cut, apply the local 24-label lemma of 214d7cec3210e05c0e0932c12b3f656564011760 with its actual internal cut bound nineteen and solid bound eight. The same contradiction proves assertion 2.

## Reproduction

Use Python 3.10+ and GNU C++17 with POPCNT on Linux x86-64, assertions enabled.

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py
    python3 -B -S verify.py --full

The first Python mode reconstructs both inputs and the secants, inserts a dump just before the DFS, and compares every retained initial mask, pair interaction (83,028 and 83,436), and old-sign drop to direct seven-coordinate projective lines. It verifies four partial 80-caps with one extra label, not 118-cap examples. Full mode additionally compiles the unchanged probe and repeats both complete searches, comparing stdout to the two recorded transcripts (both original exits zero). Each depth entry is depth:visited,postfilter-prunes. The maximum visited depths were 20 in Delta and 4 in Gamma, below the evolving target at every visited node. The two input files are the trit-based integer labels of the 20 directions followed by 36 affine points.

## Archived verifier

```
printf '%s  %s\n' a0950af109b1f9e14e9d12aeb31f393a71f513ca7e9f4e5e66ce003b13d20585 u36public.tar.gz | sha256sum -c
mkdir u36-replay
tar -xzf u36public.tar.gz -C u36-replay
cd u36-replay
sha256sum -c SHA256SUMS
python3 -B -S verify.py --full
```
