# Repeated 018 slots of difference norm 22: all fourteen root-parent equations

Zhang, Yongxian

This is rank-free and assumes no missing field. Use the [norm-22 equality and inverse](https://github.com/mxym/math/commit/9f9132db5b9b66960ab7e454562da1a9de362627). Orient the actual 022 line w=f−g once. The slot root p is blind for w. Each of its 84 far sites has two unique parents in N(p), necessarily not mates, and every nonmate pair occurs once. The 22 sites of w therefore give a simple graph L on the 14 parents. Color each L-edge by the value ±1 at the represented far site. L avoids the fixed seven mate edges M on N(p). Each parent i has h_i incident edges of each color. In matrix formulas L and M denote adjacency matrices.

For each realized slot Q, all six parent pairs within Q occur as actual far stations. The two pairs carrying a +1 of w are private f positives, the two −1 pairs are private g positives, and the remaining two actual stations are the shared positives besides p. Thus Q induces four edges in L. Each signed w-site touching Q is positive in its unique summand and each signed site not touching Q is negative there; the assignments are fixed by w=f−g. At all remaining stations there is no freedom: p and the two zero pairs are common positives, Q are the common negatives. This recovers the whole pair.

Let q=1_Q and let 1 mean the fourteen-component ones vector. Then for every actual Q,

    (L−I−M) q = h−1.

On i∈Q, its four opposite neighbors in f include p and as many of the two shared extra positives as there are zero pairs within Q through i. If this number is c, then h_i=3−c and (Lq)_i=3−c; the mate of i is not in Q. On i∉Q, f and g are zero and p is a common positive neighbor. Neither other shared positive can touch i, since both of that far site's parents are in Q. Among common negatives, precisely the mate of i can be adjacent. The other positive f-neighbors of i are the + colored L-edges from i into Q; the other negative f-neighbors are the − colored L-edges from i *outside* Q. Equating these two total signed-neighbor counts proves 1+(L_+q)_i=(Mq)_i+h_i−(L_-q)_i. This proves the displayed equation on all fourteen parents.

For two realized choices Q,R at the same p and w put n=|Q∩R|, m=qᵀM1_R. This is the number of physical mate pairs with one endpoint in Q∖R and one in R∖Q. It does not double count: the common vertices' mates lie in neither set. Then

    f_Q·f_R=4+2n+C(n,2)+m,       f_Q·g_R=f_Q·f_R−11.

Indeed e_L(Q)=e_L(R)=4, hence Σ_{i∈Q}h_i=8. Multiplying the full parent equation for R by q gives qᵀL1_R=4+n+m. Let A=Q∩R; every vertex of A has total L-degree 2h_i, exactly h_i into Q and h_i into R. It follows that the number of edges from A to the outside of Q∪R equals 2e_L(A). In counting the L-edges touched by both Q and R, qᵀL1_R counts each edge internal to A twice and misses the edges from A to the outside, so their correct number is 4+n+m+e_L(A). Both Q and R touch exactly 12 of the 22 edges. Write d=8−n−m−e_L(A) for the number newly touched by R. There are k=C(n,2)−e_L(A) common zero pairs. The four-shell sign list gives (f_Q+g_Q)·(f_R+g_R)=22−4d+4(1+n+k). Each midpoint is perpendicular to w, of norm 22, giving f_Q·f_R=12+n+k−d and the claimed identity.

As f_Q and g_R share p as a positive, their sum has a double. Its squared norm is 14+2(f_Q·f_R), at least 26 by the all-rank unit property through norm 24. Distinct 018 fields have product at most ten. Thus 6≤4+2n+C(n,2)+m≤10, in particular n≤2, n=0 implies m≥2, and n=2 implies m≤1. The difference f_Q−f_R is unit: signs are fixed on w, on the root star, and on the possible positive zero pairs away from the star. If true 016 is absent then n=2 forces m=0 and an actual true 018 difference. These are common-pivot conditions; no claim here equates different blind roots.