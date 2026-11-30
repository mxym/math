# What two forms of compression preserve in the local-square moment model

This note uses the exact encoding of [the one-hot local-square table](https://github.com/mxym/math/blob/2f10447787545336a5fb00c07ecfb4575d60eac7/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-degree-two-moment-gap.md). The sum \(s\) is unpinned, \(A=\lceil2\sqrt N\rceil\), \(U=\lfloor3\sqrt N\rfloor\), \(V_Q=\lfloor U/Q\rfloor\), and each row has a canonical one-hot residue \(R_Q\), a binary quotient \(t_Q\), and its sharp slack \(V_Q-t_Q\). Write \(W=U-A\). Level \(d\) means total degree \(2d\). We distinguish a modular-prefix model and a scalar-separator sparse relaxation from that full model.

## 1. Modular-prefix branching has no high-bit information after the 2-row

The original panel of [7b622856](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md) has odd \(Q\) apart from one \(2\)-power \(Q_2=2^e\). Let \(b\ge e\), and replace the main affine row relations by their versions modulo \(2^b\), while keeping the actual sum window and each integer quotient/slack bound. Assume \(2^b\le W+1\) and \(2^b-1\le \min_Q V_Q\). Then *every* prefix \(c\bmod2^b\) that agrees with some allowed label of the \(2\)-row modulo \(2^e\) has an actual joint integral completion in this modular model.

Indeed the window contains an \(s\equiv c\bmod2^b\). Choose any permitted label \(r\) in each odd row, and take the least representative of \(Q^{-1}(c-r)\bmod2^b\) as \(t_Q\). This fits the private bound and one can set the slack to exactly \(V_Q-t_Q\). In the \(2\)-row, use a label \(r\equiv c\bmod2^e\), and take the least representative of \((c-r)/2^e\bmod 2^{b-e}\). The normalized binary words and selectors are genuine assignments. Thus when the next prefix length is in this regime, both high-bit extensions of an already allowed lower prefix have true assignments. No SOS hierarchy can distinguish them in that modular model.

If the affine relations are instead kept as integer equalities, a given prefix \(c\bmod2^b\) and a fixed odd-row label \(r\) permit an arithmetic progression modulo \(2^b Q\). The actual number of possible \(s\) in the window lies between the floor and ceiling of \((W+1)/(2^b Q)\); every such value gives a different genuine row quotient within its prescribed bound. Until \(b=L/2-O(\log L)\) in the original panel, those quotients cannot be guaranteed to number at most two merely from the low prefix and one row: \(W+1\asymp 2^{L/2}\) and \(Q\le L^{128}\). In particular, \((W+1)/(2^b\max_Q Q)\ge3\) suffices to defeat that guarantee simultaneously for all odd rows and labels. These statements do not rule out obtaining a new global theorem that couples many exact rows before fixing a bit. They isolate the missing step in replacing a long quotient by its next modular digit.

There is a related narrow limitation on a direct reuse of a pinned-point proof. Fix any allowed label \(r\) of an odd row. On the integer points \(c=r+Qt\) in the window the low quotient bit alternates between 0 and 1. A single univariate polynomial in the pinned parameter \(c\) that selects these two branches by strictly opposite signs has degree at least the number of those points minus one, by a distinct zero between each consecutive pair. The same numerator-plus-denominator bound applies to a rational sign test without a pole at the sample points. Thus replacing each already-chosen low-bit decision by such a bounded-degree univariate coefficient cannot parametrize the pinned argument uniformly. This does not bound the degree of other multi-variable SOS certificates.

## 2. Exact failure of scalar-separator consistency

Adjoin the common scalar variable \(s\). Consider the chordal clique system with a window clique containing \(s\) and all window bits, and one clique per row containing \(s\) and the variables of that row. Each intersects the other cliques only in \(s\). In the separator relaxation discussed here, keep a level-\(d\) moment functional for every clique, all the equalities of that clique and permitted multipliers from it, and agreement on the scalar separator moments \(1,s,\ldots,s^{2d}\). This is not the full mixed-monomial moment matrix.

There is a small exact instance of the same integer equations and actual square residue tables for which the full level-2 Gram matrix is rank one, but the separator level-4 relaxation has a spread-out feasible solution. Take
\[
                  N=1009\cdot1013=1022117,\quad [A,U]=[2022,3032]
\]
and the twelve prime moduli in the checker below. Every modulus exceeds \(U\), so its prescribed quotient and quotient slack words are empty, without omitting a variable required by the model. The common table intersection in the window is \(\{2022\}\). By [the full mixed-moment result](https://github.com/mxym/math/blob/8b70c0e2542bfe4328de5f4cca51a89828f6b14e/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-full-psd-anchor.md), the full level-2 matrix is necessarily rank one.

For the separator model choose the genuine uniform law of \(s\) on the entire integer window in its window clique. At each row select the nearest allowed window value to each of the nine specified node targets. Ties use the lower value. These nine distinct row nodes \(u_i\) carry positive rational weights
\[
               w_i=\frac{1}{U-A+1}
                    \sum_{v=A}^U\prod_{j\ne i}\frac{v-u_j}{u_i-u_j}.
\]
Lagrange interpolation proves exact agreement with the window law on all degrees \(0,\ldots,8\). Every \(u_i\) is actually allowed in its own row, so its clique law is a genuine distribution of solutions. The explicit exact verification below checks positivity for all rows, the window intersection, and all 108 moment equalities. Therefore the sparse level-4 model has a feasible scalar variance \(\frac{255530}{3}\), or \(\frac{253}{3030}\) after division by \(W^2\), although the full level-2 variance is zero.

This is an exact synthetic counterexample to treating scalar-separator consistency as equivalent to the full model. It is not an experiment on the literal \(L^{32}\) prime-power panel, nor a statement against an exact chordal decomposition that retains the missing mixed constraints.

## 3. What mixed information repairs the zero-width case

If all quotient words are empty, it suffices to keep a connected graph of mixed selector couplings, not all pairs of rows. For each edge \(Q,Q'\), preserve nonnegative joint pair moments \(C_{r,t}\) and require their marginals to be the row selector weights. Keep the degree-three test of \(s=\sum r y_{Q,r}=\sum t y_{Q',t}\) against \(y_{Q,r}y_{Q',t}\), which gives \((r-t)C_{r,t}=0\). Thus each edge enforces equality of the two row mass functions on integer labels; absent labels have zero mass. By connectivity they agree everywhere. Nonempty support is now contained in the actual table intersection, and the row's scalar moments therefore have the correct support. In particular one spanning tree suffices for this repair. This is precisely the pair information dropped by a separator on scalar moments alone.

This repair uses the short supports of the *whole* row values in the zero-width case. With long quotient words no such compact one-hot description of whole row values is given. How to generate comparably strong cross-row information in the asymptotic full model is unresolved. Nothing here constructs long-quotient feasible full pseudomoments or a general polynomial-time factorization method.

## Exact replay

```python
from math import isqrt,prod
from fractions import Fraction

p,q=1009,1013
N=p*q
A,U=isqrt(4*N-1)+1,isqrt(9*N)
primes=(3037,3041,3049,3061,3067,3079,3083,3089,3109,3119,3121,3167)
targets=[A+((U-A)*z+500)//1000 for z in (0,40,150,310,500,690,850,960,1000)]
sums=[sum(s**j for s in range(A,U+1)) for j in range(9)]
rem=set(range(A,U+1))
low=Fraction(1)
count=0
for ell in primes:
    assert ell>U and all(ell%d for d in range(2,isqrt(ell)+1))
    sq={z*z%ell for z in range(ell)}
    allowed=[s for s in range(A,U+1) if (s*s-4*N)%ell in sq]
    rem.intersection_update(allowed)
    nodes=[min(allowed,key=lambda s:(abs(s-t),s)) for t in targets]
    assert len(set(nodes))==9
    weights=[]
    for i,x in enumerate(nodes):
        others=nodes[:i]+nodes[i+1:]
        num=sum(prod(s-z for z in others) for s in range(A,U+1))
        den=(U-A+1)*prod(x-z for z in others)
        weights.append(Fraction(num,den))
    assert min(weights)>0
    for j in range(9):
        assert sum(w*x**j for x,w in zip(nodes,weights))==Fraction(sums[j],U-A+1)
        count+=1
    low=min(low,*weights)
assert rem=={p+q}
assert all(p%i for i in range(2,isqrt(p)+1))
assert all(q%i for i in range(2,isqrt(q)+1))
print("table:",N,A,U,len(primes),sorted(rem))
print("moment checks:",count,"minimum positive weight:",low)
mu=Fraction(sums[1],U-A+1)
var=Fraction(sums[2],U-A+1)-mu*mu
assert var==Fraction((U-A+1)**2-1,12)
print("shared scalar variance:",var,"normalized:",var/(U-A)**2)
```
