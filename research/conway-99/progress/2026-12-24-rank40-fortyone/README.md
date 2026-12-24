# Rank 40: the global actual Fano cap is at most 41

Zhang, Yongxian.

The [elliptic-quadric character matrix bound](../2026-12-24-rank40-seven-and-fortytwo/README.md) gives at most 42 actual unoriented lines and a maximum of seven through a vertex. Here the equality case is excluded. No bare six-edge exclusion is required.

**Local fact at seven.** Orient normalized lines through p as in [the affine-clique theorem](../2026-12-24-fano-affine-cliques/README.md). Seven such residues lie on a plane conic in the elliptic quadric. Mark infinity, translate the one absent affine parameter to 6: the other six parameters may be taken to be 0,...,5, with normalized pairings (s−t)² after reparametrization. Actual scalings take all three square values independently. This is the **seven-row**, not the eight-row, enumeration. The 3⁶ choices give 66 Gram orbits. The same integral overlap-column enumeration as for eight, before adding mate or private information, gives 40 terminal incidence sheets. For 23 their maximum column degree is three, for 17 it is four; none has a terminal of degree five or greater. Each sheet has at least two terminals of degree ≥3, and the sum of the degrees of such terminals is at least seven. The code independently enforces these values. The input bounds are the old universal rank-40 edge cap six and actual edge angle-two triangle exclusion.

Suppose p is a point on seven supports and an adjacent q lies in at least three of these supports. If q also carries seven Fano lines then the two projective plane conics agree: their shared three residue points are noncollinear since an elliptic quadric has no projective line. A plane through these points is unique, and its conic contains eight projective isotropic points. Thus the two seven-element subsets share at least six lines. This contradicts the local maximum four on a terminal of p. Hence p has at least two distinct covered neighbors whose multiplicities are between three and six.

**Equality obstruction.** Suppose F=42. Use the complex 50 by 50 cubic-character matrix C with CC*=49I from the preceding global cap theorem and the same phase vector z on the F actual points (zero otherwise). Fix a physical line f. The numbers a,b,c of other lines meeting f in 1,2,4 points obey

    a+b+c=41,     a+2b+4c = Σ_{p∈supp f}(d_p−1) ≤84.

The squared modulus of the f-entry of Cz equals a²+b²+c²−ab−bc−ca, since multiplication by the unit phase of f gives a+bω+cω². Among all nonnegative integer triples satisfying the preceding conditions, the value is at least 49. Equality occurs only at (16,16,9) or (18,13,10), both of weighted sum 84. But ||Cz||²=49F. Thus every one of the F physical rows attains 49, forcing weighted sum 84 on every physical line. Every p on any support must therefore have d_p=7, since no support point has degree >7 and every support contains fourteen vertices. This contradicts the necessary covered neighbors of degree at most six. Hence F≤41.

```sh
set -eo pipefail
python -I gram.py | node sheets.js | node check.js
```
