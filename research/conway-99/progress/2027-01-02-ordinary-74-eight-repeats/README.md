# Seventy-four ordinary axes need at least eight repeated squares

Zhang, Yongxian

In a putative SRG(99,14,1,2) of station rank 38 select **any 74** distinct ordinary 016 axes. Count unordered pairs within the selection: let Bₑ,Bₙ be the numbers of near and far light pairs sharing a square, and b₄ the number of pairs of absolute product four. Then

    K = Bₑ + Bₙ + b₄ ≥ 8.

No palette is prescribed. This is a lower bound on pair multiplicity, not eight geometrically distinct squares in general. In particular, in a family of size D≥74 one has 2701 K ≥ 8 binom(D,2) by averaging over 74-subsets, with K now taken over that family. If neither light nor heavy pairs occur then D≤73. The argument does not rely on eliminating the far pairs independently.

## The two graphs of errors

Let A be the adjacency matrix. For each selected axis let P,N be its two independent eight-site shore indicators. On its support each vertex has four neighbors on the opposite shore; off the support the number of neighbors in either shore is the same, called the height, and is 0,1 or 2. See the [ordinary exterior rules](../2026-12-31-ordinary-exterior-load-budget/). Write m for the support count vector and B for the sum of PPᵀ+NNᵀ. For each distinct nonadjacent pair x,y put q=B(x,y), the number of common shores, and set

    R(x,y) = max(q−1,0),       U(x,y) = [q=0].

On the diagonal and on edges both matrices vanish. The respective row sums r,u satisfy

    B = J−I−A + diag(m) + R−U,       u_x = 84−7m_x+r_x.

By the [same-shore rule](../2026-12-28-rank38-ordinary-016-cap142/), when q≥2 the two common neighbors of x,y lie in the opposite shore on all q axes. Applying the rule also to those two neighbors shows their multiplicity is exactly the same. The four sites form a physical alternating square. Thus R is a sum over such squares of the two diagonals, each with multiplicity q−1. By the [whole-palette square classification](../2026-12-31-ordinary-square-palette/), two axes on a square are either light or heavy, and each such pair occurs on exactly one square. Consequently

    K = Σ_square binom(q,2),       Σ_x r_x = 4 Σ_square (q−1) ≤ 4K,       r_x ≤ K.

For a set S write R[S] for the total edge multiplicity induced by S (each unordered edge once), and likewise for U. There is a useful **individual** identity R[N(x)]=r_x: each diagonal of a repeated square contributing to R inside the neighborhood N(x) has x on the other diagonal, since it has just two common neighbors.

## Two parity tests

Compute the diagonal of ABA over the integers. At x, the direct sum over all axes gives 12m_x+(Am)_x+4h₂(x), where h₂ counts off-support height-two occurrences. Indeed the support contribution per axis is 16 and an exterior contribution is twice the height squared. In the matrix formula for B, use A²+A=12I+2J. The same diagonal is 168+(Am)_x+2(R[N(x)]−U[N(x)]). Hence

    U[N(x)] ≡ r_x (mod 2).                                             (1)

Over the binary field we have A²=A, Am=0, and AP=AN for each axis. Thus ABA=0. Whenever m is even everywhere,

    A(R+U)A=0.                                                        (2)

Any nonempty binary word Y in the kernel of A has weight at least eight, and at eight it is independent and each vertex sees zero or two sites of Y. Indeed all degrees into Y are even, so with w=|Y| the sum of binom(d_Y,2) is at least 7w and equals 2 binom(w,2)−e(Y). Equality at eight gives the additional assertions.

## Reduction of K≤7

Suppose K≤7. Every m_x≤13. A site of multiplicity 13 requires r_x=7, so all seven pair occurrences are on distinct, doubly occupied squares through it. Two sites of multiplicity 13 must be adjacent: otherwise their common diagonal determines a unique square. There cannot be three since they would form a triangle on a square. Write j for the number of 13s. Since Σm=1184=12·99−4, at most 4+j vertices are below 12. The odd support of m is a binary kernel word of weight at most 4+2j. A 13 would force j=2 and weight eight, contrary to the adjacency just proved. Hence m is everywhere even and at most 12.

The low set T, on which m<12, consists of one 8 or two 10s. Write H for the other sites. Let τ=U[T], l=U[H] and r_T=Σ_{x∈T}r_x. Counting the degrees in U on both sides gives

    2l = Σ r_x − 28 − 2r_T + 2τ.

The sum of r is a multiple of four and at most 28, so it is 28. Thus K=7 and all repeated squares are doubly occupied. Both R and U are now simple and disjoint, and l=τ−r_T. If T has one site, U is a star of size 28. Its leaves have r=1 and do not see the center, contradicting (1). For two low sites x,y, if r_T=1 then τ=1 and l=0. The unique high endpoint of an R-edge from T has one U-edge to the *other* low vertex, since it can have at most one and misses the first in R. This high vertex is nonadjacent to both low vertices and has r=1, again contrary to (1).

It remains to treat two low sites x,y, both with r=0. Either τ=l=0 or τ=l=1. In the latter case call the two endpoints of the sole high U-edge special. For a high site i let f_i⊆{x,y} record its U-neighbors in T, and let s_i indicate special status. Its R-degree is |f_i|+s_i. Its degree in the high part of R+U is

    d_i=|f_i|+2s_i.

Call i active if d_i>0. Each low site has 14−τ high U-neighbors; put h equal to the number shared. This fixes the three nonempty flag sizes before separating the two special sites. Up to interchanging the low sites and the special sites, the latter flags, encoded by x=1,y=2, are 00,01,03,11,12,13 or 33 (two digits, one per special vertex). The case without a high U-edge and the seven with one, over all h with nonnegative sizes, yield 104 cases.

## A finite system of neighborhood counts

Make singleton groups for x,y and each special site, and ordinary groups by nonempty flag among the other high sites, omitting empty groups. For a vertex z record its group k (or −1 off all groups) and the numbers v_i of neighbors in each group, of size n_i. Use ordinary capacity, no loops, and total ≤14. A U-edge is a nonedge of the original graph. On the active high neighbors of z let X,Y count the flags containing x,y respectively, and let a,b be adjacency of z to x,y. The induced U count in (1) is exactly

    [both special sites seen] + τab + aX + bY.

The number of neighbors of z in the listed groups must permit r_z distinct R-edges among them, by R[N(z)]=r_z. For r_z=1,2,3 the lower bounds are 2,3,3 respectively.

For z seeing neither low site, (2) puts the binary vector (R+U)A e_z in the kernel of A. Count before any high-coordinate cancellations: set t equal to the sum of d_i over the active neighbors (here i indexes individual vertices), and

    w = t + (X mod 2) + (Y mod 2).

This is an upper bound on the weight. If w<8 the vector must vanish. Both low parities must be zero, t even, and there cannot be just one active neighbor. Moreover each of the t high contributions cancels in an even group at its receiving vertex. This costs at least t/2 pairs of sources with a common high target. Summed over these z the total cost is at most 2 Σ_{i∈H} binom(d_i,2), since any pair of sources has at most two common neighbors z in the physical graph.

Still assuming a=b=0, if r_z=1 then the vector is nonzero: on N(z) it is the odd-degree indicator of the single R-edge and possibly the distinct special U-edge. Thus w≥8. If r_z=2 and the two special sites are not both seen, that indicator comes from precisely two distinct R-edges. When they meet, a high cancellation already drops the actual weight by at least two; when disjoint, z sees four nonzero coordinates so actual weight eight is impossible. In either case w≥10 since all the weights here are even (each contributing column of R+U has even sum).

Finally sum over all 99 vertices. Each group occurs n_i times and Σ_z v_i=14n_i. For every i≤j,

    Σ_z (v_i(v_j−[i=j]) + [k=i] v_j) = 2 n_i(n_j−[i=j]).

This is the common-neighbor identity on ordered pairs, with their adjacency added back. For i<j the directed edge totals Σ[k=i]v_j and Σ[k=j]v_i agree. Include the upper bound on the cancellation cost as the last row.

The accompanying integer multipliers combine these equalities and the final upper bound (its multiplier is nonnegative). The coefficient on **every** possible local row is nonnegative, whereas the combined right side is strictly negative. Thus even a nonnegative real population is impossible in every case. The search for multipliers is not needed to check the result.

## Reproduction

Run `python3 -IB verify.py` with Python 3.10 or later. Only the standard library is needed. The verifier rebuilds all local possibilities and checks the exact integer inequalities from scratch, not a solver status.
