# No pure-red 028 difference with four edges on each shore

Zhang, Yongxian

For two genuine ordinary 016 fields f,g sharing only two positives p,q (simultaneously orient them positively there), the neutral unit difference f−g cannot have e=4 physical edges per shore. With the published e=0,1 exclusions and e<=4, **only e=2,3 remain**. This says nothing about pairs with additional oppositions or arbitrary non-red 028s.

Use the [pure-red height theorem](../2026-12-28-rank38-028-pure-heights/), or the following facts from its proof. In the e=4 case the six private positives and eight negatives per source participate in 4 cross-edges in each of the three rectangles private-positive × private-positive, private-positive × opposite negative, and negative × opposite private-positive. On each core's negative shore the extra-neighbor counts from the other private positives are r=2 at the p,q-blind negative, r=1 at one of the three p-only negatives and at one of the three q-only negatives, and zero elsewhere. Indeed the two shared-root stations each see only two high outer vertices of a source (one for each incident edge in the deficient-pair cycle). The other core's common cap consumes one of those slots at each root; at most one p-only and one q-only negative may take an extra, and the blind can take at most two. All four slots are needed. For the 69 sites outside both cores, write h(z)=|N(z)∩(f^+ union g^+)|. This equals the common shore height of f−g (both source heights agree on an external site). The height budget from that theorem is
```
Σ_external (h−1)(h−2)/2 <= 1.
```
Indeed its original bound 29−5e=9 pays 6 for p,q and at least two further for the two degree-two blind negatives. Thus h never exceeds 3, and at most one of the 69 has h=3.

**Which positives are unspent?** In f's private positives call i *unused* if it has no neighbor among g private positives. By equalization it also has no g-negative neighbors. Let r_p and r_q be the respective other neighbors of p and q in the f-positive deficient-pair 8-cycle (other than one another). On g's negative shore, the p-only negative taking an extra is an f-high vertex, so its two f-positive neighbors must be a deficient pair, necessarily p,r_p. Likewise the q-only is adjacent to r_q. The g-blind negative takes its two extras at two private f positives forming another deficient pair a,b. Thus f's unused set is exactly the complement of {r_p,r_q,a,b} among the six private positives; overlaps are allowed. The induced deficient graph on those six is a 6-vertex path, with five choices of a,b. The symmetric description holds for g's unused set.

**A deficit forced on the 69 sites.** Let T=f^+ union g^+ (size 14). Each unused private f-positive i has exactly four neighbors in the two cores, all f negatives, and ten outside. It is nonadjacent to the other 13 members of T and has exactly two common neighbors with each of them. Each of its four inside neighbors c is adjacent to 4+r_c members of T, hence accounts for 3+r_c of those 26 common-neighbor incidences. Consequently, putting
```
Δ_i= Σ_{z external adjacent to i} (h(z)−2),
```
we get Δ_i = (26−12−Σr_c)+10−20 = 4−Σr_c. Equivalently 26−12−Σr_c counts all external (z,j) with j in T other than i, then subtract the ten external neighbors. The analogous formula holds on the other side.

For each shore independently, the r_c distribution on its own negatives consists of its blind (weight two), one p-only and one q-only (weight one each). Their choice is unrestricted for this lower bound. Against each of the five possible omitted private deficient pairs a,b, test 3×3 single-negative choices. The distribution of the sum of Δ over this shore's unused positives is:
```
sum Δ:   2  3   4   5  6  7  8
count:   1  8  10  12  9  4  1 .
```
This is a 45-case relaxation: it does not falsely identify which positives and negatives of different sources coincide. The ordinary deck is unique up to reversal and shore interchange; the verifier independently checks this 45-case distribution for every labelled deficient pair on **both** shores. Hence the sum of Δ over both disjoint unused sets is at least four.

But on summing the definition of Δ in the other order, h<=2 can only contribute nonpositively. An h=3 site contributes 1 per adjacent unused member of T, at most three. There is at most one such site. The combined sum is therefore at most three, a contradiction.

Reproduce: `python3 -IB verify.py`. The computation is integer-only, with no solver, external data, or graph-existence assumptions.

