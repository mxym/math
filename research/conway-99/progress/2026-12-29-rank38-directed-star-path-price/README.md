# Directed vertex-star counting halves the nonsquare path penalty in the 016/121 trade

Zhang, Yongxian

Let the Conway graph candidate have F7 rank 38 for K=27I+J−9A, with **any palette**, including 026 and 018. Write D for all unoriented ordinary 016 axes, g for all positive-charge genuine 121 vectors, and P for the number of unordered ordinary pairs whose acute four agreements induce a three-edge path. Then

    g + 8D − P ≤ 2772.

This halves the path coefficient in [the earlier all-palette star trade](https://github.com/mxym/math/commit/29c50edb2e5811d1eacfe81786a0539592470b1a), without declaring P zero. Since P≤E026, where E026 sums per-shore internal edges over genuine 026 axes, this also gives g+8D−E026≤2772 in the original inventory. The conclusion is not an exclusion of an entire marker entry.

**Common cap for every same-shore pencil.** Orient the ordinary lines through a same-shore nonedge x,y to be positive there. Each line includes either one (deficient) or both (full) actual common neighbors on its negative shore, by the individual C8 core. The [rank-38 full-palette pair classification and its explicit signed-product scope](https://github.com/mxym/math/commit/29c50edb2e5811d1eacfe81786a0539592470b1a) say every repeated pair of lines at this same-shore nonedge is either full in both or has exactly four common equal signs inducing a P4 in its acute orientation. A signed product below 0 with two positive agreements is ruled out by the two-pole shift; products at most two cannot have a non-square same-shore contact; three does not occur. Thus there is no negative-product exception to this use of the classification. In a P4 on the four agreements the two positive vertices have a common negative neighbor **inside** the path. In particular two deficient lines cannot choose opposite singleton caps. All lines share at least one cap c. In the physical matching on N(c), x,y are nonadjacent and have different mates. The two additional positive c-neighbors of each line avoid x,y and both mates, and are disjoint from those of every other line (otherwise three positive agreements). There are ten available sites. Thus the entire pencil, including its deficient members, has size at most five.

**Two kinds of repeated tips at one star.** Fix x, and orient all m sources there positively. Let k be the number of active neighboring ports (an incident edge supported by some ordinary source), j the number of matching pairs of active ports in N(x). Let n count P4 pairs containing x as any of their four agreements, and h those where x is an interior path vertex. Thus
    Σₓ n=4P,      Σₓ h=2P.
On an active port t let r count the sources through xt; v indicates whether the mate of t in N(x) is active. Each source uses t and three other negative neighbors of x. Their three unordered pairs cannot be used by another source through t, because the two sources would agree negatively on those two tips and t. Among the twelve tips excluding t and its mate six pairs are forbidden (the mates cannot both be negative). Therefore 3r≤C(12,2)−6=60, so r≤20 universally.

Use the 12 square labels on xt as in the [original 30-domain star proof](../2026-12-28-no026-ordinary-star-148/README.md): a p-wing tip here means a neighbor of x besides t and its mate, matched by its square to an exclusive neighbor of t. Let u of the r sources use two full labels, the other r−u use three. Each of the u also uses one private tip on the x wing. Let d be the distinct occupied full tips. Exactly as for one ordinary core, Σr=4m, Σu=2m, and

    2≤d≤min(12,k−1−v),       d≤3r−u≤5d,
    3r−2u≤C(d,2)−max(0,d−6).

The pair count in the last bound counts pairs of full tips in the same source, each at most once; the two tips and t would otherwise give three negative agreements. Define z=(d+u−min(12,k−1−v))₊. There are only min(12,k−1−v) possibly active usable tips. The loss from counting d full labels and all u private tips with repetition is at least z. At each individual tip the loss is at most the number of source pairs in which that tip is used by both but is private in at least one. To see this, if it has b private and c full users, the loss is b if c>0 and (b−1)₊ otherwise, bounded by C(b,2)+bc. Two sources in such a repeated use give the same-shore pair of negatives t,tip with a missing shared full square. They must give a P4; both negatives meet x, so x is **interior**. At a given x and fixed paid pair, there are only two possible orders (t,tip) of its two negative agreements. Therefore

    Σ_ports z ≤ 2h.

Independently count the distinct **positive** partners y of x. The 2m deficient occurrences together with the distinct full partners (Σd/2) overcount the occupied stations by at most n. Indeed apply the same loss formula at y with b deficient and c full users; whenever a counted pair has a deficient member it is a P4, and it cannot have a second positive partner besides x,y. Each full partner is counted on exactly two ports even if a deficient source also uses it: both its caps furnish the actual full square labels. Among the 84 positions corresponding to two nonmate ports, the C(14−k,2)−(7−k+j) positions with two inactive ports cannot be used. Consequently

    Σ_ports (r+d) ≤ R(k,j)+2n,
    R(k,j)=168−(14−k)(13−k)+2(7−k+j).

The first loss bound was on negative tips adjacent to x in both sources, whereas this second one is on positive partners; no charge is counted as two distinct actual paths.

**Exact local price and integer exceptions.** Use the minimum admissible d at each (r,u,v), since every cost depending on d has nonnegative coefficient. The supplied table checks 4,876 port rows in the 30 possible (k,j) domains with rational numbers. Per domain it bounds r by l(r+d)+b(r−2u)+c_v+wz, with l,w nonnegative, 2l≤41/34 and 2w≤506/511. Its constant lR+c₀(k−2j)+c₁(2j) is ≤8k+2. Hence

    4m ≤ 8k + 2 + (41/34)n + (506/511)h.

We claim 3(m−2k)≤n+h. For n+h≥16 the fractional bound proves it directly. Rounding m−2k down handles smaller n,h except (1,1),(2,0),(5,0). A small exact dynamic program over successive ports maintains the minimum Σd for each (Σr,Σu,Σz). Each port takes all feasible columns of its required v. No conditions between ports beyond the necessary totals and Σz≤2h are imposed, so this is an upper bound. Require (Σr,Σu)=(4m,2m) and Σd≤R+2n−4m. For the exceptional n,h all m≥37 were already ruled out by the fractional bound; no range is discarded on cost or timeout. Even allowing r up to 20 in all three cases, the largest m−2k over all domains is respectively 0,0,1. This proves the claim including inactive vertices (m=k=n=h=0).

Sum over all 99 stars: if L counts active physical edges then Σm=16D, Σk=2L and Σ(n+h)=6P, hence 16D≤4L+2P. By the [all-palette double-centered-edge exclusion](https://github.com/mxym/math/commit/1ccd8a47b1f308986300d4cb08c0df466b1c6d88), g+2L≤2772. Elimination proves the stated bound.

**Replay:** `python3 -IB verify.py` with a C++17 compiler. The table is verified as rational inequalities, not optimizer output; the exceptional discrete computations are regenerated from scratch.
