# The two residual projections on the seventy Fano bright vertices

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2). Fix an actual Fano field with 14-point support S, 15 independent blind points W and 70 bright points L. Each bright point y has one neighbor on each shore of S (indicator a_y) and three in W (indicator b_y). The Fano incidence on S is the symmetric 2-(7,4,2) bipartite graph. Write C=A[L,L]. For y,z in L, put c_yz=a_y·a_z, q_yz=a_yᵀ A[S,S] a_z and l_yz=b_y·b_z. Throughout J is an all-ones matrix, including its diagonal.

On the 70 actual vertices, the following are orthogonal projections of ranks 16 and 27 respectively:
~~~
P− = (63I −21C +12J −9c −3q −7l)/147,
P+ = (112I +28C − J −8c +2q −7l)/196.
~~~
They project onto the −4 and +3 eigenspaces of the original graph consisting of vectors which vanish on S∪W. In particular the two integer numerators square to 147 and 196 times themselves respectively, and their product in either order is zero. These are real projections at every rank of the station matrix over finite fields.

**Derivation using only adjacency.** Let U,V have the a_y and b_y as columns. The blocks Uᵀ and Vᵀ join L to S and W. The restriction of A²=12I+2J−A gives
~~~
C² = 12I+2J−C−UᵀU−VᵀV,
CUᵀ = 2J−Uᵀ(I+A[S,S]),        CVᵀ=2J−Vᵀ.
~~~
The ordinary Fano partition gives degree nine on L. Every point of S lies outside W and is nonadjacent to every W point, so UVᵀ=2J. Likewise VVᵀ=12I+2J. For opposite shores on S the bright-pair multiplicity is 2−A_ij, and the same-shore blocks of UUᵀ are 10I. On S, its signed Fano direction is killed by Uᵀ. The 12 directions with zero sum on each shore have A[S,S]-eigenvalues ±√2, six of each, since the square on each shore is 2I+2J. On them UUᵀ=10I−A[S,S], hence Uᵀ is injective. Thus the constants, the images of those twelve directions and the 14 zero-sum W directions are mutually orthogonal, of total dimension 27. Their C eigenvalues are 9, −1∓√2 and −1, respectively. On the complementary 43-space the first identity gives C²+C−12I=0. Its eigenvectors extend by zero to actual global −4 or +3 eigenvectors. Trace zero of C gives multiplicities 16 and 27.

For an explicit check on the 43-space, U and V kill it, so the two numerators act there as 63I−21C and 112I+28C. On Uᵀx with A[S,S]x=t x, t=±√2, the four operators C,c,q,l act as −1−t, 10−t, t(10−t), 0. On Vᵀx for x of zero sum they act as −1,0,0,12. On constants they act as 9,20,80,42. Substitution verifies both vanish on all 27 complementary directions. In particular no extra eigenvalue or unproved independence is hidden in these formulas.

**Concrete price for a single mixed path.** Let d be an ordinary 016 with an aligned four-site path on S. By [the blind-edge classification](../2027-01-02-mixed-path-four-blind-edge/), W contains exactly two d-support sites u,v, one of each sign; orient d(u)=+1. Set x=d|S. It consists of two positive and two negative sites, with three edges between them. The restriction d_L has ten occupied sites. Define R=P−d_L, extended by zero outside L. Its exact residual norm and entries are
~~~
||R||² = 64/21,
21R_y = 21d_y + 3 a_yᵀ(3I+A[S,S])x + 7(1_{y~u}−1_{y~v}).
~~~
For detail, the full −4 projector is K/63 with K=27I−9A+J. Project d out of the span of the site projections indexed by S∪W. Its trace there has zero sum on each of the two blocks. The W-zero-sum block is 27I, so the W part costs 63(2/27)=14/3 in squared norm. On S's 12-dimensional part the inverse of K is (3I+A[S,S])/63. Along the signed Fano direction its eigenvalue is 1/63 instead of −1/63 from this polynomial, adding 2·16/14 to the expense. The S part costs xᵀ(3I+A[S,S])x+2·16/14=58/7. Subtraction from d²=16 gives 64/21. At a bright site the crossed signed-Fano correction is zero since a_y sees both signs once; the crossed W and S terms give the displayed entries. Thus if w_y=21R_y and B is the integer numerator 147P−, then **64B−7wwᵀ is positive semidefinite** on all selected bright sites. The positive-eigenspace projection annihilates w (P₊ w=0). No experimental classification of single paths is needed or claimed.
