# The 22-line, 35-full-pair ordinary star costs at least 121 collisions

Zhang, Yongxian

At a station of a hypothetical rank-38 SRG(99,14,1,2), suppose 22 ordinary 016 lines use twelve neighboring tips, five complete mate pairs, and 35 full pairs. Let P be the sum of binom(n,2) over their loads. Then **P ≥ 121**, on every palette. No assumption about zero stations, exterior heights, 018, or 026 is used.

Use the [full-edge rules](../2027-01-01-ordinary-star-full-edge-23/README.md). An ordinary line gives a four-tip block, all nonmates. Five of the six pairs are full and the sixth is private, used by this block alone. No triple of tips recurs. The full pairs form a simple graph H. There are 110 full uses on 35 edges. By discrete convexity P≥120, with equality only for thirty edges of load three and five of load four.

For a tip, let e be 1 when its mate is among the twelve, c its H-degree, b its number of private partners, g=11−e−b−c its number of other nonmate partners, a its block count, and h the number of incident load-four edges. There are 4 unused active pairs, so g≤4. We have
~~~
3a = 3c+h+b,          b≤a,         3a≤L(c+b),     3a−2b≤L(c),
L(w)=binom(w,2)−max(0,w−6).
~~~
In the last two inequalities the other tips available at a fixed tip occupy at most six physical mate groups. Each pair of other tips in a block occurs just once on this link. If the tip is private, exactly one pair among its other three tips has both ends full partners; otherwise all three do. An incident edge of load n needs at least max(0,2n+1−c) blocks marking this tip private: the other 2n tips in those blocks are distinct, and at most c−1 are its other full partners. This minimum cannot exceed n, and its sum over full neighbors cannot exceed 2b, since each private use marks two incident full edges. These tests, c≥2 and integer counts produce only 39 possible local types. The global sums of a,b,c,h,g are respectively 88,44,70,10,8. There are two unpaired and ten paired tips.

Every possible type has c≥4. If c=4 then a=b=6: this **low** tip is always private. Each of its six blocks contains two of its four full partners and one private partner. The pairs of full partners are all distinct by triple uniqueness, and all six are full edges themselves. The four full neighbors thus form a four-clique. Each edge from the low tip has load three. At its opposite end none of these three blocks marks the opposite end private (the low tip is already in the private pair and their shared edge is full), giving six distinct further full neighbors there. Thus all neighbors of a low tip have full degree at least seven: call them high.

Write l for the number of low tips. There are 6l occurrences of low tips in blocks. Any two low tips in a block necessarily form its private edge, so there are at most binom(l,2) such doubled blocks, and no triples. There are at most B=22−6l+binom(l,2) blocks free of low tips. In any block with a low tip, both nonprivate corners must be full neighbors of the low tip, hence high. Consequently medium tips of degrees 5 and 6 can occur nonprivately only on the B blocks: each has a−b≤B, and the total of their a−b is at most 2B. This counts corners of genuine blocks, not just edges of H.

The five type-sum constraints, the existence of at least four high neighbors for a low tip, and the last block constraints have a small complete integer replay (enumerate.cpp). On enumerating the two types of the unpaired tips and the ten types of the paired tips as **unordered multisets within each group**, the first filter leaves 470 populations and the last leaves 117. All surviving populations have no medium tips. The numbers with (low,high)=(5,7),(6,6),(7,5) are 5,68,44. Physical mate assignments inside the groups are deliberately forgotten in this relaxation.

No such H exists. On the h=12−l high vertices there must be exactly 35−4l edges. Every high tip meets a low one (its degree is at least seven, but there are at most seven high tips); hence the high graph is covered by its four-cliques. Generate **all** labeled simple graphs on these five to seven vertices with the required edge count, retaining one representative per vertex relabeling. For h=5,6,7 there are 0,1,8 covering graph types. For each take every multiset of l four-cliques (repetitions permitted), as the full neighbor sets of the low tips. In every case at least one high vertex has internal degree plus occurrences in those cliques less than seven. This exhausts a relaxation of every actual arrangement, independently of all flow prices.

Run python3 -IB verify.py; it compiles the type counter in a temporary directory and independently generates the small graphs and clique-multiset tests. Python standard library and a C++17 compiler only.
