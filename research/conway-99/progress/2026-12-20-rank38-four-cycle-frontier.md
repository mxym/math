# The small equality frontier for every repaired square (rank 38)

Zhang, Yongxian · 2026-12-20

Use the 48-mark square-shell notation in the [universal four-cycle reduction](2026-12-20-rank38-universal-four-cycle-shell.md). All forms below are modulo 7; “disc” means discriminant of the nonsingular quotient, up to squares. The preliminary shell reduction is rank G48=10−k+rank Q and disc G48=(−1)^d disc Q up to squares, with k opposite hat links and d=2−k. None of the following assumes automorphisms.

Let Z be the 36-dimensional space of 40-site vectors summing to zero on each ten-site group. Its orthogonal complement W of group constants is nondegenerate. A denotes the restriction of the symmetric *form* 3I−H* to Z, n its nullity, K its radical, and B any nonsingular complement. On W the four eigenvalues of 3I−H* are −2,2,4,4, so K is also the entire 40-site 3-eigenspace. In the basis of the four group constants the form determinant is 10^4 (−64), a nonsquare. Thus disc(3I−H*)=−64 disc A up to squares.

In a missing opposite pair j,j+2, write t_j(x)=u_j·x, p_j(x)=(u_j−u_{j+2})·x where u_j is the indicator of the two singleton neighbours of that hat. The d forms p have independent restrictions to Z, for arbitrary actual hat assignments: in each group many positions are zero so any combination constant on the group is zero there, and the four group sums of p (respectively proportional to (−1,−1,1,1) and (1,−1,−1,1) if both present, up to ordering) are independent. Prior reduction gives Q the restriction of A+tᵀEt to ker p with E=[[1,2],[2,1]] for k=0, E=[4] for k=1, empty otherwise. Each det E is square in F7.

Put U=(t;p), L=U|K, U_B=U|B, M=diag(−E⁻¹,0)−U_B B⁻¹ U_Bᵀ. Define the symmetric (n+2d)-matrix S with four blocks 0,Lᵀ,L,M. Then

    rank G48=44−2d−n+rank S,      disc G48=(−1)^d disc A disc S.

Indeed in the bordered matrix [A,Uᵀ; U,diag(−E⁻¹,0)], elimination of B leaves S. Alternatively eliminate −E⁻¹ and then the d independent p forms together with a dual complement: the latter gives d hyperbolic planes and leaves Q. The product (−1)^d det(−E⁻¹) is a square, so disc Q=disc A disc S. The dimensions give the rank equation above. These operations do not invert the singular A.

Rank 38 therefore requires 2 rank L ≤ n+2d−6 (rank S≥2 rank L by congruence). If n equals its minimum 6−2d or exceeds it by only one, every missing hat has the sum of the two evaluations of **each** 3-eigenfunction equal to zero, because rank L=0 annihilates both t and p. At the minimum even M must be zero. G48 then has rank 38, so its nonsingular quotient equals the full 38-dimensional mod-7 ambient space with square discriminant. Consequently at minimum nullity disc(3I−H*) must be nonsquare for k=0, square for k=1, nonsquare for k=2. These are tests on the *repaired 40-site table independent of the chosen hat positions*, in addition to the explicit evaluation and M tests when positions are given.

Run `python3 2026-12-20-rank38-four-cycle-frontier.py 2026-12-20-rank38-four-cycle-frontier-control.json` (standard library). The k=0 control has exact positive-semidefinite real Grams of ranks 44/44, complete corner quotas, physical pair caps and n=2, but square repaired discriminant. Thus every shell giving that same H* is rejected, even before positions are chosen. The listed placement itself gives rank 44. This is not an example of a completed 99-graph, nor an exclusion of every k=0 square.