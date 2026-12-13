# Punctured difference-ray search

Author: Zhang, Yongxian.

Use the coordinates and hypotheses in FRACTION.md and assume additionally 7≤|R|, |S|≤11, with at least one of these two counts at most 8. Thus b=|R|+|S| ranges from 14 to 19. We do not require R or S to hit any prescribed set of other cuts. The sum test gives at least seven X labels. Neither sign of the missing direction q counts as an X label; the possible Gamma centers do. The difference board on a prefix of d X labels has the edges (i,j) with Aᵢ−Aⱼ chosen. Its verified matching size m satisfies m≤b≤19, so |Z|≥max(14,m)+3. A match is rechecked against the active graph on every update, even on overflow.

## Bounding the number of axis labels

An X prefix excludes affine zero triples. Each difference along a model direction prescribes the missing q; two distinct such prescriptions are forbidden. If q is undetermined, consider all twenty choices independently, always in the same chart. On each choice forbid the signed endpoints of the twenty axes that conflict with a prefix label by a **true** direction or complete a zero triple with two prefix labels. An actual axis supplies at most one endpoint because its endpoints differ along that direction, but both endpoints of q still count if available. If x=a+b for signed representatives of distinct actual axes, their two axes cannot both contribute: a and b conflict by actual directions with x, and −a,−b together complete a triple. Discount one per disjoint conflict of this sort among the surviving actual axes. This gives an upper bound k.

When useful, test feasibility of n=max(14,m)+3−d endpoints by a conflict graph on the remaining signed endpoints. Opposites conflict unless on q, and two endpoints conflict if they complete a zero triple with any prefix label. A greedy partition into conflict cliques bounds the independence number; branch on choosing each member of the smallest part or skipping the whole part (when fewer than n parts remain the target is impossible). If n is unattainable reduce k to at most n−1. The routine poss need only consider choices which could increase the best upper bound η already found. When d<7 the threshold passed to poss is 40, larger than any initial k, so only the cheap upper bounds apply. For d<3 no endpoint estimate is needed.

Any completion of a prefix must add at least max(7−d,max(14,m)+3−d−η) more X labels. The upper bound remains safe for supersets even if a greedy discount changes, since a true completion must already obey the endpoint constraints of the prefix. The code also requires at least one further label unless the current exact X passes all tests, in which case it aborts. At 24 X labels no larger X is possible. Pair and triple pruning uses the verified affine stabilizers and the optional leading-ray exchange as in GEOMETRY.md of 439091f0e39dec87f5ff8bc831d27db9673be92f; the puncture moves with the configuration. Here all 202 extras and all distinct pairs are eligible at initialization.

## Exact X: cover plus sum holes

Once d≥7 and η≥max(14,m)+3−d, consider a hypothetical completion with **no further X labels**. Then |Z|≤min(24,d+η), hence b≤B=min(19,d+η−3). Enumerate partial deletion covers R₀,S₀ of the current board by branching at an uncovered maximum-degree row: either delete the row or delete every still uncovered neighboring column. Every actual deletion set contains a branch with these decisions. Reject if one side already exceeds 11 or both exceed 8, or if max(7,r)+max(7,s)>B, where r=|R₀|,s=|S₀|. Each greedily found disjoint uncovered edge requires one further deletion, giving another valid total bound.

At a leaf, a candidate sum label y must force any row Aᵢ=−x−y and column Aⱼ=x−y for x already in X. Indeed, in coordinates (v,s,t), subtracting the representative (y,1,1) from (x,1,−1) gives (x−y,0,1); adding them and negating gives (−x−y,1,0). Adjoin all forced rows and columns to the partial cover. The remaining uncovered edges with Aᵢ+Aⱼ=y are pairwise disjoint, since each endpoint determines the other. If the new deletion count plus these edges exceeds B then y is impossible. This calculation permits a different extension of the partial cover for each y, a relaxation. The number of labels still individually possible must be at least

    27 + max(7,r) + max(7,s) − min(24,d+η),

by |C|=27+b−|Z|. On success the program prints OPEN with the prefix and masks and stops. On failure for every cover, it continues to **longer** X prefixes; neither B nor the sum-label counts for fixed X are inherited.
