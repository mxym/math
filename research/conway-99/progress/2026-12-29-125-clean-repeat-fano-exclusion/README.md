# Two zero-cap genuine 125s at the same two positive edges never differ by a Fano

Zhang, Yongxian

In any SRG(99,14,1,2), take two genuine 125s whose positive shores contain the same two matching edges X. If neither source has a negative edge with a positive triangle cap, their difference cannot be a Fano (neutral norm 14). Equivalently, the **genuine 230 term drops entirely** from the [whole-graph same-key zero-cap repeat bank](https://github.com/mxym/math/commit/a28775a3b69ac064c440cb3a7d856a63237d7dd9). This result needs no absence, nativity or rank assumption. It does not exclude general Fano pairs with a positive-capped negative edge somewhere, nor all genuine 230s or all two-edge 125s.

**From real fields to four actual Fano edges.** Keep the notation of the linked inverse: each source has the four common positives X and a disjoint private positive triple, ten common negative two-neighbors B2 of X, and eight additional negatives in its one-neighbor layer B1. Distinct private triples are disjoint by the unrestricted [five-positive inverse](https://github.com/mxym/math/commit/2ea2f1a043a376280bb3cfe3412f57413272c01e). If the two additional sets of eight negatives meet in c, the unit difference has norm 22−2c. A Fano requires c=4. Its support has two shores of seven, independent, with cross graph the complement of the order-two projective plane. Label the shores by the seven nonzero binary triples; for convenient identical labels on the two sides a cross edge is x·y=1 modulo two. Every exterior station sees either zero or exactly one site on each Fano shore. For example the two canonical Hoffman 22-cocliques are respectively its seven positives and fifteen blind sites, or its seven negatives and the same blind set. The signed field equation gives equal numbers toward both Fano shores outside; the common-neighbor bound together with the Fano's complement-of-plane cross pattern also gives at most one: two distinct points of one shore already have their two commoners on the other.

At x∈X the two sources differ on the free matched pairs described in the [inverse](https://github.com/mxym/math/commit/a28775a3b69ac064c440cb3a7d856a63237d7dd9). If they agree in c_x of their two binary choices, then x sees 2−c_x Fano points in each sign. Summing over X gives eight minus four, namely four per shore. The one-per-site bound forces exactly one at each x. Its two Fano neighbors are the ends of a **single matched pair in N(x)** (the unique differing bit), so they are adjacent and x is the unique cap of their Fano edge. The four edges have disjoint Fano endpoints: the supported one-neighbors are in B1, with a unique neighbor in X. Their eight endpoints are written p,n by shore; the remaining three points on each shore are exactly the private positive triples P,N. With orientation chosen appropriately, the first source has positives X∪P and known Fano negatives n; the second has positives X∪N and known Fano negatives p. The two fields agree off the Fano.

**Only 770 four-matchings need a positive-matching assignment.** Put C=L∩L' (four negative one-neighbors common to the two sources). Since each site in C is negative in a source and sees only one point of X, the equation AY=−4Y−2 requires it to see at least one of that source's three private positives. Each C site therefore sees exactly one member of P and one of N by the Fano property. For a private a∈P let b be its number of B2 neighbors. Its positive shore is a matching plus isolates. It has six negative neighbors; its eight common-neighbor incidences with X allow exactly 8−2b one-neighbors adjacent to a, among which 6−b must be first-source negatives. Thus b≤2. Now the first-source negatives at a consist precisely of its neighbors in B2, in C, and in n. The number of neighbors in n is 4−deg_N(a) from the Fano graph. Consequently deg_C(a)=2+deg_N(a)−b≥deg_N(a). Summing over the three a gives e(P,N)≤4. This is a restriction on one actual pair, not an assumption on its isomorphism type. Among 3,514 four-edge matchings, exactly 56 have e(P,N)=3 and 714 have e(P,N)=4; none have fewer. There are three possible matchings on their four determined caps X, hence 2,310 labelled boards. The 168 invertible binary linear maps on the first Fano shore induce inverse-transpose maps on the other, and the shores may be exchanged together with the two sources. Applying only these legitimate relabelings and the inherent order-free description of two matching edges partitions all 2,310 possibilities into 11 disjoint orbits. The verifier proves coverage and disjointness directly, without assuming any automorphism of the 99-vertex graph.

**A two-field, 18-station integer test.** The labelled board consists only of the 14 Fano points and X. Its induced adjacency is fully determined: Fano edges, the four cap incidences with their respective two parents, and the matching on X. Write S for this 18-set. All positive points of both fields are already named. At each remaining point z the two signs agree with value s. There are four possible categories:
  
| neighbors in X | s | population |
|---:|---:|---:|
|2|−1|10 (all B2)|
|1|−1|4 (all C)|
|1|0|20 (remaining B1 after eight named Fano vertices and four C)|
|0|0|47 (B0 minus six named private positives)|

Enumerate every mask of z on S using its X neighbor count and either no Fano neighbors or one on each shore. A candidate must respect codegrees with every named point, and cannot fill a named pair whose quota is already zero. If z and two *adjacent* named neighbors form a triangle of signs +,−,− in either source, discard this mask by the actual clean hypothesis. For a station of known sign s in a source (named or not), its required number of **unnamed negative neighbors** is
~~~
 ν = 4s+2 + (positive neighbors on S) − (negative neighbors on S).
~~~
This uses that every positive is on S. Both sources must give the same ν since exterior negatives coincide. Require 0≤ν≤14−|mask|. For a station in C its entire negative degree is zero: it sees one X and at most one private positive, while its total positive degree is its negative degree plus two. For a zero no more than two positives can be seen: the 21 positive pairs require 40 commoners with multiplicity; if the 18 negative degrees are d≤2, their positive degrees are 2+d, and summing d gives 10 from 46 edges between shores. Thus negative stations already consume 38+#(d=2) of those 40, leaving at most two witnesses counted with multiplicity on zeros. In fact the inequality 38 lower bound uses only binom(2+d,2)≥1+2d; no negative-degree classification is necessary for the two-positive limit.

Let A be the named adjacency. Each allowed exterior mask gives a column of nonnegative multiplicity and the following exact equalities on those columns:
* each distinct named pair u,v needs 2−A_uv−(A²)_uv more common neighbors;
* each named u needs 14−deg_S(u) more neighbors, and exactly ν(u) of them must be negative;
* the four category totals are as displayed.

For every orbit the stored integer combination of these **193** rows is nonnegative on every admissible column but strictly negative on the physical right side. This uses no numerical optimizer to verify, no presumed realizability of aggregate profiles, and no third 125. Thus none of the 2,310 boards can occur. In particular, writing M for the actual zero-cap repeat pairs, the whole-graph bank becomes
~~~
 M ≤ 57 G222
     + Σ_(real W of type 226 or 228) floor(18−12e₊(W)/c(W)),
 c(W)=2 for 226 and 3 for 228.
~~~
Run `python3 -IB verify.py` from this folder. All proof arithmetic and orbit enumeration are in the Python standard library.
