# Private-arrow parity forces common-shore vacancies

Zhang, Yongxian

Let Z0 count actual graph nonedges with **no ordinary 016 containing the pair on the same shore**. They may still carry opposite-shore sources. On both surviving rank-38 fourth supports,
```
4 Z0 ≥ #{x: m_x odd} ≥ 16D−2178.
```
Thus D=141 requires at least 20 such vacancies; D=140 requires at least 16. The argument does not exclude either value of D.

The [private-arrow theorem](https://github.com/mxym/math/commit/46b8bcb2369a953ae1f14118d54787ee0033ad0a) gives one arrow per ordinary-source support station x, pointing to the unique external common neighbor y of the two distinguished opposite-shore neighbors. Unordered arrow pairs are graph nonedges, cannot repeat, and cannot carry a full common-shore line. They may carry a unique common-shore singleton. Therefore the graph P obtained by forgetting arrow direction is simple, with 16D edges. Its vertex x has outdegree m_x.

**Every indegree is even.** Fix one source f and a point y outside it that receives an arrow for f. Two of its opposite-shore neighbors are seen by y. At y the signed neighbor sum is zero, so it sees equal numbers in the two shores. No exterior point can see three from the same shore: all pairs of such a triple would be deficient (one internal common neighbor, the other being y); the ordinary nucleus has no triangle of deficient pairs in either shore. Thus y sees exactly two in each shore. Each pair has a unique internal common neighbor of the opposite shore, which yields an incoming arrow to y, one from each shore. There are no others. The 16-point standard-library check enumerates both deficient-pair graphs, verifying degree two, eight edges, no triangles. All actual incoming arrows are already unique by the arrow theorem. Consequently deg_P(x) is odd exactly at odd m_x.

Let S be the simple graph whose edges are all nonedge slots bearing a common-shore singleton: one source, with precisely one of the two caps internal. In either shore a supported x has exactly two deficient partners. By the [clean, no-Q0 pencil census](https://github.com/mxym/math/commit/2f9b94795e176ec13dce24c4ec065b5cd23995f8) these singleton edges of different sources do not coincide. Hence deg_S(x)=2m_x and |E(S)|=16D=|E(P)|. At all vertices of odd m_x there is an odd degree in the symmetric difference P△S. Its edge count equals twice the number of arrows which are not singleton edges, i.e. twice the number of used vacant slots. The handshaking upper bound by twice the edge count gives the first inequality. For the second use the [23-source cap](https://github.com/mxym/math/commit/1253a3c1a97111c343101c5bc564f17c737a5489): each even m_x costs at least one unit from total deficit 99·23−16D, so the number of odd m_x is at least 99−(99·23−16D). Run `python -IB verify.py`.

