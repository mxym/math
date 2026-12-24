# Twenty-two-dimensional rooted Gram and ternary nullity at most three

Zhang, Yongxian

**Scope.** For every actual 22-point Hoffman coclique C in an SRG(99,14,1,2), its 77 exterior neighborhoods determine a 22-dimensional root projection for all other actual Hoffman hosts with the native intersection properties below. Under the no-Fano hypothesis, the ternary nullity of the 22-by-77 neighborhood incidence matrix is at most three. The rank and ternary nullity constrain actual physical coordinates; they do not exclude the graph or the [forced mutually-eight eight-host family](2026-12-24-M48-Y4-K4-eight-high-clique.md).

**The exterior eigenspace.** Order the vertices as the 22 in C followed by the 77 outside. Let B_{ix}=1 if i in C is adjacent to the exterior vertex x. In this order the SRG adjacency matrix is the block matrix with blocks 0,B,Bᵀ,K. Each B row has 14 ones and each column four, since C is a Hoffman coclique. The 77 columns are distinct four-subsets, and each pair of C sites lies in exactly two columns. Distinct columns meet in at most two sites by the SRG common-neighbor counts. Thus the columns are a simple 2-(22,4,2) design.

The identities from A²=12Id−A+2J give BBᵀ=12Id+2J, KBᵀ=2J−Bᵀ, K²+BᵀB=12Id−K+2J. In particular rank_R B=22. K has eigenvalue 10 on the exterior constant and −1 on the other 21 dimensions of the B row space. Its complementary 55-dimensional ker B has eigenvalues 3,−4 by the third identity. As K has zero trace, its −4 multiplicity on ker B is exactly 22, and its 3 multiplicity 33.

**A common 22-dimensional Gram.** For another native 22-host D, let U_D=D∩C, V_D=D outside C, and a=|U_D|, either 1 or 8. The physical identity B1_{V_D}=4(1−1_{U_D}) determines its projection off the row space. Put t_D=Bᵀ1_{U_D}, and define on the 77 exterior sites

    w_D = 3·1_{V_D} + t_D − d·1,   d=1 if a=1, and d=2 if a=8.

Indeed w_D=3·proj_{ker B}(1_{V_D}) since (BBᵀ)⁻¹=(Id−J/28)/12. The exterior part of A1_D=4(1−1_D) implies K w_D=−4w_D by projection. Extending w_D by zeros on C therefore gives a true integral neutral −4 field on 99 sites.

Let E be another host, b=|C∩E|, k=|D∩E|, t=|C∩D∩E|. The normalized Gram entry is

    (w_D·w_E)/21 = [21(k−t)−28(22−a−b+t)+(22−a)(22−b)]/49.

All norms are two (a=8) or six (a=1) in this normalization. For two high hosts (a=b=8) the off-diagonal value is one precisely for (k,t)=(8,3) or (1,0), and zero for (8,4) or (1,1): the native triple intersection in the pairwise-eight case is three or four. For one high and one low the values are −2,−1,1,2; for two lows they are −3,−2,0,1 (each is a list of necessary values, not a realization assertion). Thus the entire rooted 47-host Gram is integral, positive semidefinite, and has real rank at most 22. In particular the high-only Gram has the form 2Id+L for a simple graph L; its vectors are norm-two roots in a positive definite even integral lattice in dimension at most 22.

On the specified four-high K4 face, for a fixed original C at most 2 one-small, 9 two-small (three large-pair channels of at most three each), 3 three-small, and 1 four-small outsider can have small intersection with C; the other three old sets are all high. Hence C has at least 32 high partners, or at least 35 when the complementary-double edge mask is empty. The eigenvalue −2 of L consequently has multiplicity at least 10 or 13, respectively. In an eight-family of mutual large intersections, the link on the other seven at each chosen C uses edges exactly at triple intersections of size three; the eight links must all come from the *same* triple-coloring. The numerical lower bounds on high partners apply to each of the original four when used as center, not automatically to the four new hosts.

**Classifying the ternary words.** Let V=ker_{F3}(Bᵀ). For z∈V, represent its nonzero coordinates by +1 and −1, with counts a,b, c=22−a−b; negate if necessary so a≥b. Every four-block has coordinate sum zero modulo three. Its sign multiset must be one of 0000, 00+−, 0+++, 0---, or ++--. Write the numbers of these five types F,X,Y,Z,W. Counting the 14 incidences per site and the two incidences per pair gives

    F+X+Y+Z+W=77,
    X+3Y+2W=14a,      X+3Z+2W=14b,
    3Y+W=2·binom(a,2),   3Z+W=2·binom(b,2),   X+4W=2ab,
    2X+3Y=2ac,        2X+3Z=2bc,             6F+X=2·binom(c,2).

Also 14(a−b)≡0 mod 3. The [short integer checker](2026-12-24-M48-Y4-K4-22-local-root-code.py) enumerates 0≤a≤22, 0≤b≤a and 0≤W≤77, deriving F,X,Y,Z from the pair rows. The complete nonzero table is:

| (a,b,c) | (F,X,Y,Z,W) |
|---|---|
| (6,6,10) | (7,48,8,8,6) |
| (9,6,7) | (1,36,18,4,18) |
| (15,0,7) | (7,0,70,0,0) |

For the last row take P the seven zeros in C and Q the seven exterior vertices whose four-blocks are contained in P. Every pair of P sites occurs twice in those seven blocks: the other blocks have only one P site. Thus each P site occurs four times and these seven four-subsets form a symmetric 2-(7,4,2) design; every two distinct blocks meet in exactly two P sites. For completeness their square incidence M satisfies MMᵀ=2Id+2J and M is invertible and four-regular; hence MᵀM=M⁻¹(MMᵀ)M=2Id+2J. The seven Q vertices therefore cannot be adjacent, since any adjacent pair in the SRG has only one common neighbor. Both P and Q are independent, and the bipartite incidences are four-regular. The signed vector 1_P−1_Q is orthogonal to constants, has squared norm 14, and its Rayleigh quotient for A is −4. It is consequently a true neutral norm-14 field, equivalently the forbidden Fano configuration in the no-Fano case (the seven complements of its blocks form the Fano plane). This rules out the entire last row.

**The dimension bound without a rank search.** Write k=dim_F3 V and m_v for the number of occurrences of v among the 22 columns of any k-by-22 generator of V; m_0 counts zero columns. For a∈F3^k, put S(a)=Σ_v m_v ω^{a·v}, where ω is a primitive cube root of unity. Let A12,A15 count the actual nonzero codewords of those weights, so A12+A15=3^k−1. The two surviving sign distributions give S(a)=4 in the weight-12 case, and S(a)=−1/2±(3√3/2)i in the weight-15 case; the latter pair has squared modulus 7. S(0)=22. Character orthogonality at zero, with conjugate terms paired, gives

    3^k m_0 = 22+4A12−A15/2,
    9(A12+5) = (2m_0+1)·3^k.

Parseval then gives

    3^k Σ_v m_v² = 484+16A12+7A15 = 432+(8+2m_0)·3^k.

The left-hand multiplicity sum Σ_v m_v² is an integer. Hence 3^k divides 432=16·27, so **k≤3** (and rank_F3 B≥19). There are at most 13 nonzero projective words on each physical C. For k=3 the only possible (m_0,A12,A15) are (1,4,22), (2,10,16), (3,16,10): m_0=4 would demand five coincident-column pairs although four zero columns alone give six.

**Application to integral root relations.** For a relation Σα_D w_D=0 supported on the high partners, let z=Σα_D 1_{U_D}−2(Σα_D)·1_C. Since Bᵀ1_C=4·1, reduction of the physical relation modulo three gives Bᵀz=0 mod 3. In particular any balanced relation gives the actual word Σα_D 1_{U_D}. An induced four-cycle 1,2,3,4 in the high-root link satisfies w_1−w_2+w_3−w_4=0, because its unnormalized Gram is 21·(2Id+A_cycle). If its four hosts themselves meet pairwise in eight, the diagonal pairs have C-triple size four, and the four cross pairs have size three. The corresponding signed sum of their four U-indicators has coordinate range [−2,2], ordinary sum zero and squared norm 32+2(4+4−4·3)=24. It is nonzero even modulo three, and must have weight 12 or 15 of the types above. Distinct cycles are *not* asserted to give distinct projective words. It remains to determine whether relations of the eight genuine link systems can coexist.

The root projection needs no no-Fano assumption beyond the stated native host angles; the ternary dimension bound does use no-Fano. A necessary link or ternary population is not a Conway graph.
