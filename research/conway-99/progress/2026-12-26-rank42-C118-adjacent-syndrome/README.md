# An odd-degree syndrome eliminates the adjacent silent-root case on both tight mixtures

Zhang, Yongxian

Consider the [two tight C mixtures](https://github.com/mxym/math/commit/af240c3c9ade8f089c14940cfc08a98980353fb0) on the selected N412, E=C=212, u=34, m=1, r=7, e=118, T=2 face. Here S has 35 vertices, nine of induced degree six and 26 of degree seven. The two mixtures have (squares, edges across degree classes) equal to (161,44) and (162,36).

**The two silent norm-one centers cannot be adjacent in either mixture.** Thus the entire previously retained 249-board adjacent class is excluded. There remain at most the 323 nonadjacent signed plane boards on these mixtures, not 323 entire graph candidates. This neither excludes the nonadjacent case nor covers other mixtures or the full rank.

Suppose the centers a,b are adjacent. Set X=N_S(a)−{b}, Y=N_S(b)−{a}; each has six points. The cited theorem proves that each center is in no internal triangle and has no nonneighbor with precisely one common neighbor in S. Thus X and Y are disjoint independent sets. For x in X the pair x,b is nonadjacent, already with common neighbor a; it must have exactly one more in Y (globally nonadjacent vertices have just two common neighbors). Symmetrically the edges between X and Y form a perfect matching. Write Q={a,b}∪X∪Y. Any w outside Q has 0 or 2 neighbors in X and independently 0 or 2 in Y, by the same common-neighbor rule at a,b. So for B=A[S] we have, over the field with two elements,

    B 1_Q = e_a+e_b.

Indeed the two centers have seven neighbors in Q, each point of X∪Y has two, and every other point has an even number.

The cited theorem constructs a signed-unit −4 eigenvector V supported on S, supported on exactly two vertices p,t of Q and all but one vertex z outside Q. In particular its mod-two reduction v satisfies Bv=0, and

    1_S = v + 1_Q + e_p+e_t+e_z  (mod 2).

Multiplying by B gives the parity vector of all 35 induced degrees:

    B 1_S = e_a+e_b+B(e_p+e_t+e_z)  (mod 2).

Its Hamming weight is at most 2+d_S(p)+d_S(t)+d_S(z)≤23 by the triangle inequality. But precisely **26** degrees are odd. This contradiction needs no color enumeration or floating-point computation.

The same argument in any graph with such a binary kernel word and such Q gives a general sparse-syndrome test: if Z is the symmetric difference of its support with S−Q, the number of odd degrees is at most wt(B1_Q)+∑_{z∈Z} d_S(z). The proof only uses support parity; in the application the real eigenvector and its exact support come from the cited physical theorem.

Run `python3 -I -B verify.py` for the finite degree/support checks.