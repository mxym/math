# A matched-station budget across all Fano switches and 851,802 non-Fano close pairs

Zhang, Yongxian

Use one point per real signed-unit 026 field up to sign. Put r(u,v)=26−|u·v| and let E_{7,e} count its unordered r=7 pairs of Fano old incidence e. Let L014 count physical Fano lines, M the number of physical 026 lines. For a line u, its two 13-site shores each induce j_u matched edges when true 337 is absent (0≤j_u≤4); the unique triangle mate of each such matched edge belongs to its opposite shore. Write A026 for the sum of the number of negative-shore edges over **all oriented** true 026s, so A026=2Σ_u j_u. This is the graph-wide physical quantity in the [real 234 / 026 edge inventory](https://github.com/mxym/math/commit/6483b203736832b93de8ad8ad32e5933fe6c3367), not the uncorrected raw two-station coefficient.

**Main consequence.** In all of Seidel rank 38 with no true 018 or 337,
```
E7 ≤ 2044 L014 + 10 A026,
E_{8≤r≤17} + 10 A026 ≥ 851802.
```
The second therefore requires at least 851,802 actual unordered non-Fano close pairs when all real 026s have independent shores. No absence of 020, 022 or 024 is assumed. With nonzero A026 this is a joint lower requirement, not an unconditional 851,802 pairs alone. It does not exclude the branch.

## Matched-site transfer

For a switch u,v=u−f, normalize the old word as in [the switch inverse](https://github.com/mxym/math/commit/f2c29a0cb8a81e8795d18002eee0a9de44ef2ea6). On the fourteen sites of f, exactly seven are occupied at each end, disjointly. In the chosen representation the active old group at u has three positive and four negative sites, and the active group at v is their complementary old group (after swapping shores, also three and four). If e is the number of opposite edges within the first active group, it is the same count in the other by Fano 4-regularity. All occupied sites off the support of f are unchanged.

Write ℓ_u(f) for the number of the seven real active old sites that have a same-sign neighbor in u. A same-sign edge cannot lie wholly in the active old group, since each Fano shore is independent. Nor can it lead to a blind site of f. Thus ℓ_u counts precisely the same-sign edges from the old group to the visible exterior, with no multiplicity. The same holds for v. Summing over the old sites, the total of these same-sign contacts is 2e−12, as obtained by counting 32 old/occupied-visible incidences and opposite-minus-same=56−4e; see [the joint minimum layer](https://github.com/mxym/math/commit/a7bc085a6de91cb863a4bb931fa1cf8004fbd936). Of the 2j_u same-sign edges on both shores of u, all except these ℓ_u lie in the unchanged exterior, with exactly the same signs in v. Consequently
```
ℓ_u+ℓ_v=2(e−6),     ℓ_u−ℓ_v=2(j_u−j_v),
ℓ_u=e−6+j_u−j_v,    ℓ_v=e−6+j_v−j_u.
```
These identities are independent of rank and do not require absence of 018.

In the sum over all actual switches at a fixed u, a fixed station x only pays when it is matched and lies in f. For a given u and physical f there is at most one projective switched neighbor: with the orientation determined by u·f=7 it is u−f. Thus any matched x pays at most the graph-wide number F_x of physical Fano lines through x. There are 4j_u matched sites. In fact, a same-sign edge xy at u has at most F_x+F_y−2F_xy usable physical lines through one endpoint, since any Fano containing both adjacent sites has opposite signs there and cannot switch u. Summing the exact two-end identity counts each switch once in
```
Σ_e (e−6)E_{7,e} ≤ (1/2) Σ_u Σ_{xy matched in u} (F_x+F_y−2F_xy).
```
At rank 38, F_x≤10 by [the rooted limit](https://github.com/mxym/math/commit/390f8744af53fd5ad4e35486b9cb6c412da38f35), hence the right is at most 20Σ j_u=10A026. Every switch with e>6 spends at least one unit, and none with e=6 spends anything. On the additional no-018 assumption the distinct e=6 layer is bounded by 2044 L014, without charging any of these matched units. This proves the claimed E7 upper bound. Now the [mixed angle/finite Gram price](https://github.com/mxym/math/commit/0b23ce75e28068aaae097a175ec2571fec896f9e) requires at least 994,882 unordered physical pairs at r≤17 everywhere on this face (M≥69,080); L014≤70 and r≥7. Subtracting the Fano supply gives 994882−2044·70=851802.

## Same- and opposite-shore inventories at one physical endpoint

This part holds at all ranks without true 337 and does not use absence of 018. Let m_u be the r=7 degree. For each switch f at u, its active old sites determine 12−e opposite-signed nonedges. A physical nonedge supports at most one Fano putting its endpoints in opposite shores, by the [all-rank nonedge theorem](https://github.com/mxym/math/commit/070deb2f082a755dd3ac874e8966baa045cccfd6). Opposite shores of u have 52+2j_u edges (each positive sees four opposite neighbors plus its same-sign degree), hence 117−2j_u nonedges. These are one shared stock across all f:
```
Σ_{f at u}(12−e_f) ≤ 117−2j_u.
```

Let Q be the number of actual four-cycles alternating between the two u shores. For the nine same-sign pairs among the seven active sites let n_i(f,u) count those having i=0,1,2 common neighbors in the opposite u shore. They are all genuine nonedges. In f two same-shore sites already have their two common neighbors on the other Fano shore, so the count i is read from the old active bipartite submatrix itself, not a prediction from a relaxed graph. Each same-shore nonedge is in at most three physical Fanos with the pair on one shore, by the [physical square limit](../2026-12-20-norm14-universal-at-most-207/README.md). In each u shore the number of nonedges with two opposite common neighbors is Q. The total number of opposite-neighbor wedges on pairs in that shore is (13−2j)·6+2j·10=78+8j. Of these, j are on adjacent pairs since each matched edge has precisely one opposite triangle mate. Subtracting twice Q gives the number having just one; subtraction from 78−j nonedges gives the number having none. Thus over both shores the three separate necessary conditions are
```
(Σ_f n_0, Σ_f n_1, Σ_f n_2) ≤ 3(2Q−16j, 156+14j−4Q, 2Q),
```
with the comparison coordinatewise. They use the same Q, not three different maxima.

The exact possible two-end profiles of (n0,n1,n2) are below. The count is the number of labelled old (three,four) words in the abstract Fano graph, *not* the count of graph fields. The two endpoint entries can be exchanged.
```
e=6:  (3,6,0)/(3,6,0) ×252; (4,3,2)/(4,5,0) ×168
e=7:  (1,6,2)/(1,8,0) ×168; (2,5,2)/(2,5,2) ×168
e=8:  (0,5,4)/(0,7,2) ×168; (1,4,4)/(1,4,4) ×189
e=9:  (0,3,6)/(0,3,6) ×28.
```
Every entry therefore satisfies 4(12−e)+n1+2n2≥27. Summing it and the physical inventories gives 27m_u≤4(117−2j)+3(156+14j)=936+34j. Also 3m_u≤117−2j since e≤9. At j=0,1,2,3,4 respectively the resulting degree ceilings are **34,35,37,37,36** (upper bounds, not attainment). These individual inequalities and the global matched-site transfer can coexist; do not sum their upper bounds as if they were disjoint supplies.

Run `python3 -I verify.py` to enumerate all 1,225 old words, their two-end profiles and the integer substitutions.
