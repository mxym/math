# A cap in PG(6,3) has at most 119 points

Author: Zhang, Yongxian.

A cap is a set of projective points with no three collinear. We exclude a cap of **120** points by a finite computation and a case argument. This suffices for the asserted upper bound, since every subset of a cap is a cap. It does not settle the exact maximum. No claimed implication about caps of size 119 is needed or implied.

The proofs, programs and terminal records for the steps below are in 18 byte-pinned archives. This document specifies the order in which the conditional statements apply. It supersedes the provisional cross-references in individual historical components. In particular, the intact-Delta argument for width 56 below **allows** a width-43 companion. The imported local classification computations are specified separately in §2; these are not recomputed by the assembled checker. See AUDIT.md for the precise independent review and replay scope.

## Reproduction

Use assertion-enabled CPython 3.10+ on x86-64 Linux with g++, GNU ld and executable memfd support. From the directory containing this file:

```sh
sha256sum -c SHA256SUMS
python3 -B -S -u verify.py
```

The second command checks 18 archives and all 499 enclosed files including their manifests. It checks the numeric interfaces, runs each package's ordinary entry point, reconstructs the actions needed at width 48, and repeats the intrinsic Gamma union for width 56. It is not a full second enumeration of the long searches. To add the width-48 and width-54 geometry reruns, use `python3 -B -S -u verify.py --geometry`. To inspect the original components or run individual long jobs, use `python3 -B -S -u verify.py --unpack parts` with a **new** destination. Names below denote the resulting subdirectories; `components.json` specifies each archive and its entry argv after `python3 -B -S -u`. Historic suffixes on fixed filenames are retained for byte identity.

## 1. Solids and pencils

Suppose C has size 120. Write J, K, H for projective subspaces of dimensions 3, 4, 5 respectively, and also write J8, K19, H48 etc. for their **actual** occupancies. Let h be the greatest H occupancy. Over each K there are four H, partitioning the points off K. Consequently their widths sum to

    120 + 3k,  where k = |C ∩ K|.

A shore means the part of one member outside K, of size its width minus k. In vector coordinates fixing K, the four transverse directions are the four projective points of a two-dimensional quotient over F3.

First use `pg63-120-no-nine-solid`, specifically its README and TOTAL-INDEX in the indicated order. Sections 01 and 02 rule out J10 or larger and rule out a K of size at least 20 through a nine-point solid. Section 03 restricts the possible 19-point sections through a nine-solid to eight types and bounds the widths **through that mark** by 47; this is not an ambient bound. Section 04 eliminates seven types. Section 05 uses `close.py`, not its inner checker alone, to eliminate type 19 by all nine width groups, including the full right domain of the last 45/44 group. A change of flag preserves the entire H up to isomorphism, not necessarily the original mark. The largest width there is taken across all admissible flags before that change.

Section 06 proves the missing implication: if some J has at least nine points, **some** K with at least 19 contains **some** J′ with at least nine. J′ need not be the initial J. A 44-point set obtained by deletion in this step is a subset in H inheriting the forbidden larger marks, not a new ambient section of width exactly 44. Thus every J has at most eight. Nothing in this deduction assumes the width exclusions below.

## 2. Shared local inputs

Use `commoncut`. The seven K18 frames and all 14 transfers give k≤20, an explicit Delta (D) or Gamma (G) model for K20, and for K19 one of those models punctured at a specified point. A missing point is only a coordinate reference. For the fixed model, a sufficiently large H through K has its shore inside a signed translate of a fixed 36-point bank A in F3^5:

| cut | width threshold | other condition in addition to J≤8 |
|---|---:|---|
| D20 | 43 | none |
| G20 | 44 | none |
| D19 or G19 | 44 | no 20-point 4-space in that H |

The imported input is the **single-bank classification**, not any prior ambient upper bound. The six source/receipt files are fixed by Git blob and SHA-256 in `commoncut/SOURCES.txt`, at mxym/math commit `07dc074b789d13097bab0d65018b26384de89f11`. Under `research/theory-2026-12-11/`, N124 names are in `pg63-cap-upper-123/` and N125 names in `pg63-cap-upper-124/`. Use D20/H43 on inclusive ranges 1–4000, 4001–8000 and 8001–11165; G20/H44 **--memfd 1 16570**, not its shorter default; and the punctured K19/H44 runs **--memfd D** and **--memfd G** ending at 17887 and 49747. The exact commands, thresholds, terminal records and interpretation of older introductory strings are in `commoncut/README.md`.

The bounds in the classifiers are hereditary on threshold subsets retaining the chosen K. By changing one off-cut point at a time between such subsets, the bank is unchanged: the common affine set has at least 22 points whereas distinct signed translates overlap in at most 20 in D and 10 in G. Hence the same bank works for the full H. In particular the G20 result also works at width 45 and above, without excluding any other K20. This supplies the Gamma chart whenever the high-width notes cite an earlier width-45 classifier.

With these hypotheses `cross120` shows that **at most two** of the four H reach the indicated threshold. This includes the three- and four-bank alternatives with genuine signs; there is no freedom to exchange signs independently of ordered quotas. Do not use the punctured assertion before its extra condition holds. When two leading shores are fixed, choose their independent transverse basis vectors to absorb their own signs and shifts. The other rays then give the physical sum and difference tests. No coordinate change of the two remaining shores independent of this choice is assumed.

### 2a. For h≤48 only

A K20 would have pencil total 180. At least two members are large, since 48+3·43<180. In D the only pattern is (48,48,42,42); the leading banks omit 16 positions altogether and the difference shore must have 22 points, against the bound 21 in `delta22`. In G put b=112 minus the sum of the two largest widths. Then b is 16,17 or 18. The lower two shores total 28+b with each at most 23, so either requires at least b+5. The bound for the difference shore in `gamma22` is b+4. Thus there is no K20. **Now** the punctured row and signed test apply to every K19. Its pencil total is 177. If h≤45 even a K19 is impossible, since 2·45+2·43<177.

### 2b. At all widths

Any H with at least 46 points has some K with at least 19. Indeed, if all were smaller, keep any 45 points. The single-bank census in `maximum45` and the saturation check in `cover45` show that each of the other 319 points of that PG(5,3) belongs to a saturated 18-section (in fact to at least eight). Adding even one more point contradicts the assumption. The 45-point census requires J≤8 and K≤18 **only in the 45-point set**; it does not use the later ambient maximum-45 exclusion.

Take a most occupied K in that H. It has size 20 or 19 and in the latter case that H itself has no K20. Apply §2, then absorb the signed translation into the transverse coordinate. The H is contained in the displayed Hill 56-cap, so h≤56. As shown in `hillcuts`, at most seven deletions leave at least four genuine D20 sections, covering every H of width at least 49. The explicit secant histograms distinguish the two already-classified section types. This route needs no external ambient spectrum theorem.

## 3. The low and middle maxima

* **h≤44.** By `low17`, either h≥45 or h=44 with a K18. In the latter case §2a and `h44work` exclude all seven frames on the three ordered residual quotas (24,26), (25,25), (26,24).
* **h=45.** Section 2a gives K≤18. Use `maximum45`: all seven local frames enter the quadratic argument, which forces **some** useful K18 with a companion of width at least 44, not a companion through an arbitrary marked cut. The four resulting joint tests are empty.
* **h=46.** By §§2a–b a largest H contains a genuine K19. Total 177 and at most two widths ≥44 leave precisely (46,46,43,42) and (46,45,43,43). These are the boundary hypotheses of `max46`. It does not exclude an H46 in a cap with h>46.
* **h=47 or 48, first the H48 precursor.** Under h≤48, consider **any** H48 and **every** K19 in it. A companion of width 44–48 would have 55−s points with s=7,…,11. With first deletion count r=7 the lower two shores total 36+s and have at most 24 each. The twelve literal left masks against these five right widths are excluded by `pencil48`, without changing the flag. Hence the pencil is (48,43,43,43). The 48 K19 normals in each left model have linear rank 6 and quadratic rank 21; the section moment has rank 4, with the indicated common radical solid. This is a local property of any H48, **not** its nonexistence.
* **Next any H47 when h≤48.** There is a genuine K19 by §§2a–b. Since 47+3·43<177, it has a companion ≥44, and at most one. A companion of width 48 is impossible by the preceding pencil property. Therefore `h47cap` covers the possibilities: D and G at r=8, s=8,…,11 with true residual target 37+s. This excludes H47 without assuming h≠48.
* **Finally h=48.** The hypotheses of `integrated48` now hold. Its H48/H46 crossing uses local information on H46, not the maximum-46 conclusion. Both H48/H45 streams and the other geometric tests force uniform eight. Its phase check credits the low supports and discharges the high supports separately, not by counting budget overruns as zero. The supplemental checker `H48-actions.py` proves the legitimacy of the residual support transfers; see AUDIT.md.

## 4. The high maxima

* **49≤h≤53.** Section 2b gives a genuine D20 in a largest H. At most two widths are ≥43, and at least two because 53+3·42<180. Write them 56−r,56−s, with 3≤r≤7 and s≥r. The remaining two shores total 28+r+s and have size ≤22 each, hence s≤16−r. These are precisely the 35 cells of `grid35`.
* **h=54.** Use `integrated54`. At each intact D20 there may be just one width ≥43, in which case all outside fibers are 22. Otherwise r=2, 2≤s≤13, and the target is 30+s. The joint tests exclude the latter case. The Gamma step uses the physical chart from §2 and **no individual small-shore bound**. The 126 intact cuts are thus balanced. The modulo-nine lift, two mixed sectors and centered polynomial certificate finish this case. There is no requirement of a prior common K18 exclusion.
* **h=55.** Use `upper55`, with the Hill containment and intact D20 supplied by §2b. The included direct matching argument checks all 36·243·4 sign/translation choices and replaces any sorted loss reference. For a second D width ≥43 the target is 29+s for s=1,…,13. Otherwise the Gamma forcing argument at exterior mass 65 applies, using §2 at width ≥45. The two unresolved Gamma shores are not individually capped at 22.

### Width 56: precise replacement of the threshold passage in max56

Use `max56` with an entire Hill cap at infinity by §2b. Let X be the 64 exterior affine points. For any intact D20 the at-most-two statement of §2 applies at width **43**. If another width is ≥44, write it as 56−s. Each remaining shore has size ≤22 and their sum is 28+s. The direct s=0,1 bounds and the fixed score-8 scopes s=2,…,12 (including the 16 and 440 joint masks) exclude just this alternative. We do **not** rule out s=13: **one** width-43 companion is allowed, but there cannot be two by §2. No older signed loss bound is invoked.

Sort the three exterior counts as a≤b≤c. Thus c≤23 and b≤22. At sum 64 the squared Fourier modulus
`a²+b²+c²−ab−bc−ca` is at most 13, attained by (19,22,23). Over 252 Delta normals, each with two nonzero scalar multiples, this gives at most 6552. If all Gamma exterior counts were ≤24, the corresponding bound per frequency would be 64 at (16,24,24), hence at most 7168 over the 56 Gamma normals. But the signed Hill Cayley graph forbids all X differences. Using the eigenvalues 112 at zero and 4,−23 on the 20- and 11-cuts respectively, incidence and Parseval give
`27 E20 = 23(729·64−64²)−112·64²`, i.e. E20=19264>6552+7168. Some G20 therefore has a real companion of width ≥45.

Use §2 and the single-exchange argument to chart it with the full bank and s≤11 deletions on the other. The baseline negative capacity is 21, the diagonal positive capacity at most s. The **intrinsic** Gamma union calculation in `max56` gives at most six additional positions combined, from 998643 genuine unions. Its source and original receipt have SHA-256 `05975c7c261c69ab7655c0d8e8d42caabcb3708ff60a5d1a507c2b0d0f47d56b` and `a71e7e56958b13ef2d753c36166fb9c7bc2f49078893e2f0a925252479fe2be2`. Only this last union lemma is used, not the inherited mass-65 preliminary calculation. The two unknown shores then have at most 27+s against the required 28+s, a contradiction.

These cases exhaust every possible h and prove the asserted upper bound with the specified finite computations.
