# One plane is impossible in the opposite 24 points

Keep all assumptions of [the physical companion result](https://github.com/mxym/math/tree/5ac28b07ebac63fdd231ca894d4d89dc2c977dd3/research/theory-2026-12-13/sidon12-size76-q0-40-physical-companions), in particular the size-76 Sidon hypothesis in binary dimension twelve, width at most 45, g nonzero, polar rank ten, q(a)=0, split 36+40, projected 40-side rank two, signed λ=0, and cell sizes (12,12,12,4). We exclude D_A=1 and likewise D_B=1. With the earlier zero-plane obstruction both counts are at least two. This is not an exclusion of the profile.

## 1. A graph with prescribed degrees

Work in the nine-dimensional cut T=B∪C opposite P∪A. Write the two cells by their E coordinates; the remaining bit distinguishes them. They have size 12 and sum zero individually. Let F be the Walsh transform of T and J the normalized inverse transform of γ=(−1)^(F/4). The exponent is quadratic by even evaluation weights, and γ is constant in the last bit since the separate cell transforms are divisible by four. Hence J is supported in the eight-space E, where its values are the normalized inverse transform of the corresponding sign in eight variables. Both cells span E affinely: for any nonzero t of E*, the sum and difference of their two Walsh values at t are bounded by eight by the anti-radical cut.

Suppose D_A=1. Then D_A=2+16J(0) gives J(0)=−1/16, so the sign in eight variables has polar rank eight. Completing the square gives

    J(x)=−(−1)^q*(x)/16   for x in E,

where q* is a quadratic vanishing at zero with nondegenerate polar form. Indeed if γ(t)=(−1)^q(t), write t·x as the polar pairing of t with z(x) under q. This defines an invertible linear z, and translating t by z(x) gives q*(x)=q(z(x))+q(0). The q in this calculation is the cut exponent, not the ambient second bit.

As F³=(40+24γ)F+24·512 δ₀, valid by the cut bound and F(0)=24, inversion and removal of 70 repeated-index triples give at every point x of T

    1+d(x)=4 ∑_{y in T} J(x+y),

where d(x) is the number of planes of T through x. Only y in the same cell contribute. On either cell with E coordinates b_i make a simple graph with adjacency matrix N by putting an edge at i≠j if J(b_i+b_j)<0. Thus q*(b_i+b_j)=1+N_ij for distinct i,j in binary arithmetic. The diagonal in the signed row sum is negative. A vertex of graph degree m has row sum 10−2m after multiplication by 16, so m=3−2d(x). Exactly the points on the unique plane have degree one; the others have degree three.

## 2. Rank and quadratic tests on the even words

On the space D of binary even-weight words of length twelve the map

    f(c)=∑ c_i b_i

is onto E by affine spanning. Its kernel K has dimension three and is the affine-dependency code. It includes the all-ones word 1 by the cell sum. For every c in D, the explicit pullback is

    Q(c) = q*(f(c)) = ∑_{i<j} c_i c_j (1+N_ij)
         = wt(c)/2 + (number of edges induced on supp(c))  mod 2.

For the middle equality expand the quadratic on each pair sum. Each single-point term appears wt(c)−1 times on its support, and each pairwise polar term appears once. The polar form of Q on D has matrix I+N there, since the all-ones matrix vanishes on even words. Because f is onto and the polar of q* is nondegenerate, c is in K **if and only if** it is in the polar radical, equivalently

    c in D,    (I+N)c is either 0 or 1.

Here the two vectors on the right form D^⊥. In particular the form on D/⟨1⟩ has radical K/⟨1⟩ of dimension two and rank eight. In addition Q must vanish on all of K, since q*(0)=0. The polar test alone does not imply this.

## 3. Placement of the plane

The last bit forces an even number from each cell, so the plane is either internal or split 2+2; 3+1 is impossible.

If internal, use that cell as the graph. Its indicator c of the four points belongs to K. The vector (I+N)c cannot be 1, because then each of the eight outside vertices would need a neighbor among four degree-one vertices. If it is zero, each of the four vertices has its only neighbor inside the plane. This gives an isolated edge whose two-point indicator belongs to K, impossible for distinct points.

If split, take B as the graph (either cell works). There are two vertices of degree one and ten of degree three. The kernel K has no word of weight two or four since the cell has no repeated points and no internal plane. Since 1 is in K, the six words other than 0 and 1 must all have weight six.

## 4. Small exhaustive check

Run `python3 -BS check_one_plane.py` with assertions enabled. The graphs are a covering list, **not** a count of isomorphism types. Start with degree classes {0,1} and {2,…,11}. At each step the unprocessed vertices are partitioned by original degree and identical adjacency to processed vertices. Fix the next vertex as the first of the first class. For each remaining class, try every possible count of neighbors there, taking exactly that many initial vertices of the class, and split it into the neighbors followed by the others. The chosen vertex has its required total degree and no saturated vertex receives another edge.

This covers all graphs up to relabeling: within each current class one may move the chosen neighbors to the front without changing earlier edges or degrees. The future edges are transported by that same permutation, and are still unrestricted. Induction on the number of processed vertices proves the claim. The graph tests are permutation invariant; no assertion equating physically marked arrangements is needed. No condition on the other cell or on the adjacency of the two low-degree vertices is imposed.

The program computes (I+N)c on all 2,048 even words using the basis e_i+e_11 for i<11. It lists every graph reaching the last test, its kernel and the exact violating words. Graph rows and words are decimal bit masks with position zero as low bit.

    generated                                           576
    polar radical of size eight on D                    393
    only weights 0,6,12 in that radical                   13
    Q vanishes there                                       0

In fact each of the thirteen fails on four words. This disposes of the mixed case and concludes the obstruction.
