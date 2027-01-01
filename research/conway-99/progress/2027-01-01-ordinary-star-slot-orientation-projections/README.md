# Orienting extra-positive slots and deleting subsets of tips

Zhang, Yongxian

Fix a station and any selected family of m through ordinary 016 lines in a hypothetical station-rank-38 SRG(99,14,1,2), on any palette. Denote its active tips by V, with cardinality k and j complete mate pairs. Each block has four distinct tips, five full pairs and one private pair. Write H for the full graph on V, s for its number of edges, and H_n for the number of full edges of load n. Put P=Σ binom(n,2)H_n. A pair is private if it is the private pair of a block; it then occurs in no other block. G=binom(k,2)−j−s−m is the number of nonmate pairs unused by the blocks. These assertions and the two distinct additional positive slots, *one at each private endpoint*, are from the [ordinary full-pair theorem](../2027-01-01-ordinary-star-full-edge-23/README.md) and [hooked-cap flow](../2027-01-01-ordinary-hooked-cap-flow/README.md).

## A finite orientation test applying to every star

Let C be the graph on V of **nonmate nonfull** pairs; its edges are all private pairs and gaps. At a vertex t, let b_t,g_t be its private and gap counts, let e_t indicate an active mate, and set

    u_t=13−k+e_t,    r_t=max(0,b_t−u_t),    L=|E(C)|−Σ r_t.

Here u_t counts eligible unused receivers: the inactive mate, when present, is ineligible. The b_t positive slots sent from t are all distinct. A label on an active pair cannot already be full; its two endpoints cannot both send to it. At most u_t of the sends can go to unused receivers. Select any r_t of the actual remaining sends. They give a partial orientation of C, with tail counts exactly r_t, no edge used twice and L edges left over. L≥0; this statement does **not** say all the unselected slots are physically unfilled. In particular for every S⊆V,

    |E(C[S])| ≤ L+Σ_{S} r_t,
    |E(C[S])| ≤ Σ_{S}(b_t+g_t−r_t).

The first inequality charges an edge in S either to one of its tails or to the leftover stock. For the second, the r_t outgoing edges from S require distinct incident edges; their number is bounded by Σ_S(b_t+g_t)−|E(C[S])|. Both families give the same unmarked Hall test by taking complements. A tip with b_t=1 cannot send to its own private edge: the other private tip already belongs to the block whereas the receiver is exterior. Its only permissible active destinations are therefore gaps. In the Hall test one may prohibit this tail on that private edge. In particular, writing C_1 for the private edges joining two b=1 tips gives |C_1|≤L, and Σ_{b_t=1} r_t≤G. These are necessary conditions for real stars; the abstract orientation itself need not give a physical completion.

At k=12,j=5,m=23,s=37, all eleven eligible sends to either inactive tip occur and b_t≥1+e_t. Thus L=0, all 24 edges of C (23 private and one gap) receive one direction with tails r_t=b_t−1−e_t. The vertices with r=0 induce only full edges or physical mates. At k=13,j=6,m=23,s=38 all 84 far positive labels are covered: the one inactive tip receives all twelve eligible sends, b_t≥e_t, L=0, and the 34 edges of C are all oriented with tail counts b_t−e_t. If the one unmatched tip has b=1 its outgoing edge is a gap. Neither application asserts that its star exists.

## Exact deletion counts

For S⊆V retain *only* the blocks wholly in S. Count their number m_S, their distinct surviving full pairs s_S (using the same five marked pairs per retained block), and their collisions P_S. Some tips of S may become inactive, changing the mate-pair classification: apply geometric bounds only for the **actual** active set. With the convention that a binomial is zero for invalid choices, for 0≤h≤k,

    Σ_{|S|=h} m_S = binom(k−4,h−4)m,
    Σ_{|S|=h} P_S = binom(k−6,h−6)P,
    Σ_{|S|=h} s_S = Σ_n H_n Σ_{i=1}^n (−1)^(i+1) binom(n,i) binom(k−2−2i,h−2−2i).

The first two equations count a specified block and a specified colliding pair: no triple repeats, so two blocks counted in P meet in exactly their full pair and have union of size six. For a full pair of load n, the n disjoint pairs of other corners give n possible ways for its full label to survive. Inclusion-exclusion gives the last equation. For one deletion the last sum is (k−2)s−2H_1; for two it is binom(k−2,2)s−(2k−7)H_1−4H_2.

There is also an exact weighting before taking the sum. For a block B let w(B)=Σ over its five full edges of (n−1), its number of collision partners. After deleting t, the losses in m and s are respectively a_t (the number of blocks containing t) and c_t+v_t, where c_t is its degree in H and v_t the number of nonincident load-one edges in a block through t. The number lost in P is Σ_{B containing t} w(B) minus the sum of binom(n,2) over full edges incident to t. Indeed this last term is exactly the twice-counted pairs of deleted blocks. The identities count only these actual selected blocks, not all fields of an alternative rooted graph.

Run the standard-library regression with `python3 -IB verify.py`; the physical proof is the counting argument above.
