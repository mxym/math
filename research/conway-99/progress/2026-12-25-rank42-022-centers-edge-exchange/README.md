# Every true 022 has a remote center, and the 022/230 edge exchange

Zhang, Yongxian

A genuine charge-a square-t field has integer entries, coordinate sum −11a, and Ag=−4g−2a·1. Put d_x=3e_x−1_{N(x)}, so g·d_x=7g_x+2a. The [native field bounds](https://github.com/mxym/math/commit/2b6a274df0a988b4701d0367b72dd661968ee9f5) include no charge ±1 of square ≤19. A field of charge three and square 33 is necessarily a negative 33-set indicator. The combinatorial claims below only use these bounds and the (99,14,1,2) graph equations; the stated stocks and further intersection bound use the selected rank-42 case specified below.

## Positive-edge exchange

Every genuine neutral field q of square 22 is a signed indicator of disjoint shores P,Q of size eleven: any entry |q_x|≥2 would, after orientation and station subtraction, give absolute charge one of square at most 17. Every true charge-two square-30 field h has exactly four +1 and twenty-six −1 entries. Indeed a positive entry ≥2 gives charge one of cost ≤17 after station subtraction, and an entry ≤−2 gives charge three of cost ≤33 after station addition. Equality requires h_x=−2, but h+d_x has value +1 at x, impossible for a 333.

For adjacent i,j put D=d_i+d_j, of charge two and square 36. At i,j its value is 2, at their unique triangle cap −2, at their other neighbors −1 and elsewhere 0. At a positive edge ij of q, the genuine field h=D−q is 230, hence unit. Its values are +1 at i,j, and the triangle cap must be negative in q; any third positive q-site neighboring i or j gives a forbidden h-entry ≤−2. Thus the positive shore and, by negation, the negative shore are matchings plus isolated points. Conversely for a positive edge ij of h, D−h is a genuine 022, positive at i,j. This also forces the positive edges of h to form a matching. These maps are inverse for the same edge.

Let e be the number of edges inside P. It is also the number inside Q since each vertex in either shore sees four more opposite- than same-shore vertices. For a given q every edge of P goes to a different flagged pair (h,ij). In the [unique-extra-123 determinant-49 rank-42 endpoint](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc), the raw counts are G022=220 oriented vectors, G230=1744. It follows below that the total number of positive edges over **all** 1744 fields is exactly Σ_q e(q)≤440, and is even. There is no claim that each 230 has a positive edge.

## A center disjoint from the whole support always exists

Let O have the remaining 77 points. Each v in O sees k(v) points of P and k(v) of Q. Write N_i=#{v:k(v)=i}. Counting its two-step walks to P gives 22−k(v). Each adjacent Q-site sees at least four P-sites, so 4k≤22−k and k≤4. Let t(v) be the number of its shore-neighbors that are endpoints of a matching edge, counting both shores. Among shore-neighbors, the sum of their numbers of P-neighbors is exactly 4k+t(v). Hence

    Σ_{u~v, u∈O} (k(u)−1) = 8−3k(v)−t(v).                      (1)

The sum of exterior heights is 110−4e. The two-step witnesses for all unordered pairs in P number 110−e. No witness in P sees two P-sites; the witnesses in Q contribute 66+8e, since 2e Q-sites see five P-sites, the others four. Thus Σ_{O} C(k(v),2)=44−9e. Subtract the first moment and add 77:

    N₀ + N₃ + 3N₄ = 11−5e.                                     (2)

In particular e≤2. A zero-height point is a center x with the entire closed neighborhood N[x] disjoint from P∪Q. The number of centers is **at least 3−e**:

* For e=2 there is exactly one center. By (2) there is one height-zero or one height-three. Any height-three point needs a height-zero neighbor by (1). So (N₀,N₁,N₂,N₃,N₄)=(1,50,26,0,0).
* For e=1, height four is impossible (it would require ≥4 zeros by (1), leaving ≤3 by (2)). With N₀=0 there would be height-three points but none of their required zeros. With N₀=1 all five height-three points must touch this single zero. Its budget (1) is 8 whereas these five contribute 10 and it has no other zero neighbor. Thus N₀≥2.
* For e=0, if N₀≤2 then no height-four point can exist. With zero or one zero, the identical height-three argument rules out the 11 or 10 height-three points. With two zeros there would be nine height-three points, all touching a zero. Summing (1) at both zeros gives 16: the nine or more zero-to-three contacts already contribute ≥18, so the two zeros must be adjacent, there are exactly nine contacts and the zeros see no twos. At either zero equation (1) now reads 2·#(height-three neighbors)−1=8, impossible.

At an e=2 center, summing the numbers of P-neighbors over its fourteen neighbors gives 22 by A². They consist of six height-one and eight height-two sites. Identifying its 84 remote vertices with the nonpartner pairs of the fourteen neighbors as in the [remote graph construction](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc), P and Q induce disjoint eleven-edge label graphs with the same degree at every label, six degrees one and eight degrees two.

In the stated 412 endpoint there are **110 unoriented axes but only 99 possible centers**, so at least one center carries two distinct axes; opposite signs of the same field are not a second axis. If a_j is the number of axes of internal matching size j, there are at least 3a₀+2a₁+a₂ real center-axis incidences. Counting centers of each field once is not assuming centers are unique except for j=2. No entire endpoint exclusion follows from this pigeonhole statement.

## Contacts with 333 and 339

If t=−1_T is a true 333 then |q·t|≤11 by the two eleven-point shores. In the [selected 333 intersection spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd), absolute value 11 would give, after orienting q, t−q another 333 at intersection 22 with T, impossible. Values 10 and 9 would instead give absent 335 or 337. Thus |q·t|≤8. Orient so q·t=8. The true 339 t−q has one −2 per point of T∩P, and these cannot be two or more by the [339 classification](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc). Thus (|T∩P|,|T∩Q|) is (0,8) or (1,9). In the second case the two missed negatives are precisely the two positives of the 339 and must both neighbor the sole selected positive of q.

At the unique-extra-123 endpoint the exact total of positive edges over positive-charge 339s is **694**: all 231 triangle fields contribute three, independent-positive fields none. For any remaining unit or nonunit field g with at least one positive edge ij, g−D_{ij} is charge-one of cost 23. At i,j its value is −1. It is not a station: if it were d_k, k is the triangle cap, and we obtain the already counted triangle field D_{ijk}. Hence it is the unique extra s and ij the unique edge yz in the negative shore of s. Conversely g=s+D_{yz} always has this positive edge; its other positive sites are the P-sites of s outside N(y)∪N(z), either none or one with no adjacency to y,z. So exactly one additional field adds one edge.

## A sharper bound for independent-positive 339 pair multiplicity

As in the [previous 14-pair proof](https://github.com/mxym/math/commit/f13919a01435c97af83b24592b7e7452af8213a7), let Y be the three independent positive and 36 negative sites of a unit 339 g. Its 81 edges are capped by unique triangles. For z outside Y write b=deg_B(z) for its number of positive neighbors. The field equation gives 6+2b neighbors in Y. Those neighbors are among seven partner pairs; at least max(0,2b−1)≥b pairs are wholly in Y. Such edges with exterior cap z are distinct over all z since λ=1. Each of the three positives has four exterior neighbors, so at least twelve edges are capped outside and Y contains at most 23 triangles. The original third-trace estimate now gives tr(W_Y³)≥1786320 and the exact polynomial rank bound is greater than 30. The residual dimension is at most thirteen. Across the 680 counts of fourteen sectors the determinant min is 42140, so 14 sign vectors would be independent. Consequently each independent-positive g supports at most **thirteen** unordered intersection-three 333-pairs. In the notation of that proof, E₃≤(U+F)/2+13I. This does not change the remote seven-rank or prove any whole branch impossible.

Run `python3 -I -B verify.py` for the elementary arithmetic and `python3 -I -B stock.py rank42-one-fano-rich.tar.gz` for the endpoint stocks using the pinned archive specified in that verifier. No optimization solver is used.
