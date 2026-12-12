# The maximum size of a cap in PG(6,3) is between 112 and 118

Author: Zhang, Yongxian.

A **cap** is a set of projective points with no three collinear. We show that no 119-point cap occurs in ternary projective six-space. This is an upper-bound improvement, **not** a determination of the exact maximum.

## Upper bound

Suppose C is a cap of size 119. For a projective solid (a 3-space) J write s(J)=|C∩J|. There are two cases.

* **Some s(J)≥9.** Use `pg63-n119-no-nine`. It first excludes s(J)≥10 and excludes a 4-space of size at least twenty containing a nine-solid. Through possibly a *different* nine-solid it forces a 4-space of size nineteen. Eight unmarked models cover these sections. Seven fail directly or imply one of the failed types. In the eighth, every hyperplane through such a section must have exactly 44 points: first maximize width over all sections of that type, allowing a change of flag and accounting for every new second width. The final four widths 44 are impossible by the three-collinear-rays argument in the quotient projective plane.
* **All s(J)≤8.** Use `pg63-n119-requires-nine`, the exact earlier packet from mxym/math commit `add49445486c2b428dcb3683525174fd72d747e7`. Under precisely this hypothesis the local Hill and common-cut classifications apply. The cases of maximum hyperplane size 49–56, 47–48, 46, 45, and at most 44 are all excluded there. The local 20-cut, 19-cut and 18-cut steps have different hypotheses, used in the order specified in that packet. No property proved only in the preceding marked case is needed here.

The alternatives exhaust the possibilities. In both packets a pencil through a 4-space containing k cap points has width sum **119+3k**, since those k points and no others are counted four times. In particular, the complementary case is not taken from an exclusion at size 120. A larger cap would have a 119-point subset that was also a cap, proving the upper bound.

## Explicit known lower example

In the affine chart with last homogeneous coordinate 1, take all x∈F₃⁶ with support in

    123 124 245 345 135 146 156 236 256 346

and also every x with full support and an even number of entries equal to 1. There are 10·8+32=112 such points. These are the two signed lifts of each direction of the standard Hill 56-cap. In affine ternary coordinates, the only other affine point on the line through distinct x,y is −x−y. The outer verifier checks its absence for all 6,216 pairs. The example is included to make the lower endpoint reproducible, not as a new construction.

## Audit instructions

Use Linux x86-64 with POPCNT, GNU C++17 and ld, executable memfd support and CPython 3.10+ with assertions enabled. No network is needed for these commands.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

The second command checks the construction, validates the two pinned packets, and runs the two ordinary case audits in separate fresh directories, comparing both outputs with their archived verification logs. This includes actual computations as well as checks of the sources, hashes, targets, coverage and exit records from longer computations. It does **not** freshly run every native search. In particular the complementary case documents six earlier local classifier files by source hashes in commoncut/SOURCES.txt, with replay instructions in commoncut/README.md.

For a quick inventory only, add `--inventory`. To inspect both proofs and keep all 28 constituent packets unpacked, use `python3 -B -S -u verify.py --unpack review` with a new directory. Both of these choices perform membership and interface checks, not the two case audits. For extended audits, enter the respective case directory under review and run `python3 -B -S -u verify.py --geometry` on the marked side or `python3 -B -S -u verify.py --full-new` on the complementary side. Instructions for complete regeneration of individual searches are in the retained components under parts/.

## What is archived and what is regenerated

The two case archives are byte-preserved. Each includes a components.json listing the hashes of its own component archives and manifests. After the outer `--unpack review`, the following names are relative to the corresponding parts/ directory. Use a **fresh copy** for a new run; account for logs printed by the process driver, such as the final actual process exit, separately from stdout of a solver. A zero line in a receipt is not a certificate of enumeration completeness on its own. The proofs specify the geometries searched, the actual orientations and extreme choices, and when an equivalent row may replace another.

On the side with a marked solid:

* **ten119** and **k19width** build their finite spaces and banks in memory. The former's check20.py and check10.py perform the two new joins; the latter's geometry.py produces local marked types, widths and matrices, without the ambient 119 pencil step. The short width check directly verifies the actual transformations, not merely matching spectra.
* **big119** uses bank119.py to build the complete generated/ directory from the marked twenty-cuts. Only the three small files used by the independent color checks are embedded. Regenerate before the `--data` check or a full join. In particular, one-bank generation and the join on the two unknown directions are distinct computations.
* **force119** includes the original local catalogue and witnesses in legacy/. Under the contrary assumption that there is no marked K of size at least nineteen, a width 45 through a J9 can first be reduced to a 44-point **subset** in that hyperplane. The earlier deletion argument needs only heredity. Run `verify.py --bridge` here to regenerate the minimum-flag lists in minimal/ and the reoriented lists in bridge/ in a temporary working directory. The second hyperplane in the bridge test starts from the **whole** 118,436-row catalogue. Use `--full` for the two new joins as well. The 120-point double-join arithmetic printed by the old packet is not a premise.
* **seven119** uses banks19.py for widths 45–47 on the seven non-Class19 types and catalog.py for width 44 on **all eight**. Each reconstructs generated/ from the explicit marks. The short check uses recorded masks and coverage; `--data` binds the regenerated masks and right ranges. The original relative working-directory name in the **crux119** record is `../marked119`; the only datum read there is generated/raw-19-44.bin. Passing `../seven119` after regeneration supplies exactly the same file, with SHA-256 `62075cccefdf38736e27ce78d731f8be824f9679ab0e73bcb6ce15f2d1cdab9e`.
* **high119** reconstructs its own banks directly. Its `--geometry` run checks every rejected row and every six-dimensional transfer for the widths 44–47. The retained right-bank encoding at 44 has SHA-256 `4525530c29df315beb0ed2c86af1ff462d3b567b9679cacd4404c54e89c307f5`; the marked-case `--geometry` checks the conversion from the preceding raw file. The width-43 group instead streams all first stripes of sizes eight, nine and ten with no right-bank deletion. Use the component's `--extra` to repeat that group; the other nine groups have separate monitor commands. The common local source still contains earlier diagnostic strings, but the actual size-119 logs enumerate the 34 profiles at sum 176, including 24+25 and 25+24 after leading widths 45 and 44.
* **crux119** checks the last-layer signs and translations directly in Python after the C++ filters. That last check covers all 2,910 surviving second-stripe choices, not an independent second implementation of the earlier filters. It is included in the full three-ray replay of the marked-case `--geometry`.

On the side with every solid of size at most eight, follow the standalone proof and its components.json in dependency order. The `--full-new` mode adds the longer new computations it lists; it does not recreate the earlier classifications in commoncut. In particular the fixed local input paths in commoncut refer to an earlier repository commit, not to locally generated 119-point data. The archived maximum-47/48 computation uses the 119-specific width sums under its stated solid hypothesis only. These data are independent of the marked-side banks.
