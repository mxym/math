# Twelve odd sites: Fano differences cannot repeat a negative-double set

Zhang, Yongxian

**All ranks and palettes.** Write A for the adjacency matrix of a hypothetical strongly regular graph (99,14,1,2). Let W,W' be pole-free integral charge-four fields satisfying AW=−4W−8·1 (and likewise for W'), each with twelve odd sites and values in {−2,−1,0,1}. Suppose their sets I of −2 sites are identical. Then W−W' cannot be a genuine Fano axis. This rules out signed field repetitions of this type, not binary twelve-word pairs with a Fano difference. It does not assert that a remaining individual field, or an individual square, is impossible.

Write σ=W+2·1_I, with positive and negative values just on its odd support O. If t counts its positives, summing the adjacency equation gives ΣW=−44 and |I|=16+t. Reduction modulo two shows that O meets every open neighborhood evenly. Suppose f=W−W' is Fano; orient its shores P,Q so that f=1_P−1_Q. They are independent seven-sets with a four-regular bipartite graph between them. Other vertices either are blind (no shore neighbors) or bright (one neighbor in each shore). There are fifteen blind and seventy bright sites; each blind has fourteen bright neighbors and each bright has nine bright and three blind neighbors. Their blind triples are distinct. These facts follow from λ=1, μ=2, as in the [physical Fano puncture lemma](../2026-12-31-twelve-fano-word-fiber/). 

The two equal-sized odd supports agree outside S=P∪Q and partition S, so each uses seven of its points and has the same exterior five-set C. Each site of I is outside S∪C. Put r=|O∩P|. On S the only nonzero W values are +1 on those r points and −1 on 7−r points of Q: an odd site of one field in S is zero, not −2, in the other. At each vertex one has 2A1_I=8·1+4W+Aσ. Summing on P, and using that every bright point neighbors P exactly once, gives the following **exact signed balance**:
~~~
 2|I_bright| = 56 + 4r − 4(7−r) + Σ_{bright c in C} σ(c).
~~~
Write d for the number of blind sites of C and z for the number of positives among them. The bright sites of C have signed sum 2(t−r−z)−(5−d). Thus
~~~
 2|I_blind| = 9−d+2z−6r,       hence 6r ≤ 9+d.
~~~
In fact the second display holds for any common number n≥7 of odd sites by using |C|=n−7 and |I|=22+t−n/2 in the same calculation. It does **not** use an upper bound on t, a shell-222 assumption or a classification of native fields.

At a blind point the selected bright sites of C must give even incidence. The corresponding triples have even XOR, so the number of brights is even; it cannot be two because the triples are distinct. There are two cases.

* Five blind: r≤2. No selected exterior site sees a root, so every root must see evenly many selected opposite roots. The labels on each shore are the nonzero three-bit vectors, with dot-product-one cross adjacency. Thus the r selected P labels have sum zero, impossible for one or two distinct labels. If r=0, O∩S is the entire Q shore. At all 70 bright sites this creates a parity mismatch. The five blind points have 70 incidences in total on bright sites and any two of them share two bright neighbors, so they cannot make all seventy bright parities odd.
* One blind and four bright: r≤1. Root selections of sizes 0 and 7 mismatch in all 70 bright cells. For r=1 call the selected P root u and the omitted Q root v. Among the 70 cells begin with 10 times the total of seven selected roots and subtract twice the count at which both roots are selected. The latter count is the sum over the six selected opposite roots of 2−1_{u adjacent j}, equal to 12−(4−1_{uv})=8+1_{uv}. Thus there are 54−2·1_{uv} ≥52 mismatching bright sites. Yet the four exterior bright points and one blind point have only 4·9+14=50 total incidences on bright sites, so cannot supply these odd parities.

**Consequences for actual square inventories.** In the [fixed-I midpoint / low cost bands](../2026-12-31-twelve-fano-word-fiber/), a distinct field on the same I necessarily has Fano difference at (t,k)=(4,1),(5,3) in all palettes, and also at (6,5) in L+226 (there the charge-two norm-28 correction would instead give a missing genuine 228; charge-two norm 24 is empty). In each of these bands every I now has at most **one** W, not merely bounded Fano reuse. More generally, for L+226's absence of ordinary 016, a midpoint bound 2(t²−3t+6−3k)≤16 precludes any such repetition. This does not identify square presentations of the same W and does not lower the unrelated bound on unsigned binary word pairs.

Run `python3 -IB verify.py` for a dependency-free check of all root patterns, all possible exterior sign populations and the three midpoint bands.
