# At most 207 norm-14 lines, from two eigenspaces and a square-incidence projection

Zhang, Yongxian · 2026-12-20

For any hypothetical SRG(99,14,1,2), the 44-dimensional negative eigenspace contains at most **207 antipodal lines** of integral squared norm 14 (414 signed vectors). This is a universal necessary bound, not a solution of the graph-existence problem. It uses no enumeration of candidate graphs, no modular-rank hypothesis and no numerical SDP solver. The [Python verifier](./verify.py) uses exact fractions only.

If there are no such lines the claim is immediate. Otherwise let n be their number. For ordered distinct roots let k=|f·g|, t=|S_f∩S_g|, u=|S_f∩Z_g|. Here S is the support and Z its invisible set. The [exact intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) gives the six types
    (0,4,0), (0,4,2), (1,1,3), (2,2,2), (4,4,0), (4,4,2).
Let x_j denote the number of ordered pairs of type j divided by n, so x≥0 and Σx=n−1. Inner products of f may have either sign, but all the kernels below are sign independent. In a diagonal slot put (k,t,u)=(14,14,0).

**Two normalized spaces.** Let Π₋,Π₊ be the projections on eigenvalues −4 and +3, of dimensions 44 and 54. Define three unit vectors
    F_i=f_i/√14,    P_i=Π₋1_{S_i}/√(10/9),    Q_i=Π₊1_{S_i}/√(120/11).
Their normalized support pairings are
    p=P_i·P_j=(9t+18u−56)/70,
    q=Q_i·Q_j=(t−196/99−(10/9)p)/(120/11).
Indeed the remaining constant component of either support indicator is 14·1/99, and the negative pairing comes from 63Π₋s_i=9s_i+18z_i−4·1. Also (F_i·F_j)²=k²/196, while (F_i·P_j)² equals 9/140 for k=1 and zero otherwise (including the diagonal): the unique common vertex in type 1 contributes its sign, even types are balanced. For unit directions a,b in a d-dimensional Euclidean space, the scalar
    C_d((a·b)²) = (d(a·b)²−1)/(d−1)
is the Gram kernel of the traceless matrix sqrt(d/(d−1))(aaᵀ−I/d).

**Five necessary inequalities.** The following real symmetric kernels have nonnegative sum over all ordered pairs. For a PSD kernel this is the squared norm of the sum of its representing vectors. Use z=−5/4.

1. a=C₅₄(q²), a traceless quadratic Gram in the positive eigenspace.
2. b=pq, the Gram of tensors P_i⊗Q_i.
3. c=C₄₄(k²/196)+2z C₄₄((9/140)[k=1])+z² C₄₄(p²). This is the Gram of Φ(F_i)+zΦ(P_i), with Φ the traceless normalized quadratic in dimension 44. The crossed pairings have the same squared magnitude in both orders.
4. d=−[k=4] off diagonal and d=42 on the diagonal. Here no PSD assertion is needed: each f contains 21 squares, each shared by at most three roots, and a k=4 partner shares exactly one. Thus x_{4,0}+x_{4,2}≤42.
5. e=[k=4]−7/33−(40/39)p−(1080/319)q, replacing [k=4] by 21 on the diagonal. Let h_i be the 0/1 indicator of the 21 squares of root i, and M the 99×2079 vertex-square incidence matrix. We have h_i·h_j=[k=4] off diagonal, and M h_i=6·1_{S_i}. Also MMᵀ=83I+11A+J because a vertex is on 84 squares, an adjacent pair is on 12, and a nonadjacent pair is on its unique square. The three eigenvalues on the constant, positive, negative spaces are 336,116,39. Project the h_i onto ker M. The Gram of the residuals subtracts the Gram of (MMᵀ)^(-1/2) M h_i. Its three subtracted coefficients are 36(196/99)/336=7/33, 36(120/11)/116=1080/319, and 36(10/9)/39=40/39, proving the claimed positivity.

Write D for the five diagonal entries and R_j for the five off-diagonal entries in type j. Each column inequality is D_s+Σ_j x_j (R_j)_s ≥0. Multiply by these exact nonnegative weights in the order (a,b,c,d,e):
    w=(45966380600, 22875375600, 5551152768, 3500778303, 3037084479)/1358434897.
Straight rational arithmetic gives R_j·w=−1 for EACH of the six types and
    1+D·w=281517743529/1358434897=207.236831261… .
Consequently n=1+Σ_j x_j≤1+D·w<208. This proves the integer bound 207. Running `python3 verify.py` derives the same weights by solving five rational linear equations, verifies all six equalities and weight signs, and checks the strict rounding without floating point. The earlier 284 incidence-only bound is not needed as a premise.
