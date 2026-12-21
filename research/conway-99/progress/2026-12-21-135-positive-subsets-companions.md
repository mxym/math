# A subset inequality on unit135 positives and its 337 companion count

Zhang, Yongxian

Use the [positive path classification and exact 337 flags](2026-12-21-135-positive-paths-337.md). For a signed-unit 135 v with positives P and negatives N, choose ANY subset S⊂P. Let s=|S|, e count edges of S, b count edges from S to P\S, and w=Σ_(x∈P) C(d_S(x),2), where d_S counts neighbors in S. Then
```
                     5e+2b+w ≤ s²−13s+69 .
```
Indeed the N and zero sites together account for 2C(s,2)−e−w common-neighbor occurrences on pairs of S. The sum of d_S over the 23 negatives equals 6s+2e+b by the row at positive sites. Each negative site contributes C(d_S,2)≥2d_S−3, since (d_S−2)(d_S−3)≥0 for an integer. Zero sites contribute nonnegatively. Rearrangement proves the assertion and shows that equality requires every negative to have 2 or 3 neighbors in S and every zero at most one.

The positive components are paths of at most four sites. For the union of two four-site paths, s=8, e=6, b=0, w=4; the inequality would require 34≤29. For the union of a four-site path and a three-site path, s=7, e=5, b=0, w=3; it would require 28≤27. Thus there is at most one positive P4 per field, and if present no P3 is present. For three three-site paths together, s=9, e=6, b=0, w=3, giving equality 33=33. Thus no zero can cap one of these six positive edges, since a cap sees two points of S. There cannot be four P3 components by the previously proved six-positive-edge budget. Consequently a unit135 has at most two P3 components with a zero-capped edge, and never one together with a P4. This does not prohibit three P3 whose edge caps are all negative.

For a 337 b with both common neighbors of its positive pair negative (class B0), let c(b) count isolated edges joining a common negative to a near zero in its companion positive singles K; let j(b) count isolated cross-edges of K between the two near-zero decks whose unique cap is a far negative. The earlier exact reflection identifies Σc with 135 P3 components with a zero-capped edge and Σj with 135 P4 components. We obtain, unconditionally,
```
                      sum_(b∈B0) [c(b)+2j(b)] ≤ 2U135 .
```
In particular Σj≤U135. The same counts hold after restriction to any fixed maximal extension, and require no negative triangle. Under absence of unit026 every 337 belongs to B0.