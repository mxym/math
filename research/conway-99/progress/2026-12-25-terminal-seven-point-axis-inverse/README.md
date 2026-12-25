# Seven exterior sites reconstruct a terminal all-20 triple's actual 028 axis

Zhang, Yongxian

**Scope.** On the rank-38 seven-family face, fix three physical signed 121 fields in the [two residual full-height populations](https://github.com/mxym/math/commit/a01112aeca1d5af16c10f3eacf550ad1567e7778) of a three-record, matching e=5 (J=0) true 028 axis. Fix **which two distinct records have a high free private negative**, the actual free negative in each, and the actual private positive of height two in each. This fixes all marked heights and fixes the eight common positive shore isolates. All comparisons below keep these data fixed. Neither residual height population, nor this face, is excluded. This is an inverse *multiplicity* theorem, not a lower bound on the number of triples.

**Theorem.** Every completion is determined, up to sign of its 028, by seven wholly unmarked exterior vertices. Two distinct seven-sets from the same fixed data meet in at most one vertex. No six seven-sets may pass through a common site. Hence there are at most 42 physical 028 axes (at most five using any specified one of the seven sites). In particular this count does not multiply again by the choices of shore signs.

Let A be the adjacency matrix of the actual SRG(99,14,1,2), j its ones vector. Thus A²=12I−A+2J. For a completing true 028 let S be its unsigned 28-support, I its eight common 121-positive shore isolates, H the four actual height-three vertices (two common negatives, two specified private ones), and P the 19 exterior positive sites of height one. The seven unmarked exterior height-one sites are Z. The other 41 exterior vertices have height two. Shore endpoints have total internal degree six; isolates have total internal degree four. An exterior site of height t sees t vertices in each shore. Put g=1_H−1_I−1_P. The physical integer field

    τ = g−1_Z = A1_S/2−2j−1_S
    (A+3I)τ = 3·1_S−6j

follows by checking the four site types and then using A²=12I−A+2J, |S|=28. Thus Z determines S, with no assumption that sites in one class are exchangeable. Notice also that A1_Z mod 3 is determined by the marked triple and fixed heights (it equals Ag mod 3).

Two real 028 fields f,f′ supported on exactly the same S are equal up to sign. Otherwise (f+f′)/2,(f−f′)/2 are two nonzero *integer* balanced unit −4 eigenfields with disjoint supports; their ordinary squared norms add to 28. Every such field has norm at least 14: for a shore of size t its opposite sites each require ≥4 neighbors there, so the t opposite sites account for ≥6t common-neighbor pairs of that shore; there are at most 2 binom(t,2). Equality at t=7 gives precisely the norm-14 Fano fields. Disjoint support for two actual Fanos contradicts the all-rank [Fano intersection theorem](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-norm14-all-intersect-orthogonal-ten.md).

**Collision.** Compare Z with a different Z′, with corresponding S,S′. Set w=1_Z−1_Z′ (each nonzero sign occurs k≤7 times) and

    θ = A w /3 = −(1_{S∪Z}−1_{S′∪Z′}),     u = θ−w.

Here unions are disjoint within each completion. Thus θ is a balanced integer signed unit field (zeros allowed). Moreover (A+4I)u=0 by the SRG identity and balance of w. Write d for the number of changed seven-set vertices lying on the opposite support, i.e. |(Z minus Z′)∩S′| + |(Z′ minus Z)∩S|. On those sites θ vanishes; on every other changed site θ=−w. Consequently 0≤d≤2k and

    wᵀ A w = −3(2k−d),
    ||θ||² = (10k−d)/3 = 2m,
    ||u||² = 7(4k−d)/3.

The last norm is a multiple of 14: integer coordinates imply divisibility by 7 by the formula, and balance implies an even sum of squares. At each of the m sites with θ=+1 the field equation Aw=3θ forces ≥3 positive w-neighbors. The positive w-shore has k sites and every pair has at most two common neighbors. Hence

    3m ≤ 2 binom(k,2).

These exact restrictions leave only (k,d,||u||²)=(6,0,56), (6,6,42), (6,12,28), (7,4,56), (7,10,42). In particular k≥6. In the unique norm-28 collision d=2k, so u has no double entries and is itself a real unit 028, not merely a raw norm-28 vector. All these vectors vanish at every 121-marked site (S and S′ meet that set precisely in I); the collision 028 is physically disjoint from the three 121 supports.

The ambient unmarked set has 99−(8+21+11)=59 vertices: eight common and 21 exterior positives; two common and nine private negatives. 
### The physical five-block pencil bound

Suppose six seven-sets contain p. On removing p they give six mutually disjoint petals X_i of size six, with completing supports S_i. Let b_ij=|X_j ∩ S_i| and D_ij=b_ij+b_ji; for i≠j this is d in the table with k=6. The sum J of D_ij over unordered pairs is at most 6·20=120: each S_i has only twenty unmarked sites and the other petals are disjoint. D_ij is 0, 6, or 12.

* For fixed i at most three j have D_ij=12: each uses all six X_j on S_i.
* For fixed i at most one j has D_ij=0. The collision count then has m=10. All 30 common-neighbor tickets of the six-set X_i are used by ten different stations each seeing at least three of its vertices. Therefore X_i is independent, these ten stations see exactly three each, and every other station sees at most one. Every site of X_j is one of those ten: it has θ=1 for the difference 1_{X_i}−1_{X_j}, since D_ij=0. Two disjoint six-petals cannot both fit in ten stations.

Thus every i has at least one j with D_ij=6. For each station v write d_i(v)=|N(v)∩X_i|. All six counts share an actual residue r(v)∈{0,1,2} modulo three by the collision equation. Each station has at least two neighbors in the union of the three 121 supports: indeed Ac=2j−4c for even a single signed 121 forces a signed sum of absolute value at least two using only marked neighbors. Consequently the total of the six counts is at most twelve. Where r(v)=2 all six counts must equal two.

Let n_h count sites of residue h, h=0,1,2. Since each six-set has 84 incident edges,
 
    a = Σ_v floor(d_i(v)/3) = (84−n_1−2n_2)/3

is the same for all i. No need for an equitable partition. There are at most 30 pair tickets per petal, or more precisely Σ binom(d_i(v),2)=30−edges(X_i). The inequality binom(d,2)≥3 floor(d/3), with a further unit at d=2, gives 3a+n_2≤30. A D_ij=6 partner has m=9 distinct θ-positive sites where d_i≥3, so a≥9. Put K_i={v:d_i(v)≥3}.

**a=9.** Every K_i has size nine, each high degree is three or four (floor at least two would raise a to ten). If n_2>0 then none can be four, costing an extra three pair tickets; hence ∪K_i lies in the 42+n_2≤45 zero-residue stations. If n_2=0, each petal has at most one degree-four site; hence |∪K_i|≤42+6=48. No D_ij is zero, which would require ten high sites. Writing d_i(v)=r(v)+3·1_{K_i}(v) shows |K_i∩K_j|=9−m, zero or one according as D_ij=6 or 12. The base cost is 6·15=90, so J≤120 allows at most five D_ij=12 pairs. Bonferroni now gives |∪K_i|≥6·9−5=49, a contradiction.

**a=10.** Equality in the pair-ticket bound gives n_2=0, X_i independent, all d_i=0,1,3, and exactly ten sites in K_i. Again d_i=r+3·1_{K_i}. Thus |K_i∩K_j|=10−m=D_ij/6 and |∪K_i|≥60−J/6≥40. However, for x∈X_j the independent X_j gives d_j(x)=0. The exact signed collision formula gives d_i(x)=3 precisely when x∉S_i, and zero otherwise. Therefore the number of incidences between K_i and all *other* petals, summed over i, is 6·5·6−J≥60. All six K_i have only 60 incidences in total. Every one of their sites therefore lies on the 36-point union of the petals, contradicting the lower bound of 40.

The maximum through any p is five. Counting incidences with 59 ambient sites now gives floor(59·5/7)=42 possible seven-sets, and hence 42 actual axes. For a fixed actual residual triple without prescribed high vertices there are at most 3(2·6)²=432 data choices: choose the two of three higher fields, then one of two free private negatives and one of six private positives in each field. This gives a coarse cap 18,144 per given residual three actual signed 121s, not a bound on the whole graph's 028 inventory. Neither the two-coordinate shape possibilities nor this inverse cap asserts a completion exists.

Run `python3 -B verify.py` to check the finite arithmetic and packing order. The deductions involving A are symbolic; no candidate graph or solver is used.
