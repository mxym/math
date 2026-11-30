# Exact digit separators for composed local-square rows have product width

This note examines a specific long-quotient compression of the [local-square rows](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md), distinct from the [scalar moment separator](https://github.com/mxym/math/blob/a9e1f3f1b1016e7cd1fd7f67a29c44d95ac786bf/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-sparse-separator.md). An intermediate row group is represented by its **exact acceptor on the shared sum word**. One would like a small separator state between lower and upper digits, even when the private quotients are long.

For this representation, the sharp width is available. An odd row \(\ell\nmid N\) has effective period \(\ell\) or \(Q_\ell=\ell^{2a_\ell}\) according as \(N\) is a nonsquare or a square unit modulo \(\ell\). For a group of distinct odd rows put \(P\) equal to the product of their effective periods. At a digit cut with at least \(\lceil\log_2 P\rceil\) free bits on either side, the exact acceptance matrix has **real rank \(P\)**. Thus even an arbitrary signed real-linear separator cannot use smaller dimension. For the actual original panel and balanced distinct-prime inputs of sufficiently large bit length \(L\), every binary exact row-composition tree encounters such a cut with \(P\ge2^{L/10}\) at one intermediate node, wholly inside the original window.

This is not a lower bound on arbitrary SOS certificates, general symbolic representations, or integer factorization. It is also not a lower bound in bits on writing down a single residue label: a label needs only \(O(\log P)\) bits.

## 1. Every frequency of a reduced odd row survives

Take an odd prime \(\ell\nmid N\), put \(Q=\ell^{2a}\), and let \(T(s)\) indicate that \(s^2-4N\) is square modulo \(Q\), including zero. Let \(P_\ell=\ell\) when \((N/\ell)=-1\), and \(P_\ell=Q\) when \((N/\ell)=+1\).

First, \(\sum_{s\bmod\ell}\left(\frac{s^2-4N}{\ell}\right)=-1\), since the number of pairs \(s,y\bmod\ell\) with \((s-y)(s+y)=4N\) is \(\ell-1\). In the nonsquare case no \(s\) gives a zero modulo \(\ell\), so the square test is decided just modulo \(\ell\) by Hensel lifting of units. The indicator in this period is neither zero nor constant. In the square case there are both rejected and accepted classes modulo \(\ell\); fix a root \(\rho\) of \(X^2-4N\) modulo \(Q\), which exists by Hensel and is a unit.

For every \(j\) with \(\ell^j\mid P_\ell\), consider the integer count
\[
       H_j(u)=\#\{s\bmod P_\ell:T(s)=1,\ s\equiv u\bmod\ell^j\}.
\]
The coefficient polynomial \(\sum_{u=0}^{\ell^j-1}H_j(u)x^u\) vanishes at a primitive \(\ell^j\)-th root if and only if it is divisible over the rationals by \(\Phi_{\ell^j}(x)\). Here
\[
       \Phi_{\ell^j}(x)=1+x^{\ell^{j-1}}+\cdots+x^{(\ell-1)\ell^{j-1}},
\]
and the quotient can have degree at most \(\ell^{j-1}-1\). Hence vanishing is equivalent to \(H_j\) being constant on each fiber modulo \(\ell^{j-1}\): multiplying by this polynomial simply repeats identical coefficient blocks.

For \(j=1\), the accepted and rejected classes just established exclude constant \(H_1\). For \(j\ge2\) we are in the square case. The class of \(\rho\bmod\ell^j\) has positive count. At a sibling class \(\rho+c\ell^{j-1}\bmod\ell^j\) with \(c\ne0\bmod\ell\), every lift \(s\) satisfies
\[
 v_\ell(s^2-4N)=j-1,\qquad
          (s^2-4N)/\ell^{j-1}\equiv 2\rho c\pmod{\ell}.
\]
If \(j-1\) is odd this alone excludes a square. If it is even, choose \(c\) so that the indicated unit is a nonsquare; then again the entire sibling has count zero. Thus \(H_j\) fails the coefficient-block test at every \(j\). The zero frequency is positive by nonemptiness. All Fourier coefficients on the reduced cyclic group are therefore nonzero, and the effective period \(P_\ell\) is indeed minimal.

The fact that a nonzero square modulo an odd prime lifts is used only for residue units. At the zero classes the valuation and its leading unit, rather than merely the Legendre symbol, are what prove nonvanishing at the higher conductors.

## 2. Exact separator width at a finite cut

Let \(F(s)\) indicate acceptance by a group of distinct odd rows. By CRT it is the product of the reduced indicators in their independent coordinates on \(\mathbb Z/P\mathbb Z\). Its Fourier transform is the corresponding product of Fourier transforms, so **all \(P\)** coefficients are nonzero. In particular the cyclic matrix \((F(u+v))_{u,v\bmod P}\) is nonsingular, by Fourier diagonalization and a column permutation.

Now restrict the shared word to a finite affine binary domain
\[
                 s=s_0+2^e x,\qquad 0\le x<2^{m+k}.
\]
For lower digit block \(b\) and upper block \(a\), the acceptance matrix is \(F(s_0+2^e(2^k a+b))\). If \(2^m,2^k\ge P\), restrict each block index to \(0,\ldots,P-1\). As \(P\) is odd, the two powers of two in this formula are units modulo \(P\), so this square submatrix is the nonsingular cyclic matrix up to row and column permutations. The rank is at least \(P\), and at most \(P\) by dependence on the prefix residue alone. Both natural reading orders have the same rank statement, since swapping the digit blocks transposes the matrix.

In particular, if an exact linear separator of dimension \(D\) represents the cut as \(\sum_{j=1}^D L_j(a)R_j(b)\), then \(D\ge P\), even with arbitrary real signs. Likewise a deterministic sequential decision diagram must have at least \(P\) distinct states here because these \(P\) prefixes have pairwise distinct response rows. The obvious residue-state diagram shows the deterministic upper bound \(P\). This is the finite-cut form of the state/rank connection for sequential systems established by [Carlyle and Paz](https://doi.org/10.1016/S0022-0000(71)80005-3); the arithmetic work here is identifying the exact nonsingular cyclic kernel.

For a genuine integer \(s\) in the window, a row's allowed selector and its private quotient/slack assignment are then uniquely specified if the row accepts. Thus \(F\) is exactly the projection of the original private row constraints, not a relaxation of the quotient. The large-rank cut shows why a compact state that purports to retain *all* such exact continuations cannot rely only on a low-dimensional linear summary.

## 3. The unavoidable large intermediate node for binary composition

Take the original scale \(B=L^{32}\), \(Q_\ell\le L^{128}\), and a balanced \(N=pq\) as in the local-square result. For all sufficiently large lengths the odd row primes are smaller than \(p,q\) and hence units. Give each odd-row leaf mass \(\log_2 P_\ell\), and the 2-row mass zero. Each mass is at most \(128\log_2 L\), and the total mass dominates \(\sum_{3\le\ell\le B,\ \ell\ {\rm prime}}\log_2\ell\), which grows much faster than \(L\) by the prime number theorem. In any binary leaf-composition tree, follow children until reaching a minimal node of mass at least \(L/10\). It is not a leaf; both children have mass below that threshold. The node therefore has
\[
                         L/10\le\log_2 P<L/5.
\]

The lower bits of the full sum word \(z=s-A\) can be held fixed to make the 2-row accept, whether or not it occurs in this node. Put \(Q_2=2^e\) and take \(d\in[0,2^e)\) with \(A+d\equiv N+1\bmod Q_2\). Let \(n=\lfloor\log_2(U-A+1)\rfloor\). The words \(z=d+2^e x\) for \(0\le x<2^{n-e}\) all lie in the original window and are valid in the 2-row, since \((N+1)^2-4N=(N-1)^2\). There are \(n-e=L/2-O(\log L)\) free contiguous bits. Since \(2\lceil\log_2 P\rceil\le 2L/5+2\), this supplies a cut with enough bits on both sides entirely within the original finite domain. The intermediate-node representation consequently has width at least \(P\ge2^{L/10}\).

This does not suppose that the *final* acceptor has such a large width. For example, if the final window has one survivor and it is already known, the accepted singleton has a small diagram. The lower bound applies to a composition strategy that insists on representing every intermediate row intersection exactly in this separator model. Keeping an implicit modular integer, using a different symbolic representation, combining nonlinearly, or exploiting other global mathematical certificates is not excluded. No claim is made about arbitrary bit orders, approximate acceptance, full SOS feasibility, or a factorization algorithm.

## Exact arithmetic replay

The following checks verify 372 finite row-level count contrasts and three synthetic finite-window instances, including a genuine surviving higher prime-power period. The two natural bit-order cut matrices are independently checked for full rank modulo \(1\,000\,003\), which proves full rational rank of these integer matrices. None of these small controls is intended to be the full asymptotic panel.

```python
from math import isqrt,lcm

def prime(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))

def row(N,Q):
    squares={z*z%Q for z in range(Q)}
    return [int((s*s-4*N)%Q in squares) for s in range(Q)]

def rank(A,p=1000003):
    A=[[x%p for x in r] for r in A]
    i=0
    for j in range(len(A[0])):
        z=next((z for z in range(i,len(A)) if A[z][j]),None)
        if z is None: continue
        A[i],A[z]=A[z],A[i]
        inv=pow(A[i][j],-1,p)
        A[i]=[x*inv%p for x in A[i]]
        for z in range(i+1,len(A)):
            if A[z][j]:
                w=A[z][j]
                A[z]=[(a-w*b)%p for a,b in zip(A[z],A[i])]
        i+=1
        if i==len(A): break
    return i

checks=0
for ell in (3,5,7,11):
    for a in (1,2):
        Q=ell**(2*a)
        for N in range(2,31):
            if N%ell==0: continue
            T=row(N,Q)
            e=2*a if pow(N,(ell-1)//2,ell)==1 else 1
            P=ell**e
            assert all(T[s]==T[s%P] for s in range(Q))
            for j in range(1,e+1):
                mod=ell**j
                half=mod//ell
                count=[sum(T[s] for s in range(a0,P,mod)) for a0 in range(mod)]
                assert any(count[b]!=count[b%half] for b in range(mod))
                checks+=1
print("root-level count contrasts:",checks)

for p,q,mods,base in [(1009,1013,(9,25),1),
                       (10007,10009,(9,25),4),
                       (100003,100069,(9,25),4)]:
    assert prime(p) and prime(q)
    N=p*q; A,U=isqrt(4*N-1)+1,isqrt(9*N)
    periods=[ell if pow(N,(ell-1)//2,ell)==ell-1 else Q for ell,Q in zip((3,5),mods)]
    P=lcm(*periods)
    tables=[row(N,Q) for Q in mods]
    n=(U-A+1).bit_length()-2
    size=1<<n
    s0=((A+size-1)//size)*size
    assert s0+size-1<=U
    if base==4:
        off=(N+1-s0)%base
        assert row(N,base)[(s0+off)%base]
        n-=2
    else: off=0
    want=(P-1).bit_length()
    assert n>=2*want
    def value(x):
        s=s0+off+base*x
        assert A<=s<=U
        return int(all(t[s%len(t)] for t in tables))
    for low_first in (False,True):
        X=[[value(a+ (1<<(n-want))*b) if low_first else
             value((1<<(n-want))*a+b) for b in range(P)] for a in range(P)]
        assert len(set(map(tuple,X)))==rank(X)==P
    print(N,periods,P,"two bit-order finite ranks verified")
```
