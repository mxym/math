# An exceptional norm-28 shore collision forces a binary nine-site support

Zhang, Yongxian

Use the [global signed-shore transform](2026-12-21-independent-neutral-shore-transform-injective.md). Suppose an actual double output occurs in its only exceptional radius, r=14. Its physical three-half configuration has independent union X=X₀∪X₁∪X₂ of size 18, with each (Xᵢ,Yᵢ) of sizes (6,8) and bidegrees (4,3). The three Y-to-Y links are perfect matchings. In the remaining population W of 57 physical points, each point sees the same number a of neighbors in each X group.

**A triangle and a six-site 2-factor are forced.** As vertex neighborhoods are matchings, each has at most seven neighbors in the independent set X. Hence 3a≤7 and a≤2. The first moment over W is Σa=60: each Xᵢ uses four neighbors in Yᵢ. The second is Σ binom(a,2)=2 binom(6,2)−8 binom(3,2)=6, using the two common neighbors per pair of Xᵢ. Consequently exactly three W sites have a=0, 48 have a=1, and six have a=2. Denote the a=0 sites by E and the a=2 sites by H. These are actual site sets, not fitted degree distributions.

On the full graph put T=1_H−1_E. Then
```
     A1_X = 3(1−1_X+T),
     A T  = 2(1_X+T).
```
The first identity enumerates the incidences at X, Y and W. The second follows from A²=12I−A+2J, using |X|=18. At any e∈E the difference between its H and E degrees is −2. There are just two other E sites, so E must be a triangle and H must miss it. Then each H site has two H neighbors. H is either a six-cycle or two triangles.

In particular **E∪H is a support of a weight-nine binary adjacency-kernel word**: the induced degrees on E∪H are even, and outside it the degrees into E plus H have the parity of d_H−d_E=2[x∈X]. It lies in one of the two [known 2-factor decks](../unpublished-neighbor-sieve/binary-nine-support.md), 6+3 or 3+3+3. We do not exclude either deck.

**Strict structure on the sixty sites far from E.** Any outside vertex sees at most one site of E (an E edge already has its cap in E). A vertex outside E,H,X sees equally many H and E sites, hence at most one each. Thus the 36 vertices in the three physical E wings each see one H and three X, whereas the remaining 36 far sites B miss H and see three X. X misses the triangle, and each X site has two H neighbors by the second identity. Codegree two gives each far site exactly two contacts in each E wing. It follows that on the far population (H,X,B) the exact quotient of within-far neighbor counts is
```
      H  X  B
 H    2  6  0
 X    2  0  6
 B    0  3  5
```
In particular B is the 36-site 5-regular zero layer of the binary support, while X and the E wings have the extra labeled three-half structure. For two H vertices all shared neighbors lie in X or H: every wing site sees only one H, and all other sites outside X and H miss H. Therefore in the six-cycle case their shared X counts at cycle distances 1,2,3 are respectively 1,1,2. In the two-triangle case their shared X count is zero within one triangle and two across the two triangles. Each half Xᵢ contributes a 2-regular multigraph of pairs on the six H sites, since each Xᵢ vertex meets two H sites and each H meets two vertices of Xᵢ. These are additional necessary incidence restrictions, not physical completion claims.
