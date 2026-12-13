# Large sections and marked 43 companions on an intact Delta cut

Author: Zhang, Yongxian.

In any cap of size 118 in PG(6,3), let H have width h≥49 (not necessarily maximum). On **every intact Delta 20-cut** inside H, any other member of width 43 contains a nine-point solid. We do not claim such members exist in general. This gives the following necessary conditions:

| h | Lower bound on the number of intact Delta cuts | Other widths on each such cut | Required marked 43s per cut |
|:--|--:|:--|--:|
|49|4|43,43,43|3|
|50|10|43,43,42|2|
|51|20|43,43,41 or 43,42,42|at least 1|

For a fixed H different cuts give different companions because H intersects each such hyperplane in exactly its defining cut. The lower bounds on **distinct marked hyperplanes** in these rows are therefore 12,20,20 respectively. This makes no assertion that the nine-solids are distinct. No restriction on unrelated hyperplanes is used.

## Geometric entrance

By mxym/math 0a927c2e57feb82efcb97355acb1e749f6379f56 and 9c7b21213266e25a8e82eb2ea91e4128d77532de, H has solid bound eight. Use the one-section Hill containment and deletion census of hillcuts (SHA256 9f2c985acbf8a648aae0a1094cdea02eb31783d338cc789c4ee191a218d8d01d at add49445486c2b428dcb3683525174fd72d747e7). Thus h≤56 and the stated lower bounds on actual Delta cuts apply. On each such cut the other three widths are at most 43 by 439091f0e39dec87f5ff8bc831d27db9673be92f. Their sum is 178−h, giving the table by measuring deficits from 43.

Suppose one of these 43 members has no nine-solid. Apply the local **intact Delta through width 43** classifier and transfers of commoncut at add49445. This needs the solid bound eight within each of these two members, not in the entire cap. In one chart on the common cut K, the two exterior banks belong to signed translates of the **same** 36-set A. Choose transverse basis vectors e,f absorbing signs and shifts independently. The actual leading banks are then A minus R and A minus S on e and f, with sizes of the deletion sets r=56−h in {0,…,7} and s=13. The sum and difference rays e+f and e−f have labels C,Z respectively. Put b=r+s. Since neither other width exceeds 43,

    |C|, |Z| ≤23;    |C|+|Z|=118−20−72+b=26+b;    |C|, |Z|≥3+b.

In particular b≤20. At b=20 the difference bank needs 23 labels. The local test in PROOF.md, “Difference-ray normalization”, of 755c829993ed4fc792414babeb6aa0f1f904a45c uses only a **total** budget 20 on the ordered difference edges, together with the intact-axis difference and zero-triple rules. It never imposes the 10/10 split used in its original application. Therefore b≤19.

## Transfer of the two finite searches

We use the Delta runs of 439091f above, in its notation. The proof needs a relaxation symmetric between the two leading banks: each deletes **at most 13**, with no individual lower bound. The projection and prefix searches depend only on the total b except for one explicit exit described below. They do not test whether either leading side has its specified exact width. This allows exchanging R,S, which transposes the difference board, fixes the sum labels and negates the difference labels. The verified affine permutations preserving A and K preserve both side sizes. One may choose a minimum representative in this relaxed orbit even if it exchanges the designated large side. There is no relative shift on the difference labels.

Let Ω be the forty signed labels of K. Set X=Z outside Ω, Y=C outside −A. Zero in Z is impossible by the 36 disjoint diagonal edges. The point (0,e−f) can therefore serve as a projection center. As in GEOMETRY.md the losses in the 56 projected Hill fibers are

    λ_i = [i∈R]+[i∈S]−[−A_i∈C],     δ_j = 1−|Z∩{±k_j}|.

All are nonnegative, |X|+|Y|=6+Σλ+Σδ and |Y|=|C|−b+Σλ≥3+Σλ. These identities hold with the new side bounds. For each y of any prefix of Y, every edge y=A_i+A_j (i≠j) requires a row or column deletion, and λ_i+λ_j≥1; if y+A_i=±k_j then λ_i+δ_j≥1. The loss inequalities follow since the projected secant lifts to a plane with at most four cap points. Put both orders of each edge in a bipartite graph on the affine 36 or the full 56, with certified matching sizes m,M. Thus m≤b≤19, m≤2Σλ, M≤2(Σλ+Σδ). If |X|≤6 then

    max(3+ceil(m/2),ceil(M/2)) ≤ |Y| ≤23,    M≤46.

These are exactly the budget and size tests in y.cpp, function check. No side restriction is used. Its y0.txt exhausts 168 canonical first pairs with no survivor.

For |X|≥7, xcov.cpp, function rec uses a matching of size m on the ordered difference edges of the prefix and the upper bound η on additional old labels from Ω, with the same intact twenty directions. After d extras the required additional number is at least max(7−d,3+m−η−d). An endpoint test checks that 3+m−d old labels can coexist. No side limit is used before the final call to coverage. In the recorded Delta intervals xc0.txt, xc31.txt, xc32.txt, covering [0,31), [31,32), [32,123), the respective COVERS counts are 0,1,0. The previous side cutoff of 12 in coverage must **not** be taken over silently. The next paragraph replaces that single rejection. The old traversal still searches every possible proper extension of the rejected prefix by imposing only one additional extra, not by imposing the same terminal budget on extensions.

## The sole replacement at root 31

If X ends at the recorded prefix

    X = {40,52,94,106,109,54,162}

in the standard lexicographic five-trit numbering, the only signed axis labels even individually compatible with it are

    13,25,16,22,62,59,182,173,222,219,234,225.

The test is to reject differences on an actual K axis and affine zero-sum triples. The twelve are on distinct axes and can all coexist with X under these rules. This gives the exact bound 12 for this **relaxed endpoint problem**. We do not claim a compatible full second leading bank. Thus 3+b≤|Z|≤7+12, i.e. b≤16. Directly on X alone form the 42 ordered edges A_i−A_j∈X. Enumerating covers of size at most 16 gives only side sizes (0,16) and (2,14). For −X the edges and all resulting covers transpose. Neither orientation permits both sides at most 13. Hence the original rejection at this prefix is valid in the enlarged relaxation as well. This proves the claimed marked-43 necessity.

## Replay and scope

Run `python3 -B -S check31.py` with assertions enabled. It recomputes the exact surviving axis lists and the board for both X and −X. At each uncovered edge it branches independently on the two endpoints, stopping only at a cover or total above 16. Every covering superset contains a reached leaf, so no further optional deletions can repair the side excess. The earlier first-pair and matching searches are referenced, not repeated. Their own full verifier at 439091f checks the source and log bindings; the reused y.cpp and xcov.cpp have SHA256 82d7669efd3fa77ffa83d4642f6e6780604474f8a927ec26799853c9c5548711 and a5128fcce668f46d5eecf54a289b031ef3e8c740cd15c0f762885a2739cc538d.

There is no new global size bound here. The 43-threshold classification invoked above is Delta-specific; the proof makes no Gamma-43 claim and does not assume the solid bound eight globally.
