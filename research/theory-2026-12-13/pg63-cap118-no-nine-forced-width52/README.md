# Size 118: no nine-solid and a section of at least 52 points

Author: Zhang, Yongxian.

In PG(6,3), if there is a cap of size 118, **each solid contains at most eight of its points, and some hyperplane contains at least 52**. These are necessary conditions, not a decrease of the upper bound to 117.

## 1. Remaining marked pencil

Use d66c86e01e9e29effb31970f1bc8c34cc4fda259 of mxym/math, including its local applications of 9db0c218cf36f13c9ee1bacc22223b21c294e6ff and 3022a8da1f42c9c6a187b08d00fca563e7301a63. The solid bound is nine; if a solid with nine points exists, there is a marked hyperplane of width 44 containing a true 19-point four-space K. On K exactly one other member has width at least 44. This is an unmarked hyperplane of width w=49,…,55, and the two remaining members have width at most 43. In particular no global no-twenty assumption is made here.

Use the same marked physical census and full-parent change of coordinates as in d66c86e0. The marked member itself contains no 20-cut, while the larger member enters via its Hill parent and the unique completion in the common four-space, even when it contains 20-cuts elsewhere. Our input marked-input.txt, SHA-256 9ba0088a51a492f15496cfd3206f2ed484d3453b86fc8b2b331280149938beb2, is the 12,993-row representative table of 7b6a8df6c001b8de3d6b42b1a6af27b45c382a6d. See 82d1201c486d95b6236bc93b62f2fc474d8be54f for its owner maps and 5066cf2628e2afea27e4f4df004278ee8605b3c6 for the 69,982 marked incidences. The census includes *every* actual 19-cut in the retained marked members. These tables and identifications are independent of the current values of w, not a replay of earlier smaller width budgets.

Write V=F₃⁵ and take homogeneous coordinates (v,s,t). Use e=(1,0) and f=(0,1) for the two transverse coordinates. The reference complete set of twenty directions contains K and one auxiliary point q. Number its projective directions starting at q with index zero. Write Ω for their forty signed labels, and A for the common 36-element affine Hill parent. Use shifts and signs on the two rays independently to put the high member on e with bank A minus R and the marked member on f with bank B of 25 true labels maximizing p=|A∩B| among all signed translates of B. The first maximizing choice suffices. The checked coordinate changes taking a full row to a representative preserve the actual nineteen directions and the parent A up to allowable shifts and signs. They can exchange the remaining two rays. This is immaterial since we leave their sizes unordered.
```
 r=|R|=55−w is 0,…,6,    k=14+r.
 C on e+f,   D on e−f,   |C|+|D|=118−19−(36−r)−25=k+24.
 k≤|C|,|D|≤24.
```
The Δ rows 1–16 have p=23, the Δ rows 17–10799 and Γ rows 10800–12993 have p=24. No point of B is dropped. In particular q is never treated as a real forbidden difference.

## 2. A projection loss stronger than counting one bank at a time

The point with label zero on e−f is external: otherwise each of the p shared labels would require deleting its e-point, yet p>r. Project from this point by (v,s,t)↦(v,s+t). Images of the two leading banks are on the usual affine chart, images of C have affine labels −y, and images of D are projective directions [x]. Every image fiber holds at most two points, since its preimage is a line on the center. Count fibers over the 56 reference directions (the twenty points at infinity, including the auxiliary one, and A); this is simply the full Hill configuration in the projected six-space. Let L be the sum of the deficits from two in these 56 fibers. Write
```
 d_all = |D outside Ω|,      b = |C outside −A|.
```
Counting the projected points **with multiplicity**, the total outside these fibers satisfies
```
 d_all + b + (25−p) = 118−(112−L) = 6+L.
```
Take any of the 25−p≥1 true B labels outside A. Its image lies on ten secants of the reference Hill set, with disjoint pairs of endpoints. The exact statement for each of the 308 external points in each chart is checked directly by literalhi.py. For each secant the preimage of its line is a projective plane. That plane has at most four points of the cap: a hypothetical five-arc in a plane of order three has no tangents as each of the four lines at a chosen point is already a secant, yet the lines through an external point would have to partition five into pairs. The B point uses at least one of the four positions, so the two endpoint fibers together contain at most three. Each disjoint pair costs at least one, giving L≥10. This uses real occupied fibers, not an assumed lift of q.

Consequently **d_all+b≥p−9**, i.e. 14 or 15. Also a diagonal C label −A_i with A_i in B needs i in R. At most 36−p+r diagonal labels can occur, so b≥k−(36−p+r)=p−22 independently.

Choose k labels from D giving priority to extras outside Ω, and let d be their extra count. In a traversal of exactly those d extras, we require
```
 t = k−d old labels from Ω;
 b ≥ max(p−22,p−9−d) if d<k,   b ≥ p−22 if d=k.
```
In the first case d=d_all. In the second we do **not** infer any upper bound on d_all; the projection bound is not substituted at the truncated count.

## 3. The finite test

All row sets below refer to the same r deletions on the e-ray. For x in D and y in C require respectively
```
 M(x)={i:A_i−x∈B} ⊆ R,       N(y)={i:y−A_i∈B} ⊆ R.
```
The two other points on the line between the lifts of x,y yield x−y outside B and the extra forced row A_i=−x−y whenever it exists. On either ray differences in the nineteen true directions and zero-sum triples are forbidden.

The native search lists selectable D extras in decreasing mandatory count, breaking ties by the numeric label. It forms increasing subsets under the above same-ray tests and retains the union U of their mandatory rows. Discard on more than six rows. Maintain the possible old signs after forbidding true directions against selected extras and negative sums of two extras. If six rows are already fixed, also require M(o)⊆U for an old sign o. The basic old capacity, capold, counts one slot for each nonempty pair of signs of an actual direction, and **one for each available sign** of q. No two signs on a true direction are possible.

The optional upper improvement uses an extra x=a+b on distinct true signed axes: a and b are forbidden by differences from x, and −a and −b cannot both occur by the zero triple with x. Discount one slot per greedily selected disjoint pair of such still-available axes. With η this upper bound, after j extras at least 14+|U|−η−j further extras are necessary, since k=14+r and r≥|U|. A previous deficit minus one remains valid on extensions. With nonpositive deficit try all feasible k, **including the empty prefix**, and still search all strict extensions requiring at least one further label, up to j=20. If h=6−|U| is 1,2,3, masks of the remaining selectable extras after removal of U are subsets of a single set of h new rows. At most binom(h,i) distinct i-masks can fit. Summing the largest such multiplicities at each size, including every empty mask, gives a safe upper bound for the remaining number. Both optional improvements can be disabled.

For each tested k require d≤k, |U|≤r and capold≥t. For every y outside −A combine U with N(y) and all its extra-pair requirements. Reject incompatible y or overflow. For each available old o do the analogous test jointly for y and o, including M(o) and any extra row from −o−y, obtaining a sign mask and necessary row set for each surviving sign. If the resulting slot capacity is below t, discard y. If it equals t **every slot must be used**, so take the union of the following forced sets: for each true axis, the intersection of the requirements of the surviving signs; for the auxiliary axis, the requirements of each surviving sign separately. Discard on overflow. This can only strengthen a necessary row mask for the fixed y.

Finally choose the required number of extra y's in increasing order, testing true same-ray differences and zero triples. Unions of their forced rows must fit r, and the **intersection** of all surviving sign masks must have capacity at least t because the actual old D labels must work for all y at once. No claim of sufficiency is needed. Passing the test is OPEN, an immediate nonzero exit, as is a node-limit stop.

## 4. Coverage and scope

All intervals are inclusive; the recorded process ran them consecutively as one command with a single terminal success.

| Rows | Chart / p | Prefix nodes | Prefixes due to test | Feasible k probes | Rejected |
|:--|:--|--:|--:|--:|--:|
| 1–16 | Δ / 23 | 23,307 | 5,162 | 15,716 | 15,716 |
| 17–10,799 | Δ / 24 | 12,386,548 | 2,756,085 | 8,369,683 | 8,369,683 |
| 10,800–12,993 | Γ / 24 | 4,055,718 | 574,974 | 1,820,588 | 1,820,588 |
| Total | | 16,465,573 | 3,336,221 | 10,205,987 | 10,205,987 |

None of the probes surviving the prefix bounds had d=k. The implementation separately handles this case nevertheless. In cover.log a FRAME row gives row, chart, p, original zero-based incidence id, initial extras count, then prefix nodes, prefixes due, probes, probes with d=k, rejections, children before frequency filtering, children rejected there, and OPEN count. The time.log per-row CPU microseconds are informational only.

Thus there is no marked pencil in the range forced by §1. This proves the solid bound eight. By 9d52cf96b0ffd23ead98e8dbeb891bc990d3ff0e at least one hyperplane has width ≥49. A hyperplane of width 49, 50 or 51 would force actual marked 43-companions on its intact Delta cuts by c94f2d71dd0e4b50194f9213b4312c035bc2cb29; the solid bound eight now excludes all of those widths. The latter argument uses **only Delta**, not Gamma. Hill containment bounds the maximum by 56. The remaining maximum widths 52 to 56 are not resolved here.

## Replay

Linux x86-64 with GNU C++17, POPCNT and Python 3.10+ with assertions enabled:
```
sha256sum -c SHA256SUMS
python3 -B -S verify.py
python3 -B -S verify.py --sample
python3 -B -S verify.py --full
```

The basic check audits source, table, exit, all row identities and totals. The independent literalhi.py constructs both charts and their secant counts. At the empty-extra prefix it separately builds the seven-coordinate line restrictions for rows 1,17,10800 with k=18,18,19, respectively. Direct comparison with details.log checks the candidate sum labels, every row mask and every sign bit. It enumerates the allowed extra sum subsets in reverse order, keeping all common old-sign capacity requirements. It gets 73,88,128 individually allowed labels, but at most 8,7,7 simultaneously, respectively, against the required 14,15,15. In each case it also constructs and verifies a real 95-point partial cap with k old labels on D and only one extra label on C. These are weaker controls, not 118-point examples. Sample mode compiles the source, regenerates these details and checks the same three frames with and without both accelerations. Full mode also compares the entire native stdout byte for byte. The checks use the published input table, not a rerun of the older marked census.

## Archived verifier

```
cat no9high.tar.gz.part00 no9high.tar.gz.part01 no9high.tar.gz.part02 > no9high.tar.gz
printf '%s  %s\n' 63f9e58b0b39702078893cff33e879c6ec27e8b64d67641cedc19f0610b7257e no9high.tar.gz | sha256sum -c
mkdir width52-replay
tar -xzf no9high.tar.gz -C width52-replay
cd width52-replay
sha256sum -c SHA256SUMS
python3 -B -S verify.py --full
```
