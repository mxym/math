# A one-mate flip forces physically short 337 pairs; equality buys a paired-zero 446

Zhang, Yongxian

**Set-up.** Use the no-signed-unit-026 337 root profile. Each true field contributes two positive-root flags. A flag specifies root p and its four zero neighbors O, one from each of four distinct pairs in the seven matched pairs of its link. Its other ten neighbors are negative; A are O's four mates and B0 the other six. In this note B is the graph-wide number of true 337s; B0 is a local six-set. The same station identities work in one fixed extension if all inputs/absences do, but do not combine a rooted fixed-extension count with the global numerical examples below.

Consider one pool at p consisting of two zero-neighbor decks on the **same four pair axes**, differing by exactly one mate flip on an edge o–a (o∈O, a∈A). For any five distinct fields from that pool, take O to be their majority deck, and write j≤2 for the number from the minority deck. Set Q=Σ_{i<l}b_i·b_l and r_il=||b_i−b_l||²/2=37−b_i·b_l; for different second roots r is this physical distance, not a one-sided count of moved negative sites.

**Exact five-field tableau.** Put σ=6d_p+2D_O+D_A and h=σ−Σb_i. The charge is 3. The star values of σ at p,O,A,B0 are 6,−1,−5,−6. Its norm is 704 (=2·18²+21·56−14·80, counting the 4 O–A link edges). For a majority field σ·b=122, and for a minority field 115, since the differing seat is transferred from coefficient 2 to coefficient 1. Therefore h has squared norm 2Q−331+14j. The site p is +1. At o,a its values are j−1 and −j, respectively. Every retained O site is −1, every retained A site zero, and all six B0 sites are −1. The charge defect Σ h_x(h_x+1)=||h||²−33 now gives:
```
minority count j                 0        1        2
minimum permitted Q            183      176      171
maximum permitted Σr           187      194      199
```
For j=0,1 the root already forces cost≥35. For j=2 the two positive singles at p,o and the negative double at a force cost≥39. Hence any five contain an actual r≤19 pair. For j=0 this also forces r≤18. The known *four*-field common-star bound and the older 55,440 independent seed boxes are not new here.

**Scarce equality stocks.** At j=1,Q=176 or j=0,Q=183, h has norm35 and is a true335 (at Q=183 for a common seed the result recovers that seed from the unique p, the four zero-neighbor seats, and their mates). At j=2,Q=171, h has norm39 and exactly the two prescribed positives and one negative double. Put w=h+d_a. Its charge is 4, cost 39+23+2(−14+6)=46, and a becomes its positive singleton. Thus all other sites are zero or −1. The old p and o become adjacent zeros in the positive a's link. On any true446 positive link there are just two zero neighbors by the eigenrow; consequently w identifies a and the unordered pair {p,o}. For each of its two choices of p, the four zero vertices in the link of p consist of o and the three retained A members. Inside the link of p, d_a modifies a and its unique link mate o only; it leaves every retained pair unchanged. The three retained A sites determine the three other axes and the majority O by taking their mates; the fourth axis is the edge ao. Thus w recovers the entire one-flip pool up to those two choices. In particular globally at most **2P** pools contain even a single j=2,Q=171 subset, where P is the literal count of all true 446s with paired zero neighbors of their positive. This is NOT an injection of all subsets or of all pairs.

The exact graph-wide P=U+E−J is from the negative-edge 123 identity ([proof](../2026-12-22-123-negative-edge-339-446-link-identity.md)). U=#actual genuine 123s, E=their positive-edge count, J=#actual true339s whose positives have a single edge with a negative cap. P≤5 whenever global G014=0,G123=102, since U=3 and E≤2; if actual U=3,E=2,J=2 then P=3. No native-only Q or T inventory is substituted here. The graph-wide B=99,381 and those other restrictions are conditional controls, not presumed for every candidate.

**Counting one designated matching of the seed orientations.** For each p and each four-axis choice, designate any one axis, and pair the 16 zero-deck orientations by flipping that axis. This partitions all 2B rooted occurrences into 99·C(7,4)·8=27,720 pools. In a pool of n fields, the graph of r≤19 pairs has independence≤4. Consequently it has ≥n−4 edges: delete one endpoint per edge to leave an independent set. The sum is at least 2B−110,880 physically short pairs with the root retained, e.g. **87,882** at B=99,381. Each distinct positive-root flag lies in only one pool of this designated design. The two second positives need not be equal, but are NOT promised to differ: an unrooted pair can count at both old roots only if both positives coincide. Pair-weight counts from earlier same-*two*-positive native/non-native splits must not be added as disjoint without an extra argument. Running the four separate designated-axis partitions gives 4·S0+S1≥4(2B−110,880), where S0 counts equal-deck rooted short pairs and S1 counts those with exactly one mate flip. Equal-deck flags appear in all four partitions; a one-flip flag appears in only the partition for its own axis.

**Stronger positive-part radius demand.** Fix this designated partition and put W=Σ(20−r)_+ over pairs in it, retaining the physical root. Five fields contribute at least 13 for a pure split, 6 for 4+1, and 2 for 3+2, except that 1 is still guaranteed in a pool that contains an extremal Q=171 subset. These bounds follow from 200−Σr, not from a model of independently placed pairs.

For a pool with x,y fields of its two orientations, let L,R be the total nonnegative integer weights inside the two sides, and M the weight across. Averaging separately over the m+ℓ=5 subsets of each feasible split gives
```
 (m(m−1)/(x(x−1))) L + (ℓ(ℓ−1)/(y(y−1))) R
                 + (mℓ/(xy)) M ≥ 13, 6, or 2−ε,
```
where ε=1 only for an exceptional pool. A term with nonexistent pairs is zero. The attached standard-library verifier enumerates only bounded triples of nonnegative integers and clears every denominator. The resulting lower bounds for a pool of size n=0,…,10 are
```
ordinary:     0 0 0 0 0 2 3 7 12 19 26
exceptional:  0 0 0 0 0 1 2 6 12 19 26
```
They imply L+R+M≥5n−28−ε. For n≥10, every ten-set has weight at least 26; double counting gives L+R+M≥26·C(n,2)/C(10,2), which starts above 5n−28 and then grows faster. Since at most 2P pools are exceptional, summing over the 27,720 pools gives
```
             W ≥ 10B−776,160−2P.
```
Under the numerical conditions above this is ≥217,640 (P≤5), or ≥217,644 (P=3). W counts shorter pairs with multiplicity above one. It neither counts this many distinct pairs nor excludes the endpoint; do not add these weighted rooted counts to unrelated same-positive-pair bounds without checking the overlap.

Run `python3 verify.py` to replay the finite integer and arithmetic part.
