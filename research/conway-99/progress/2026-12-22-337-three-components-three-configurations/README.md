# Three surviving negative-shore configurations in the three-component girth-six case

Zhang, Yongxian.

Let b be a genuine 337 in an SRG(99,14,1,2) with no genuine unit026, and suppose its negative shore has three components and girth at least six. The entire 35-site negative shore with the two positive-root labels must be one of the three explicit templates regenerated here. They all have component orders 11,12,12 with respective excesses 3,3,4. **This is a necessary classification, not a construction:** the three templates pass only the published necessary tests and need not extend to a Conway graph. No rank or no-unit121 assumption is used.

## Complete physical coverage

Use the [three-component size/excess proof](../2026-12-22-337-three-components-seventeen-hexagons/README.md), the [weighted-core enumeration](../2026-12-22-337-three-component-25-hexagons/README.md), and the [12-site balance proof](../2026-12-22-337-exclude-11-12-12-excess-2-4-4/README.md). The two hats are the two common negative neighbors of the positive roots. The 12-site excess-four and 11-site excess-three cores have no hats; the 10-site excess-two core has either none or both, not one. This yields exactly the following five ordered profile lists before enumerating colors. Superscripts count hats.

| Order / excess / hats per component | Necessary colored templates | Remaining after exact near-root tests |
|---|---:|---:|
| (10,2,0) + (12,4,0) + (13,4,2) | 0 | 0 |
| (10,2,2) + (12,4,0) + (13,4,0) | 27 | 0 |
| (11,3,0) + (11,3,0) + (13,4,2) | 4 | 0 |
| (11,3,0) + (12,3,2) + (12,4,0) | 7 | 3 |
| (11,2,2) + (12,4,0) + (12,4,0) | 2 | 0 |

For the generation, suppress degree-two paths and enumerate each connected weighted core with the same loop, multiplicity, girth, and hat tests as in the previous proof. The two-hat excess-two cores are represented directly by their four paths of weights 3,3,3,3 or 3,3,3,4. For each core enumerate the two-root labels, up to permutation of equal-weight, equal-degree core positions. Degree-three sites have one label, the two hats both labels, and degree-two sites none. Keep all labels consistent with the common-neighbor budget for any two sites in the physical negative core or for one such site and a root. Impose ten contacts and three negative-neighbor edges per root across the components. Where applicable, use the balanced 4:4 labels already proved for the 12-site antipodal core and hence also the hat-free 13-site companion to the two-hat 10-site core. No necessary template is discarded by these label identifications: each uses a relabeling, not a presumed graph automorphism.

## Exact certificates on the whole 35-site shore

For each ruled-out labeled template, choose one positive root. Its four near-root zero sites must each select a seven-set of physical negative neighbors, with one near-root contact and at most two contacts to the other root's negative neighborhood. For each negative site x, its prescribed multiplicity among those four seven-sets is the common-neighbor budget for x and the root after the known negative witnesses are removed. Candidate seven-sets also obey all local pair tests from the [earlier two-template obstruction](../2026-12-22-337-exclude-11-12-12-excess-2-4-4/README.md).

A test can be replayed by splitting a candidate seven-set among its three components, tracking its cardinality and its two root contact counts. No cross-component pair gets exhausted by a known negative witness or edge; the only possible cross-component known witness is one positive root, because the two hats are in the same component. Thus computing the minimum certificate weight for each local triple of counts and combining compatible triples reproduces all the candidate weights relevant to the minimum. For each of the 37 rejected templates, an integer weighted sum on the 35 sites is nonnegative on every candidate seven-set but negative on the exact prescribed total over the four actual sites. No optimizer is used in verification.

## Remaining cycle inventory

The three uncancelled templates are indices (1,1,4), (3,1,1), (3,1,2) in the fourth profile. Each has **exactly 28** induced negative hexagons. The numbers meeting both roots are 26, 28, and 28. Thus the [existing injection to directed raw040](../2026-12-21-337-negative-hexagon-exits.md#a-unique-positive-hexagon-on-every-neutral-norm-40-field) makes the conditional lower stocks 28 B₃ in total and 26 B₃ without a positive double, improving 25 and 23. Here B₃ counts the actual 337s in this subcase; nothing here forces B₃>0.

Run `python3 verify.py` with the standard library. An independent replay checked every one of the 37 integer contradictions and the exact cycle counts of the three remaining graphs.
