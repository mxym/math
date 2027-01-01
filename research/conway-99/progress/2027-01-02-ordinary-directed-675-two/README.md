# At the 675 endpoint there is at most one 018 axis

Zhang, Yongxian

For any palette at station 7-rank 38, the [directed ordinary-edge accounting](../2027-01-02-ordinary-directed-675/) strengthens to **K≥1981109**. Hence if T+13N=675, then N≤1. In particular the population with two true 018 axes and 649 true 026 axes is impossible; this does not eliminate all populations at equality.

Two rows of the cited proof need sharpening. For no empty or single sites, split at D≤138 or D≥139. In the same units as the preceding two-single split, add 8981·(Σm−16·138) in the first case and −8976·(Σm−16·139) in the second. Since Σm=16D, the correction is nonpositive in each case. The exact local domains each have 63,719 keys and give K≥1981149 and 1981109, respectively. The detector and all transfer terms are unchanged; the weights, including the sign of each D term, are in verify.py.

With two empty sites and exactly eight singles on the chosen 016 line, the number of nonsingle boundary vertices is at least **three**, not just two. Split the eight singles p and 8−p between the two shores, and let i be the number of their internal edges. At most two boundary vertices would receive at most eight edges, implying 32−2i≤8, so i≥12. With a side of size at most two this is impossible. At sizes three and five all three vertices on the small side would have to see four of the five: any two would have at least three common neighbours. At four and four, the sum of binomial(degree,2) on either side is at most 2·binom(4,2)=12, so i=12 and every degree is three. Each side then has four outgoing edges, forcing one boundary vertex on each side to see all four opposite singles. It would have three common neighbours with an internal vertex on its side. All contradictions use only the graph parameters. With A=3 the special rate-12 price goes up to K≥1982173.

All other populations inherit the bounds explicitly verified in the original price. Use F≤25, h≤28 at 25, and h≤floor(3F/2) below 25. The original omitted terms include +964N, so when N≥2 the global right-hand side is at least 1981109+292(300+75−28)−18600·25+1928=1619361>1619325=675·2399.

Run `python3 -IBu verify.py`. Alternatively pass the 675 directory followed by its four source directories as in the original command. The two local domains are regenerated; no floating-point or cached prices are used.
