# Any 118-cap in PG(6,3) has a hyperplane of width at least 49

Author: Zhang, Yongxian.

A cap has no three collinear points. Width means the number of cap points in the stated projective subspace. This is a necessary condition on a possible 118-cap, **not** an exclusion of 118 or a claim that such a cap exists.

## The last pencil when the maximum is at most 48

Suppose all hyperplane widths are at most 48. By §§1–2 of mxym/math 2c2032e86e0c5c80085da3cb15f979b83a2d25a5:

* every solid has width at most eight and every four-space width at most nineteen;
* the maximum hyperplane width is 48, and such a hyperplane contains an actual 19-point four-space section;
* the four hyperplanes on that section have widths **48,43,42,42**.

We do not need the Gram conclusion there. Fix this actual 19-cut. Let e,f represent the first two directions in the transverse quotient, and let V=F₃⁵ be the vector space of the cut. The four banks of actual points off the cut have sizes 29,24,23,23.

By the local Hill containment and flag transfers used in that proof (hill44 at add49445486c2b428dcb3683525174fd72d747e7, and 214d7cec3210e05c0e0932c12b3f656564011760), the 48 is represented in the standard Δ or Γ chart. Its 19-cut is nineteen of the twenty directions K of the parent cut, omitting its first sorted point q; its 29 other points have labels U in the 36-label parent A. The transformation on this hyperplane extends linearly to the ambient vector space. The missing direction q is **not** a twentieth point of the actual cut.

The local 43-section lemma of 214d7ce now applies to the 43: its actual cut is the same punctured K in these coordinates, its solids have width ≤8 and its four-spaces have width ≤19. Thus its 24 labels along a chosen f₀ are a subset of t+εA. Taking f=ε(f₀+t) makes the 24 labels a subset W of A: multiply f₀+t+εa by ε to get f+a. This does not change U or the cut. In particular, W is not freely rotated relative to U. Changing the sign may exchange e+f and e−f in the quotient, but **both** remaining banks have 23 points. Therefore the labels D on e−f must number 23 in the final coordinates. We place no restriction on the other 23-point bank; we will rule out D alone.

## The two chart lists

table.py constructs the 56-point Hill model: first nonzero entry 1, support 123,124,245,345,135,146,156,236,256,346 or full support with an even number of entries equal to 1. For cutting normal 000001 (Δ) or 000111 (Γ) drop its first nonzero coordinate on the cut and after rescaling each other point to normal evaluation 1. Sort the normalized directions and the affine labels in lexicographic order on five trits, most significant trit first. The parent in these coordinates is K×{0} together with A×{1}. The input has one line for K followed on that line by A, then one line for the hit masks, for each chart.

Of its 364 hyperplanes, 56 have width 11 and 308 have width 20. The latter must all lose at least one point in the true 48. Those containing q already do. There are 198 remaining 20-cuts; for each, record the 36-bit mask of its labels in A. A possible seven-deletion set A∖U must meet every such mask. The executable traverses all binom(36,7)=8,347,680 weight-seven masks in each chart. For a positive mask w with low bit r it moves the lowest contiguous block of ones up by adding r, and puts the other ones of this block at the bottom: the next mask is (w+r) OR (((w+r) XOR w) / (4r)). This is the immediate successor of equal weight. There are **12** admissible Δ masks and **none** in Γ. These are the same local rosters used earlier in balance119; no ambient 119-point totals enter this argument.

## A necessary upper bound on the difference bank

Write x for a label of D. Three points u+e, a+f, x+e−f are collinear when u−a=x. Consequently the twelve deletions A∖W must contain the entire set

    M(x) = {a in A : a+x in U}

for every x simultaneously. This excludes x=0 since |U|=29. We never assume that any other twelve-deletion set gives a legal W.

Call the 40 labels ±K old, including **both signs of q**, and every other eligible nonzero label extra. For any two distinct labels x,y of D, x−y cannot be a signed **actual** cut point. Three distinct labels cannot sum to zero. The traversal chooses extras in order of decreasing |M(x)| and then increasing label index. At a prefix of length d it keeps the union of deletion requirements, the later possible extras, and a superset of the possible old labels:

* For each new x, join its required mask and reject a union of size above twelve. Drop later candidates whose individual addition exceeds the budget.
* For later extras and for old labels discard those failing the difference test against x, or making a zero-sum triple with x and a previous extra. No direction ±q is used in this difference test.
* From the surviving old labels count at most one per actual axis, since opposite labels have difference on that axis. Count the two signs of q separately. This is capold.
* If a chosen x is a+b with a,b signed labels on different **actual** axes, a and b are individually impossible by the difference test against x. The remaining two signs −a and −b cannot both occur, because they sum with x to zero. Thus one may deduct one for each such pair of axes, greedily using only disjoint pairs of still-counted actual axes. This gives upper, a valid upper bound η on all old labels compatible with the current prefix.

At a node with d+η≥23 the program reports OPEN and fails, without claiming a completion. Otherwise at least 23−d−η additional extras are necessary: adding extras cannot restore a previously unavailable old point or invalidate a conflict between two surviving old points. This lower bound applies at the current node even if a later greedy matching is weaker. Try each next extra in order provided there are enough later candidates, checking that at least the needed number minus one survive after the insertion. This exhausts all potentially relevant subsets, including ones with no old points. No frequency heuristic or pre-imposed minimum number of extras is used.

The actual run traversed 2,092,477 nodes in the twelve Δ inputs. No OPEN occurred, so no difference bank of size 23 exists. The twelve admissible inputs are exhausted, and the empty Γ list completes the contradiction. Thus the maximum width is at least 49.

## Controls and verification

The weaker single-axis bound without the two-axis deductions can be inconclusive. On the first Δ mask 310380866 the extras 108 and 33 force exactly twelve deletions, and both signs of q and at least one sign of every actual axis remain individually possible. The weak count is 2+21=23. By literal seven-coordinate line incidence, seven.py verifies all signs, all twelve required deletions, and the four conflicts between surviving different actual axes, including three disjoint conflicts. It also exhibits a genuine 92-point partial cap with these two extras, eighteen old labels, and the 19,29,24 prescribed points. A shear and both signs of f are checked on that positive control. This is not an example of size 118. Both the weak bound and the tightened test are evaluated in the production traversal, with only the latter used for the contradiction.

Use CPython 3.10+ with assertions, Linux x86-64 with POPCNT, and GNU C++17. In the extracted directory:

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py

This regenerates cuts.in, checks the physical controls, recompiles search.cpp and requires byte-identical native stdout. Executable hashes may vary with compiler versions. The original native.log contains source, input and executable digests, argv, stdout and the actual process exit. ATLAS lists chart, masks tested, masks retained. DONE lists chart, seven-deletion mask, initial extra count, DFS nodes, visits where the weak count already reaches 23, and the number of later-candidate inspections. No upstream classification archive is rerun here.

## Archived verifier

```
printf '%s  %s\n' 93e01036e0fb92259135dbcef9d6aacdf665abca94ab0088be63960a72e8fbdf U48final.tar.gz | sha256sum -c
mkdir width49-replay
tar -xzf U48final.tar.gz -C width49-replay
cd width49-replay
sha256sum -c SHA256SUMS
python3 -B -S verify.py
```
