# A common physical short-pair inequality in all four rank-38 entries

Zhang, Yongxian

**No absent marker is assumed.** In a rank-38 Conway graph fix any nonadjacent pair P and any m distinct genuine 337 fields whose two positive sites are P. Their short graph joins fields that exchange at most 18 of their 35 negative sites. Let N be its unordered edge count and I7 the number of **original isolated two-vertex components** at exchange seven. Then

    3 N + I7 ≥ 4m − 73.

In particular, summing over all 4,158 nonedge positive pairs gives 3N+I7 ≥ 4B−303,534 for the entire Seidel rank-38 case (here and below rank means rank of the Seidel matrix over the seven-element field). Both true 018 and true 026 may be present. If true 121 is absent then I7=0 by the physical midpoint. The [no-121 fourth-entry bound](https://github.com/mxym/math/commit/2ad21de83e70b1bd8d36b76c9f9c0415609ed3b1) of 18,146 distinct short pairs remains an application, not a graph-wide numerical conclusion without its B lower bound. A necessary lower bound on pairs is not elimination of any of the four entries.

There is an additional bound on **bad** sources, meaning exactly those with a zero common neighbor of P. In every all-long subfamily there are at most six bad sources, at most two in a subfamily of 16, 17 or 18; and its total size t and bad count z satisfy t+2z≤23. Thus on any bad-only fiber with b bad sources, the short graph on those sources has at least T_6(b) edges. For a mixed fiber with N_bb edges between two bad sources, one also has N+2N_bb ≥ m+2b−23 (delete a lighter endpoint of each short edge, assigning weights 3 to bad sources and 1 to good ones; charge at most one per edge except three for a bad/bad edge). These are actual inventories, not caps on abstract residues. Globally the number of bad fields equals the number of oriented true 026 markings with a three-vertex path on their negative shore, by the two-way transfer below.

### Root-square geometry with no forbidden colors

By the [all-rank 026/337 transfer](../2026-12-20-unit-26-37-transport.md), P is always nonadjacent, and its two common neighbors H include at least one negative. A zero hat is unique in its field. Subtracting the three site fields of P together with this zero hat gives an oriented signed-unit 026 on which those three sites form the negative three-path component. Conversely that marked component recovers the actual 337 and the zero hat. There is at most one such path on a given sign. These statements do not forbid bad sources merely because some *other* marker is absent.

Let the two members of H be the opposite diagonal of the square on P and H. Off the square partition into M (the four edge caps), A (20 sites meeting only the P diagonal), C (20 meeting only H), and D (51 meeting neither). Write d=1 for a bad field, otherwise d=0. If it has e negatives on M, its negative populations on (M,A,C,D) are

    (e, 16+2d−e, 8+4d−e, 9−5d+e).

Each positive root sees ten negatives, of which 2−d are hats. A negative hat sees four negatives, but a zero hat sees eight, because both have two positive neighbors. This gives all four totals by subtraction. The private twelve-site deck at each positive thus contains 8+d negatives. For two sources, the shared negatives include their common negative hats and at least (8+d)+(8+d')−12 on each of the two disjoint private decks. In particular **every exchange is at most 25**, even if either or both sources are bad.

Set T_k(u)=min Σ binom(n_i,2) for k nonnegative integers of sum u (balanced integers attain it). For m fields, b of them bad, the sum L_actual of (r−19) over their pairs has upper bound

    L(m,b) = 14 binom(m,2) + b(m−1) − T_2(b)
             − min over 0≤u≤4m of
               [T_4(u)+T_20(16m+2b−u)+T_20(8m+4b−u)+T_51(9m−5b+u)].

Indeed r=35−negative overlap. If b_1,b_2 fields omit the respective hats, the sum of pair-overlaps on H is 2 binom(m,2)−b(m−1)+binom(b_1,2)+binom(b_2,2); the four other blocks give the displayed minimization. The checker runs every b for every m from 4 through 32: the maximum is always L(m,0), exactly the earlier physical bound. Keeping b, not maximizing it away, gives the additional bad-source results.

### What is rank-dependent, and what is not

The [native six-space reduction](../2026-12-20-rank38-337-seven-common-pair.md) requires rank 38 but no absent color: center b_i by adding one third of the all-ones vector. The resulting Gram entries are 26−r_ij, and the nonsingular reduction has square determinant and dimension six, with norm-five native residues. The least weight w_ij=(r_ij−19) modulo seven belongs to 0..6. Since actual radii never exceed 25, the total W equals L_actual+7Q for Q the actual weighted deficit below 19. For a long transversal W=L_actual. The [original-class inventory](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962) excludes a *native* 014 at rank 38, but does not exclude true Fanos or true 026s. This is exactly why a radius-seven toggle cannot keep the identical oriented residue. It is not a ban on all radius-seven toggles.

For nineteen long fields the [anchor lower bound](../2026-12-21-rank38-no-nineteen-long-exchanges.md) exceeds L(19,0)=36, hence no such set exists, including with bad hats. The checker compares the native anchor floors at 4..19 against all L(t,z), obtaining for t=4 through 18 the successive maxima for z

    4,5,6,6,6,6,6,6,5,5,4,4,2,2,2.

At t≤3 the advertised bounds are immediate. No larger all-long family can occur. This proves the bad-only and linear mixed consequences above. Also no radius-seven edge has a bad end: its genuine 121 midpoint has the two old positive roots at one endpoint of its unique positive edge and one isolated positive. Both common neighbors of these two positive sites are negative in the 121 (the endpoint saturates its two available caps with this isolate). Subtracting its two Hoffman indicators cannot turn either negative into a zero in either original signed-unit 337. Consequently I7 also uses only good sources.

### Rebuilding the switching bounds when hats can be zero

A batch consists of t physical groups of one or two sources such that all cross-group pairs are long. Select one independent fair endpoint per double group. For D=3I−adjacency and D_P=D1_P, form f=aD_P+c·1−Σ_b b over the t selected sources. The cap on f² is unchanged because D_P·b=26 and the remaining pair products are 37−r, regardless of the hat states. For t=14,15,16,17 the parameters (a,c), native lower weight, and old maximum of f² are respectively (6,−3;20,97), (6,−4;24,87), (6,−4;28,80), (7,−4;32,51).

The integral vector y=2 E(f) has charge q=2(2a−9c−3t). Its total p on P is 4(3a+c−t); the two hats have total h=4(−2a+c+t)−b', where b' is twice the expected number of bad fields (any integer 0..2t is conservatively allowed). Let z be the sum on M. The four exterior sums then are z, x_P−z, x_H−z, −11q−p−h−x_P−x_H+z, where x_P=−4p−4q−2h and x_H=−4h−4q−2p. This follows by summing Ay=−4y−2q·1 on each diagonal. Use the balanced square-sum on both corners and all four blocks. Cauchy gives z²≤4||y||²≤16 max ||f||². Checking every such integer z and b' gives the respective lower floors 98,88,120,54; each is strictly higher if b'>0. By the independent-toggle variance identity E(f²)=y²/4+(1/2)Σ r_i, the old bounds on 4 E(W)+Σ r_i therefore survive with genuine 026 allowed.

For completeness here is how the [twenty-source/18-group exclusion](https://github.com/mxym/math/commit/7d888dce551ff207a700e282b1e69178c2f18013) survives. If a 20-set has at most two short pairs, the exclusion of long 19-sets forces exactly a two-edge matching. The corresponding 18-long transversal obeys the unchanged W≤44, hence fixes a six-axis frame with at most one outsider by the published anchor enumeration. From W≤L(20,0)+7Q and the published Q_20≥3 anchor price, Q=3 would force all twenty entries onto six wholly oriented axes. Same-axis short exchanges can then occur only at 14 (7 is non-native), different-axis short exchanges only at 12 (5 is too short). These have unit not double weight, incompatible with Q=3 on just two edges. Thus Q=4 and both radii are in 7..11. The 20-set has at most three outsiders from the just-fixed 18-transversal; its W is ≤58. The published enumeration reduces this to (i) two split two-groups giving an 18-long transversal of weight 48>44; or (ii) one outsider with signed minimum 60>58. This uses neither zero-free hats nor the absence of radius thirteen: that radius has weight one and does not occur between the six oriented types in the Q=3 test. Thus at 18 groups at most one group can switch.

Now consider a short graph with **no radius-seven pair**, but with 8,9,12,13 all allowed. At t=17 the six-switch bound uses min W≤floor((203−6·8)/4)=38. To avoid importing the hidden radius-thirteen ban, the checker replays the [original 17-group oracle](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775) with that one filter removed. It still returns no possible six-switch configuration. The four- and five-axis strata use the same all-native weights; all ten six-axis frames are addressed, including repeats. At t=16 the old two-face test is only for selected actual radii 8/9; whether 13 occurs elsewhere makes no difference. If ten groups switch with ≥2 such radii the span bound forces all ten radii exactly eight, ruled out by the unchanged 33-weight chart classification. With at most one 8/9 the old one-face comparison uses only the lower bound ten on every other switch. At t=15 the [two-radius-eight face and integral Walsh proof](https://github.com/mxym/math/commit/2ad21de83e70b1bd8d36b76c9f9c0415609ed3b1) likewise uses only whether each actual radius is 8,9, or ≥10. The allowed switch maxima at t=15,16,17,18 therefore remain 13,9,5,1.

Finally the isolated-edge matching reduction and the large-component independence deletion in that same proof are purely graph-theoretic. They give 3N+I7≥4m−73 for arbitrary m directly by vertex deletion; **no numerical large-m extrapolation** is needed. As a separate check, the older anchor-only affine weighted bounds Q≥m−18, 2Q≥3m−55, Q≥2m−38 also transfer: for m≤32 use the unchanged L(m,0), and at m>32 average the Q≥31 bound over all 32-subsets, giving Q≥m(m−1)/32. No equality between weighted Q and unordered N is assumed.

Cold replay with Python 3 standard library and a C++17 compiler. The previously committed source and headers are content-pinned; no existing repository file is modified. The verifier compiles the radius-thirteen-inclusive DFS in a temporary directory.

    python -I verify.py /path/to/fourth-short-circle/verify.py /path/to/full-fiber-price/verify.py /path/to/broad-component-prices
