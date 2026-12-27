# Rank 42, selected E=C212: the entire m=2 positive exceptional-site signature is excluded

Zhang, Yongxian

On the selected determinant-49, no-Fano N333=412, E=C212 single-anchor, effective-rank-seven, negative-center t=4 sector, there is no graph with e(X)=120, T(X)=6, m=2 and s(z)=+1. This is the second **complete signature** exclusion, distinct from the neutral m=2 case da40ec87. The original five (e,m,s(z)) signatures from 7f42e54e were (119,3,+1), (120,2,0), (120,2,+1), (120,3,+1), (120,4,+1). After these two complete exclusions the three m=3/4 signatures remain, without any claim that all the negative t=4 sector, rank 42, or the graph itself has been excluded.

## Physical hypotheses and two stars

Use 68297c5c for four actual ordinary k=3 points and both remaining (tau=5,6; qtype=1, positive q mate) windows for this signature. Let p be the negative center, X=H union {p}, |X|=36, O its complement. The local 14 are ten U and four ordinary C (two low C3, two high C4). Their ordinary involution f takes them individually to four distinct negative F, with equal X degrees on each pair. The six positive sites are independent and the only edge among the 17 negatives is p-q. There are three positive U and the unique negative U=q belongs to a U-U matched pair with a positive mate. Hence all four U partners of C are nonnegative. Up to relabeling the local seven pairs and independently permuting twins of equal type, exactly six local sign charts remain (regenerated).

The unique marked z is adjacent to both C4 and neither C3. It is remote from p, for a p neighbor cannot see two vertices of N(p), and its two radial anchors are exactly those C4. It is positive here. Each low C has X footprint {p,U_i,R_i}; a high C has {p,U_i,z,D_i}. A low F has {z,a_i,b_i}, with a_i positive and b_i neutral (negative F has exactly two positive neighbors and no negative neighbor). The low C's footprint has one edge p-U_i: U_i cannot also see R_i in the matching on N(C_i). The paired low F also has one edge in its X footprint, since BA_X B^t is f-invariant. Thus b_i meets exactly one of z,a_i; if b_i meets z it is z's unique triangle mate for this F and it is not a U. Each high F has two positive and two neutral X neighbors.

Write u(F_i) for its number of p-local U neighbors. It has 2-u(F_i) C anchors, exactly the F-degree of C_i by the ordinary involution. Since C_i is neutral and sign counts satisfy N_-(C_i)-N_+(C_i)=2, summing signs on its specified X footprint gives
```
s(R_i) = 1-u(F_i)-s(U_i)    (low pair),
s(D_i) =  -u(F_i)-s(U_i)    (high pair).
```
In particular u(F_i)<=1 for high pairs. Low F also has at least one C anchor: if a_i,b_i were both local U, they would be the nonadjacent p-anchors of the remote F_i, and neither is adjacent to z, contradicting the one-edge footprint. This low condition was already enforced in the preceding signed window.

A high C is called hot when z is adjacent to its private D; the number hot is tau-4. Its p/U edge is already matched inside its X footprint, so this is the only possible second edge. For a hot C4 the triangle partner on the edge z-C4 is D in H, thus **no ordinary neighbor of z can meet this hot C4**. In particular it sees neither low F, both of which meet z. At tau=6, both high C are hot, so both corresponding high F have no C3 anchors, by symmetry of A(C_i,F_j). They cannot have two C4 anchors because that unique p-remote slot is occupied by z. Consequently each high F has exactly one U and one C4 anchor, and the high sign identity forces s(U4)=0, s(D)=-1 for both. This excludes whole sign charts 0,1,3 at tau=6.

## Integer proof on all 99 actual vertices

Represent one graph vertex by its scalar signed-neighborhood column from the published small-star and signed-window system, and, simultaneously:
1. Its actual slot relative to p (p itself, its 14 neighbors, or one of the 84 nonmatched local pairs). Every slot is occupied once. This determines its adjacency to **every** local site, in particular to C_i and each U_i, q and the three positive U.
2. Its four separate adjacency bits to F, and its F label if it is a member of F. Low/high indices agree with the low/high C indexing. Keep precisely the allowed scalar F and F3 degrees, local sign/role, and the fixed z slot.
3. The true identities for all 14 local sites and all four F: for flags Z,V with neighbor counts d_Z,d_V, the handshakes and two-step totals are sum Z d_V = sum V d_Z and sum d_Z d_V + sum Z d_V = 2|Z||V| + 12|Z intersect V|. The private signed R/D relations are checked as population equalities for each individual sign, not just as one averaged charge.
4. On X impose the f-invariant common-footprint Gram BB^t for all four labelled pairs (same-side and cross) and the two-sided h (=X-degree) mass. For B=A[O,X] and Y=A[O,O], BA_X=2J-(I+Y)B gives invariance of BA_X 1 since f preserves Y, B1. On O, impose that the entire vector of four C and four F membership/adjacency bits has the same joint distribution as its swapped vector, separately for each X degree. These are consequences of the physical f, not a claim that f permutes H.
5. The remote 25 H sites (off the p neighborhood) consist of 3 positives, 11 negatives and 11 neutrals. In a scalar row, the remote negative neighbors number N_--f-A_q-[p is adjacent], remote positives B-(positive U adjacent), and the remaining k-u neighbors in H are remote neutral neighbors. The generation also discards impossible negative or over-11 counts.

At tau=5 the first five local sign charts already have strict certificates. At sign chart 5 all four U mates of C are neutral, so the hot C4 is first by symmetry. Let nu_i record whether its actual private neutral b_i meets z; this is a single bit at each low F. Marking these bits filters the whole 99-site matrix: the remote D's adjacency to z is its hot bit; no ordinary z neighbor sees a hot C4 or an F3 whose private neutral is matched there; every X-neutral neighbor of F3_i has the indicated nu_i. When nu_i=1 and F_i has any U anchor, that anchor is the positive private site, since the neutral is adjacent to z and z has no U neighbors. Equal low C mate signs permit swapping the low pair labels, leaving only 00,01,11 at chart 5. All three are strictly separated. At tau=6 the three allowed p charts (2,4,5) have respectively 3,4,3 such labelled private-match tests; all ten separate.

## Reproduction

Use Python with NumPy and SciPy sparse, no LP solver call. Supply the four previously published directories under research/conway-99/progress in this order:
```
python3 verify.py \
  ../2026-12-26-all-minus4-six-at-least33 \
  ../2026-12-27-fullstar-open-ladder \
  ../2026-12-27-rank42-r7-negative-t4-two-spectra \
  ../2026-12-27-rank42-negative-t4-small-star
```
The four dependencies supply only their verify.py source. The local signed source transparently includes the remote sign-capacity filter. All 18 integer certificates are independently checkable: upper-bound multipliers nonnegative, every allowed column nonpositive, and the required right side strictly positive (with explicit integer-overflow protection).
