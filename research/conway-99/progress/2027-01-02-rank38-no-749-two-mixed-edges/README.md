# Two mixed edges rule out the 749 endpoint

Zhang, Yongxian

In a putative SRG(99,14,1,2) of station 7-rank 38, assume the **L+226** restrictions: no ordinary 016 and no genuine 024, 026, 121, 228 or 230. Let F and N denote the numbers of unoriented Fano and genuine 018 axes. Then

    N ≥ 751.    If F=0 then N ≥ 752.

In particular the last integer row at **F=0, N=749 is impossible**. The new step is a contradiction from two marked edges on the same 236 field, not an enumeration of possible double grids. It does **not** exclude the whole L+226 support or any entire station rank.

The [integral count](../2027-01-02-rank38-shell-boundary-749/) gives F≤1 and N≥749. The [446 complement and shell signs](../2027-01-02-rank38-446-complement-congruence/) exclude N=750 for both F, exclude N=749 for F=1, and exclude N=751 for F=0. We work only at the remaining F=0, N=749 row.

## Input at this row

Write D=3I−A for A the adjacency matrix, d_t=D1_{t}, and D_E the sum of the two station columns on an edge E. A cap of an edge is its unique common neighbor. A *shore* is a positive or negative set of a signed field. Use the [corrected native census and edge inverse](../2027-01-02-native028-heavy-matching-boundary/). The following counts and correspondences concern the original-native class only.

* There are 302 unoriented 028 axes, all unit, and 430 genuine 236s, each with three disjoint positive edges and one further positive isolate. On a 028 an isolated shore edge is **paid** if its cap is on the opposite shore. The 236 inverse gives exactly 3·430=1290 paid flags in total, counting each axis-edge once and orienting the edge positively.
* A 236 with a positive edge of two single entries is either genuine or a spoke X=G−d_t, where G is one of the 30 independent-positive high 339s and G(t)=1. The 693 adjacent-station literals have positive doubles instead and are not eligible. A spoke has just one negative double, at t, and no entry below −2. Its six positive sites are the other two G-positives and the four G-zero neighbors of t. Its positive edges form a matching.
* Each G is of type g₁ or g₃. In type g₁ there is a central positive t whose spoke has two mixed positive edges and one all-zero edge. A mixed edge joins another G-positive to one of those zero neighbors of t. “All-zero” means zero in G, not in X. All type g₃ spokes have two all-zero edges and no mixed edge.
* A positive edge E of X gives the actual unit 028 W_E=D_E−X. In reverse, on a unit 028 W with an isolated **negative** edge F, a zero cap s gives D_F+W with positive singles on F and a negative double at s. This is the same edge inverse with −W as the orientation.

Each shore of a 028 consists of isolates, single edges and three-vertex paths, and has the same number e≤5 of edges. Join two opposite shore edges in a *hole graph* if no physical edge connects their endpoints. Each has hole degree one or two. The number d of degree-one edges per shore is the same by the two degree sums. Paid edges have degree two.

## The opposite edge of mask (0,1)

For a positive path write x,b,y in the [path convention](../2027-01-02-native028-nonmatching-complete/): x is the central high positive and y peripheral. A negative site has mask 1, 2 or 4 for a single hit at x, b or y, respectively, with bits added for multiple hits. Recall that the opposite shore contains three **vertex-disjoint**, uniquely specified edges of mask pairs (1,1), (4,4), (0,1). The first two are capped at x and y. We claim that the last edge is **isolated in its shore and unpaid**.

1. If the negative shore is a matching, then e≥3. We have d≥1 from the path; for e=4 and e=5 the [single-path exclusions](../2027-01-02-native028-nonmatching-complete/) give respectively d≥2 and d≥3, independently of the number of unpaid degree-two edges. Hence the matching shore has at most e−d≤2 edges of degree two. The first two specified edges are both paid, using both slots. The last is isolated and unpaid.
2. Otherwise, by [at most one path per shore](../2027-01-02-native028-one-path-per-shore/), there is one path on each shore. At most one of the three disjoint edges can lie on that shore's path. On **each** shore at least one of (1,1),(4,4) is therefore isolated and paid. The [two-path bound](../2027-01-02-native028-two-paths-two-flags/) allows at most two paid edges in total. Accordingly exactly one of the first two edges on each shore is on the path. The (0,1) edge cannot be on it, and cannot be paid.

In either case its cap has value zero: it cannot be on the same shore since the edge is isolated, nor on the opposite shore since the edge is unpaid. We need no further classification of the last two-path layouts.

## The two caps must coincide, and cannot

Suppose some type g₁ field G exists. Take its central positive t and put X=G−d_t. Call its two mixed edges E and F. They are disjoint and anticomplete since the positive graph of X is a matching. Site t is adjacent to exactly one end of each, namely its G-zero end.

Form W_E=D_E−X. The ends of E have value +1 and W_E(t)=−1−(−2)=1. They give the positive path with x=t, b the G-zero end and y the peripheral end. The old G and t really are the ones of this path, since D_E−W_E=X has its unique double at t. The ends of F have value −1 in W_E because they miss E and have value +1 in X. They have precisely masks (0,1): their only contact with the path is from the G-zero end to t. Consequently the cap s_F of F is zero in W_E. Interchanging E and F shows that the cap s_E of E is zero in W_F.

Now the **same** native 236 is obtained twice:
~~~
                 X' = D_F + W_E = D_E + W_F = D_E + D_F − X.
~~~
It has positive singles on F, since D_F is 2 on its two ends. At s_F it equals −2; at s_E it also equals −2. The census forces X' to be a spoke with just one negative double. So s_E=s_F=s. But then

    X(s) = D_E(s)+D_F(s)−X'(s) = −2−2+2 = −2.

The unique negative double of X is at t. This would make t the cap of both E and F, contradicting that t sees only one end of each. Thus **there is no type g₁ field**. No distinctness of W_E and W_F as unoriented axes was assumed.

## The remaining total is impossible modulo four

There are now no mixed-edge flags, hence no paths, by the same native inverse. Equivalently the total number of paths is twice the g₁ count. Every axis has matching shores. All unpaid edges come from g₃ spokes and have hole degree one. By the [one-hole involution](../2027-01-02-native028-one-hole-spokes/) each such edge is paired to a degree-one edge on the very same axis. Removing these isolated hole-graph edges leaves a simple 2-regular bipartite graph, all of whose vertices are paid.

With at most five edges on either shore, its cycles have lengths 4, 6, 8 or 10. A six-cycle is impossible: [a paid edge in any such component gives a g₁ field](../2027-01-02-native028-forced-double-grid/), independently of how many other edges lie on the axis. A ten-cycle would require five paid edges on each shore. Its ten positive endpoints send 50 links to the negative shore; at most 16 go to the four negative isolates. Yet each of the five positive edges misses two negative edges and sends at most two links to each of the remaining three, for at most 30 links to matched negatives instead of the required 34. The two-link bound follows from the unique cap of an edge.

Only four- and eight-cycles remain. Therefore every individual axis pays a multiple of four. Their total, 1290, is 2 modulo 4. This is the required contradiction.

**Replay.** Run `python3 -IB verify.py` with Python 3.10 or newer. It checks the small logical and counting reductions, not the geometric and inventory inputs in the linked proofs. In particular the one-path and two-path bounds used above rely on the earlier exhaustive checks. This proof does not require a bound on the number of actual double grids, or the later 12-record paired-path search.
