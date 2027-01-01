# A linear cost for fully matched 339 frames from a single receipt

Zhang, Yongxian

Work at station rank 38 with no ordinary 016 and no genuine 026, 121 or 230. Assume also the two original stocks T=H=0 (no original genuine 123 or original Hoffman indicator). The counts below are original, not counts in the union of all residue classes. We bound the number B₆ of **unordered** double-fully-matched reciprocal pairs. No exclusion of a complete palette is asserted.

Use the [original 137 deficit](../2027-01-01-native137-double-defect/) notation. Among the I genuine 339s with three independent positives, let g_j count those with exactly j missing positive pairs, j=1,2,3. A positive pair is missing if it has no common zero neighbor of that field. Among the Q singly negative-double 339s let q count those whose two positive singles form a missing pair. Thus M=g₁+2g₂+3g₃+q. Let d be the total loss of positive matching edges in the 236 account and Δ the 137 surplus, so that Δ≥d. Then
~~~
 B₆ ≤ 2M + 2q ≤ 2M + 2Q,
 I ≤ 2d + g₁ + 3g₂ + 7g₃ + 4q,
 3I + 11g₁ + 12g₂ + 2q ≤ 13d ≤ 13Δ.
~~~
These are simultaneous necessary conditions. The first is a **linear** bound in the missing-pair counts; for small populations the pairwise collision bound can still be better. They are not additive charges to the earlier quadratic bank.

## From one field to a bounded number of frames

Use the [six-cap construction](../2027-01-01-native339-692-excluded/) and [seven-board reduction](../2027-01-02-native339-seven-frames/). Each frame has two partial blocks on four distinct triangle groups. Count the four receipts incident to these blocks, even if some of the other two receipts also have missing pairs. For one such receipt Z denote its triangle by A and orient the neutral 042 field W so that Z = D 1_A − W, where D is three times the identity minus adjacency. A is on the positive shore of W. Let y be the opposite cycle root and B the negative triangle at y. These symbols are local; the orientation works equally for a receipt from the other color.

The necessary facts from the cited construction are:

* The opposite block A:B consists of a matching between their two pairs of tips, with **neither** root incident to a cross edge. Thus Z vanishes on A, is +1 at y and is zero at the two other vertices of B.
* The partial block at A gives a missing positive pair of Z with one endpoint y.
* For fixed W and y at most one frame can occur: different cycles on the same unoriented W are vertex-disjoint, and the cycle and W determine the unordered pair, by the [reverse cycle theorem](../2027-01-01-042-reverse-cycle-fiber/).

Fix Z. For a positive single y belonging to a missing pair, let b_y be the number of edges induced by its Z-zero neighbors. These are the only choices for the two tips of B. If Z is genuine, write m_y for the number of missing pairs at y. Its four zero neighbors follow from the field equation (its ten other neighbors are negative). At m_y=2 we have b_y≤2 because the neighborhood of any vertex is a matching. At m_y=1 the third positive has a zero common neighbor with y. That neighbor cannot be in a zero-neighbor edge: in the 236 field Z−d_y, with d_y the column of D at y, it is positive and already adjacent to that third positive, and the positive singles induce a matching. Thus b_y≤1 here. In sum, b_y≤m_y, giving at most 2j choices of (y,B) for a field counted in g_j. In the singly negative-double case the double is adjacent to both positive singles. Each has five zero neighbors by the field equation, so there are at most four choices of (y,B) for a field counted in q. We never designate an endpoint without a missing pair.

Fix such a B and order its two tips u,v by any fixed physical vertex order. Each is Z-zero and sees the positive y. If Z has a negative double it cannot be adjacent to u: it is a neighbor of y and the edge yu already has its common neighbor v. Thus if u sees s positive singles, it sees exactly 6+s negative singles, since the neighbor sum of a zero of a 339 is −6. It has 8−2s≤6 zero neighbors, **one** of which is v.

The vertex t of A matched to u is therefore one of at most **five** other zero neighbors. It cannot meet v. The other matched vertex of A must be a common neighbor of t,v different from u. There is at most one such vertex by the nonadjacent codegree two. Finally the edge of the two matched vertices of A has a unique common neighbor, so it fixes the whole triangle A. The same injection applies starting from v. A choice of A recovers W = D 1_A − Z, and hence at most one frame when y is its opposite cycle root.

## Why five choices spend the whole local budget

Suppose for one B there are five possible triangles A as above. This argument needs only a Z-zero triangle A meeting B in a two-edge matching between the two tips u,v and two vertices of A, with y missing A. Both u and v have exactly six zero neighbors; in particular neither sees a positive other than y. The matching endpoints on the A side are all distinct across the five choices: on each side this follows from the injection just proved, and no vertex can meet both u and v except y.

Set X=D 1_B − Z. It has charge zero and squared norm 39+39−2·25=28: indeed Z has sum one on B and Z·D 1_B = 7+3·6. On B, X has values 0,1,1 at y,u,v. Outside B, D 1_B is zero or −1. No other positive of Z touches B, and a possible negative double touches y. Hence X is genuine. Its negative shore contains five vertex-disjoint edges, one between the two matching endpoints of each A.

For completeness every genuine 028 has at most five edges on each shore. Both shores have size 14 and the same internal edge count e, by the field equation. A site of internal degree t sees 4+t sites on the opposite shore. Count pairs of positive sites at all common neighbors. The total is 182−e; the 14 negatives already account for at least 84+8e since binom(4+t,2)≥6+4t. The 71 zero sites have total positive degree 140−4e and account for at least 69−4e further pairs, by binom(t,2)≥t−1. Thus 5e≤29.

There can now be no second edge among the Z-zero neighbors of y. Both ends of any such other edge avoid u,v (the neighborhood of y is a matching), and both have X value −1. It would be a sixth edge, distinct since all the A vertices avoid y. Also, if any other positive z of Z has a common zero neighbor r with y, then X(z)=X(r)=−1, again a sixth edge. Indeed r is outside B since u,v see only y among the positives.

Consequently at a genuine Z with m_y=1 there are at most four choices of (B,A) in total. At m_y=2 or for a singly negative-double Z there are at most eight: with two choices of B each admits at most four A, and with just one there are at most five. These bounds for the number of triangle configurations hold even if y is only a designated positive site, not known to be a cycle root. In the application to frames above we specifically use the opposite root to recover the frame from W and y.

There are four distinct charged receipts per frame. Summing the preceding bounds gives
~~~
4 B₆ ≤ 4 (2g₁ + 4g₂ + 6g₃ + 4q).
~~~
This proves the first claim.

## The complete-pair stock

Every receipt with one missing pair loses at least one matching edge at each of two shifted pivots. A genuine receipt with two or three missing pairs loses at all three pivots. Hence
~~~
c = 2g₁ + 3g₂ + 3g₃ + 2q ≤ d.
~~~
The remaining I−g₁−g₂−g₃ genuine fields have a complete set of positive pairs. On these the reciprocal map is a fixed-point-free involution by the original 137 deficit theorem. A field there that is not fully matched loses at least one edge at a shifted pivot, disjoint from the c charges just counted. At most d−c fields can fail; throwing away each failing field **and its mate** costs at most 2(d−c). Thus
~~~
I ≤ 2B₆ + g₁ + g₂ + g₃ + 2(d−c).
~~~
Substitution gives the second claim. Three times its four extra terms plus 11g₁+12g₂+2q is exactly 7c, giving the third. In particular the coarse form 3I≤13Δ requires no separate Q estimate.

Run `python3 -IB verify.py` for the finite local degree and matching bounds and coefficient arithmetic. This small check uses the geometric and original-stock theorems above as inputs; it is not itself a recomputation of their larger case splits.
