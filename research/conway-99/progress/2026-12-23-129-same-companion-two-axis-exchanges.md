# Two occupied star bins with one common 016 companion produce a matched pair of ordinary cost-at-most-38 exchanges

Zhang, Yongxian

In the last rank-38 seven-type face, let vertices be genuine unit 129 fields. Take the union of the following two graphs (cost means ordinary squared Euclidean difference):
1. Two fields have cost at most 46 and the same complete signed star at a common isolated positive p.
2. They have cost at most 38, a common isolated positive p, and their negative six-sets in N(p) coincide on the same two singleton seats and one complete matching edge; the other complete negative matching edge changes to a different full edge. In particular the symmetric difference has four seats, not one point on each side.

The union admits a matching of **at least 3,993 vertex-disjoint field pairs**. It is not asserted that a specific number come from the second relation, that a swapped star is an identical star, or that the matching is a collection of globally different difference lines.

Use the published complete-star capacity result. With no edge of the first kind, the four types k=0,1,2,3 have baseline occupancy caps 3,2,1,2 totaling 555,786 flags, with the only excess being one for a double-occupied k=2 bin. Its two genuine 129s have cost exactly 50 and, writing m for their midpoint, R for their six negative p-neighbors, j=2m+1+D_{p+R} is a genuine, oriented 016. Its values on N(p) are +1 at the two singleton negatives of R, −1 on their respective mates and zero on the remaining five matching axes. The full axes of R are any two among these five. All these statements concern physical field values; j is not specified just up to an original residue.

Fix one oriented j and p and take two different excess bins. Suppose their two-axis choices share one full axis, so R₁ and R₂ differ by swapping exactly one full matching edge. Write their differences as h₁,h₂, each of cost 50, and their endpoints as m_i±h_i/2. The equations for the shared companion give 2(m₁−m₂)=D_{R₂}−D_{R₁}; after cancellation the right side is D_E−D_F for two different matched p-edges. It has cost 56: on the four signed seats the station Gram gives 4·21−7·4=56, as there are two internal edges and no cross-adjacencies. Each h_i vanishes on N[p]. The neutral station pairing h_i·d_x=7h_i(x) implies that both h_i are orthogonal to the center difference. Therefore the four cross-pair costs are
```
39 − (h₁·h₂)/2, 39 − (h₁·h₂)/2,
39 + (h₁·h₂)/2, 39 + (h₁·h₂)/2.
```
A smaller-cost choice occurs on two vertex-disjoint pairs. Every ordinary difference here is integral and neutral, so its squared norm is even; the smaller cost is thus at most 38. The four fields are distinct since the two signed stars differ. Each smaller-cost pair is an actual edge of the second kind.

There is a useful additional physical mark. Orient both smaller cross differences from bin 1 toward bin 2; calling them w,w′, their sum is D_E−D_F. They are neither opposite (sum nonzero) nor equal: the sum is odd at any site adjacent to precisely one endpoint of E and blind to F. Such sites exist; equivalently its only four inner entries on N[p] are ±2 (cost 16), and outside N[p] its values are in {−1,0,1} since both edges have unique cap p. Its total squared norm 56 therefore gives 40 outer odd entries. Hence the two differences are genuinely distinct unoriented lines, of equal cost. The only positive and negative double coordinates of their sum are the two ends of E and of F, recovering both edges and their common cap p. These are not additive lower bounds on the global number of directions.

Now remove both endpoints of a maximum matching M of the union, at most 2M fields. The remainder has neither relation. For each (j,p) the occupied excess two-axis labels form a matching on the five zero axes, of size at most two. The labels have no internal multiplicity: j and p determine the singleton seats, and the two edges determine the whole bin, whose excess is exactly one. Each oriented 016 admits eight possible height-two sites p by the unconditional C8 deck; its opposite orientation already has its own entry in G016. Thus the total excess is at most 16G016. Do not add a count for the same bins from an independent short-direction argument.

Write U for the genuine 129 inventory and G335 for the ordinary stock used in the published isolated-positive flag bound. Any induced subfamily obtained by deleting 2M fields retains at least 3(U−2M)−20G335 isolated positive flags. Consequently
```
6M ≥ 3U − 20G335 − 16G016 − 555786.
```
The previously verified 16G016 (typed-hybrid) exact 144-coordinate certificate yields the right-hand lower bound
```
3·15010329615836286685985502502765053217081865675 /
  77674074425465538398904777272086551709733 − 555786
= 1860825718877070333382816967351263422699931887 /
  77674074425465538398904777272086551709733
> 23956.
```
Ceiling after division by six proves M≥3993. No additional numerical chart or optimizer is used.