# Rank 40 has at most 39 physical Fano lines: typed two-ended charging

Zhang, Yongxian.

Let F count actual unoriented Fano lines, and d(p) the number of their supports through p. The [preceding theorem](../2026-12-24-rank40-forty/README.md) gives F≤40 and d≤7. This note excludes F=40. It is an inventory bound, not a nonexistence proof.

## Type a physical heavy terminal on both sides

Orient the lines through a site p so that their values at p are positive. Their four negative neighbor sets S_i on its 14 actual terminals have overlaps 0,1,2 at respective pair angles 1,2,4. These angles are the true support overlap magnitudes, independent of the choice of orientation. For a neighbor q write C={i:q∈S_i}; these are precisely the lines covering the edge pq. At a high (d=7) p all its residues lie on one eight-point plane conic in the 50-point elliptic quadric; its terminal columns have size at most four, by [the 40 seven-line sheets](https://github.com/mxym/math/commit/f883622a). Call an edge heavy if |C| is 3 or 4. Its **type** is k=|C| together with the unlabelled angle-four edge graph among these k lines; all other pairs in this set meet at angle two. Encode by taking the smallest binary integer whose bits in lower triangular row-major order say angle four, over all permutations. The graph is the same at both ends.

Two distinct high sites cannot have the same plane conic: their two seven-subsets would share at least six physical lines (distinct true Fano residues are distinct projective points). If the sites are adjacent this contradicts the four-terminal cap. If not adjacent, two shared lines meet in their common square: a two-overlap cannot contain a nonedge by [the nonedge exclusion](https://github.com/mxym/math/commit/070deb2f082a755dd3ac874e8966baa045cccfd6), and a four-overlap is a square. Its other two vertices are the unique two common neighbors of the sites. Consequently each of the ≥6 lines contains those two common terminals, again contradicting the four-terminal cap. In particular every heavy terminal of a high p is low: three common elliptic quadric points uniquely determine their spanning plane and conic.

For high p use as demand h_t the actual number of its heavy columns of type t. At low q get a rigorous upper supply as follows. For every column C of size 3 or 4, take the plane through its first three lines and let O be the subset of all d(q) lines in that plane. If the opposite endpoint is high, C⊆O and |O|≤|C|+1: at most one of the plane conic's eight points is absent at that high endpoint. Group columns by type t and equal subset O and count each group just once as h_t. Indeed O contains at least three lines, hence determines the plane; different high neighbors on that same plane are impossible. Distinct types may still overcharge the same plane, which only relaxes supply. Thus for each t the global sum of h_t over the high sites is ≤ its sum over the low sites. For d<3 supply is zero.

## Finite coverage, then one integer inequality

For d=3..6 fix one residue at infinity. Its actual pair products with the finite rows are square scalings a_i∈{1,2,4}, independent choices. By the [published affine chart](../2026-12-24-fano-affine-cliques/README.md), their mutual products have form a_i a_j c Norm(x_i−x_j). Translate and divide by the difference of the first two finite coordinates; they become 0 and 1 in F49=F7[i], i²=−1. The new c is a square because their actual product is square. All mutual norm differences are now square. Enumerate all subsets containing 0,1, all 3^{d−1} scalings and all three choices of c, deduplicating only row permutations. For d=7 use the already proved conic-line catalogue (the scalings on infinity-normalized parameters 0..5). The five Gram counts are 10,51,117,148,66. Reconstruct every incidence column sheet as in the seven-line proof: row size four; positive pair quotas 1 or 2; at most six at one terminal by the old edge bound; angle-two triangles at one terminal forbidden. For a still-needed pair the next column in its completion may be selected in nondecreasing index for that pair; remaining singleton and empty columns are forced. Two columns sharing ≥4 lines are excluded: at nonmate terminals in S_i∩S_j the two terminals are nonadjacent and their unique square is forced for every shared line (any two share that square), where [at most three Fano lines occur](../2026-12-20-norm14-universal-at-most-207/README.md); mate terminals never share even one Fano row. No actual mate or private completion is assumed. When computing O, the Gram of any triple is nonsingular (determinant twice the product of its three nonzero pairings); its orthogonal complement in the four-dimensional nondegenerate ambient space is a nonsingular line. Thus an additional row is in that plane iff the enlarged Gram rank stays three. Canonical planes are computed using this finite rank, not the real numerical rank.

Let g=(g1,g2,g4) count **unordered pairs** by angle at p. Assign the following integer type prices, all unlisted prices zero:
    
    type     3:1  3:3  3:7  4:12  4:13  4:31
    price     111   80   58   237   141   104.

Write v(h) for the weighted sum, ε=+1 on high sites and −1 otherwise. The exact enumeration gives for every site

    −855 d + 2(149g1 + 150g2 + 157g4) − ε v(h) ≤ 0.

For d=3,4,5,6,7 the respective numbers of distinct (g,h) profiles are 13,56,122,89,20, with largest left sides −1540,−1346,−788,−3,−1. The d=0,1,2 cases hold directly. Summing and using the physical demand≤supply removes the last term, so 2Σ(149g1+150g2+157g4)≤855·14F. For each Fano line count its other partners at magnitudes 1,2,4 by a,b,c. The same two-ended incidence can be read by line: 2Σ g_j=j Σ_f N_j(f), since each pair is present at exactly j sites, and is counted from both lines. Therefore

    Σ_f (149a+300b+628c) ≤ 855·14F.

Set F=40. For all nonnegative integers a+b+c=39 and w=a+2b+4c≤84 (sum of d−1 over its fourteen vertices), an exact three-counter loop gives

    20P +149a+300b+628c ≥ 13016,     P=a²+b²+c²−ab−ac−bc.

Consequently 20ΣP≥F(13016−855·14)>20·49F. The strict gap is 2640. This contradicts the [unitary cubic character row budget](../2026-12-24-rank40-seven-and-fortytwo/README.md), including only its occupied rows. Hence F≤39.

The price check uses standard-library integer arithmetic. Reproduce without cached profile data:

```sh
set -eo pipefail
for d in 0 1 2; do python -I price.py "$d"; done
for d in 3 4 5 6 7; do
  g=small.py; if [ "$d" = 7 ]; then g=seven.py; fi
  python -I "$g" "$d" | node sheets.js | node types.js "$d" | python -I price.py "$d"
done
```


Independent cold replay: all five catalogues pass, strict integer gap 2640.
