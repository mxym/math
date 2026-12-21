# The blind-root 337 exchange is globally injective in the physical norm-20 difference

Zhang, Yongxian

Fix the actual independent-shore 020 difference f from the [preceding blind-root price](../2026-12-21-blind-root-337-per-020-at-most-three.md). Two distinct unordered common-positive 337 exchanges on it, all with two blind roots, are impossible. This improves the global price per physical difference line to **one**. It is a marked-exchange bound, not a graph nonexistence conclusion.

Recall the prior hand reduction. M is the twenty signed sites, Z,T,U are the 9,30,40 exterior sites of height 0,2,1. Every realizing root pair P is isolated in Z; different realizing pairs are disjoint and have one exchange each. Define J_P=N(P)∩T, of size ten. K_P=P ∪ (T\\J_P) is a 22-coclique meeting every outsider's neighborhood four times. The graph on Z has an edge. These statements follow by the radius-ten midpoint and the double count 2e(T)=54+2e(Z). The only original type hypothesis needed is that both common root-neighbors are negative in the two input marks, in particular when no unit026 is present.

Label the two disjoint pairs (0,1),(2,3) in Z, the other five vertices 4,...,8. All Z-edges occur on the latter five. Moreover every remaining blind vertex z is negative in either 337 on the first pair: it is far from its roots, h=0 and off K, so its originally recovered 337 value is −1. With no positive neighbors it has precisely two negative neighbors. Its neighbors in Z are all among the remaining five and therefore negative. Thus d_Z(z)≤2; this conclusion is not inferred just from the roots' isolation. Exhaust all 1,023 nonempty labelled graphs on the five vertices, reject degrees exceeding two, and quotient by every permutation of those five (not by any supposed graph automorphism). Exactly ten representative graphs remain. Cycles are allowed here despite stronger far-path exclusions available elsewhere.

## The contact system

For each site x outside Z let B(x)⊆Z be its exact neighbor mask. A vertex in M has empty mask. Let t(x)=0,1,2 stand respectively for T,U,M and l=|B|. The degrees from x into (T,U,M) and into each T\\J_i are:
```
x∈T: (l,10−2l,4); to T\\J_i: 0 if j_i=0, otherwise 4−j_i.
x∈U: (l+3,9−2l,2); to T\\J_i: 4−j_i.
x∈M: (6,4,4); to T\\J_i: 4.
```
Here j_i=|B∩P_i|. The T/U/M degrees follow from the height equation Ah=20−5h off M and Ah=16 on M, where h is extended by zero on M. The last incidence follows from the regular coclique K_i, since its roots account for j_i contacts. Discard only negative/inconsistent degree profiles. The remaining equation for each z∈Z is an SRG common-neighbor count: the sum over outside neighbors y of x of [z∈B(y)] is exactly 2−[z∈B(x)]−|N_Z(z)∩B(x)|.

The total vertex counts are 30,40,20. Each z∈Z sees 6+d_Z(z),8−2d_Z(z),0 in these three populations. For distinct z,w, their joint exterior incidence is 2−[z~w]−|N_Z(z)∩N_Z(w)|. Each hole set J_i has size ten; contacts from each z to its exterior complement T\\J_i are zero for z∈P_i and four otherwise (the old roots are isolated in Z).

Use nonnegative variables for the number of vertices of each mask/type and the number of **unordered exterior edges** between each two types/masks; two distinct vertices with the same mask are allowed. An edge requires the two masks' overlap at most one (λ=1), and two T-sites cannot be adjacent if both miss one P_i. Vertex degree and neighbor-composition rows are formed by summing the contributions from each endpoint of an edge, counting both endpoints on equal-mask edges.

To keep the arrays small, average a putative solution over the finite group preserving the set of pairs, and separately preserving the fixed graph on 4,...,8. No graph automorphism is assumed. A variable in an orbit denotes the common mass *per labelled mask (or mask pair)*. Global vertex tallies are obtained summing all members of a mask orbit. Degree equations need only be checked for a representative source mask, but all nine coordinate rows and both K_i rows are retained there. For an edge orbit, the verifier explicitly walks its set of labelled unordered mask pairs; each occurrence of a representative source accumulates its neighbor mask in those equations. Thus fractional orbit averaging cannot lose a genuine graph.

## Independent exact replay

Run `python3 verify.py` (NumPy/SciPy for integer sparse arithmetic only; no LP solver). In the verifier's canonical 5-vertex bit-mask order (1,3,19,20,21,28,54,58,184,220), the ten arrays have (3908,7048,3357,4294,9257,7048,3274,8648,3357,1963) nonnegative columns. The supplied integer rays give nonnegative values on every column and negative required totals with respective gaps (1177,1193,2,79666,14,4,19,5,2,20). Rays use semantic row keys rather than implementation-dependent row numbers. Passing all ten excludes two realizing pairs for this fixed f.

An independent replay regenerated all ten representative graphs and the listed integer gaps. This replaces the earlier bound of three in exactly this scope (independent 020, two blind roots, both common neighbors negative).
