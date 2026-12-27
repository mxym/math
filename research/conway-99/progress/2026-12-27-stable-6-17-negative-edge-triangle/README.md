# The unique negative edge of a stable (6,17) signed field determines two complete triangle inventories

Zhang, Yongxian

Let the putative Conway graph have parameters (99,14,1,2). Suppose a signed field s has positive support P of size 6, negative support Q of size 17, stable P, exactly one edge in Q and As=−4s−2·1. These are input hypotheses, not an assertion about arbitrary 23-site vectors. This lemma does not decide existence of the Conway graph.

Write B(v)=|N(v)∩P| and N⁻(v)=|N(v)∩Q|=B(v)+4s(v)+2. Write a,b for the two ends of the unique Q-edge and g for their unique common neighbor. Each end sees three positive vertices, and every one of the other fifteen Q-sites sees exactly two. Their two positive triples have intersection of size at most one since a and b are adjacent. In case of intersection one, the common positive vertex is g; in case of disjoint triples they cover all six positive vertices, g is neutral (a negative third vertex gives another negative edge), and g has no positive neighbor. Indeed any positive neighbor of g belongs to one of the two triples and is then a second common neighbor of g and that end, in addition to the other end. Consequently in this case g sees exactly a and b among all negatives. In the other case g is positive with exactly six negative neighbors. Also each pair of positive vertices has two common neighbors: the Q-sites occupy exactly 2·C(3,2)+15=21 of the 30 positive-pair incidences. Exactly nine incidences are left at neutral vertices (nine distinct vertices when the additional known bound B(v)≤2 on neutral sites holds). Two vertices carrying the same positive pair are nonadjacent and have exactly those two common neighbors.

Separate the three nonhub sides of the triangle abg, S_v=N(v) minus its two other hubs, from the remaining remote vertices R. All sides have size 12 and are disjoint. Each side induces six disjoint edges: the neighborhood of any vertex induces a perfect matching, and the other two hubs are paired. Between each two sides is also a perfect matching: x on one side and the other hub are nonadjacent; besides the first hub their second common neighbor is uniquely on the other side. Every remote vertex sees exactly two on each side, hence eight in R. Each two nonmatched vertices on a given side have a unique common neighbor in R besides their hub, since no vertex of their own side or the other two sides can meet both. Mated vertices have no such common neighbor. Hence the 60 remote sites correspond bijectively to the 60 unordered nonmate pairs for each of the three sides separately.

The signed inventories of these four parts follow (entries are positive, negative, neutral), without any automorphism, support-rank, or orbit assumptions:

| g | S_a, S_b separately | S_g | R (60 sites) |
|---|---|---|---|
| neutral | (3,0,9) | (0,0,12) | (0,15,45) |
| positive | (2,0,10) | (0,4,8) | (1,11,48) |

For example when g is neutral, all fifteen nonendpoint negatives form an independent subset Q_R of the eight-regular remote graph. If H_i is the 12-by-60 0–1 incidence matrix between side i and R, M_R is remote adjacency, and P_a,P_b are the two positive triples on their respective sides, restriction of the signed equation to R gives

 (M_R+4I) 1_{Q_R} = 2·1 + H_a^T 1_{P_a} + H_b^T 1_{P_b}.

Each of these six positive vertices sees exactly five of Q_R (its sixth negative neighbor is its side's hub). This is not in itself a contradiction. The two inventories enable simultaneous exact pricing against other anchor charts.
