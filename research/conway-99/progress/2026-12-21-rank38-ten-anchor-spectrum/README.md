# Ten-anchor propagation and the three-edge sparse fibers

Zhang, Yongxian

Use rank 38 and the established six-dimensional square-determinant native model over F7. A genuine 337 gives a norm-five line; distinct fields may give the same native line. Two fields are not jointly eligible precisely when the native product lies in {1,−1}, the condition being independent of projective signs. No common maximal extension for the whole family is assumed.

Fix ten pairwise non-coeligible actual fields, called anchors. Their ten lines are distinct. The ten-line two-graph classification of d03a5a7a applies: the negative triple count through each pair is t(i,j). Four anchors are type A and six type B. The t=4 locations are all six A–A pairs and three matched B–B pairs; t=3 on A–B and t=6 on unmatched B–B. Normalize the sign at each line by demanding positive product with a chosen A vertex labeled 0 (the vertex is isolated in the negative-edge sign graph). Label A=0..3 and match B as 45,67,89. There are 24 allowable normalized graphs, and they form one orbit under the 288 allowed relabelings fixing 0, permuting the other three A sites, permuting the three B pairs, and swapping individual B pairs. The representative below has Gram rank six. Any two labeled configurations with that Gram matrix therefore differ by a linear isometry of the native space: their vectors span, and a linear relation in either list is exactly a kernel vector of the shared Gram matrix. Hence matching corresponding columns defines a well-defined surjective isometry. This proves that the single representative suffices for the following eligibility census.

Over all 8,428 norm-five projective lines, the counts with k coeligible anchors, for k=1..10, are
```
10, 18, 120, 88, 744, 1296, 2248, 2631, 1008, 265.
```
The degree-one lines are just the ten anchors themselves. Thus any other field coeligible with just one anchor is a same-line duplicate; this implication also follows directly by unique completion of the other nine anchors. In particular, if the coeligibility graph on a fiber attains the Turán lower edge bound, its balanced ten cliques are each actual fields on one native line: take an anchor from each clique and apply degree one to the rest.

Degree two occurs only over the nine t=4 defect pairs, and exactly two lines occur over each. They are non-coeligible with each other, so if both are actual fields they can replace the two original anchors in a maximal non-coeligible ten-set. The two possibilities by defect are:
* A–A. If a,b are norm-five vectors and ε=a·b=±1, give both candidate vectors x,y the sign with a·x=a·y=2. Then b·x=b·y=−2ε, x·y=−1, and x+y=a−εb. The four vectors have rank three. In physical orientations a cross product +2 gives exchange 10,17,24 and a product −2 gives exchange 7,14,21; absence of 020 or 121 removes 10 or 7 respectively.
* Matched B–B. Both absolute products with the two affected anchors are zero, so the physical exchanges to them are 12 or 19. The four old and new vectors have rank four.

## Actual 12-vertex coeligibility graph when it has exactly three edges

By the ten-line bound there is no independent 11-set. The possible graph shapes, before the extra restrictions, are a triangle, P4, P3+K2, or 3K2 with the necessary isolated vertices.
* Triangle: this is the previously proved one repeated line.
* P4+8 isolates is impossible. Its two path endpoints and eight isolates are ten anchors. Each interior vertex has exactly one coeligible anchor, so they duplicate the lines of the two distinct path endpoints. Those anchor lines are non-coeligible, in contradiction with the interior edge.
* P3+K2+7 isolates: take the two P3 leaves, one K2 endpoint and seven isolates as anchors. The unchosen K2 endpoint duplicates its own anchor. The P3 center has degree two into the anchors, so its leaves must be one of the nine t=4 defect pairs, with exactly the physical possibilities above.
* 3K2+6 isolates: take an endpoint of each edge and the six isolates as nine anchors, and let z be their unique tenth modular completion. The line z is only a projective line, not an additional physical field. A missing endpoint that is not a same-line duplicate has degree two into the ten lines: it must be coeligible with z since otherwise the other eight actual anchors together with z would have two distinct completions. Thus each nondoubling edge uses a defect pair consisting of z and its selected endpoint. A type B phantom allows at most one nondoubling edge, its matched B pair. For a type A phantom, the three possible partners are the other A anchors. Exactly 1,6,6,2 choices of absent-or-replacement candidates over those partners are non-coeligible among themselves, by number of replacements 0,1,2,3. Thus if all three edges are nondoubling there are exactly two simultaneous modular replacements, not a physical realization claim.

Both all-nondoubling replacements have the same canonical physical-sign-free Gram matrix on their six endpoints. Orient the three original partners a_i to have z·a_i=1 and the three selected replacements x_i to have z·x_i=2. Both triples have internal products −1; a_i·x_i=−2; and a_i·x_j=1 for i≠j. The six vectors span the native space, with no linear relation. These facts are modulo seven; physical field signs may independently differ from these normalizations.

## Exact replay

Run `python3 verify.py` (standard library). It generates the 24 normalized sign graphs anew, checks the single orbit and representative, and regenerates the full line spectrum. Prerequisites: [ten-line two-graph classification](../2026-12-21-rank38-ten-337-differences/README.md) and [unique nine-line completion](../2026-12-21-rank38-nine-line-completion/README.md).
