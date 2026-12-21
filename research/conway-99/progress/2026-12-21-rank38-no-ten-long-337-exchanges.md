# No ten long exchanges on one positive pair at Seidel rank 38

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2) of Seidel rank 38. A 337 field has two entries +1, thirty-five −1, and satisfies (A+4I)b=−6·1. Fix any positive pair P={p,q} of such a field. The pair is nonadjacent by the existing rank-free 337 positive-pair theorem (it does not require 026 absence). No absence of any short-shell type, or restriction on negative triangles, is made here.

For two such fields sharing P, let r be the number of switched negative sites on each side. Their corrected centered vectors `b+(1/3)1` have ordinary dot product 26−r (26 on the diagonal). The bilinear products reduce mod seven to a Gram matrix in the six-dimensional native nonsingular quotient at rank 38. This is the same corrected form as in the published co-positive residue calculation, and does not put all the fields into any one maximal extension.

**Theorem.** Ten fields with common P cannot have all 45 exchanges at least 20.

Indeed, let M be their sum and R the sum of their 45 exchanges. Then M²=3700−2R and M has charge 30 and sum −330. With D=3I−A and X=D1_P we have X²=50, M·X=260, and ΣX=−22. The integer field
```
                         F=M−4X+2·1
```
has charge 4, and
```
||F||² = (3700−2R)+16·50−8·260+4·99+4(−330+4·22)
       = 1848−2R.
```
Its coordinate sum −44 implies norm at least 44, so R≤902. If all exchanges were at least 20, their baseline is 45·20=900 and at most two unordered pairs could exceed 20. Removing one endpoint per exceptional pair leaves at least eight fields with every exchange equal to 20. Their 8-by-8 Gram matrix mod seven is −I−J, because 26≡5 and 26−20≡−1. This is nonsingular: −1 acts on the sum-zero subspace and −9≠0 on the all-ones line. It cannot be a Gram matrix in dimension six. This contradiction proves the theorem.

In fact any seven with all exchanges exactly 20 are already ruled out, since the corresponding determinant is (−1)^7(1+7)≠0 mod seven, even though the two invariant subspaces in this case need not split. Also at most six can have all exchanges exactly 19, since then the matrix mod seven is diagonal with nonzero entries 5. Neither bound limits the total number of co-positive fields without a distance restriction.