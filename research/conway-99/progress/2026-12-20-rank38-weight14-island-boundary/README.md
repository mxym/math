# The boundary of a signed integral +3 field of weight 14

Zhang, Yongxian.

Assume a 99-graph has the weight-14 case of the [modulo-seven image theorem](https://github.com/mxym/math/commit/d7450fe19233e54159c320d515c654b435a03fe5) at rank 38. Its signed integer lift is a real +3 eigenfield, with positive island P and negative island N, each of size seven. The one edge between the islands joins their centers. Give each island labels 0 to 6 and the edges 01,02,03,04,12,34,56,15,35,26,46.

## The 21-point contact problem

For a known induced graph O, two old distinct vertices i,j still need 2−Oij−(O²)ij common neighbors. Within an island exactly the pairs 14,15,23,26,35,46,56 require one, all others none. These seven pairs form a triangle-free graph H. Thus an outside point meets at most two vertices of an island. By the +3 equation, each outside point sees equal numbers in the two islands: two each (class D), one each (S), or none (Z). Each H-edge needs a unique two-contact witness; 75 external edges leave each seven-set, so |D|=7, |S|=61, |Z|=17. The D points correspond to a bijection of the two copies of E(H). After filling their four contacts each, every cross-island residual capacity is an exact S multiplicity (allowed 0,1,2). Enumeration of 7! bijections gives 195 orbits under both copies of Aut(island) and shore reversal, 166 meeting all old pair caps, with 4480 labeled bijections represented.

Let a_d be the number of D neighbors of a double d, b_s the number of D neighbors of a single s and c_z the number of D neighbors of a zero z, and let e be the number of edges in D. The equation A²1_(P∪N)=(12I−A+2J)1_(P∪N) gives:
- d has 6−2a_d S neighbors and 4+a_d Z neighbors;
- z has c_z Z neighbors;
- s with h center contacts has 2+h+b_s Z neighbors.
For example, d sees four low support points, each of internal support degree three. Counting two-step support walks gives 12+4a_d+2|S∩N(d)|=28−4=24, and the degree equation gives its Z count. The z and s rows follow the same way. In particular Σc_z=28+2e and e(Z)=14+e.
   
Each island uses ten of the common-neighbor slots of the 21 unordered D pairs, since Σ_i binom(deg_H i,2)=10. The total remaining is 42−e−20−Σ_d binom(a_d,2). After the S and Z contributions this gives the exact identity

    Σ_s binom(b_s,2) + Σ_z (c_z−1)(c_z−2)/2 = 11−3e−Σ_d binom(a_d,2).

In particular e≤3. For e=3, all c_z are 1,2,3; the numbers at 1 and 3 agree and are at most 2−Σ binom(a_d,2). Indeed when their mean is 2, a c_z=0 would need two c_z≥3 to offset it, costing at least three, and c_z≥4 costs at least three on its own.

For a D-graph on a fixed bijection we test the old pair budgets. For a given d the residual single neighbors must fill prescribed row and column degrees in the two copies of the island. Each eligible pair label has capacity one at d even if two singles exist: they already share their two support contacts. Reject by the ordinary bipartite flow cut inequalities; prohibit a single that would share two support contacts with d. Likewise a prospective Z's D-mask must leave a single-neighbor transportation and cannot contain a D pair already out of common-neighbor budget. For any subset I of D, distributing the Σ_(d in I)(4+a_d) required Z-incidences among 17 Z sites minimizes the in-I Z-pair bill at the two closest integer counts; that bill cannot exceed the actual remaining old D-pair capacities. The necessary tests give the following. Counts are per marked D-graph on the 166 named representatives, not all nonisomorphic full graphs.

|e(D)|Tried|D-neighborhood and pair tests|Including Z cut|
|---:|---:|---:|---:|
|0|166|166|166|
|1|2700|946|946|
|2|20746|1500|1404|
|3|100094|715|216|

Standalone first-pass replay from this directory:

    python3 -c 'import double14 as d; f=open("double14-reps.txt","w"); [print(*p,v,file=f) for p,v in d.classify().items()]'
    c++ -std=c++17 -O2 double14_emit.cpp -o emit
    ./emit

The program writes double14-accepted.tsv with one representative ID per zero-based line. No third-party packages or graph corpora are needed.

Run `python3 grid_check.py` to check the finite rook-grid facts below.

## Two further necessary geometries

**Nine-grids.** For a 3×3 rook grid K, every point outside has exactly one contact with K: each two grid vertices already have their requisite one or two common neighbors inside, and the total number of external contacts is 9(14−4)=90. Thus 11·1_K−1 is an integral +3 eigenvector. A signed u in im(Q mod 7) has zero pairing modulo seven with this vector, giving |P∩K|−|N∩K|=0 modulo seven. An unbalanced grid would contain one whole seven-site island and no opposite point. But deleting two nonadjacent grid sites leaves only ten edges; deleting two adjacent sites leaves eleven and gives their common third site degree two. Neither is the island. Therefore all grids balance exactly. In a 3×3 grid two disjoint triples always have at least two edges between them; two disjoint pairs with no cross edge are necessarily a same-row pair and a same-column pair (or transpose). Two disjoint pairs with one cross edge have at least one internally adjacent pair. These lattice facts can be checked by the small finite loop in grid_check.py. Since there is only one actual P–N edge, a grid contains only 0+0, 1+1 or 2+2 points of P,N. The four pure triangle lines are in no grid; no grid contains two nonadjacent positive lows, or the negative counterpart.

**A dark support behind an arbitrary triangle.** If the support avoids a root triangle and all its neighbors, the root vertices are Z. Every one of the fourteen support points has two contacts in each open twelve-vertex wing (the two common neighbors with the relevant root, neither a root). In each wing, the seven positive sites therefore supply 14 contacts, hence #D−#Z=2 in that wing. Globally the three wings comprise (D,S,Z)=(6,30,0) or (7,28,1). In the former case the sole far D point must be isolated in the D-graph: all its other D sites are in the wings, and its six old neighbors therefore include a_d doubles and 6−a_d singles, but it only has 6−2a_d singles in the whole graph.

None of these facts proves that a signed weight-14 field occurs or that rank 38 is impossible.

**Follow-on exact tests.** A [shared-marginal certificate set](../2026-12-20-rank38-weight14-grouped-moments/README.md) reduces the 2,732 marked candidates to 2,704. With rank 38 and a virtual weight-14 Gram tag, the [complete #124 / high-matching (0,6) subfamily](../2026-12-20-rank38-weight14-paired-high-star/README.md) is excluded: 180 joined partial diagrams over all 12 relative orbits. Neither result closes this weight layer.

For e(D)=3 an additional [exact topology test on the 17 zero sites](../2026-12-20-rank38-weight14-zero-topology/README.md) rules out 66 strict spectral failures and seven equality topologies, without choosing a double alignment.
