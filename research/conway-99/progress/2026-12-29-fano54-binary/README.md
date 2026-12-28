# Fifty-five Fano lines are impossible in rank 38

Zhang, Yongxian

Every rank-38 Conway candidate, **with any marking palette**, has at most **54 unoriented Fano lines**. This removes the entire former F=55 equality layer. It does not exclude all rank-38 graphs.

We use the [fifty-five equality inventory](../2026-12-28-rank38-fano55-and-no018-337/) and the [matched-pair binary-capacity theorem](https://github.com/mxym/math/commit/6e4745ebe7a71980cd50f660f72f93285b35a2fa). In this proof all vectors, matrices, orthogonality and ranks are **binary**, except the integer graph cardinalities; the given ambient rank 38 enters only through those cited theorems.

Suppose F=55. Write H_i for the indicator of the 29 vertices in Fano support i or blind to it, H for the 99-by-55 matrix of these columns, and D for the matching on the exceptional Fano pairs. There are two uncovered nonadjacent sites p,q and three deficit sites X, each of support degree six. Each of p,q has exactly one physical neighbor in X. The number d of matched pairs is 7−e(X) and has already been reduced to 5,6,7. Every H_i contains **at most one** member of X, and the H_i in a matched pair contain **none**: this is the exact equality-case identity sum_(x in H_i)(8−t_x)=2−2d_i, with d_i the exceptional partner count and t_x the support degree.

Put U=im(A)⊕⟨1⟩. Its ambient binary orthogonal projector is P=A+J (A is idempotent, A1=0 and 99 is odd). Its dimension is 55, and its form is nondegenerate. V consists of the vectors of U vanishing at p,q, and contains W=im H. It has dimension 53, with radical exactly the line of
```
w=P(e_p+e_q)=[Γ(p) △ Γ(q)].
```
Indeed the coordinate functionals in U are P e_p and P e_q; their Gram is the 2-by-2 all-one matrix. They are independent. In particular w has **weight 24**, because p,q each have 14 neighbors and exactly two in common.

Let k=dim(W) and R=rad(W), c=dim(R). HᵀH=I+D implies c=k−55+d. The radical R is spanned by the pair sums L=H_i+H_j for ij in D; all vanish on X. Each such L has weight **32** and each distinct L occurs at most twice. By the cited bound c≤floor((d−1)/2).

For d=5 or 6, at least three distinct nonzero pair sums occur, so c=2, and **all three nonzero words of R have weight 32**. It follows that w is not in W, because if it were, orthogonality to all V would put it in R. The quotient V/⟨w⟩ is a nondegenerate space of dimension 52. W maps injectively to this space with radical dimension c=2, so 2≤52−k. However k=55−d+2 is 52 or 51. Both values are impossible.

Finally take d=7. There are at least four distinct nonzero L, so c=3 and k=51. If w were absent from W, the same injection would give 3≤1. Thus w belongs to R. Since every vector in R vanishes on X, w shows that p and q have the **same** neighbor x in X. Pick another y in X. As d=7, e(X)=0 and x,y are nonadjacent.

The image of W in V/⟨w⟩ now has dimension 50, with radical R/⟨w⟩ of dimension two. Its orthogonal complement there has dimension two, hence is exactly that radical. In particular every vector of V orthogonal to W already belongs to R. But consider the vector
```
v=P e_x + sum_(i : H_i(x)=1) H_i .
```
It belongs to V: the first summand vanishes at p,q because x is adjacent to both, and all the other summands vanish there. Since each indicated i is unmatched, row i of HᵀH is exactly the i-th unit row. Also ⟨P e_x,H_j⟩=H_j(x). Hence v is orthogonal to W and must belong to R. This is impossible at y: the first summand has coordinate one (x and y are nonadjacent), and every remaining summand is zero there because no H_i covers two sites of X. Thus v(y)=1 while R vanishes on X.

This contradiction completes all the possibilities under F=55, independently of any assumption about 018, 026 or 337. Use F≤54 in prior inventory prices; endpoint formulas conditioned on F=55 are no longer candidate populations.

Run `python3 -IBu verify.py` for the small discrete and binary-Gram checks. The argument does not require an optimization solver.
