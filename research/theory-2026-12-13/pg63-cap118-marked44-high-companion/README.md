# A 19-cut in a marked 44 forces a companion of width 49–55

Author: Zhang, Yongxian.

Let X be a 118-cap in PG(6,3); mark a hyperplane if it contains nine points on a projective solid (dimension three). If a marked 44-point hyperplane contains a 19-point projective four-space K, exactly one of the other members of the pencil on K has width ≥44. That member is unmarked and its width w is **49 through 55**. The remaining two widths are ≤43. No global ceiling below 56 is assumed, and 20-cuts are allowed. In particular the local contradiction for w≤48 below is not an application of the nonexistence of a cap with *maximum* width 48.

Up to swapping the two smaller members their widths are given by
```
 43−i, 43−j,    0≤i≤j,    i+j=w−45,     49≤w≤55.
```
These are arithmetic alternatives only. For w=49 through 55 this leaves 3,3,4,4,5,5,6 possibilities respectively. This note does not decide those alternatives or exclude size 118.

## Localizing the previous geometric inputs

Commit references are in mxym/math. Use the established solid bound nine, and P: no cut of width ≥19 contains a solid with nine points (9c7b21213266e25a8e82eb2ea91e4128d77532de, 6f54604c8482bd552f23b70989891282244d06c3 and 159e902e6994813f1d06b7287a688b1244bc9c62). P and the local cut classification in commoncut at add49445486c2b428dcb3683525174fd72d747e7 imply the bound twenty on cuts. Every width ≥45 is unmarked (0a927c2e57feb82efcb97355acb1e749f6379f56). A marked 44 has **no internal 20-cut** (580ddca3c73c111dea0050728bf9a57a287bcc8c). No such restriction on its companions follows automatically.

Use the one-member classification PUNCTURE.md at 5066cf2628e2afea27e4f4df004278ee8605b3c6. Its local hypotheses are precisely the preceding ones on the marked member. Inside this member the four cut widths through its nine-solid sum to 71 and are each at most 18, hence are 18,18,18,17. All 69,982 actual marked-member 19-cut incidences are covered. The true 19 points have a **unique auxiliary completion** q preserving the cap and the solid bound eight. A chart on K takes these 20 reference directions to Δ or Γ, with q as specified there. The marked member has 25 actual off-cut labels B, whose maximum overlap p with a signed affine translate of the chart's 36-set A is 23 or 24. The point q is never inserted into the actual cap.

**Unmarked companions, including with internal 20-cuts.** By hill44 and hillcuts at add49445, any unmarked member of width ≥44 is contained in a Hill 56-cap. This is the local containment theorem under its internal solid bound eight, not a punctured classifier on a member that may itself have 20-cuts. The parent intersects K in width 11 or 20; it already contains the nineteen true points, so the width is twenty. The additional point must be the same q, by uniqueness in K. In the *fixed marked-member chart*, apply the intact classifier of commoncut to that auxiliary 56-cap. Its 36 affine labels form one signed translate of A. In particular the real unmarked member lies in this signed translate off K and has at most 55 points in total. The same argument on a full signed parent transports p for any other **marked** member, as in GEOMETRY.md at 5066cf26.

**No triple including a marked member.** If three members have width ≥44 including a marked one, take a marked one minimizing p among the marked members of the triple. Each of the other two has at least p actual labels in a signed parent: by the preceding argument for an unmarked one, and by minimality and transport for a marked one. This is exactly the geometric input to the finite sum/difference matching at 5066cf26. Its 68,022,504 graphs check both ray choices, signs and all translations of the 25 labels. A verified matching of size ≥73−2p forces more than the 72−2p available parent deletions. This uses the local computation, not its previously stated stronger ambient no-twenty hypothesis.

As the pencil widths sum to 118+3·19=175, one other width is at least 45 (44+44+43+43=174). It is unique by the triple test; denote it by w. For w=47 or 48 the finite part of 7b6a8df6c001b8de3d6b42b1a6af27b45c382a6d now applies directly: the same full marked list, one unmarked bank in A by the parent transfer above, two remaining widths ≤43. Its quotas use r=55−w in {7,8}, retaining k=r+14 off-K labels and total k+24 across the remaining two banks. Its difference and triple tests only use actual points and the nineteen real directions, and there is no lower threshold on the number of labels outside the forty signed reference labels. It requires neither a further cut-width test on those two banks nor the ambient reduction used originally to enter that calculation. Thus w is not 47 or 48.

## A directional bound allowing 20-cuts

To handle w=45 or 46 the arithmetic gives 45,44,43,43 and 46,44,43,42 respectively. The finite test of 82d1201c486d95b6236bc93b62f2fc474d8be54f retains k=24 or 23 labels on each of the two smaller members. There is a genuine extra dependency here: its threshold for the difference bank D invoked 4be4e45cd7e90229f7bb8186711aa6223157997c, whose directional search rejected every internal 20-cut. We replace that restriction next.

Use the notation and verified sign enumeration in Sections 1–2 of PROOF.md at 4be4e45c, archive mix-overlap.tar.gz SHA256 ff06062dd37b30a2ababd32d5bcccd03e27f3cbb6b48113046667dc4b97672cd. With the same actual nineteen directions at infinity and a bank D in five-space, the following bounds now hold under the conditions **cut maximum 20, solid maximum nine, P within the member**. In the table Ω denotes the 40 signed reference labels (including both signs of q) and z is any affine translation.
```
                     |(D−z)∩Ω| at most
      |D|              Δ         Γ
       22              17        16
       23              16        14
       24              12        12
```
Only the last two rows are needed. A translation is a shear fixing infinity, and negation preserves Ω. The conditions are hereditary when retaining nineteen points at infinity and a subset of the bank.

For clarity, translate first. If zero is present at most one signed endpoint can occur, since every actual direction forbids both its signs and the two signs of q together with zero form a triple. Otherwise, for a reference direction i let δ_i be two minus the number of real points in that projection fiber (infinity and affine labels). Only q can have loss two. Then d=Σδ_i equals 21 minus the number of hits. On an exterior direction x on a reference secant through i,j, the number of its affine labels is ≤δ_i+δ_j: the preimage of this line is a plane and a plane cap has at most four points. Every exterior direction lies on a reference secant. For d≤3 the total capacities, each also capped at two, sum to at most d by the unchanged low-loss test of 4be4e45c. Yet |D|−21+d exterior labels are needed.

For d=4 through 8 the scripts independently reconstruct all necessary losses and reductions by actual affine maps for the two charts; the native tests permit every puncture consistent with each pattern. They enumerate zero, one or both signs for exterior directions subject to capacity, then restore the required signed endpoints, rejecting triples and differences in actual directions. Earlier unavailable-sign checks in stages sevenopt and eight are the same as before. The *only* changes to each previous native source are inside valid(): reject a cut above **20** and test every cut of size **at least 19** against all other cuts for intersection at most eight. As before, on cuts of width 18 the bound is nine. A solid of size at least ten in a local cap of at least 41 points would have a containing cut of width at least 18 by the sum over its four containing cuts. Hence the test is sufficient for the local conditions; all its rejections are necessary.

| Stage | Losses | Input rows | Native nodes | Complete signs tested | Passing cut maximum 20 before P |
|:--|--:|--:|--:|--:|--:|
|sign|4,5|59|435425|5426|5426|
|six|6|222|8023967|890|890|
|sevenopt|7|1185|14454916|9003|9003|
|eight|8|4929|161459396|18850|18850|

All required negative RESULT rows remain zero. As in the old verifier, a positive RESULT row stops at its first witness, and is not a coverage assertion. None of these positive rows is used for a negative conclusion. All five recorded local positive examples still check.

Thus k=23 needs at least 7 or 9 labels outside Ω for Δ or Γ, and k=24 needs at least 12 in either chart. The remaining 82d1201c calculation uses precisely these thresholds, the marked table and normalized parent proved above. Its tests by row budgets 9 or 10, signed endpoint restoration, forbidden differences, affine triples and sum-bank capacities impose no further internal no-twenty assumption. This excludes w=45 and 46, completing the pencil result.

## Consequence for each nine-solid

By 9db0c218cf36f13c9ee1bacc22223b21c294e6ff, any nine-solid J lies in at least one marked 44. If **every** 44 on this J had internal cut maximum eighteen, the 16 presentations in 0a927c2e would apply to each. Use only the local panel tests of 3022a8da1f42c9c6a187b08d00fca563e7301a63 as detailed in Section 1 of 2c2032e86e0c5c80085da3cb15f979b83a2d25a5: the 213 paired-44 tests and single-44 case use that fixed J, its cuts of size at most eighteen, the 118-point total, the solid bound nine and those local 16 presentations. The required width 44 exists and no larger member contains J. The computations do not use a cap-wide ceiling of 48; the additional caps on unrelated widths in earlier applications are not assumed. They give a contradiction. Thus **on every J there exists a marked 44 with a 19-cut K**, to which this note applies. K does not contain J by P. We do not claim the large companion on K contains J, nor that different nine-solids give different companions.

## Replay

Linux x86-64 with POPCNT, GNU C++17 and Python 3 with assertions enabled. From the unpacked directory:
```
sha256sum -c SHA256SUMS
python3 -B -S verify.py
python3 -B -S verify.py --full
```
The verifier checks the previous Python and native hashes by reversing exactly the two changes, the four new input digests, logs, result rows, all witness coordinates and all translations. Full mode rebuilds the four amended searches and compares stdout byte for byte. The sign stage uses the original short-run stdout archived as sign.log; the three later stages have separate process receipts. The low-loss estimate and the other explicitly cited computations are earlier inputs, not rerun in this package.

## Archived verifier

```
printf '%s  %s\n' 23183b72fb72c4bcccf6146444f34cf792e345fe6f87f60945891ea58eb776bb local19w.tar.gz | sha256sum -c
mkdir local19-replay
tar -xzf local19w.tar.gz -C local19-replay
cd local19-replay
python3 -B -S verify.py --full
```
