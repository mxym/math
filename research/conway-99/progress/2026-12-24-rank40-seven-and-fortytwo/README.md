# Rank 40: at most seven true Fano lines at a point, at most 42 in total

Zhang, Yongxian.

Count actual unoriented integral Fano lines. Rank 40 and the strongly regular parameters (99,14,1,2) are assumed. This is a restriction on inventory, not exclusion of either rank 40 or the graph.

## Eight lines through one point are impossible

The [elliptic-quadric theorem](../2026-12-24-fano-affine-cliques/README.md) gives the prior point cap eight. Orient all eight positively at p; fix one marked line at infinity. The other seven, normalized to scalar product 1 against infinity, correspond to all seven positions of one affine F7 line in the F49 plane. Their mutual normalized products are c(t−s)². The scalar c is a nonzero square because all actual pairings at p and all normalization factors are squares; reparametrize that affine line to take c=1. Thus the products with infinity are a_t∈{1,2,4}, and the finite pair products are a_t a_s(t−s)² mod 7. Enumerate all 3^7 slope scalings. Canonicalization performs actual row permutations only; 48 distinct Gram representatives result. Actual absolute products are determined uniquely by their residue magnitude because 1,2,4 give the three distinct nonzero classes modulo sign.

The eight four-sets of negative terminals on N(p) must have pairwise overlaps 0,1,2 according as their products are 1,2,4. Reconstruct every multiset of incidence columns, using the [rank-40 six-line edge bound](https://github.com/mxym/math/commit/259d341fd608967d039d7bf461e29bb97958b70a) and the [all-rank prohibition of a triangle of angle-two lines on one edge](https://github.com/mxym/math/commit/62087727d3defe0f97a1a197fc66db167ff6aa4f). A column of size ≥2 is any allowed row subset whose induced pairs still need one common incidence each. Choose a pending pair and branch over a column containing it. When that pair must be covered twice one may require subsequent choices *for that pair* to have nondecreasing index: the first choice can always be the least of its still needed columns in a completion. Stop when all pair counts are met, fill row degrees to four by singletons and the fourteen terminal sites by empty columns. Deduplicate just identical sorted lists. This gives 11 incidence sheets.

Enumerate actual terminal mates (permutations of identical incidence columns are harmless). A row must be transversal; if two rows share exactly one terminal, a mate must cross between their private triples as in the [four-pencil proof](https://github.com/mxym/math/commit/6786eef540ad554175ca063d707bd6d9d9ea8020). The census gives 427 mate assignments. A row's six positive far sites are all pairs of its four terminals; choose the three negative far sites as a cross-matching among the three unused mate groups (eight ways). They avoid every positive and are private across the different fields. 238 mate assignments have a placement available in every row individually and 156 full signed boards result. Other than equal-column permutations there is no quotient on the private sites.

### The 15 blind sites as an exact cubic graph

For each row f its blind set W_f contains only remote sites, since p and its 14 neighbors are in contact with its support. Identify a remote site with the pair of its adjacent terminals, which must be nonmates. A support terminal has zero neighbors in W_f and each of the ten remaining terminals has exactly three, by A1_W=3·1_visible. Thus W_f is a simple cubic graph on the ten unselected terminal labels. Its edges cannot be any mate pair, any private negative of f, or any pair with a terminal of f. A positive is automatically excluded. No structure of the unknown far-far adjacency matrix is needed.

For every other row g put k=|S_f∩S_g| for terminal four-sets. Let P'_g,N'_g be its far positives and negatives. Apply the [support/invisible theorem](../2026-12-20-norm14-support-and-zero-set.md) and [contact table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). In order (|W_f∩P'_g|,|W_f∩N'_g|,|W_f∩W_g|), the requirements are:
* k=0: (3,0,3). The unique shared positive point is p, hence the signed identity forces the three invisible contacts all positive.
* k=1: (1,1,2).
* k=2: (e,e,5e) for one common e∈{0,1} in both directions.

Enumerate each row's cubic edge sets: at an undecided terminal with residual required degree h, exhaust all ways to select h of its remaining incident edges. Reject only an impossible terminal degree or a support-contact count outside the displayed possibilities. For 155 boards one of their rows has no admissible cubic graph even by itself. For board 77 each of the eight rows has exactly three admissible cubic graphs. Exhaust compatible choices, enforcing the displayed pair intersections and the common value of e: none of the three first choices has a possible compatible choice in every remaining row. The enumeration gives 4,378,407 single-row recursion nodes in total. No circuit on far sites, opaque data, linear solver or floating tests enter this proof.

## A global cube-root character bound

This also gives a stronger whole-graph bound than the direct incidence count of 49. The elliptic quadric is indexed by F49∪{∞}, one index per possible Fano line (distinct physical lines cannot map to the same index). Choose normalized representatives with pair products κ Norm(t−s) for different finite t,s and product 1 against infinity, as in the same affine chart; κ≠0. Let ω be a primitive complex cube root and χ:F7*→{1,ω,ω²} be the multiplicative character with χ(2)=ω. It is trivial on −1. Define the complex symmetric zero-diagonal 50 by 50 matrix C by C_st=χ(κ Norm(t−s)) and C_∞t=C_t∞=1. Its rows have squared norm 49. The inner product of a finite row and the infinite row is zero by the nontrivial character sum on F49*. For two different finite rows, x↦(t−x)/(s−x) maps x not equal to t,s onto F49* except 1, whose character sum is −1. The infinity entry contributes +1. Hence CC*=49I.

Pick either orientation for each physical field: its representative is a nonzero scalar times the chart representative. Set z_t to χ of this scalar, and z_t=0 for an absent line. Then z_t z_s C_ts is χ of the actual pairing; its complex phase determines the positive magnitude j∈{1,2,4}. On the three phases the weight j has mean 7/3 and takes the form 7/3+2 Re(a χ(j)), where |a|=√7/3 by the three-point discrete Fourier transform. For F actual lines and maximum point multiplicity m,
    
    (7/3) binom(F,2) − (7√7/3)F ≤ Σ_{f<g} |supp(f)∩supp(g)|
                                   = Σ_p binom(d_p,2) ≤ 7(m−1)F.

Indeed the physical support overlap is j, and |zᵀ C z|≤7||z||²=7F, with unordered and ordered pairs accounted for as displayed. The right side uses Σd_p=14F. If F>0 this gives F≤1+6(m−1)+2√7. With m≤7 established above, F≤42. With only the previous m≤8 it already gives F≤48.

```sh
set -eo pipefail
python -I gram.py | node sheets.js | node mates.js | node cubic.js
```

No conjectured larger exclusion is used.