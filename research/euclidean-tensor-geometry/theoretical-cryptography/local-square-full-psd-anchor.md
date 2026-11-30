# When the full local-square moment relaxation is exact in the sum

We use the unaltered one-hot encoding at [2f104477](https://github.com/mxym/math/blob/2f10447787545336a5fb00c07ecfb4575d60eac7/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-degree-two-moment-gap.md) and the original local-square panel defined at [7b622856](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md). The sum \(s\) is **not fixed**. Level \(d\) means total degree \(2d\), with all original equalities, all permitted multipliers, and positivity of all squares of degree at most \(d\). Quotient and slack words are not removed unless their specified bit length is zero.

There are two exact conditions for the **full** model:

* If every \(Q>U\), level 2 already makes all scalar moments actual moments of a probability law on the intersection of the full tables and the integer window.
* At level 4, it is enough that **one** row satisfy \(Q>(U-A)/2\). All other rows may have long quotient and slack words. The first two scalar moments come from a probability law on the same full integer intersection.

If that intersection is a singleton, either condition forces the **entire** Gram matrix to be rank one. Neither condition covers the asymptotic large-length regime of the original panel.

## 1. Degree four: pair consistency of zero-width quotient words

For \(Q>U\), \(V_Q=\lfloor U/Q\rfloor=0\), so the corresponding private words are empty in the original encoding. Its relation is exactly \(s=\sum_{r\in R_Q}r y_{Q,r}\). Write \(\mathcal L\) for any feasible moment functional. Test \(s-A=\operatorname{bin}(\mathbf z)\) and \(U-s=\operatorname{bin}(\mathbf z')\) against \(y_{Q,r}\). Products of two Boolean literals have nonnegative moments at level 2, since each is its own square modulo the degree-four Boolean equalities. Consequently
\[
          (r-A)\mathcal L(y_{Q,r})\ge0,\qquad
          (U-r)\mathcal L(y_{Q,r})\ge0.
\]
Labels outside the window therefore have zero mass.

For distinct rows \(Q,Q'\), multiply their difference by \(y_{Q,r}y_{Q',t}\). The expression has degree three; one-hot exclusions and idempotence give
\[
                    (r-t)\mathcal L(y_{Q,r}y_{Q',t})=0.
\]
Summing over the labels \(t\) of \(Q'\) gives the marginal \(\mathcal L(y_{Q,r})\). Thus a positive-mass label of \(Q\) must also occur in every \(Q'\). These nonnegative weights sum to one. The identity \(s=\sum_r r y_{Q,r}\), raised through any degree within the relaxation, yields
\(\mathcal L(s^j)=\sum_r r^j\mathcal L(y_{Q,r})\) by the equality multiplier and the selector reductions. The converse comes from actual Boolean assignments for each integer in the intersection. This proves the scalar characterization, not a representation theorem for the full multivariate moments in the multiple-survivor case.

## 2. A bounded-branching anchor with nonempty private bits

For a chosen anchor row \(Q\) and allowed label \(r\), put
\[
      I_r=[(A-r)/Q,(U-r)/Q]\cap[0,V_Q],\qquad
      m_*=\max_{r\in R_Q}|I_r\cap\mathbb Z|.
\]
Let \(b_*\) be the maximum, over \(r\), of the branching depth of the binary prefix tree of \(I_r\cap\mathbb Z\); delete nonbranching nodes and give empty intervals depth zero. More generally than the stated condition, if \(d\ge3+b_*\), then every feasible full level-\(d\) functional has its first and second scalar moments equal to those of a probability law on the full integer intersection. The quantities \(m_*,b_*\) use just the specified anchor row and the input endpoints; they do not assume a known surviving sum. In particular,
\[
  m_*\le\lfloor(U-A)/Q\rfloor+1,\qquad
  b_*=0\text{ if }m_*\le1,\qquad
  b_*\le1+\lceil\log_2(m_*-1)\rceil\text{ otherwise}.
\]
For the last bound, the first genuine split creates a suffix of the lower binary half and a prefix of the higher half. An endpoint-aligned prefix or suffix of \(m\) consecutive integers has branching depth \(\lceil\log_2 m\rceil\), by the aligned dyadic splits after deleting unary nodes. Each child has at most \(m_*-1\) integers. In particular, two consecutive integers such as 3 and 4 require **one** branching decision, even though their low bits differ throughout the word.

**Cutting the quotient without spending a level at unary nodes.**
Condition first on an anchor selector of positive mass, spending one level and fixing its label \(r\). Conditioning on a Boolean literal \(\eta\) means replacing the functional by \(\mathcal L(\eta f)/\mathcal L(\eta)\); the square condition follows by writing \(\eta f^2=(\eta f)^2\) using idempotence. A branch on one more literal costs one more level. At every node retain level at least two. In this conditioned functional \(M\), the row imposes \(s=r+Qt\). For any literal \(X\) of a quotient bit, use the window and private slack equations and nonnegative products of two literals to obtain
\[
             \min I_r\, M(X)\ \le\ M(Xt)\ \le\ \max I_r\, M(X)
\]
when \(I_r\) is nonempty. The two window bounds, for example, follow from \(M(X(s-A))\ge0\) and \(M(X(U-s))\ge0\). If the real interval itself is empty, the corresponding bounds for \(X=1\) already contradict normalization.

Suppose the higher quotient bits have been fixed and contribute \(K\), with next weight \(W\) and bit \(x\). A deterministic bit is a deterministic Gram vector by the Boolean equality and Cauchy--Schwarz, so its affine contribution is exact also against literals. Binary weights and two-literal positivity give
\[
 M(xt)\ge(K+W)M(x),\qquad
 M((1-x)t)\le(K+W-1)M(1-x).
\]
If \(I_r\) contains a permissible integer in only the lower half, its upper endpoint must be below \(K+W\), and these inequalities force \(M(x)=0\). In the analogous upper-half case they force \(M(x)=1\). No conditioning and no degree are spent on such forced bits. A current branch with no permissible integer cannot carry positive mass: if the interval misses its entire possible range, the mean already contradicts it. Otherwise a real interval without any permissible integer inside the range cannot meet both halves, since that would cover an integer endpoint; the cuts force a continuation or give a contradiction, ending in an impossible deterministic value. At a true branching node, condition on the next bit and follow both positive-mass children.

**Leaf certification uses every other row.**
At a surviving leaf the anchor quotient \(t\) and label \(r\) are deterministic, and the scalar moment of \(s\) has zero variance at the integer \(u=r+Qt\). The conditioned functional still has level at least two for the **full** model. To see that this leaf value is genuine, in any other row the values \((u-r')/Q'\) for all allowable \(r'\) lie in a real interval of width strictly less than one. The same two-literal cuts apply to that row's quotient word: \(M(Xs)=uM(X)\) by zero variance, and \(M(X\sum_{r'}r'y_{Q',r'})\) lies between the least and greatest labels times \(M(X)\). Thus its quotient word is deterministic at an integer \(t'\). The original affine equation against each selector then forces positive mass only for \(r'=u-Q't'\), so the full row accepts \(u\). The real window and private sharp bounds still hold by the original slack bits.

All positive-mass leaves of this procedure are therefore true integers in the full intersection. Their weights sum to one, and conditioning partitions the original first and second \(s\)-moments exactly. At any discarded zero-mass literal the corresponding contributions vanish by Cauchy--Schwarz, since each parent retains level at least two. Conversely, laws on surviving integers give feasible full moments by their genuine assignments. If \(Q>(U-A)/2\), there are at most two consecutive candidate quotients in each \(I_r\), so \(b_*\le1\) and level 4 suffices. If \(Q>U-A\), \(b_*=0\) and level 3 suffices, even when other rows have long private words.

In the singleton case, \(s\) has zero variance in the original functional. The quotient-bit argument just given fixes all row words and selectors without conditioning in that original functional. It also fixes both window words and each private slack word, since each of their binary values is pinned to an integer. When all Boolean variables are determined, every monomial of degree at most \(d\) is a deterministic Gram vector: a monomial containing a deterministic-zero literal has zero squared norm by idempotence and Cauchy--Schwarz, and complements handle the other literals. Hence the full Gram matrix is rank one.

These are applications of the Boolean moment conditioning in the [moment-SOS framework of Lasserre](https://doi.org/10.1137/S1052623400366802). Here the interval cuts save degree at the unary nodes, and surviving leaves must meet **all** the original rows, not just a subpanel.

## 3. What the requested small-scale experiments would mean for the exact panel

Let \(L\) be the bit length, \(B=L^{32}\), \(B^2\le Q_\ell\le B^4\). The inequality \(L^{128}>9\cdot 2^L\) holds for \(2\le L\le1324\), so all its original quotient words are zero in that finite length range. Their full level-2 scalar moments are thus exactly supported on the original table intersection.

For \(2\le L\le253\), the stronger \(B\ge5\cdot 2^L>5N\) holds. Every positive nonsquare discriminant \(D=s^2-4N\le5N\) then has some prime \(\ell\le B\) at odd valuation. Since \(Q_\ell\ge B^2>D\), that odd valuation is strictly below its modulus exponent and rules out a square modulo \(Q_\ell\). Zero and genuine squares are accepted. Thus in the specifically proposed 30–60-bit range the original full model has **no false integer survivors**, and for distinct odd prime factors with their sum in the window, its full level-2 and level-4 Gram matrices are necessarily rank one. This is an exact deduction, not a numerical SDP run. The literal panel's construction enumerates rows and residue domains of enormous numeric sizes at those lengths; a truncated experimental panel is not the same model.

For a wider finite comparison, Bertrand's postulate gives a prime \(B/2<\ell<B\) for \(L\ge2\), with \(a_\ell=2\). This row has \(Q_\ell=\ell^4>B^4/16\). Also \(U-A\le\sqrt N\). The conditions \(L^{256}>256\cdot2^L\) and \(L^{256}>64\cdot2^L\) respectively guarantee a level-3 and level-4 anchor, holding throughout \(2\le L\le2941\) and \(2\le L\le2944\), respectively. These bounds concern the **local intersection**; the no-false-integer argument from \(B>5N\) has not been extended to these wider ranges.

As \(L\) grows arbitrarily, every modulus is at most \(L^{128}\), while \(U-A\) is of order \(2^{L/2}\). No row then has the required short range of anchor quotients. Nothing here decides whether the asymptotic full level-2 or level-4 model admits spread-out feasible moments or forces concentration by a different mechanism. There is no general polynomial-time integer factorization algorithm in this result.

## 4. Exact arithmetic controls

The self-contained check below verifies the finite width inequalities, the binary interval depth in 43,945 small exact cases, and the actual intersection in small synthetic instances of the same equation format. Two of the controls use a three-bit anchor quotient with pairs of consecutive candidates, not a zero-width quotient. These checks are not floating-point SDP computations and do not enumerate the literal original huge prime panel.

```python
from math import isqrt

def bit_depth(a,b,n):
    if a>=b:
        return 0
    assert n>0 and 0<=a<=b<(1<<n)
    edge=1<<(n-1)
    if b<edge: return bit_depth(a,b,n-1)
    if a>=edge: return bit_depth(a-edge,b-edge,n-1)
    return 1+max(bit_depth(a,edge-1,n-1),bit_depth(0,b-edge,n-1))

def depth_bound(m):
    return 0 if m<=1 else 1+(m-2).bit_length()

checked=0
for n in range(1,9):
    for a in range(1<<n):
        for b in range(a,1<<n):
            d=bit_depth(a,b,n)
            assert d<=depth_bound(b-a+1)
            if b-a<2:
                assert d==b-a
            checked+=1
print("binary-prefix interval depth checks:",checked)

# Finite integer controls of the exact-width hypotheses, not a full
# prime-table enumeration or an optimization experiment.
assert all(L**32>=5*(1<<L) for L in range(2,254))
assert 254**32<5*(1<<254)
assert all(L**128>9*(1<<L) for L in range(2,1325))
assert 1325**128<=9*(1<<1325)
assert all(L**256>256*(1<<L) for L in range(2,2942))
assert 2942**256<=256*(1<<2942)
assert all(L**256>64*(1<<L) for L in range(2,2945))
assert 2945**256<=64*(1<<2945)
print("finite bit-length cutoffs: 253, 1324, 2941, 2944")

for N,qs,expected in [
    (143,[7,4,9,11,13,25],[24]),
    (551,[13,4,9,25,49],[48]),
    (221,[29,4,9,11,25,49],[30]),
    (221,[47,53,59,61,67],[30,33]),
]:
    A,U=isqrt(4*N-1)+1,isqrt(9*N)
    sets=[]
    for Q in qs:
        squares={a*a%Q for a in range(Q)}
        sets.append({r for r in range(Q) if (r*r-4*N)%Q in squares})
    Q=qs[0]
    V=U//Q
    n=V.bit_length()
    leaves=set()
    max_count=0
    for r in sets[0]:
        a=max(0,-((r-A)//Q));b=min(V,(U-r)//Q)
        if a>b: continue
        assert b-a+1<=(U-A)//Q+1
        assert bit_depth(a,b,n)<=1
        max_count=max(max_count,b-a+1)
        leaves.update(r+Q*t for t in range(a,b+1))
    assert max_count<=2
    reconstructed=sorted(s for s in leaves if all(s%Q in R for Q,R in zip(qs,sets)))
    independent=[s for s in range(A,U+1) if all(s%Q in R for Q,R in zip(qs,sets))]
    assert reconstructed==independent==expected
    print("small model:",N,"window",(A,U),"anchor quotient bits",n,
          "max candidates",max_count,"actual table intersection",independent)
```
