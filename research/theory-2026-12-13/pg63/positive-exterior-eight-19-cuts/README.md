# Positive rank-one Gram on an exterior point: exclusion of the eight-cut sections

Author: Zhang, Yongxian.

## Claim

Let X be a 118-cap in PG(6,3) with hyperplane maximum ≤46, four-space maximum ≤19, every 19-pencil of widths 46,43,43,43, and at most eight points in each solid inside every hyperplane of width ≥45. Suppose its ambient Gram is zzᵀ for an exterior point z.

**No width-46 section has exactly eight 19-cuts.** The ten- and twelve-cut sections are not excluded here. This is not an overall upper bound.

We use the local rank census of mxym/math 58d4729b75a1dc59b6e25ee5e62e624f46211404 and the reconstructed coordinates of 8fd4c7254c46258e6d9f2fa546dfc3513da6414e. Their geometric input is independent of the sign argument here. Write W for the actual 19-cut normals in a 46-section and Z for their common projective kernel.

For each ambient hyperplane of width w and normal n we have w≡118−(n·z)² modulo three. Thus every width-46 or width-43 hyperplane contains z, and all true 19-cuts contain z by pencil balance. Every 46-section has a 19-cut: otherwise take any of its 45-subsets by deleting one point t. The local Hill containment and the two spectra (add49445486c2b428dcb3683525174fd72d747e7, hill44; 1d44672d654a9d98e9f58776f1d36d38206d8190) give Gram zero or uuᵀ for an actual remaining u. Hence the section Gram has image containing t, since it is either ttᵀ or ttᵀ+uuᵀ with independent columns. This would put all 46 points in a fixed vector space of dimension ≤2. Therefore every 46-section in this proof is covered by the 22 low-rank rows: it has a true 19-cut, no 20-cut, the solid bound, and W has a nonzero common annihilator.

## Projection at the chosen section

Fix a width-46 section H with eight W. In each such row the program verifies Z is a line containing exactly two actual points a,b, and either exterior choice z lies on that line. It also checks Gram(H∩X)=aaᵀ+bbᵀ. Delete the **actual** a to get Y of size 117. There is no deletion of z. In Y,

* every **hyperplane through b** has width divisible by three (on its normal, the squares of z and a agree), hence ≤45;
* every **four-space through b** has size ≤18. Otherwise a 19-cut of X contains b and z, hence a, and lost one point;
* G=H∩Y has size 45, four-space maximum ≤18 even off b (all its original 19-cuts contained a), and Gram bbᵀ.

We do not assert the global four-space bound 18 in Y. In the following all uses of this bound are through b or inside separately qualified full members.

Use H as infinity. The 72 exterior points (x,1) have Σx=0, and modulo b their quadratic moment vanishes: the exterior Gram in six coordinates is zzᵀ−aaᵀ−bbᵀ and z projects to ±a. Their projections L in F₃⁵ are distinct by the forbidden direction b. For quotient normals p write h(p) for the cut size in G and nᵢ(p) for the counts in L at p·y=i. At every h=18 the counts are 24,24,24. Indeed if p annihilates a this is a 19-cut of X, giving the three counts by balance. Otherwise the other three hyperplanes miss a, have widths divisible by three and ≤45, and cannot have width 45. A width-45 member in X has no 19-cut by the pencil condition; together with G in Y it would meet the Hill two-bank hypotheses of 2db5593d4e13f0815ca68272076e45c6ec20d687 on an 18-cut, leaving 45 required outside points against an upper bound of 42. Thus they all have width 42.

These are sufficient inputs for the projected triples and the 308-edge filter of b54c9edf5eb18c0560638f8fa52ccd8624f10833: its forbidden 19 lies in Y **through b**. Use the full edge survivors of 651c016bef8f82ce820c6bd5ae49490380fa7a41, 691 and 962 respectively. Do not use its Gram rejections as unconditional. The two charts cover G. In the full Hill parent containing H, a is one of the eleven positions deleted to form G. The chart transformations of 651c016b are actual full-parent maps; all eleven possible images of a are allowed. Number the 77 nonuniform candidate directions as the 66 with h=15 followed by the eleven with h=9. Put ρ=(24−nᵢ)/3 mod 3, independent of i. Full means h+nᵢ=45 in Y. At h=15, ρ=1 forces at least one full phase, and only then can fullness occur. At h=9 only ρ=2 permits fullness, which is optional.

## A necessary signature for a full member

Take any full member on p. On each line of quotient normals through p choose another q. For this line l let

    s = (Σ_{r∈l} h(r)−45)/3,
    R = s+8−Σ_{r∈l} ρ(r)   in F₃.

Here s counts the intersection in G of p and q. For the actual full phase i and any additional phase j, the exterior cell has size (Σ n_{i(r)}(r)−72)/3 on the same four directions with compatible phases. This is 8−Σρ modulo three, independent of i,j. Hence R is the residue of the corresponding four-space in Y. The 40-entry **signature** is the multiset of (s, indicator of q(a)≠0, R). For p annihilating a, the indicator is constant on the three other directions of each line. Squared evaluations and residues are not affected by changing the representative signs.

If p does not annihilate a, the full member is a width-45 section of X, with no 19-cut. If p does annihilate a the original section H′ has width 46, contains a,b,z, and gives a full member after deleting a. Whenever all the 19-cuts of H′ contain a, the deletion again gives a 45-section with no 19. Call both of these cases **ordinary**. In either case the full section of Y has the solid bound and four-space maximum ≤18. The ordinary Gram compatibility test in 651c016b is necessary: its Gram is zero or t′t′ᵀ for an actual point, and t′ lies on the common cut of size h since 45−h≡0. Its vector of R must therefore be the zero vector or the evaluations −(q·t′)² at one actual intersection point, uniformly over all 40 lines.

Only the remaining case needs a new test. It has p(a)=0 and a width-46 H′ with a,b an ordered pair on a secant through z but not both in the common kernel of the 19-cuts of H′. One lies in that kernel if and only if both do. Enumerate H′ over all 22 rows, every exterior z in its kernel, and every actual ordered secant pair through it. In that chart let n be the normal **on H′** cutting H∩H′. Try every such n through a,b with original cut size h+1=16 or 10. Put K=(H∩H′∩X)∖{a}. Among the 121 projective normals q′ on H′ annihilating b, one is n. The other 120 form 40 groups of three, with representatives q′,q′+n,q′−n. Each group corresponds to one line through p on the first side: restriction to the common four-space identifies normals modulo n in H′ with normals modulo p in H. Varying the second phase j runs over the three choices in a group. Their first entries count K on q′, the second test q′(a), and the last are the cut sizes of (H′∩X)∖{a} on q′ modulo three. By the preceding cell identity the last entries must agree within each group. Reject otherwise, and compare the whole multiset with the left signature. This uses just one quotient by b; no independent placements of the deletion or the phase are used.

### Actual right coverage

Each eight-cut row has two exterior kernel choices and twelve ordered secants on each; the twelve-cut rows have one such choice and sixteen ordered secants; the ten-cut row has none. The twenty-cut rows have a unique kernel point that is actual. The independently computed 121-residue histogram is (121,0,0) **if and only if** a,b are both in the kernel. The exceptional histograms are (67,27,27) or (49,36,36); dropping n of residue zero and dividing by three gives (22,9,9) or (16,12,12).

| W count | a common to all W | h | Reject on group inconsistency | Accepted n incidences |
|---:|:---:|---:|---:|---:|
|8|yes|15|0|1440|
|8|yes|9|0|96|
|8|no|15|0|2160|
|12|no|15|792|204|

Thus the exceptional table has 98 distinct multiset signatures, all at h=15, none zero. right.json stores the signatures followed by all retained [chart,mask,z,a,b,n,ordinary] marks linked to their signature indices (−1 for ordinary); point and normal indices are in the ordered normalized six-trit list. The stored ordinary controls are not used to remove any exceptional signature.

## Closing both sets of profiles

**Ordinary list.** The script checks every mandatory and possible full direction anew. For the 132 liveB plus eleven no46 rows per orbit there are 902 mandatory 15-direction and 55 passing optional 9-direction incidences per orbit. Every ordinary-compatible full incidence on these rows has identically zero R. There is no additional exceptional 9-direction; every mandatory 15-direction on those rows already has zero R. The complete right check above excludes a nonordinary H′ for zero R. Thus all true full members for these rows have four-space bound 18: either a physical width-45 member or a width-46 member whose 19-cuts all lost a. This inference uses the actual model census, not zero signature alone.

The synchronized-cell tests of 75f20c625e376ff669b10d0a4f9d6fc94b1d636e now apply as stated to these rows. Each tested four-space contains b and so has size ≤18 in Y. With a full member the local spectra and zero R give 9,15 or 18. At 18 the two-bank bound excludes a second full member and the other three widths are 42. Finally fa7dc7ed4c8094e5c69e912554e4d337afa7b81b excludes all surviving energy lists and the no46 profiles by ordinary inversion of 72 distinct labels. Neither previous computation assumes the origin is absent.

**New list.** For each of the other profiles try all eleven possible images of a. Every mandatory full direction failing the ordinary test must annihilate a and have one of the actual exceptional signatures above. Testing these necessary conditions independently only enlarges the possibilities. In each orbit just six rows with one choice of a each survive; each has exactly five mandatory 15-directions, all five exceptional. new.json records the profile numbers, actual omitted point index and projection, five direction indices, matched signature indices and the four witness lines of each case.

On each witness line take the first two directions p,q. They are mandatory full, both annihilate a and their original hyperplanes have width 46. Choose any full phases i,j. In the **same** affine cell, the two other directions are p+q and p−q up to sign and order, with phases i+j and i−j correspondingly rescaled. One has h=15,ρ=0, the other h=18. Both have counts 24 at every phase. The four Y-widths are therefore 45,45,39,42, summing to 171=117+3·18. The common four-space contains a geometrically since both normals annihilate a at infinity. Restoring a makes this a true 19-cut of X with two width-46 hyperplanes, contradicting pencil balance. This excludes all the new rows.

## Reproduction

Python 3.10+ with assertions. The two tables are rebuilt and byte-compared. Earlier rank and residue enumerations are cited dependencies, not rerun.

    sha256sum -c SHA256SUMS
    python3 -B -S right.py > rr && cmp rr right.log
    python3 -B -S left.py > ll && cmp ll left.log
    sha256sum -c SHA256SUMS
