# The unpinned one-hot table has no low-degree equality-only readout

This note concerns the exact one-hot square-table encoding at [2f104477](https://github.com/mxym/math/blob/2f10447787545336a5fb00c07ecfb4575d60eac7/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-degree-two-moment-gap.md) and the original panel at [7b622856](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md). The sum \(s\) is **not fixed**. Selector exclusions, the bounded window, and the sharp quotient slacks are all retained. Here \(D\) means total polynomial degree, not the moment level. Level \(d\) uses total degree \(2d\).

**Result.** Let \(n_i\) range over the bit lengths of both window words and both private binary words of every row. Put \(D_*=\min_i\lceil n_i/2\rceil\). Through every \(D\le D_*\), the span of all degree-bounded multiples of the input equalities contains no nonzero polynomial in \(s\). More generally, there is an exact nested normal form for the entire equality quotient, including mixed row monomials. Arbitrary low-degree signed moments consistent with the equality constraints extend to degree \(D_*\) while preserving all of their low-degree entries. The original panel has
\[
                       D_*\ \ge\ L/4-64\log_2 L-O(1).
\]
In particular the equality-only Hankel certificate proposed in [the higher-moment note](https://github.com/mxym/math/blob/a3f24272f02086945667527ca1324e47aab25a4e/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-higher-moment-readout.md) cannot succeed at fixed level for sufficiently large inputs of this family. The conclusion is about **equality-only** certificates. It neither constructs a higher-level PSD moment matrix nor excludes concentration derived from PSD.

## 1. The common coefficient algebra and the bit words

Adjoin an independent symbol \(s\) and the defining equation \(s-A-\operatorname{bin}(\mathbf z)=0\). This preserves all total-degree bounds: substituting the affine expression for \(s\) does not increase degree, and the difference from substitution factors by that defining equation with a multiplier of degree at most one less. Thus the result applies to the original encoding with \(s\) understood as an affine expression.

Reduce by the Boolean and one-hot equalities first. In each one-hot row, eliminate one chosen default selector via its sum-one equality. The remaining selector classes have a basis consisting of 1 and the nondefault selectors; square a selector to itself and set a product of two distinct selectors in that row to zero. Across rows take tensor products. These reductions never increase total degree and are consequences within the original total-degree bound: first substitute the default by an affine expression, then reduce bit squares and within-row exclusions one at a time. The reduced monomials are independent, as seen by evaluating on the Boolean cube and all independent one-hot assignments, and allowing \(s\) to vary freely. Hence this is the exact filtered quotient by the Boolean and one-hot equations alone.

Let \(C\) denote the resulting common coefficient algebra on \(s\) and all selector classes, filtered by total degree. For each binary word \(i\), its equation now has the form
\[
                    F_i = B_i-a_i=0,\qquad
                    B_i=\sum_{j=1}^{n_i} w_{ij} x_{ij},
\]
with all \(w_{ij}\ne0\), all \(a_i\in C\) of degree at most one, and disjoint bit words. In the original encoding the four types of \(a_i\) are
\[
             s-A,\quad U-s,\quad
             (s-\sum_{r\in R_Q}r y_{Q,r})/Q,\quad
             \lfloor U/Q\rfloor-(s-\sum_{r\in R_Q}r y_{Q,r})/Q.
\]
Replacing the source affine equations by these word equations preserves their degree-bounded span because each list is in the constant linear span of the other.

## 2. A simultaneous filtered elimination

For one bit word of width \(n\), let \(V_k\) be the span of squarefree monomials \(x_S\) with \(|S|=k\). Within its Boolean quotient, the part of multiplication by \(B\) that raises word degree is
\[
                \mathcal U_w x_S=\sum_{j\notin S}w_j x_{S\cup\{j\}},
\]
and the part that stays in the same word degree is \(T x_S=(\sum_{j\in S}w_j)x_S\). The weighted raising operator is conjugate to the unweighted operator by the invertible map \(x_S\mapsto(\prod_{j\in S}w_j)x_S\). In the unweighted basis with orthonormal monomials, its adjoint \(\mathcal D\) is deletion by one element. Directly expanding shows \((\mathcal D\mathcal U-\mathcal U\mathcal D)|_{V_k}=(n-2k)I\): each off-diagonal replacement cancels and the diagonal counts are \(n-k\) and \(k\). Consequently \(\|\mathcal U v\|^2=\|\mathcal D v\|^2+(n-2k)\|v\|^2\), so raising is injective for \(k<n/2\).

For each \(1\le k\le D_*\) choose a rational complement \(W_{i,k}\) to \(\mathcal U_{w_i}V_{k-1}\) in \(V_k\) (and take \(W_{i,0}=V_0\)). Split the exact word-degree-\(k\) part uniquely as \(w+\mathcal U_{w_i}h\) and replace it by
\[
                         w+(a_i-T_i)h.
\]
This changes the polynomial by \(F_i h\). It decreases the word degree of the rewritten part and does not increase total degree, even when the coefficients involve other words. Recurse from the top degree. Reduction \(P_i\) is linear over the common coefficient algebra and the other words. It fixes complement terms and kills every \(F_i H\) of permitted degree: for homogeneous word-\(k\) parts of \(H\), the raising contribution is replaced by precisely the negative of the word-\(k\) term of \(F_i H\). This check works over the coefficient algebra with zero divisors, since the splittings are obtained by extending rational vector-space decompositions in a free monomial basis. The reductions \(P_i\) commute, as their matrices have entries in \(C\) and act on disjoint word factors. They never increase total degree.

Write \(E_D\) for the reduced polynomials of degree at most \(D\), and \(I_D\) for the span in \(E_D\) of degree-bounded multiples of the \(F_i\). The combined reduction \(P\) kills \(I_D\), and \(f-Pf\in I_D\) by the displayed rewriting. Hence \(\ker(P|_{E_D})=I_D\). Its image is the filtered tensor space of \(C\) and the \(W_{i,k}\), and the same reductions apply at every smaller bound. In particular, for \(0\le h\le D\le D_*\),
\[
        I_D\cap E_h=I_h,\qquad I_D\cap C=0.
\]
The assertion is about a span of multiples taken **within the degree bound**, not about membership in the untruncated ideal. If the number of selectors in row \(Q\) is \(r_Q\), the number of independent degree-at-most-\(D\) normal coordinates is the sum through order \(D\) of the coefficients of
\[
          \frac{1}{1-t}\prod_Q(1+(r_Q-1)t)
            \prod_i\left(\sum_{k=0}^{D}
                 [\tbinom{n_i}{k}-\tbinom{n_i}{k-1}]\,t^k\right),
             \qquad \tbinom{n}{-1}=0.
\]

## 3. Consequences and scope

* Any linear functional annihilating \(I_h\) extends to one annihilating \(I_D\), without changing its given entries. Indeed \(E_h/I_h\) embeds in \(E_D/I_D\); extend linearly in the nested normal coordinates. These are **signed** moments, with no positivity assertion. At fixed \(D\) the extension of rational input data can be carried out by rational linear algebra of polynomial size and bit cost in the explicit panel and the supplied entries. This does not claim polynomial complexity when \(D\) grows with \(L\).
* Equalities alone do not force concentration: assign arbitrary scalar moments up to degree \(D\), or even the genuine low-degree joint moments of any distribution on \(s\) and independently chosen valid one-hot labels, using the full coefficient space in the normal form. For example, moments of \(s\) spread over sufficiently many distinct values can give a strictly positive scalar Hankel matrix, while the global equality constraints still hold on every mixed multiplier. This says nothing about positivity of squares using bit words. The full PSD feasible set may be much smaller.
* Even imposing positivity for squares that use only the shared window bits and selectors does not force a survivor. To see this, pick any actual integer window value and fix its two window words; also choose an arbitrary one-hot assignment in each row. Treat these as evaluations on the common variables. With only the quotient and quotient-slack words left, the same reduction works for their affine targets to degree \(D\). Evaluating the common part and taking zero on all other normal coordinates gives a normalized functional of the whole table, positive on the stated common-variable squares. Averaging such functionals permits an arbitrary genuine window distribution. Their mixed-row equality constraints are exact, but PSD on all word variables was not imposed. Consequently a certificate proving scalar concentration cannot use only equality multiples and squares in those shared variables.
* All \(R_Q\) in the original family are nonempty because \(r\equiv N+1\pmod Q\) works. With \(N\) of bit length \(L\), the two window widths are \(L/2+O(1)\). The inequality \(Q\le L^{128}\) gives quotient and sharp-slack widths at least \(L/2-128\log_2L-O(1)\). These yield the stated cutoff. The result does not rely on the number of integer survivors, on knowing them, or on replacing the rows by their affine integer projection.

The one-word raising fact is the standard multilinear knapsack degree argument, as used in Impagliazzo–Pudlák–Sgall and described on [p. 6 and in §2 of Grigoriev's paper](https://logic.pdmi.ras.ru/~grigorev/pub/square_knapsack_journal.pdf). The point here is the simultaneous filtered quotient with shared \(s\), all one-hot labels, and both sets of sharp slacks. General knapsack SOS lower bounds, which require a positivity argument, are not imported.

## 4. Independent exact checks

The script below assembles the static equality-span matrices directly in the reduced monomial coordinates, without using the normal-form rewrite. It works on four small synthetic integer tables. It compares ranks and degree intersections over the prime field of order \(1\,000\,003\) and checks disjointness of the full coefficient space, not just the scalar powers. These finite modular checks are not a substitute for the characteristic-zero proof. Outputs list (degree, basis size, row-span rank, coefficient-space size) for each fixture:

```
(551, [4, 9], [5, 5, 5, 5, 3, 3], [4, 3], [(1, 33, 6, 7), (2, 526, 183, 19)])
(3481, [5, 7], [6, 6, 6, 6, 5, 5], [3, 4], [(1, 41, 6, 7), (2, 818, 231, 19)])
(90001, [4, 9], [9, 9, 8, 8, 7, 7], [4, 2], [(1, 54, 6, 6), (2, 1430, 309, 14), (3, 24758, 7790, 22)])
(65537, [4, 9], [8, 8, 8, 8, 7, 7], [4, 3], [(1, 53, 6, 7), (2, 1376, 303, 19), (3, 23330, 7481, 31)])
```

```python
from collections import Counter
from itertools import combinations
from math import comb, isqrt

# Basis after Boolean and one-hot substitution: (power of s, mask of
# ordinary bits, tuple of nondefault selectors, one per selector row).
def rank(rows, modulus):
    echelon = {}
    for raw in rows:
        row = {i:c%modulus for i,c in raw.items() if c%modulus}
        while row:
            j=max(row)
            c=row[j]
            if j not in echelon:
                inv=pow(c,-1,modulus)
                echelon[j]={k:v*inv%modulus for k,v in row.items()}
                break
            for k,v in echelon[j].items():
                t=(row.get(k,0)-c*v)%modulus
                if t: row[k]=t
                else: row.pop(k,None)
    return len(echelon)

def fixture(N, moduli, cutoff):
    A=isqrt(4*N)
    A+=A*A<4*N
    U=isqrt(9*N)
    R=[]
    for q in moduli:
        sq={i*i%q for i in range(q)}
        R.append([r for r in range(q) if (r*r-4*N)%q in sq])
    assert all(R)
    sel_sizes=[len(r) for r in R]
    end_width=(U-A).bit_length()
    widths=[end_width]*2+[w for q in moduli for w in [(U//q).bit_length()]*2]
    assert cutoff<=min((b+1)//2 for b in widths)
    n=sum(widths)
    s=(1,0,())
    one=(0,0,())
    def sel(i,j): return (0,0,((i,j),))
    def mul(a,b):
        e,m,w=a
        f,l,v=b
        d=dict(w)
        for i,j in v:
            if i in d and d[i]!=j:
                return None
            d[i]=j
        return (e+f,m|l,tuple(sorted(d.items())))
    def degree(v): return v[0]+v[1].bit_count()+len(v[2])
    # First make squarefree compatible selector monomials.
    selectors=[()]
    for i,b in enumerate(sel_sizes):
        selectors += [u+((i,j),) for u in selectors if len(u)<cutoff for j in range(1,b)]
    masks=[(sum(1<<i for i in C),k) for k in range(cutoff+1) for C in combinations(range(n),k)]
    basis=sorted(((e,m,u) for u in selectors for m,k in masks
                  for e in range(cutoff+1-k-len(u))), key=degree)
    labels={a:i for i,a in enumerate(basis)}
    forms=[]
    base=0
    # Use the same affine row span as the explicit one-hot equations.
    for i,w in enumerate(widths):
        F=Counter({(0,1<<(base+j),()):1<<j for j in range(w)})
        base+=w
        if i==0: F[s]=-1; F[one]=A
        elif i==1: F[s]=1; F[one]=-U
        else:
            h=(i-2)//2
            q=moduli[h]
            v=R[h]
            for j in range(1,len(v)):
                F[sel(h,j)]=(v[j]-v[0])*(-1 if i%2 else 1)
            for a in list(F):
                if a[1]: F[a]*=q
            F[s]=1 if i%2 else -1
            F[one]=(-v[0]-q*(U//q)) if i%2 else v[0]
        forms.append(F)
    def dim(D):
        p=[1]*(D+1)
        def step(q):
            nonlocal p
            p=[sum(p[i]*q[k-i] for i in range(k+1)) for k in range(D+1)]
        for u in sel_sizes:
            if D: step([1,u-1]+[0]*(D-1))
        for b in widths:
            step([comb(b,k)-(comb(b,k-1) if k else 0) for k in range(D+1)])
        return sum(p)
    rows=[]
    for F in forms:
        for M in basis:
            if degree(M)>=cutoff: break
            row=Counter()
            for a,c in F.items():
                b=mul(a,M)
                if b is not None and c: row[labels[b]]+=c
            rows.append((degree(M)+1, row))
    modulus=1000003
    ranks=[]
    for h in range(1,cutoff+1):
        Jh=[row for cost,row in rows if cost<=h]
        bh=sum(degree(a)<=h for a in basis)
        rh=rank(Jh,modulus)
        assert rh==bh-dim(h)
        rd=rank([row for _,row in rows],modulus)
        tail=rank([{k:v for k,v in row.items() if k>=bh} for _,row in rows],modulus)
        assert rd-tail==rh
        # Low base space is disjoint from all equality consequences, including
        # mixed selector labels (not just the s powers).
        base_labels={i for i,(e,m,w) in enumerate(basis) if m==0 and e+len(w)<=h}
        rbase=rank([row for _,row in rows]+[{i:1} for i in base_labels],modulus)
        assert rbase-rd==len(base_labels)
        ranks.append((h,bh,rh,len(base_labels)))
    return (N,moduli,widths,sel_sizes,ranks)

for args in [(551,[4,9],2),(3481,[5,7],2),(90001,[4,9],3),(65537,[4,9],3)]:
    print(fixture(*args))
```
