# A physical two-edge elbow at a balanced triple of 333 residues

Zhang, Yongxian

Rank-38 terminal six face; the proof only needs absence of genuine unit 024, the neutral unit floor 14, and the centered residue identities used below. Choose three actual 333 carriers X,Y,Z whose centered original residues x,y,z (residues of their negative indicators) are distinct and sum to zero. A 333 carrier is a 33-set inducing degree 2 and met six times by every outside vertex. Each of x,y,z has norm 1 mod 7, so their pairwise products are 3 mod 7. The dot of two charge-three residues is the physical overlap minus 18 mod 7. In particular all three pairwise overlaps are multiples of seven.

Use the [coclique-pair graph and stationary neighbor table](2026-12-22-rank-free-333-intersection-eleven-mantel.md). Suppose some actual 333 carrier Q is adjacent there to both X and Y. Our claim is precise: Q has a union of cycle components of total order exactly NINE. The two coclique pairs of these edges have a rigid 3/2/1/1 intersection table. This does not exclude the remaining nine-point case or a pair of adjacencies spread across opposite Q carriers.

For Q-X, put A=Q minus X, B=X minus Q, and I the common eleven-set of the two actual 22-cocliques C=A union I, D=B union I; vertices outside Q partition into I (11), B (11), O (44). Use primes for Q-Y. In Q the complementary 22 points induce a matching. Each A vertex sees two matching endpoints, and each matching vertex sees one A and its mate. All cycles of Q therefore have length a multiple of three, with A exactly one of their three phases. The unprimed and primed phases are identical or disjoint on each full cycle. Write k=|A intersection A'|, l=|B intersection B'|, i=|I intersection I'|, j=|I intersection B'|, j'=|B intersection I'|. In particular the cycles on which the phase agrees have total order 3k.

The overlap |X intersection Y|=11+k+l is a multiple of seven. Values 28 and 21 would yield a neutral unit of cost 10 and 24, respectively (the physical difference of the two negative indicators); the former violates the universal neutral floor, the latter the face hypothesis. Thus |X intersection Y|=14 and k+l=3.

Let M be graph adjacency. The stationary row table gives d_A=0 on A, 1 on Q minus A, and 2(1+1_B−1_I) off Q. On Q, M_Q 1_A=1_Q−1_A, so e(A,A')=11−k (one neighbor in the other phase on each changed site). The M² identity gives sum_v d_A(v)d_A'(v)=12k−(11−k)+242. On Q the sum is 11+k. Hence
    i+l−j−j'=3k−11.

The outside eight-neighbor row of a vertex in I consists entirely of O. A vertex in O outside Q has exactly two of its outside neighbors in I. It follows that between I intersection O' and O intersection I' the graph is 2-regular on both sides, making their sizes equal. As |I|=|I'|, this forces j=j'. This step uses actual physical graph adjacency, not just signed residual coefficients.

Write q for the centered Q carrier residue. Since |Q intersection X|=|Q intersection Y|=22, q.x=q.y=4. The centered residues of the negative indicators of C and D are x+2q and 2x+q (mod 7), respectively. To verify with no gluing convention ambiguity, write Q0=−1_Q, X0=−1_X, C0=−1_C, D0=−1_D. With the station sum D_A=(3I−M)1_A the row table gives exactly 2C0=2X0−3Q0−2*1−D_A and D0−C0=X0−Q0. Stations and constants have zero original centered residue. The same formula holds with y. Centered products of charge-two indicators equal their overlap minus 8 modulo seven. Therefore
    |C intersection C'|=k+i ≡3 mod 7,
    |D intersection D'|=l+i+2j ≡2 mod 7,
    |C intersection D'|=|D intersection C'|=i+j ≡1 mod 7.
The first two pairs are distinct by nonzero residual difference. Any distinct 22-cocliques have difference size at least 7: their two disjoint difference sets of size d span a 4-regular bipartite graph, hence 6d≤2*binom(d,2) by the codegree bound. Thus their intersections are at most 15. Write k+i=t, so t=3 or 10. Elimination gives |D intersection D'|=17−5k+2i=17+2t−7k, which must be 2 or 9. Since 0≤k≤3 this forces t=3 and k=2 or 3. Also 2j=i+l+11−3k=17−5k, so k is odd. Consequently k=3 and i=l=0, j=j'=1, as claimed. Realizing either a choice of representatives or a scalar endpoint has not been proved.

In the final case the outside contingency table with row and column labels I,B,O is
    [0,1,10]; [1,0,10]; [10,10,24].
The two mixed-singleton physical vertices are both in D intersection D'; the common A phase has exactly three sites. These are useful seeds for checking the last nine-site configuration. The reduced first- and second-moment row model has an integer feasible point, so these moments alone cannot be cited as a contradiction.