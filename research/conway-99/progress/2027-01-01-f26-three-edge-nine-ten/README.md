# A strong ten-neighbour or a weak nine-neighbour chart on the three-edge layer

Zhang, Yongxian

Work at station rank 38 and suppose that 26 genuine Fano axes have exactly
three absolute-four contacts. The three contacts form a matching. Call a
pair blue if its absolute product is two; every other non-strong pair is red.

Use the exact deficit identities from [the third strong pair](../2027-01-01-f26-deficit-matching-three/),
writing B for sites of occupancy two and Z for unoccupied sites. The octad
exception has five strong pairs and does not occur here. Thus with b=|B|,
z=|Z| and t the number of isolated points of the matching induced on Z,
we have b+2z=16 and 10=b+e(B)+2t. If m=(z-t)/2 is the number of actual
edges on Z, elimination gives e(B)=4m−6. Hence m≥2. At m=3 we would
have b≤4 and e(B)=6, impossible since a physical four-clique would have
an edge with two common neighbours. Higher m cannot occur. Consequently
e(B)=2 and b is 4,6 or 8.

The six matched axes have blue degree 14. Each unmatched axis has exactly
one B site in its support or blind set, so it has degree 15 in the former
case, 17 in the latter. Each B site is on exactly two supports, whence
the degree list has 2b entries 15 and 20−2b entries 17.
It follows that the blue degree sum is at least 392, and that the sum of
the blue common-neighbour counts over all unordered anchor pairs is at least
6 binom(14,2)+16 binom(15,2)+4 binom(17,2)=2770.

**A covering disjunction.** For each strong anchor pair e let c_e be its
number of common blue neighbours and r_e the number of other strong pairs
entirely within that common neighbourhood. Thus 0≤r_e≤2. If c_e−r_e≥10,
delete one endpoint of the other two strong pairs, retaining at least ten
mutually weak common blue neighbours. The resulting 24-axis family has
only one strong pair, the anchor itself, minimum blue degree at least 12,
and degree sum at least 392−2·(14+14)=336.

Otherwise c_e≤9+r_e for each e. Sum common blue neighbours over all weak
anchor pairs and subtract the cost of preserving an independent set of common
neighbours when deleting one endpoint of every strong pair. The charge to e
for excluding the strong anchor itself is c_e. Its other charges are precisely
the weak anchor pairs among its c_e common neighbours, namely binom(c_e,2)−r_e.
For r_e=0,1,2 the total charges are at most 45,54,64. Hence the residual
sum over the 325−3=322 weak pairs is at least 2770−3·64=2578>8·322.
For some weak pair, nine common neighbours survive deletion. If an anchor
is in a strong pair, delete its partner; the partner is not common blue
and therefore this preserves the same count. Other strong pairs are disjoint,
so the separate deletions can be made simultaneously. We obtain 23 all-weak
axes, minimum blue degree at least 12 (a retained matched vertex can lose
at most two blue neighbours, any unmatched vertex at most three), and blue
degree sum at least 392−2·3·14=308.

In the six-dimensional finite reduction use the two-root enumeration of
[the 26-axis independent theorem](../2027-01-01-fano-four-contact-independent-26/).
The strong-root chart uses anchors e,4e', whereas the two weak charts use
e,e' or e,2e'. Nothing requires the fixed two anchors to be themselves weak.
The remaining vertices must be weak to each other and both anchors in all
three charts. For strong anchors the two common-blue layers have t=3,4
and 350 points each; after choosing a first vector a per layer, the types
(dot(a,b),proportionality) for the second weak vector b in that layer are
(0,0),(3,0),(4,0),(1,0) or (0,0),(3,0),(4,0),(6,0), respectively.
The multiplicities are 56 for products 0,3,4 and 42 for 1 or 6.
Thus there are eight, not ten, initial cases in the strong chart;
the only checker change for it is this final count assertion. Witt extension
makes this grouping valid also for pairs spanning a degenerate plane.


All three necessary finite charts are empty. The respective records of common
blue vertices, candidates meeting the raw size bound, and retained starting
cores after degree peeling are:

| anchor | required common blue vertices | size / min blue / total blue | records | size candidates | starting cores |
|---|---:|---:|---:|---:|---:|
| strong | 10 | 24 / 12 / 336 | 31,208,094 | 14,818,910 | 167,544 |
| red | 9 | 23 / 12 / 308 | 65,145,734 | 48,512,774 | 1,165,328 |
| blue | 9 | 23 / 12 / 308 | 36,455,778 | 28,068,958 | 884,890 |

These are labelled search records, not isomorphism classes of 23- or 24-sets.
The final all-weak extension stage was exhausted for every retained starting
core, and never found the required size/degree list. No test on a further
three virtual mates is used. Therefore **h=3 is impossible** and at 26
Fanos the remaining layers lie in 4..9 or 13. This does not exclude 26 Fanos.

    python3 -IBu verify.py ../2027-01-01-fano-four-contact-independent-26

The only nonstandard executable needed is a C++17 compiler. The two-file
packet pins the public upstream verifier source, checks the strong layers
independently in Python, and changes only its expected number of initial
cases for a strong anchor. The three final count records are checked exactly.
