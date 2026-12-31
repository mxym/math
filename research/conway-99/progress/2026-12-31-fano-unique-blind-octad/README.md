# Each true Fano has at most one blind octad

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2), with no rank or palette restriction, the 15 blind points of a genuine Fano support at most one nonempty binary even-neighborhood word. If present it has size eight.

Indeed the 70 bright points induce a simple 2-(15,3,2) design of their blind-neighbor triples. The preceding [puncture theorem](../2026-12-31-twelve-fano-word-fiber/) shows that the binary kernel of this triple incidence has dimension at most two, that every nonempty word in it has size eight, and that dimension two would give three zero-labeled coordinates and four coordinates of each nonzero 2-bit label (use columns of any kernel basis). Now take any two of the three zero labels. Their two distinct incident triples both require a third zero-labeled point, but only one remains. Hence the dimension is at most one. Conversely vectors supported on the blind set and in the triple kernel are actual words: all root and blind rows have no neighbors in that set.

Consequently the 49 Fano line/line-complement signatures in the puncture theorem have at most two five-blind preimages each, not three. The uniform bound on unordered twelve-word pairs differing by this physical Fano becomes **98+1287=1385**. Its fixed-X repeated-field consequence likewise improves to 1385 in exactly the same terminal bands; no assumption that a blind octad exists, and no bound on total square presentations.

If a blind octad does exist, there is a useful further necessary structure. Split the graph into the 14 Fano roots S, the blind octad U, the seven remaining blind points V, the 14 bright sites Z whose triples are inside V, and the 56 other bright sites Y (triples of type 2U+1V). The sizes follow by counting the 14·8 incidences to U. The seven points in V and the fourteen triples in Z form a simple 2-(7,3,2). Each root has eight Y neighbors and two Z neighbors, since it has exactly two common neighbors with each octad point. For the octad one has A1_U=2·1_Y, hence A1_Y=6·1_U−1_Y+8·1. Combining with the Fano degrees gives the equitable quotient
```
        S   U   V   Z   Y
S       4   0   0   2   8
U       0   0   0   0  14
V       0   0   0   6   8
Z       2   0   3   1   8
Y       2   2   1   2   7
```
In particular Z induces a perfect matching. Each root's ten bright-neighbor triples cover each of the 15 blind points twice. In the eight Y triples through a fixed root, the eight pairs on U form a simple 2-regular graph: a repeated U-pair would give two bright points three common neighbors (the pair and the root). These are necessary conditions, not a construction or a proof that the kernel is trivial.

Run `python3 -IB verify.py` for the column-count argument, quotient, and revised bounds.
