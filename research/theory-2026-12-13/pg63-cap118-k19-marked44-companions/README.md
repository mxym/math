# Ruling out a marked 44 next to width 47 or 48 on a 19-cut

Author: Zhang, Yongxian.

Consider a 118-cap in PG(6,3) with maximum hyperplane width at most 48. For every hyperplane of width 47 or 48 and every 19-point four-space section in it, **all three other hyperplanes on that section have width at most 43**. Consequently the three widths are 43,43,42 for a 47, and 43,43,41 or 43,42,42 for a 48. This does not rule out the cap, or prove an upper bound of 117.

## Input and scope

Use mxym/math 19890b62fd7ad0171e12eef5e971ffc4e2f6e177 for the reduction: the only alternative is a marked 44 (containing a solid with nine points), plus two members of width at most 43. The prerequisites established there include no 20-cut, no 19-cut with a nine-solid, and the absence of any nine-solid in the member of width 47 or 48. No unmarked hypothesis is needed on either of the small members. Equivalently, the new finite exclusion itself needs only those three restrictions and the designated pencil. Here a solid and a four-space have projective dimensions 3 and 4.

Use the incidence classification at 5066cf2628e2afea27e4f4df004278ee8605b3c6, as reduced in **only the input stage** of 82d1201c486d95b6236bc93b62f2fc474d8be54f. The latter archive fixed-marked118.tar.gz in research/theory-2026-12-13/pg63-n118-marked44-19-cut has SHA256 7850acd219558d50be029e205033be7e8517f7f3c756bf8b8ae95034f39d2b53. It covers all actual 19-cuts of the retained marked 44's, not one arbitrary cut per member. Its files pm19/ and models.py generate the exact marked-input.txt used here, SHA256 9ba0088a51a492f15496cfd3206f2ed484d3453b86fc8b2b331280149938beb2. Its search quotas, directional overlap bounds, and conclusion for smaller companions are **not** reused.

The old input geometry applies without any global bound of 46: in each marked 44 the four four-spaces on a nine-solid have total width 44+27=71 and are each at most 18, hence 18,18,18,17. Ten points in a solid are impossible since 118+12·10>13·18. This is exactly the local classification entrance. The marked member has a fixed off-cut bank B of 25 actual labels. The opposite large member is unmarked and, in the same chart, its affine bank is a subset of a signed translate of the 36-label set A by the punctured classifier of add49445486c2b428dcb3683525174fd72d747e7. Indeed, restrict it to any 25 labels, then use that distinct signed parents overlap in at most 20 while one-exchange neighbors share 24 labels. The connected 25-subset graph preserves a single parent. The missing reference axis q is auxiliary, never an actual point of the cut.

Orient the large member by a sign and shear to A minus R, and orient B by choosing the first maximum overlap p with A over all signs and shifts. The earlier owner maps preserve the chart and the puncture projectively. In coordinates (v,s,t), with the two banks on e=(1,0) and f=(0,1), a change
(v,s,t) ↦ (Mv+s u+t w, s, εt)
with ε=±1 and MA+u=A acts on B by ε(MB+w) and preserves or exchanges the two remaining directions. We need no fixed ordering of their sizes. No point of B is dropped. Each actual incidence maps to a row by a certified action of this kind; the reduction does not require inequivalence of the representatives.

| Chart | p | Actual incidences | Representative rows (one-based, inclusive) |
|:--|--:|--:|--:|
| Δ | 23 | 104 | 1–16 |
| Δ | 24 | 58,562 | 17–10,799 |
| Γ | 24 | 11,316 | 10,800–12,993 |

To regenerate the input instead of using the included table, run the published 82d1201c geometry command with force119.tar.gz as directed there, or extract that source into its own empty directory, put force119.tar.gz beside models.py, then run
```
(cd pm19 && python3 -B -S -u run.py ../force119.tar.gz)
python3 -B -S -u models.py pm19/frames.txt
```
The expected frames.txt SHA256 is 6b1dc76b5c66444d8a49473dc672a0dbd2f05164e8b7180b34ebe09355cad22e, and owners.txt SHA256 is 940de20013f449cb8b1c917c760dbc1a0dce2d77889cb24d4153b53fa4e315bc. This regenerates geometry from the older physical bank; it does not rerun the original atlas construction.

## Same deletions in the two remaining banks

The two banks are C on e+f and D on e−f, with their affine labels in F₃⁵. For |R|=r=7 or 8 the large width is 55−r, respectively 48 or 47. Write k=r+14. Then
```
|C|+|D| = 118−19−(36−r)−25 = k+24,
k ≤ |C|, |D| ≤ 24.
```
For a label x in D, delete all rows i with A_i−x in B (call this row set M(x)). For y in C, delete all rows i with y−A_i in B (call this N(y)). A pair x,y cannot have x−y in B, and it requires deleting any row A_i=−x−y. These are the two other physical points on each corresponding line, in normalized directions. In particular x=0 would force p deletions. Also at most 36−p+r labels of C lie in −A: if A_i is in B, the presence of −A_i in C requires deleting i.

Let Ω be the 40 signed labels on the 20 reference axes including ±q. Call a D-label outside Ω an extra. In a true solution choose k labels of D giving preference to extras, and let d be their extra count. When d<k, there are exactly d extras in **all** of D. If η bounds the number of possible old labels from Ω, this gives
```
Dmax = min(24,d+η)    if d<k,       Dmax = 24    if d=k.
```
The second case must not assume absence of omitted extras. Require at least k−d old labels and at least w=k+24−Dmax labels in C. In particular d=0 and d=k are both included; no independent lower bound on d is assumed.

## Prefix bounds

The depth-first traversal chooses extras in the fixed sorted order. It discards pairs whose difference lies on one of the **nineteen** actual directions, triples summing to zero, and unions of mandatory rows exceeding eight. The surviving old pool follows the same pair and two-extra constraints; after all eight rows are fixed, it discards old labels whose rows do not fit. For an old pool U, count both signs of q separately but at most one label per other axis (capold). For an extra x=a+b using signed labels on distinct actual axes, a and b are impossible by the difference rule, and −a,−b cannot both be used since x−a−b=0. Thus each pair of this kind, greedily chosen on disjoint still-available axes, deducts one from capold to give an upper bound η. No maximum matching is needed.

After d choices, at least k−d−η more extras are necessary for the k-case. A previously necessary extra count minus one remains a lower bound after extending a prefix. If both budgets are still active use the smaller of the two deficits, otherwise only the k=22 deficit; on nonpositive deficit probe both eligible cases, then look for proper supersets requiring at least one further extra. The root is probed before adding any extras. Skipping a prefix because there are too few later labels therefore cannot miss a completion. The frequency filter has the following extra justification. With t=0,1,2,3 rows left, the additional row masks of selectable extras can realize at most binom(t,i) distinct i-subsets. Add up the largest such multiplicities, including every empty mask. This gives an upper bound even without ensuring consistency between the sizes. Use the appropriate t for each budget and retain the branch if either passes. The two accelerations (axis-pair discounts and frequency) can be disabled by setting the last command-line argument to 1.

## Terminal necessary tests

For an individual y first join N(y) to the union of M(x) and all forced pair rows over the selected extras, rejecting any incompatible pair. For each available old label o, test whether o and y are compatible and whether also joining M(o) and the forced pair row for o,y still fits; store this larger mask for o. If capold on the survivors is below k−d discard y. If equal, **every** remaining axis slot must be occupied. For each ordinary slot take the intersection of the masks of the available signs (the mask itself if only one); for each surviving sign of q take its full mask. All these rows are necessary simultaneously for y. Discard y on overflow. Otherwise keep this resulting necessary row mask. When capold is greater than k−d the old-slot forcing is simply omitted.

There must be at least w remaining y. At least w−(36−p+r) must be outside −A with their masks jointly fitting r rows (fitY). Finally some single extension of the selected deletion set to at most r rows must contain at least w of all the y masks (possibleAll). To test this last condition the code orders new rows increasingly. From each mask not already contained, retain its unmet set only if the size fits and its least row was not already skipped. Branch on rows in the union of such unmet sets. This is exhaustive: from any solution discard additional rows not used by the masks it unlocks, then choose its least remaining necessary row first and induct. The masks are counted with multiplicities because they represent distinct labels. At no point is individual support assumed jointly attainable. A branch passing every test is OPEN, not a proof of existence; it aborts the program. A node-limit exit would also be inconclusive.

## Receipts and replay

Linux x86-64 with POPCNT, GNU C++17, CPython 3.10+, assertions enabled. The uncompressed table is bundled. All .log files contain argv, actual native stdout, and the real process exit. The timing files are the original stderr row number and process CPU microseconds (not used to prove any bound). The compile command was
```
g++ -std=c++17 -O3 -mpopcnt -DPILOT fast.cpp -o fast
```
Each command takes the complete table on stdin. The third numeric argument 0 selects production mode. Frame fields are one-based table row, chart, overlap, zero-based incidence id, initial eligible extras, then node count, visits with nonpositive deficit, completion probes, rejects on total C count, rejects on the required number outside −A, branches before frequency screening, rejections by that screen, and OPEN count. Every remaining probe failed possibleAll. The projective labels are indexed by five base-three digits, most significant first. In the header for each of the two charts the first 20 labels are the reference K, missing its first direction, then the 36 parent labels. Each input row after those headers contains chart number 0 or 1, overlap, zero-based incidence id and all 25 actual B labels.

The 15 production intervals returned 0 on all 12,993 representatives. In total there were 43,865,962 DFS nodes and 96,239 probes: 37,354 failed the individual-label count, 51,630 failed the extra-label budget, and 7,255 failed the final common-deletion test. The slowest recorded row was 12,879 (44,000 CPU microseconds). No inconclusive row was included.

Two independent controls reconstruct literal seven-coordinate projective lines for Γ rows 10800 and 10801. One prescribed extra forces five rows in each. For r=7 all 465 ways to delete two additional rows allow at most 12 and 13 distinct candidate C labels respectively even before inserting any old D labels. For a *weakened* C target of 3 and 4, there are real 97- and 98-point partial configurations with 21 D labels, checked on all pairs and both remaining points of each line. In C++ only the two explicit diagnostic calls use the weakened target. The Python controls test the physical geometry, not full-size positive examples.

From this unpacked directory:
```
sha256sum -c SHA256SUMS
python3 -B -S verify.py
python3 -B -S verify.py --sample
python3 -B -S verify.py --full
```
The first Python mode checks all hashes, ranges, exits, counters, row identities, and the two seven-coordinate controls. Sample mode also compiles and replays one production interval per class; full mode instead compiles and replays all 15. Both require byte-identical native stdout, not identical build hashes or times. The search here does not repeat any earlier proof of input completeness.

## Archived verifier

```
cat marked1948public.tar.gz.part00 marked1948public.tar.gz.part01 > marked1948public.tar.gz
printf '%s  %s\n' a5591b5ace6f58383faeb3ca6040722ebb181ddc107e442f525b2fa331b397e4 marked1948public.tar.gz | sha256sum -c
mkdir marked19-replay
tar -xzf marked1948public.tar.gz -C marked19-replay
cd marked19-replay
sha256sum -c SHA256SUMS
python3 -B -S verify.py --full
```
