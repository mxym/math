# A ten-position four-direction word cannot have seven positive sites

Zhang, Yongxian

In the rank-38 L+226 palette, suppose that four true one-negative-cap 226 fields occur in the four different directions of a physical square. For W equal to their sum minus (3I−A)1_C, if the odd support O has size ten then W has **at most six** positive sites. This result eliminates the entire t=7 layer; neither the remaining lower layers nor L+226 as a whole are eliminated here.

### Complete initial domain

Use [the ten-position pole exclusion](https://github.com/mxym/math/commit/1ec81cf485f405b8dbadeba92667db04a73e8db7) and the [eight-positive obstruction](https://github.com/mxym/math/commit/f6cab910e65aec407ab84121733a1e395e746c39). The entries on P,M,I are respectively +1,–1,–2; P and M partition O, |I|=17+t. Write e=e(O), u=sum over P of d_O/2, b and c for the numbers of zero-contact and four-contact members of I. The four triangle leaves belong to the first group. Thus b=7−t−u+e/2+c≥4. The same proof gives b≤22−2t−3e/4, so at t=7 only e=0 or e=4 occurs. By [the graph classification for ten words](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa) these are the independent set or a single induced 4-cycle with six isolates. The 99 degrees into O are 0,2,4 with populations 34−e/4,60+e/2,5−e/4.

Use the [four-mother wing populations and opposite/adjacent overlap constraints](https://github.com/mxym/math/commit/3270ec264a2f896fa33d2efd56ef602a4d043086), and [the leaf signatures](https://github.com/mxym/math/commit/382829458ab00acf33e02694a9bf6592eabf46d2). At cyclic corner i, mother i is zero, mother i+2 is negative, the others positive. Each of the four triangle leaves is negative in every mother and sees only W-zeros. On an ordinary site in wing i or in the far region W is, respectively, 1 minus the negative-bit count, or minus that count. Each mother is negative at four own-wing sites, five in each adjacent wing, none in the opposite wing and five far sites. Its own-wing and far negatives have no neighbors in its negative shore.

The corner O-degree o can be 0,2 **or 4**; its o odd ordinary wing sites have either an empty negative mask (W-positive) or any two bits among the three allowed. For p positives in the wing, the corner needs 4+p−o/2 I-neighbors. Removing its two leaves gives 2+p−o/2 ordinary three-bit sites; the three singleton-mask populations follow by subtracting from the mother totals. If l is half the number of near O-sites, there are 10−2l far O-sites, each with one negative bit; the far degree-two-mask populations sum to 5+l (the four mothers have twenty far negatives altogether). Each far singleton marginal follows likewise. The old physical overlap constraints used in parents.py are: for opposite mothers, total common-negative on their two positive wings plus their far double-mask population is in 3..6 and the far term is ≤1; for adjacent mothers the two joint wing counts differ by at most one, those counts plus the far term are ≤10, the far term is ≤3 and if it is three both wing counts are at least three. These are constraints on the four mothers, not on the parity weight of their sum. The wing labels may be relabelled by dihedral symmetry; stabilizer duplicates in the far masks need not be removed.

For e=4 choose the four cycle vertices and the opposite of the first, treating repeated (wing,mask) roles as interchangeable; the cycle word is normalized by its own dihedral symmetry. At most 5−e/4 minus the number of four-hit corners can be four-hit I. Here u counts the positives on the cycle. Delete graphs violating this bound, known codegrees, or a mother’s negative isolation. This gives 77 initial role profiles and 68 independent plus 598 one-cycle named cores. This is a necessary cover, not a set of graph constructions.

### The eighteen named vertices and all possible external columns

The core is exact on O, the four corners and the four leaves. Every outside vertex has one of the remaining wing/far mask roles, and its O-neighbors are a subset L of size 0,2,4. Try all four-bit leaf incidence masks. An ordinary wing vertex sees just its own corner, and if it sees a leaf it is a singleton with the unique bit in the [leaf proof](https://github.com/mxym/math/commit/1ec81cf485f405b8dbadeba92667db04a73e8db7); far vertices see no corners. A neighbor of any leaf must be W-zero. Thus a column records the complete neighborhood V inside the 18 core vertices together with the role. Reject it only for inconsistent known edge, degree or codegree budgets, or for a pair of connected negatives one of which is isolated in that mother.

Specifically, on every vertex v the required numbers of I and mother-h negatives are
```
d_I(v)=4+2W(v)+d_P(v)−|L|/2,
d_negative(h,v)=4(1+b_h(v))+d_positive(h,v).
```
Here L stands for the neighborhood inside O, at named as well as outside sites. For all sites v let tau(v)=d_O(v)/2. From A²=12I−A+2J we have sum of tau over N(v) exactly 10+6[v in O]−tau(v). For v in O all neighbors have tau at least one, so v has exactly 2−tau(v) neighbors with tau=2. For a column the specified counts and their complements cannot exceed the corresponding valency budgets. The known candidate neighborhood must not violate any individual λ=1 or μ=2 bound. The replay constructs one population per surviving column, with these necessary constraints:
* all role counts and all three tau counts, after subtracting core vertices;
* at each named vertex the valency, number of I neighbors, weighted tau sum, and all four negative-mother neighbor counts; the number of four-hit neighbors when the named vertex is in O;
* the exact remaining codegree of each named pair and at most one common neighbor per named triple, since two such neighbors would themselves have codegree at least three.

Cap a column by its full role population and by every nonnegative row target divided by its positive incidence coefficient. A negative remaining target is an immediate contradiction. No floating-point quantities or heuristic cutoffs enter replay.

**Optional stronger rows for the 47 remaining boards.** An ordinary I-site has degree into I exactly d=|L∩P|−|L|/2. A far I can be adjacent only to a far I of the complementary two-bit mask, by negative isolation. A wing-I can be adjacent only to an I of the opposite wing, with d≤1; if d=1 its mate in its own wing must be an actual positive, by the [eight-positive mate lemma](https://github.com/mxym/math/commit/f6cab910e65aec407ab84121733a1e395e746c39). Exclude columns with d above the partner population, or whose required positive mate is absent from their precise L. The sum of degrees between any two opposite groups agrees on the two sides. These rows are only necessary; no edge realization is assumed.

### Exact replay

Requires Python 3 and a C++17 compiler, no optimization library. In an empty directory with these four files:
```sh
python3 -IB parents.py > parents.rows && c++ -O2 -std=c++17 replay.cpp -o replay && ./replay prices.txt < parents.rows
```
An equality matrix row has arbitrary signed weight; an upper-bound row has weight ≤0. With population variables 0≤x≤h, every actual graph would have b·y≤sum_j h_j max(0,(Aᵀy)_j). The verifier regenerates the entire matrix for every named core and checks the strict opposite integer inequality, or an immediate negative residual. Weights are text, sparse, and shared among boards. Assertions must remain enabled.
