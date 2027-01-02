# A reciprocal 446 square must have a chord between opposite caps

**Zhang, Yongxian.** In the [reciprocal missing-spoke graph](../2027-01-02-native446-missing-spoke-cycles/) of the original rank-38 class with native T=H=0, every four-cycle has an adjacent pair of opposite triangle caps. This excludes the chordless-cap type, not all 446 four-cycles. No assumption on the global Fano count is needed. Below D=3I−A for the adjacency matrix of the hypothetical (99,14,1,2) graph.

## The 20 actual vertices

Number the genuine 446s L_i on a selected cycle cyclically modulo four. Let t_i be the unique positive of L_i, u_i the cap of t_i,t_{i+1}. By the two different successful spokes at every vertex, t_{i-1},t_{i+1} belong to different paired edges in N(t_i): the t's induce a square. Its four caps are distinct and miss the two nonincident t's (opposite t's already have both common neighbors). Consecutive caps are nonadjacent: they belong to different paired edges of the t between them. We treat the case where the opposite caps also miss each other. For each link the upper theorem gives a four-set M_i with two matched edges, all seeing u_i, missing both t_i,t_{i+1}, all zero in both fields, and
```
L_i+L_{i+1}=D(1_Mi + 2e_ui + e_ti + e_t(i+1)).
```
The M sets also contain no t: their cap u_i sees only the two incident t's, and these are excluded. No cap belongs to an M since the caps are independent. Two incident L's have dot 18: the coefficient vector in the display has sum 8, square 10, its edge-weight sum is 15 (two within M, eight from M to the double site, five in the triangle); D²=7D+2J gives square 128 for the sum.

Set y=Σ_i (−1)^i(2e_ui+1_Mi). Alternating the display gives Ay=3y. Its row at u_i says
```
6=4+d_M(i+2)(u_i)−d_M(i+1)(u_i)−d_M(i−1)(u_i).
```
The opposite term is at most two by codegree. It is exactly two and both adjacent terms are zero. Running this both ways, the same two common neighbors of opposite u's belong to both M's and no others do. No consecutive M's intersect. The two common vertices are nonadjacent (two common neighbors). Each has a private mate in each M, distinct: hence each sign of y has four double sites inducing a square (the two u's and their two shared points) and four single sites, one at each edge cap of this square.

Both shared M points have all four L values zero and see no original t. On a link of the other sign its displayed field sum is therefore zero, while its right side there is the negative of the number of contacts with M and the weighted caps. Hence a shared point misses all four M points on every other-sign link. Together with the cap row and independence of the u's this proves the two double-site squares are anticomplete and both miss the other sign's private sites. Each private sees exactly its two own square endpoints: the opposite u would make it shared and the other shared point is already paired inside N(u).

The eight private sites O satisfy (I+A)1_O=0 mod 2. Their internal degrees are odd, all outside hits even. With e internal edges and h the number of O neighbors,
`56−e=Σ binom(h,2)≥(112−8)/2`; e≥4 gives equality. Thus O induces four matching edges, and every outside site sees either zero or two. At a positive private site the two square endpoints already contribute +4 to Ay although its prescribed value is +3. Its mate must be negative, and conversely. The two sets of four privates are consequently perfectly matched across signs; all 24 matchings are tried. The 16 square and private sites and the four original t's are distinct.

## Attaching the t square without losing orientations

A private x on M_i misses t_i,t_{i+1}. Its matched negative-sign partner (or positive in the mirror case) lies in M_{i−1} or M_{i+1}. If in M_{i+1}, apply the link sum there: x sees its partner in M_{i+1}, has L_{i+1}(x)=0, so L_{i+2}(x)=−1 and x misses t_{i+2}. On M_{i−1} it sees no M-point, and L_{i−1}(x)=−[x~t_{i−1}]. The other case reverses the indices. Thus both ends of a private matching edge can only meet the t opposite the two successive links containing its ends. Shared points see no t. Each t sees zero or two privates by parity; if two, Ay=3y at t shows opposite signs (its two incident u weights cancel). These two privates need not be matched to one another: the program independently chooses each end from the eligible pairs. At t_j, L_j=1, the adjacent fields take −1 and the remaining L_{j+2} equals minus the hit count on M_{j+1}, either zero or one: use the displayed link equation for j+1. At u_i the two incident values are zero; applying each consecutive equation gives −1 for both other values. The code checks the four link equations on all 20 coordinates for each generated core.

## The 79 remaining vertices

For the 20-point adjacency K, the matrix of residual common-neighbor requirements (diagonal included) is B=12I+2J−K−K². Negative entries eliminate a core. For an outside site enumerate its incidences h to the core, and its four field signs, each −1 or zero. On each of the two small double-site squares it sees at most one site: opposite pairs have both common neighbors within the square; adjacent pairs have their unique cap already named. On the private eight it sees zero or two. It satisfies h·y=0. We include every such choice, delete incidences over budget in B or Kh+h, enforce all four pointwise link equations, and require h(t_i)=1 to imply L_i=−1 (the two zero neighbors at t_i were already named). The rows of the population system charge total outside count, all 20 degrees, four field masses, all known common-neighbor budgets, and the four equations AL_i=−4L_i−8 on every old vertex. The dot of adjacent fields is 18; the two opposite-field products need not be specified. The named contributions are subtracted once.

Run `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py` (NumPy only). The 24 private matchings give 456 labeled cores after the pointwise checks and 113,320 eligible outside columns total. For each core, a saved integral price v satisfies vA≥0 for every eligible column and vb<0, contradicting any nonnegative solution to An=b. There are 94 price vectors; `prices.b64` is the deflated 94×299 signed-byte matrix followed by 456 unsigned price indices. All products are int64, with 299 terms of magnitude at most 32×99. The proof makes no inference about the remaining one-chord and two-chord cases.
