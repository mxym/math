# The affine five-cycle is impossible at two eligible Fanos

Zhang, Yongxian

In the common determinant-49 extension of a hypothetical SRG(99,14,1,2), suppose there are two eligible Fanos. The graph on nonendpoint Hoffman 22-hosts, joining two hosts exactly when their intersection has size one, has **no affine five-cycle component**. This is independent of the residual rank and of any additional assumption about the available shells.

**Proof.** Use the [two-Fano host-component classification](https://github.com/mxym/math/commit/bef0a278c86b27f21579e59bf9c95c37f02fbade). If five hosts form an affine cycle, write them as \(H_0,\ldots,H_4\) in cyclic order. The primitive null relation for that component is
\[
 \sum_{i=0}^4 1_{H_i}=5b=2\mathbf 1-\sum_{a=0}^3 1_{E_a},
\]
where the four endpoint hosts are the two pairs supplied by the eligible Fanos. In particular, the five hosts avoid the 30 cubic sites and the four common sign points (corners), cover each of the 20 exclusive sign points once, and cover each of the 45 remote points **exactly twice**.

Choose an adjacent pair of opposite corners. Its unique common neighbor \(v\) is remote: this is one of the two opposite-pair remote sites in the [physical corner census](https://github.com/mxym/math/commit/aa45aee59cbaf0e8d6159137510a91d78341b64e). A remote site has one neighbor in each sign shore of each Fano. These four requirements are already exhausted by the two opposite corners, each on one sign shore of both Fanos. In particular \(v\) has no exclusive sign neighbor.

Exactly two of the five cycle hosts contain \(v\). Denote the remaining three by \(A,B,C\). Every vertex outside a Hoffman 22-host has exactly four neighbors in it. Thus \(v\) has four neighbors in each of \(A,B,C\), and has none in either host containing \(v\), by independence. Every neighbor counted in the three fours must be remote: the cycle hosts avoid all cubic and corner sites, and \(v\) avoids all exclusive sign sites. Each such neighbor lies in exactly two of the three hosts. Consequently the numbers of neighbors in \(A\cap B,A\cap C,B\cap C\) solve
\[
 x+y=x+z=y+z=4,
\]
and all equal two. But among any three vertices of a five-cycle some pair is consecutive, so that pair of hosts intersects in **one vertex**, not enough for two different neighbors. Contradiction. \(\square\)

**Consequences.** All nonendpoint components are finite types \(A_1,A_2,A_3\), so the nonendpoint host rank equals their number, \(M-4\). If \(j\) of the four physical corners are occupied and the cubic has \(c\) components, the [ambient-rank and denominator bounds](https://github.com/mxym/math/commit/a0cc0458047db0bbdc0be1f0b8a0a3cbd1e12188) now give, without the earlier marker-support qualification,
\[
 M\le 12+j \quad(c=1,2),\qquad M\le 10+j \quad(c=3).
\]
In particular two eligible Fanos always imply \(M\le16\), or \(M\le14\) if \(c=3\). These are necessary bounds, not an exclusion of two eligible Fanos or of the graph.
