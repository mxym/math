# No cubic 24-vertex component in the all-rank no-026 ordinary 123 graph

Zhang, Yongxian

The lower bound on the size of any cubic component of the ordinary Fano-translation graph of genuine 123s in the absence of genuine 026 improves to **at least 26**. Combine the [20- and 22-vertex exclusions](https://github.com/mxym/math/commit/c41f146086061646e8a32661f781c7330e12f502), the [no-flat theorem](https://github.com/mxym/math/commit/d35a7f0148d3b73516a8a05b499541898a789191) and the following complete n=12 per shore calculation. This is a component-size bound, not an exclusion of all cubes, all 123s or rank 38.

Use exactly the nonflat-root incidence parametrization of the 20/22 theorem: a first point, three pairs of distinct points on its three lines, and n−7 arbitrary further points. There are 1731 completed rooted boards at n=12. Of these 244 pass the requirement that every endpoint of a three-step nonbacktracking path is reached by at most two orders. In all six-cycles force the equalities of opposite directed edge vectors in the canonical orientation from point to line. Among the surviving boards the counts by numbers of equality classes are (1:134, 2:73, 3:7, 4:15, 5:14, 6:1). All but one identify two incident directions, impossible. The remaining board, with point subsets coded by 0-based binary masks, is
```
7,25,97,1154,2180,1288,2320,1568,2624,322,524,176.
```

Label its six remaining classes by first occurrence in the enumeration; denote the physical oriented Fanos by F0,...,F5. They need not be on different physical lines a priori. Consistent differences along every cycle sum to zero. BFS integrating the six signed edge labels produces the following two independent closure relations, among others,
```
 (1,-2, 1,-2,1, 1) · F=0
 (2,-1,-1,-1,2,-1) · F=0.
```
Adding and dividing by three gives F0+F4=F1+F3. Classes 0 and 1 meet at some vertex, and so do 0 and 3. Two distinct paying orientations always have mutual inner product 2 or 4; reversing both at a line-side vertex preserves the product. Thus 14+F0·F4=F0·F1+F0·F3∈{4,6,8}, requiring F0·F4∈{−10,−8,−6}. This is impossible for distinct Fano lines (only ±2,±4 under these assumptions) or identical lines (only ±14). This does not assume independence of physical Fanos or a specific Seidel rank.

Run `node verify.js 12`. The final check is generic: collect all labeled cycle sums, try normalized sums and differences of pairs of closure rows, and for each nonzero coordinate test the possible inner products against that physical Fano. The incidence masks are a diagnostic consequence, not a hardcoded filter.
