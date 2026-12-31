# A singly occupied tip in every five-axis Fano pencil; at most 35 four-contact pairs at F=32

Zhang, Yongxian

In a putative station-rank-38 SRG(99,14,1,2), select any five different Fano axes through the same vertex x. At least **two** of the fourteen physical edges incident to x are in exactly one of the five supports. In particular, if the whole graph has 32 Fano axes, the number h of unordered pairs with absolute product four is at most **35**. There is no palette assumption. This does not exclude 32 axes.

## Ruling out a fully doubled pencil

Orient the five axes positive at x. Each uses four of the fourteen tips in N(x), and by the [physical edge bound](../2027-01-01-fano-coedge-at-most-two/) each tip occurs in at most two of the five. The number of tips occurring just once is even. If it is zero there are ten double tips and four empty tips.

As in the [rooted enumeration](../2026-12-31-fano-seven-light-sixteen/), each double tip gives an edge of a 4-regular multigraph on the five labels. A pair of labels with multiplicity 0,1,2 has absolute product 1,2,4 respectively. Suppose q of the label pairs occur twice. When q=0 we would have five mutually two-contact axes through a vertex, [already excluded](../2027-01-01-fano-five-at-one-no-ten/).

For q=1,…,5 choose all q doubled pairs and all 10−2q other simple pairs. Reject excessive degree. The total degree is twenty so the remaining degrees are all four. Quotient these graphs by the 120 permutations of the labels. For q=1,4 there is no graph. For q=2,3,5 there is one graph each. Retain the full list of label permutations preserving each graph.

Generate every matching into seven mate pairs of the fourteen named tips, requiring disjoint memberships at mates. A simple label pair must have a mate crossing its exclusive triples. Taking the least sorted list of paired masks under the allowed label permutations identifies exactly data related by relabeling. Each remote positive site is a pair of tips of its field. The three private remote negatives match the six tips in the three unused mate pairs, using no mate edge: enumerate all eight options per field and require disjointness from positives and from one another. For the signed step compute the stabilizer of each paired list by trying every allowed label permutation and every bijection of the seven mate pairs with independent swaps of their endpoints that induces it. Use the least full image of the private matchings under these permutations; a match of keys thus supplies an actual relabeling.

Apply the pinned template, blind-list and simultaneous tests of the [six-axis proof](../2027-01-01-fano-five-at-a-vertex-33-total-510/), specialized to five fields but retaining seven mate pairs, fourteen terminals and all 84 remote sites. A two-tip overlap must use the [non-cheap option](../2026-12-31-fano-four-no-cheap-edge/). As there, an incomplete blind list is ignored in its entirety, a bounded local row supplies no extra deduction, and an unfinished joint search keeps its diagram. All joint survivor lists are empty. No exhaustion guard can certify impossibility.

    q   mate lists   keys   signed   signed keys  templates  blind  joint
    2        3396      22     1608        568          515     364      0
    3        4752      17     1332        528          192      51      0
    5       10896       7     1214        227            0       0      0

For q=2,3,5 the final joint stage has respectively 50,23,0 incomplete individual lists and no joint-limit exits. This proves the pencil assertion.

## Global accounting

Assume now F=32. Write k and w for support and blind multiplicity at a station, δ=5−k, D=Σδ², W=Σδw. Let a,b,c,d,z denote the numbers of stations with δ=1,2,3,4,5 respectively. From the [deficit identities](../2027-01-01-fano-five-at-a-vertex-33-total-510/),

    Σδ=47,     W=D−11−4h,     w=2−δ+(Aδ)/2.

If B is the number of two-contact pairs then 2B=565+D−6h: the two-contact degree of axis f equals 25 minus three times its four-contact degree minus the sum of δ on its support. The sum of these latter deficits is 235−D. A two-contact pair shares one physical edge, a four-contact pair shares four, and no edge is used by more than two axes. Thus the number E of singly occupied physical edges is

    E = 28·32−2B−8h = 331−D−2h.

At a station of multiplicity k, let u of the incident edges be singly occupied. The local lower bounds for u/2 at k=0,1,2,3,4,5 are respectively 0,2,2,1,0,1. For k=2 the pair shares at most two tips. For k=3 at most two of the three pairs can have product four by [triangle-freeness](../2026-12-31-fano-four-contact-triangle-free/), hence at most five double tips among twelve occurrences. For k=5 use the new result. Summing gives

    331−D−2h ≥ 99−a+c+d−z.

## The zero-support sites

Let Z be the z sites with δ=5. At a site outside Z with **positive** deficit j=1,…,4 and t neighbors in Z, its contribution jw−[j=1] to W−a is at least 5t/2. For t=0 this follows from w≥max(0,2−j). For t≥1 use w≥2−j+ceil(5t/2); each of the four values of j gives the inequality.

Each member of Z with positive w contributes at least five itself. At one with w=0, Aδ=6, so at least one neighbor has deficit in 1,…,4 since six is not divisible by five. Each such incidence is paid for by the preceding bound, even when the same neighbor serves several members of Z. Thus W−a≥5z/2.

Put Y=c+d+3z/2. Combining with the singly occupied edge count gives

    6h+Y ≤ 221.

On the other hand

    11+4h ≤ D−a = 94−2a+3c+8d+15z ≤ 94+10Y.

Consequently 64h≤2293, giving h≤35 by integrality. This step uses neither an assumption of zero blind incidences nor an inference from a bounded search.

Run `python3 -IBu verify.py` with the folder `2026-12-31-fano-seven-light-sixteen` as a sibling, or pass its path as argument. Requires standard Python 3.10+ and GNU C++17. The three upstream input hashes are checked. The five-label populations and every matching are generated from scratch. Run `python3 -IB scalars.py` to check the numerical inequalities and independently enumerate all 3^10 labeled multiplicity assignments. Exactly 1, 30, 30 and 12 assignments qualify at q=0,2,3,5, respectively, each class a single orbit.
