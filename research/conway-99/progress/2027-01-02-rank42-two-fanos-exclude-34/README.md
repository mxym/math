# Rank 42: two Fano axes rule out 34 ordinary axes

Zhang, Yongxian

Let D be the number of ordinary norm-16 axes and F the number of Fano norm-14 axes in a putative SRG(99,14,1,2). At station 7-rank 42, with no palette assumption,

**D = 34 implies F ≤ 1. Equivalently, F ≥ 2 implies D ≤ 33.**

Both types are counted up to sign.

**Scope and priority.** This is an independent argument for a narrower statement, not an improvement to the Fano bound. The [earlier physical Fano theorem](../2026-12-24-no-orthogonal-fano/#from-eligible-roots-to-all-physical-fano-fields) already excludes any two perpendicular Fano axes at every rank, hence F ≤ 1 at rank 42 without assuming D = 34. The following argument does not use that stronger exclusion. Its obstruction is a rational plane left by projecting away four physical stations. A trace test and a determinant test on its vectors are incompatible.

## 1. Four stations missed by all ordinary axes

Suppose D=34 and choose two distinct Fano axes. The [two-family reduction](../2027-01-02-rank42-ordinary-heavy-bank/) and [34 bound](../2027-01-02-ordinary-orthogonal-eighteen-seventeen/) give two mutually perpendicular families, of sizes 18+16 or 17+17, oriented with all internal off-diagonal products +2. Within each family fields agree in sign on intersections by the [rank-free ordinary pair theorem](../2027-01-02-all-rank-ordinary-no-light-pair/) (an opposition would require a repeated same-shore pair or its excluded light square). All these fields are genuine integral neutral −4 eigenvectors.

The [rank-42 residue plane](../../unpublished-neighbor-sieve/rooted-rank32.md) is anisotropic. Each Fano has norm 14, hence zero image and product divisible by seven with every integral neutral field. A Fano is perpendicular to every ordinary axis and to the other Fano by the [product bounds](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md). Write Sᵢ for its 14-site support, Wᵢ for the 15 sites blind to it, and fᵢ for its signed vector. The two [Hoffman ends](../../four-root-exclusion/) Cᵢ⁺, Cᵢ⁻ are Wᵢ with the respective seven-point shores adjoined. Every intersection of a shore of one Fano with a shore of the other is one station. Their four points, called pins here, have sign pairs (++),(+−),(−+),(−−). The Wᵢ are disjoint and miss both supports.

An ordinary axis can meet a perpendicular Fano in zero, two or four support sites. Two sites constitute the two-pin type A₂; four force the two-edge type B by the [mixed four-point theorem](../2027-01-02-mixed-zero-four-125/). Two orthogonal Fanos cannot both be A₂ partners of one ordinary by [the two-pin result](../2027-01-02-orthogonal-fano-ordinary-one/), or both B partners by [the two-edge result](../2027-01-02-mixed-two-disjoint-edges/). The mixed case is checked in §5. Thus every ordinary misses at least one of the two Fano supports. In particular **each of the four pins is empty in both families**. This already rules out 18+16: [eighteen coherent axes miss at most one site](../2027-01-02-ordinary-eighteen-one-empty/).

## 2. The rational six-space for 17+17

Use the remaining family sizes 17+17. Let V contain the 34 ordinary columns. Write a,b for the two loads at a site and s,t for their signed sums. Thus |s|=a and |t|=b. Each block has Gram 14I+2J, with inverse (I−J/24)/14. Consequently for either load
~~~
Σa=272,    Σa²=816,    Σ(a−3)²=75 .
~~~
In particular a≤10 by (272−a)²≤98(816−a²), and likewise b≤10.

The neutral eigenspace has dimension 44 and orthogonal projector (27I+J−9A)/63, where A denotes adjacency. By the [integral lattice determinant](../2026-12-22-point-gram-square-minors/) its rational determinant is a square: 9·7⁴². All determinants of subspaces below are taken in rational bases, modulo nonzero rational squares. The ordinary span has square determinant as its two Gram blocks are identical.

Put Tᵢ=1_{Cᵢ⁺}+1_{Cᵢ⁻}−(4/9)1. Each end has neutral centered vector 9·1_C−2·1 of squared norm 1386, hence again zero image in the residue plane. It follows that 1_C·d is divisible by 7 for every ordinary column d; by the [five-point bound](../2027-01-02-hoffman-ordinary-shore-cap-five/) it vanishes. The Tᵢ are therefore orthogonal to V. They are orthogonal to both fᵢ as well: within a pair the two signs contribute equally, and across pairs each end meets each of the two shores once. The fᵢ contribute Gram 14I. Within one pair of ends their intersection has size 15, and across pairs it has size 1. Hence
~~~
Gram(T₁,T₂) = (14/9)(45I−10J),       det class = 5 .
~~~
In fact 45·25=1125. Removing these four directions and the ordinary span leaves a rational six-space of determinant class 5.

Here are the entries of **5040 times the projector** onto that six-space. Write uᵢ(x)=9Tᵢ(x), which is 5 on Sᵢ, 14 on Wᵢ and −4 on the remaining bright sites. The part subtracted for the four end directions is
~~~
E(x,y) = 360 Σᵢ fᵢ(x)fᵢ(y)
       + (8/45) [5 u(x)·u(y) + 2 (Σᵢ uᵢ(x))(Σᵢ uᵢ(y))].
~~~
Indeed (45I−10J)⁻¹=I/45+2J/225. Set H=2A+VVᵀ. Before removing the pins the diagonal entries are
~~~
2240 − 360(a+b) + 15(a²+b²) − E(x,x),
~~~
and the off-diagonal entries are
~~~
80 + 15(sₓsᵧ+tₓtᵧ) − 360 Hₓᵧ − E(x,y).
~~~
These follow by subtracting the two ordinary projectors just given. Scaling by 5040 is only for arithmetic; when a block has even dimension its determinant class does not change.

## 3. Removing the four pins

Project the four coordinate vectors of the pins into the six-space. As the pins are empty, their scaled Gram has diagonal 1440. Two pins sharing one sign are nonadjacent by independence of a Fano shore, and their Gram entry is zero. The two opposite pairs have entry 0 or 720 according as they are adjacent or not. Consequently this Gram is positive definite, with two blocks of order two, each of determinant class 1 or 3. Their orthogonal complement **inside the six-space** is a rational plane of determinant class 5 or 15.

Write W=W₁∪W₂. For a site in W and any pin, there is no adjacency, E(x,y)=80, and the ordinary term is zero. Thus the projections of all 30 W-sites already lie in that plane. In particular their scaled diagonal is still
~~~
q(a,b) = 2016 − 360(a+b) + 15(a²+b²).
~~~
For two distinct W-sites of loads (a,b),(c,d) the scaled scalar product is
~~~
z = ±144 + 15(±ac ±bd) − 360j,      j=Hₓᵧ.
~~~
The leading sign is negative in the same Wᵢ and positive across W₁,W₂. The two other signs are the relative signs within their respective ordinary families. We may relax to all integers |j|≤36. For some fixed h∈{5,15} every such pair satisfies
~~~
h ( q(a,b) q(c,d) − z² )  is an integer square.
~~~
Indeed independent projected vectors give a rational basis of the plane, so their scaled Gram determinant has the same square class; dependent ones give zero. A rational square which is an integer is an integer square.

## 4. Neither possible small load works

The total of (a−3)²+(b−3)² over all 99 sites is 150. The four pins already spend 72. Each of the 20 sites in just one Fano support spends at least one, since E(x,x)=1984/5 there and loads (3,3) would have negative diagonal. Hence all 30 W-sites together spend at most 58. Some W-site has cost at most one. Loads (3,4) or (4,3) give q=−129, leaving only (2,3) or (3,3) up to exchanging families.

The accompanying elementary integer loop tries both determinant classes, every load up to ten with nonnegative diagonal, every family order, all signs and every allowed integer j in the relaxed interval. It gives:

* At anchor (2,3), every other W-site also has loads (2,3) up to order. But each q is then 411. Their sum 30·411 exceeds 2·5040, the **entire trace** of the scaled plane projector.
* At anchor (3,3), every other W-site has (0,0) or (3,3). Moreover any two (3,3) sites in the same Wᵢ must have both relative signs positive and j=0, with z=126. Thus their ordinary incidence rows are disjoint: all terms in Hₓᵧ are nonnegative here. At most five disjoint sets of size three can occur in a bucket of size 17. This leaves at least 20 empty W-sites, costing at least 360 against 58.

Both contradictions concern the actual putative graph; neither assumes a projected candidate extends. This finishes the exclusion.

## 5. The mixed A₂/B check and reproduction

For the only additional physical input in §1, take the signed and fully labeled B templates of [the two-edge enumeration](../2027-01-02-mixed-two-disjoint-edges/) and the A₂ templates of [the two-catalogue verifier](../2027-01-02-mixed-path-and-two-pin-disjoint/). Both are generated on all 243 canonical ordinary hosts with the same ordered high sites, low capacities and Fano labels. The latter file also generates path templates; they are not used. Compare the full Cartesian product on each host, including all identifications allowed at a repeated footprint. A pair of orthogonal Fanos has exactly one common site in each of the four sign cells. Thus in the cited cross checker only bit zero, the table (1,1,1,1), is needed. The checker retains every alignment not ruled out by its geometric tests, including budget exits. None of 575,040 template pairs survives. No inference from the absence of pairs of some *other* sign pattern is needed.

Run `python3 -IBu cross.py` in a full checkout (Python 3.10+ and GNU C++17) to regenerate and check the two fingerprinted inputs and compare all hosts. For split replay the two optional files are the exact B and two-pin/path streams, in that order. The fast rational-plane part is independent: run `python3 -IBu verify.py` with just standard Python. Only the two stated hypotheses on rank and axis counts are tested; no claim about 34 axes with zero or one Fano is made.
