# Four required marking families and a fifth alternative without 018 or 337

Zhang, Yongxian

At rank 38 with **no actual 018 and no actual 337**, let N(c,t) count genuine, oriented signed-unit fields. Do not count a doubled raw field as a unit marking. With no other absence,
```
N016 >= 88     N026 >= 138854     N127 >= 87     N228 >= 4890
N020 + N230 >= 22324              N024 + N230 >= 3876.
```
Thus 016,026,127,228 all occur. Either 230 also occurs, or both 020 and 024 occur. At least five of the twelve selected types are necessary, rising to at least six if 230 is missing. The result does not exclude the branch or assert that the five-type palette is feasible. All six certificates are on graph-wide numbers, not in a preselected extension; N016 and N026 are even by antipodal symmetry.

**Separate unrestricted consequence.** For Z=N018, U=N026 and B=N337, with no family absence,
```
8Z+U+B >= 362317/8,      27Z+U+3B >= 80632479/592.
```
In particular Z+U+B>=5662 since 8(Z+U+B)>=8Z+U+B. A graph attaining 5662 would have U=B=0 (any nonzero remainder costs at least seven in the first weighted expression). This is not a proof that 5662 is attained. The first certificate uses 17 positively weighted rows and three equalities.

## Physical rows and orientation

In the global 138-coordinate chart all listed units are 344 times their native selected-unit chart forms, not raw theta masses. The full 018 and 337 are already pure and agree with the global G forms in the two unrestricted objectives. The one-use theorem for the [independent 024 companions](../2026-12-21-orth121-independent024-price-one/README.md) supplies an **unrestricted** physical row: if D of the 693 edges have two cost-21 directions, each gives two distinct independent, unit unoriented lines z+w and z-w. No such line can serve twice. Hence 4D<=I024 where I counts ORIENTED independent-shore unit024. The global at-most-two-directions theorem gives N121<=1386+2D<=1386+I024/2<=1386+N024/2. The certified row is 1386+172*U024-G121; U024 here is the normalized atlas form and G121 is graph-wide.

The [four-flag Gram bound](../2026-12-21-fano-nonedge-at-most-128/README.md), also identified by commit 05d5112c, bounds 014 by 256 oriented at every rank; no source identifies 256 lines. The no018 weighted 016/Fano collision row and the unrestricted collision row are the preceding graph-wide 016 papers. Only the six branch certificates are allowed to use the no018 row or the two absence equalities.

Here is the **integer refinement** of the unconditional 016 row used in the unrestricted objectives. Fix a vertex v, let n_v be the number of true 016 with v positive, F_v its distinct good rooted triples, and c_v the number of charged dot-six pairs counted at v by the preceding 016 collision proof. Each 016 supplies two good and two bad triples there; every good flag has at most two fields and at most one of the two good flags can be doubled for each field (the unique matched-cube partition). Thus F_v>=(3/2)n_v. As in the global count, 3F_v+2n_v<=3*280+c_v. Therefore 2c_v>=13n_v-1680. For integral n_v>=130 this implies c_v>=5(n_v-129); when n_v<=129 the inequality is automatic. Sum over 99 vertices, using sum n_v=8N016 and sum c_v<=9N020. This gives
```
40N016 <= 63855+9N020.
```
These are ordinary whole-graph field counts.

Run `python3 verify.py rank38-135040-transfer-reduced.json.gz public-unrestricted-colored-cover/replay.tar.gz` (or that replay's certificates.json.gz for its second input). The original public inputs, canonical row decomposition, and complete rational identities are checked exactly by the Python standard library. No private source or externally supplied verifier is used. The checker also verifies the reported integer rounding and both aggregate thresholds.
