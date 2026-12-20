# The last pure A4 profile: a signed quotient and the three-edge obstruction

Zhang, Yongxian.

Assume the rank-38 Conway graph, a 24+12 connected triangle wing of the d4+d1 class, type A4, and its single pure unseen harmonic direction 2164 (same large-side data for B13/26/27). Use the preceding [six pure profiles](https://github.com/mxym/math/commit/f774924df818550f8d9216d2b2108ad9b2deeff8) for the reduction and canonical 731-row input; this package contains the identical global4-2164.in. We prove that each of the two six-vertex signed far shores spans **at most two edges**. The cases zero, one, two and mixed lost directions remain open.

The near wing is the disjoint union of a large piece W on 24 vertices and a piece on 12. Let C be the incidence of the 60 far vertices against W (four ones per row); F their adjacency. Common neighbours give FC=2J-C-CW. For the residues h printed in signed2164check.py, put P=(3,-1,-5,5,1,-3)/14 and Q=(5,3,1,-1,-3,-5)/14 on residues 1,...,6. Direct substitution in W gives -(I+W)P=-P+Q and -(I+W)Q=P+Q; each colour sum vanishes. On the far side y=CP is +1 on type19, -1 on type21, zero otherwise; z=CQ is +1 on types17/24, -1 on types22/28. Each signed shore has six vertices and the supports of y and z are disjoint. Hence Fy=-y+z and Fz=y+z. The other 12 near sites see equal numbers of both signs because their cross-contact product with the 24 sites is the matrix 2 minus same-colour incidence. At any y-support site the opposite y-degree is therefore one more than its own-shore degree: the two internal edge counts coincide, say e, and there are 6+2e cross-edges.

A genuine integer -4 field on the 99 vertices is r=+1 on W residues 3/6, -1 on 1/4, zero on 2/5, extended by y on the far points and zero on the rest. On W verify Wr+C^t y=-4r using the per-site quotas; on F verify Cr+Fy=-4y from the type list. Root rows vanish by colour sums, and the other component by the same cross-contact identity. No same-sign edge touches the old support; thus each full sign shore of twelve has e edges. This is **not** a norm-14 projection-lattice argument. For each of the 75 zero sites let a be its number of positive (equivalently negative) neighbours. On each positive/negative vertex its opposite degree is 4 plus its own degree. Put H equal to the sum of binom(d,2) over both internal shore-degree lists. Counting edges out of the positive shore gives sum a=120-4e. Counting pairs of positive neighbours gives sum binom(a,2)=60-9e-H: 132-e common witnesses globally by lambda,mu, less the witnesses on the plus/minus shores. Consequently sum (a-1)(a-2)/2=15-5e-H. In particular e<=3, and for e=3 every zero site has one or two positive neighbours, and each shore's inner edges form a matching.

## Finite elimination of e=3
1. From the physical 24-site pair quotas enumerate each of the signed types, without quotienting by an unknown graph automorphism. The two y shores have 37 possible six-word sets apiece. The z shores are each 2446 sets after matching physical site multiplicities. Distinct four-words cannot have three common coordinates. No two true far sites can have identical four-words.
2. For each of 37^2 ordered y-shore choices, enumerate its internal adjacency and then all cross edges using the degree equation and known common-neighbour and old-contact capacities. The 12-point counts for e=0,1,2,3,4 are 985680,1923760,32889,1061,0 (counts of labelled contact/edge charts, not graphs). For e=3, for every unchosen four-word allow every mask of contacts to these twelve sites consistent with Fy and common-neighbour caps. For each of the twelve anchors choose its remaining far neighbours (8 minus the already known far degree), matching exactly the still-needed 24 old-site counts and Fz, and respecting pair overlap at the anchor. Each true extension must pass each necessary individual test. Budget exhaustion retains, never deletes, a chart. Exactly one open chart of the 1061 survives. Its physical words and adjacency masks are in receipt.txt.
3. Build all non-anchor four-word/neighbour-mask alternatives for that chart, using the e=3 condition above. The remaining 48 far rows must meet all type/old-pair totals; each coincident old triple has capacity one; they must cover at each anchor its remaining far degree, signed difference and all 24 required contact sums; and anchor pairs have prescribed maximum common witnesses. Per-site profiles are chosen by indicator variables. This weaker bounded LP has 950 word-mask and 42 profile variables, 735 equalities and 1414 inequalities. Integer multipliers give b*l+d*v-sum_j max(0,(E^t l+U^t v)_j)*upper_j=489058>0, v<=0; impossible. Verification uses Python integers; no numerical LP or solver output is trusted.

## Reproduction
Run from this directory. Tools: C++17 (GCC), Python 3, NumPy and SciPy (only integer sparse containers). No solver needed.
```sh
g++ -std=c++17 -O2 puretpat.cpp -o types
g++ -std=c++17 -O2 signpluswit.cpp -o ygraph
./types 100000 1 19 21 17 22 24 28 < global4-2164.in > pat2164.tbl
python3 z2164.py write
./ygraph pat2164.tbl 0 1369 0 1 3 20000 < global4-2164.in > y.log
grep '^SURV' y.log; tail -2 y.log
python3 last.py
python3 signed2164check.py
```
Counts are exact, not sampling. The last command checks an explicit 60-four-word positive control: all initial large-side quotas and profiles pass, but 59/60 anchors lack an eight-neighbour selection. The sole locally passing anchor does not extend this table to a graph.
