# Fixed domain and search logic for marked 44 on K19

Use the marked local-incidence classification from mxym/math 5066cf2628e2afea27e4f4df004278ee8605b3c6. Its frames.txt (hash checked by models.py) covers **all** true 19-cut incidences in each retained marked 44 under the stated reduction, not only an arbitrary 19-cut. The normalized missing direction is the first entry q of the corresponding chart's sorted K, and is never an actual point. The other nineteen directions are actual.

A 45- or 46-point companion internally free of nine-solids is a subset of a signed affine parent A in these **same** coordinates by the punctured classifier of commoncut at add49445486c2b428dcb3683525174fd72d747e7, using no twenty-cut. For a larger member take 25 actual affine labels at a time. One-exchange neighbors have 24 in common, whereas distinct signed affine parents have overlap at most 20 in Δ and 10 in Γ, by the same local input. Such subsets are connected by exchanges; one parent contains the entire off-cut bank. Choose transverse coordinates e,f so e has A∖R and f has the marked bank B of 25 actual labels. No deletion or replacement of a point of B by a model point is used.

## Prefix parameters and orientation

We treat two width patterns with the 44 member marked:

* 46,44,43,42 gives |R|=9 and 24,23 on the two remaining rays in some order. Retain 23 labels on each remaining ray, k=23.
* 45,44,43,43 gives |R|=10 and 24 on both remaining rays, k=24.

Write C and D for the retained banks on e+f and e−f. In both rows |R|=k−14. The lower thresholds on D are independent of which remaining ray has the extra point in the first pattern. We use the actual nineteen directions and the retained k labels in the overlap lemma of 4be4e45cd7e90229f7bb8186711aa6223157997c. The local restrictions (no four-space above nineteen, no solid above nine, no nineteen-section containing a nine-solid) persist on taking this subset. With Ω the forty signed reference labels, D has at least 7 (Δ) or 9 (Γ) labels outside Ω at k=23, and at least 12 at k=24 in either chart. The bounds hold for **all shifts**, and the k=24 bound need not be sharp.

Every normalized B is taken up to translation, sign and a linear part M of an affine map a↦Ma+t preserving A and permuting the twenty reference directions, with q fixed projectively. Indeed the map of the full ambient vector space

    (v,se+uf) ↦ (Mv+s t+u w, se+εu f)

with ε=±1 takes the e bank into a bank with the same budget, changes B to ε(MB+w), and preserves or exchanges the remaining rays. The linear maps used on B are therefore ±M. Their exact witnesses, bijectivity, projective action and linearity are tested as in the directional overlap package. The center of B is its vector sum, since 25 is 1 mod 3; subtracting it makes the shift immaterial. Each row of owners.txt specifies a zero-based incidence index, the source incidence and map index taking the centered representative to the centered target, and the target center. These are an explicit cover, not a claim of orbit inequivalence. The native search independently orients each tested B by maximizing overlap with A over both signs and all translations. This only chooses coordinates and keeps all 25 labels, including every non-parent label.

## Mandatory rows and old signs

Let M(x) be the rows a in A with a−b=x for some b∈B. If x belongs to D then each such row must be deleted. Zero is impossible because the chosen orientation has overlap at least 23. Native search enumerates increasing subsets X of the non-Ω labels, restricting them by true infinity differences and affine zero-sum triples. Only labels whose M fits the maximum budget can be selected. Let U be the union of M(x) for x∈X. True budget cases are k=23 with |U|≤9 and k=24 with |U|≤10. When |U|=10 only the second case is possible. The recursive deficit is the necessary number of further extras. It can also inherit the previous deficit minus one. Suffixes too short for this are discarded.

Track possible old labels o∈Ω: eliminate only if x−o is an actual direction for some chosen x, or o is the negative sum of two chosen extras, or if |U|=10 and M(o) is not contained in U. Antipodal labels count at most once for each actual direction, and separately for the two signs of q. For an optional further upper bound, if a chosen x has a representation x=a+b on distinct **actual** directions, the two old direction pairs cannot both supply a label. The endpoints a and b are forbidden by true differences and the endpoints −a and −b together would complete a triple. Greedily choosing disjoint such conflicts among surviving direction pairs decreases the upper bound by one per chosen pair. No assertion of maximality is needed. The current bound remains valid on all completions. If it is t, then k−t−|X| further extras are necessary, in addition to the minimum extra-count threshold above. The larger k never needs fewer.

## Remaining-row frequency test

After choosing an extra, filter the later list by its pair differences, all triples with the earlier prefix, and remaining budget. A candidate y now needs the additional rows M(y) ∖ U. For a remaining budget j, these masks must be subsets of **one** set of j additional deleted rows. Hence among nonempty masks of size i at most binom(j,i) distinct ones can be used. An upper bound is the number of zero masks plus the sum, for each i, of the binom(j,i) largest mask multiplicities (zero padding). No directions or labels are identified merely because they share a mask; the full multiplicity is counted.

The code uses this bound when h=10−|U| is 1,2 or 3. The actual remaining budgets are h−1 for k=23 and h for k=24; the pruning is valid only when both corresponding bounds miss their own deficits. If h=0 the k=23 branch is already impossible. Masks with up to three indices use disjoint base-36 index ranges and a touched-entry reset before any recursion. Exact sort order within equal deletion cost is by the base-three label.

## Terminal relaxation and unresolved exit

Once the old-label capacity upper bound permits a complete prefix, try each k in range separately. For an actual D and any y∈C the mandatory rows are the union of U, all M(o) from chosen old D labels, the rows in y−B, and rows −x−y in A for x on D. Moreover x−y∈B is forbidden. All of these follow by collinearity, with e+f and e−f the actual rays for C and D. Applying only the tests for known labels first is a relaxation. Any valid C also avoids all true K differences, so disjoint conflicts among the individually remaining y give a safe upper bound by subtracting one per pair. If the prefix remains plausible, the old signs are restored in increasing order by exact true differences and affine triples and the mandatory-row test is repeated. A survivor is reported with a nonzero exit; a node guard is likewise nonzero. Either event prevents counting the affected block as exhausted. Rejecting a completed old-label option does not prune strict supersets of the current extra list. A separate slow mode omits both the disjoint secant improvement and the frequency test on selected control frames.
