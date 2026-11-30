# Exact local consistency with implicit quotient residues can miss the global window

We keep the original [local-square tables](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md) and their [one-hot words and sharp slacks](https://github.com/mxym/math/blob/2f10447787545336a5fb00c07ecfb4575d60eac7/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-degree-two-moment-gap.md). Instead of representing every continuation by an explicit state, suppose a separator keeps symbolic residue labels of the **private quotients and slacks**, selected upper bits, and moment information about the entire integer words interpreted as scalars. The result below constructs exactly matching data for this richer interface on the original panel. It includes joint positivity for all the retained coordinates, but it does not lift to an integer law for the full panel.

## 1. Precise interface and result

Write \(A=\lceil2\sqrt N\rceil,\ U=\lfloor3\sqrt N\rfloor,\ W=U-A\), and \(L\) for the bit length. The original moduli \(Q\) are pairwise coprime prime powers, at most \(L^{128}\), with at most \(L^{32}\) rows. Write \(Q_2\) for the single 2-power, and \(P=\prod_Q Q\). Fix the allowed label \(r_Q=(N+1)\bmod Q\) in every row. Indeed \((N+1)^2-4N=(N-1)^2\). All genuine row words then have these affine values in \(s\):
\[
 z=s-A,\quad z'=U-s,\qquad t_Q=(s-r_Q)/Q,\quad
 w_Q=V_Q-(s-r_Q)/Q,\qquad V_Q=\lfloor U/Q\rfloor .
\]
As in the original encoding, their prescribed bit lengths are those of \(W\) and \(V_Q\), respectively.

For each such word \(v=(s-a_v)/d_v\), with \(d_v=\pm1\) or \(\pm Q\), choose a retained residue modulus \(m_v\ge1\). We retain the **joint** tuple of all those residues \(v\bmod m_v\), the top \(H\) bits of each word, the one-hot labels, and a shared symbol \(s\bmod C\). We allow all mixed moments of total degree at most a fixed \(k\ge2\) in the whole-word scalars and the retained features, conditional on the exact shared symbol. We do not retain moments of individual omitted middle bits unless they are already determined by the declared features. Setting \(m_v=2^b\) keeps all \(b\) low bits of each word, not just fixed-order low-bit moments.

The common symbol modulus \(C\) may be any multiple of the desired shared scalar modulus and all
\[
   D_v=m_v\prod_{\ell\mid m_v}\ell^{v_\ell(|d_v|)}
       =m_v\gcd\!\left(|d_v|,m_v^{\lceil\log_2 |d_v|\rceil}\right)
        \quad (|d_v|>1);
\]
take \(D_v=m_v\) for \(|d_v|=1\). Thus common symbolic residues may share primes with the private rows, provided this saturation is included. This computation can use modular powering and a gcd; it does not require factoring an arbitrary \(m_v\). Fix any \(\epsilon>0\). Suppose the digit and row budget is
\[
       H+\log_2 C+128j\log_2L\ \le\ (1/2-\epsilon)L             \tag{1}
\]
for clusters of at most \(j\) odd rows (with the 2-row included as well). Then the following holds for all sufficiently large \(L\).

* For **every** compatible symbol tag and every such cluster, there is a genuine probability law of exact integer assignments of the window words and of the complete private words of the cluster. All overlap data in the stated interface are exactly the same, even conditioning on the tag. The top bits are fixed across all tags. All clusters may be supplied at once by an implicit description.
* A single probability law on the shared **real** scalar and retained coordinates gives all these cluster projections through degree \(k\). In particular any mixed square using those coordinates and fitting the degree budget is nonnegative, even if it involves many rows.
* There is **no** genuine global integer assignment with the chosen labels. Thus the moment agreement of the interface, even with that mixed positivity and exact local witnesses, is not sufficient for the global intersection.

The proof constructs a cluster's positive rational law using polynomial bit operations from \(N\), the interface parameters, the cluster, and a tag, without listing all tags or all high-bit cuts. This is a construction of compatible local data, not of a global witness.

## 2. A constructive interval with common upper digits

For a word \(v=(s-a_v)/d_v\) of bit length \(n_v\), a change of any of its top \(H\) bits occurs only at a boundary
\[
                  s=a_v+d_v \cdot u\,2^{n_v-H},
               \qquad 1\le u<2^H .
\]
For \(H=0\) there are none. For large \(L\), (1) ensures \(H\le n_v\) for every word, since \(n_v\ge L/2-O(\log L)\). The boundaries are integer arithmetic progressions, in forward or reversed order. If \(R\) is the row count, there are at most \(F=2(R+1)(2^H-1)\) boundaries, counting multiplicities.

Divide an initial part of the window into \(F+1\) disjoint integer cells, each of size \(d=\lfloor(W+1)/(F+1)\rfloor\). Some cell has no boundary. Such a cell is findable by bisection on the cell indices: start with a block containing fewer boundaries than cells; at least one half has the same property. Counts in a block are computed for each progression by integer floor and ceiling operations. This uses polynomial bit time because \(\log(F+1)=O(L)\) and the number of progressions is polynomial. Let \(I=[a,a+T]\) be a zero-boundary cell. It has
\[
                     T\gg 2^{L/2-H}/L^{32}.
\]
The top bits of all words are fixed on this cell whenever those words arise in genuine row or window assignments. The continuous affine expressions do not cross a digit threshold in its interior. This is the step that permits an exponentially long sequence of top patterns to remain implicit.

## 3. Affine tags, positive interpolation, and global incompatibility

A tag \(\rho\bmod C\) is compatible with the row labels exactly when \(\rho\equiv N+1\bmod\gcd(C,P)\). Indeed each row requires the common residue \(N+1\) modulo its own prime power, and the moduli are pairwise coprime. If one wants a specific additional shared residue \(s\equiv N+1\bmod M\), where \(M\mid C\), restrict the tags accordingly; the set is nonempty. The tags are a single residue progression modulo \(C\) and admit an implicit uniform law.

For a row word \(v\), the tag together with \(s\equiv r_Q\bmod Q\) determines \(v\bmod m_v\). Indeed \(\operatorname{lcm}(C,Q)\) is divisible by \(Qm_v\): at any prime dividing \(m_v\) this follows from \(D_v\mid C\), and at the other primes \(Q\) alone supplies the needed exponent. For window words \(d_v=\pm1\) the same assertion follows immediately from \(m_v\mid C\). Thus the complete tuple of retained residues is determined by the tag. This also proves coherence when different private words ask for different overlapping moduli.

For one tag and one cluster, the permitted \(s\)'s are a single arithmetic progression (CRT) of step at most
\[
                      C\,Q_2\,L^{128j}.
\]
Its mesh relative to \(T\) is \(O(L^{160}2^{-\epsilon L})\) by (1). All actual sampled integers in \(I\) on this progression give genuine window and cluster assignments, with the required canonical labels and sharp slacks.

Use the same reference probability on normalized positions \(x=(s-a)/T\) for every cluster and every tag: equal weight at the \(k+1\) rational positions \(\xi_i=(i+1)/(k+2)\), \(0\le i\le k\). For each position take the nearest progression point, choosing the lower at a tie; these give \(k+1\) distinct normalized positions \(x_i\in[0,1]\) for large \(L\). Put
\[
         \lambda_i=\frac1{k+1}\sum_{\nu=0}^k
                       \prod_{r\ne i}\frac{\xi_\nu-x_r}{x_i-x_r}.
\]
These rational weights exactly reproduce all moments of orders \(0,\ldots,k\) by Lagrange interpolation. Because \(\max_i|x_i-\xi_i|\to0\), the weights tend uniformly to \(1/(k+1)\), hence are strictly positive. All step sizes, points and weights can be obtained by CRT, integer rounding and fixed-size rational interpolation. The bit lengths are polynomial for fixed \(k\); no enumeration of the interval is required.

On a fixed tag, every retained bit or residue and every label is constant. Each whole word is affine in \(s\), on its genuine cluster assignments. Therefore equality of the \(k\) scalar moments implies equality of **all** mixed moments stated in the interface. A common real law is obtained by drawing a compatible tag and the reference position, giving the features their tag/interval values and the whole words the indicated real affine values. It realizes all projected moments at once, so it supplies the claimed positive mixed squares. It need not assign integer values to those real scalars; that is precisely what the interface lost. The scalar variance in every cluster is \(T^2 k/(12(k+2))\) since \(k\ge2\). An additional quotient \((s-\rho)/C\) for the symbolic tag likewise contributes its affine whole-word moments, if desired, but not the moments of its unretained binary digits.

Finally, the entire original panel under these labels requires \(s\equiv N+1\bmod P\). For all sufficiently large \(L\), \(P>N+1>U\); the first inequality follows already from the product of the distinct odd primes up to \(L^{32}\). Since \(s\in[A,U]\), no integer has this full label tuple. This conclusion concerns the labels imposed by the constructed local data. It does not assert that the original panel without those label choices has no survivor.

## 4. Limits and exact controls

The earlier [low-order shared sum-bit construction](https://github.com/mxym/math/blob/a3f24272f02086945667527ca1324e47aab25a4e/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-higher-moment-readout.md) matches only a chosen set of Walsh moments. The [scalar-separator example](https://github.com/mxym/math/blob/a9e1f3f1b1016e7cd1fd7f67a29c44d95ac786bf/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-sparse-separator.md) is a small zero-quotient instance. Here the quotients remain long and are genuine in the individual clusters. The retained private residue tuple can itself have exponentially many implicit tags, the upper bits are handled by a constructive common interval, and the retained cross-row positive tests can all be imposed. The result is only for that interface and the budget (1). It is not a construction of full feasible higher-order pseudomoments on the omitted individual bits, a bound against arbitrary symbolic consistency certificates, or a general factorization algorithm.

The exact synthetic checks below replay 968 cluster/tag laws (including the test with shared odd modulus 35 overlapping two private rows), 4,840 rational moment equalities, and 312 independent quotient-residue lift checks. They do not enumerate the literal asymptotic panel.

```python
from fractions import Fraction
from itertools import combinations
from math import ceil,gcd,isqrt,prod

N=(10**18+3)*(10**18+7)
A,U=isqrt(4*N-1)+1,isqrt(9*N)
odd=(3,5,7,11,13,17,19,23,29,31,37,41,43,47,53)
Q2=16; e=4
Qs=(Q2,)+tuple(p*p for p in odd)
low,high,k,D=3,7,4,35
B0=1<<low
data={Q:((N+1)%Q,U//Q) for Q in Qs}
for Q,(r,V) in data.items():
    assert (r*r-4*N)%Q==(N-1)**2%Q
words=[(A,1,(U-A).bit_length()),(U,-1,(U-A).bit_length())]
for Q,(r,V) in data.items():
    words.extend(((r,Q,V.bit_length()),(r+Q*V,-Q,V.bit_length())))

progs=[]
ncrit=(1<<high)-1
for a,d,n in words:
    assert n>=low+high
    g=d*(1<<(n-high))
    progs.append((min(a+g,a+g*ncrit),abs(g),ncrit))
def count(a,b):
    out=0
    for u,delta,n in progs:
        lo=max(0,-((u-a)//delta)); hi=min(n-1,(b-u)//delta)
        out+=max(0,hi-lo+1)
    return out
C=len(words)*ncrit+1
stride=(U-A+1)//C
l,r=0,C-1
while l<r:
    mid=(l+r)//2
    if count(A+stride*l,A+stride*(mid+1)-1)<mid-l+1: r=mid
    else: l=mid+1
a,b=A+l*stride,A+(l+1)*stride-1
assert count(a,b)==0 and A<=a<b<=U
T=b-a
reference=[Fraction(j+1,k+2) for j in range(k+1)]
target=[a+T*z for z in reference]
high_ref=[(Fraction(a-offset,step)//(1<<(n-high))) for (offset,step,n) in words]

def crt(x,m,y,q):
    g=gcd(m,q)
    assert (y-x)%g==0
    c=(y-x)//g*pow(m//g,-1,q//g)%(q//g) if q//g>1 else 0
    return (x+m*c)%(m*q//g),m*q//g
def visible(s,index):
    a,d,n=words[index]
    value=Fraction(s-a,d)
    assert value.denominator==1
    v=value.numerator
    return v//(1<<(n-high)),v%B0
pairs=0; moments=0; smallest=Fraction(1)
for size in range(3):
    for group in combinations(Qs[1:],size):
        for u in range(B0):
            x,m=crt(data[Q2][0]+Q2*u,Q2*B0,(N+1)%D,D)
            for Q in group:
                x,m=crt(x,m,data[Q][0],Q)
            nodes=[x+m*ceil((s-x)/m-Fraction(1,2)) for s in target]
            assert len(set(nodes))==k+1 and all(a<=s<=b for s in nodes)
            F=[Fraction(s-a,T) for s in nodes]
            w=[sum((prod((z-y)/(v-y) for j,y in enumerate(F) if j!=i)
                    for z in reference),Fraction(0))/(k+1) for i,v in enumerate(F)]
            assert min(w)>0
            smallest=min(smallest,*w)
            for j in range(k+1):
                assert sum(c*v**j for c,v in zip(w,F))==sum(z**j for z in reference)/(k+1)
                moments+=1
            for s in nodes:
                assert (s-N-1)%D==0 and (s-data[Q2][0])%(Q2*B0)==Q2*u
                for i in (0,1):
                    hi,lo=visible(s,i)
                    assert hi==high_ref[i]
                    assert lo==((data[Q2][0]+Q2*u-words[i][0])*words[i][1])%B0
                for Q in (Q2,)+group:
                    r0,V=data[Q]
                    assert (s-r0)%Q==0 and 0<=(s-r0)//Q<=V
                    lv=u if Q==Q2 else ((data[Q2][0]+Q2*u-r0)*pow(Q,-1,B0))%B0
                    i=2+2*Qs.index(Q)
                    assert visible(s,i)==(high_ref[i],lv)
                    assert visible(s,i+1)==(high_ref[i+1],(V-lv)%B0)
            pairs+=1
assert U<N+1<prod(Qs)
print("clusters/tags, moments, fixed labels:",pairs,moments,len(Qs))
print("common interval width:",T,"strictly positive weights:",smallest>0)

# General retained moduli may share primes with a row; saturation by
# the row step makes the quotient projections constant on the CRT fiber.
checks=0
for d in (1,9,16,25,49,53**2):
    for m in (1,2,3,5,6,8,9,12,15,25,35,77):
        C0=m*gcd(d,pow(m,d.bit_length(),d)) if d>1 else m
        mm=C0*d//gcd(C0,d)
        assert mm%(d*m)==0
        # Two exact lifts with identical state and row labels.
        for r0 in range(min(d,5)):
            s1=r0+d*7; s2=s1+mm
            assert s1%C0==s2%C0 and s1%d==s2%d==r0
            assert ((s1-r0)//d)%m==((s2-r0)//d)%m
            checks+=1
print("general quotient residue lift checks:",checks)
```
