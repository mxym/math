# No three-vertex exceptional component for even centers up to $10^{32}$

**Computational proposition.** For $4\le N\le X=10^{32}$ even, Bożek's graph has no three-vertex exceptional autonomous component. This calculation uses elementary integer inequalities and [finite.py](finite.py). It is independent of both arithmetic height estimates. It covers only components of size three.

[Bożek, Table 1](https://arxiv.org/pdf/1909.09900) gives the all-size census through $10^8$. [The earlier small-alphabet computation](../EACThreeLabels.md) treats the different range in which the two smaller primes are at most $53$ and $N$ is unrestricted.

## Exhaustive candidate generation

We use only the elementary deductions in [the three-label proof](ThreeLabels.md), also see [the exponent-gap note](../EACThreeExponentGaps.md). A necessary system is

$$N=p+q^d=q+p^e r^f=r+p^b q^c,\qquad r>\max(p,q)$$

for distinct odd primes $p,q,r$. All exponents are at most $67$ since $3^{67}\le X<3^{68}$. The loops below only need a sieve for the prime being **enumerated**. Derived integers are initially allowed to be composite. Failure even with that relaxation excludes genuine components.

### One occurrence of the largest prime

By the elementary elimination in Section 3 of the three-label proof, $f=1$ implies $c=0$, $P=p^e<q$, $e\ge1$, $d\ge2$, $b\ge ed+1$. Put $B=P-1$. We have

$$Bq^d+q=Pp^b-pB,\qquad p^b<q^d<\frac P Bp^b.$$

If $b=3$, then $e=1,d=2$. Reducing the equation modulo $p$ and $p-1$ gives $q\equiv1$ modulo each, using $p\nmid q$. Thus $q\ge p(p-1)+1$, contradicting $q^2<(3/2)p^3$. For $p=3$ this is $49>40.5$, and for $p\ge5$ already $(p-1)^2>(3/2)p$.

For each $4\le b\le67$ enumerate odd primes $p\le X^{1/b}$, $1\le e\le(b-1)/2$, $2\le d\le(b-1)/e$. For an actual solution,

$$Z=\left\lfloor\frac{Pp^b-pB-1}{B}\right\rfloor
=q^d+\left\lfloor\frac{q-1}{B}\right\rfloor<(q+1)^d.$$

Hence $q=\lfloor Z^{1/d}\rfloor$. The equality test leaves one nonprimitive tuple, $p=3$, $b=7$, $e=1$, $d=2$, $q=57$, $N=3252$, $r=1065$. It fails $p\nmid q$. It is a positive control for the raw equation and cannot represent prime labels.

### At least two occurrences of the largest prime

The elementary first two paragraphs of Section 2 of the three-label proof give $b,d\ge3$. Write $D=d-c$. Since $cf<d$, $0\le c<d/2$ and $D\ge2$. We have $r^2\le q^d+p-q$ and $r>p$. Thus $(r-p)^2<q^d$, giving the narrow interval

$$0<A=q^D-p^b=\frac{r-p}{q^c},\qquad A^2<q^{d-2c}\le q^D. \tag{1}$$

In particular $\gcd(b,D)=1$. If $g\ge2$ divides both, the gap of the two distinct $g$-th powers is at least $(q^D)^{1-1/g}\ge q^{D/2}$. For the same reason, one unit of movement of either base exceeds the available gap.

* For $b>D$ enumerate odd primes $p\le\lfloor(X^D)^{1/(bd)}\rfloor$, using $p^{bd}<q^{Dd}<X^D$. The only possible $q$ is $\lfloor(p^b)^{1/D}\rfloor+1$ since $q^D-(q-1)^D\ge q^{D-1}$.
* For $b<D$ enumerate odd primes $q\le\lfloor X^{1/d}\rfloor$. The only possible $p$ is $\lfloor(q^D-1)^{1/b}\rfloor$. Indeed, for $t=(q^D)^{1/b}$, $t-p\ge1$ would give $t^b-p^b\ge t^{b-1}\ge q^{D/2}$.

Test (1), reconstruct $N=p+q^d$ and $r=p+q^c A$, then require $N\le X$, $r>\max(p,q)$ and $r^2\mid N-q$. No candidate reaches the further division tests. The procedure visits every exponent cell with a nonempty range, independently of any bound from $abc$.

## Reproduction

Run in this directory with Python 3. The standard-library version uses integer comparisons to certify the floor of every root, including when a floating estimate initializes the calculation. The default version uses `gmpy2.iroot` when installed and checks the same brackets. Both paths were run at the full cutoff. They share the enumeration logic.

```sh
python3 -B -O finite.py --stdlib
python3 -B -O finite.py
```

| Quantity | Recorded count |
| --- | ---: |
| Odd primes through $10^8$ | 5,761,454 |
| Single-occurrence roots tested | 12,428,394 |
| Raw single-occurrence identities after order and parity filters | 1 |
| Of these, nonprimitive | 1 |
| Repeated-occurrence exponent cells | 34,051 |
| Repeated-occurrence roots with $p$ enumerated | 7,163,107 |
| Repeated-occurrence roots with $q$ enumerated | 6,495,129 |
| Passing the narrow gap and elementary label filters | 35 |
| Passing also the center, order and square-divisibility tests | 0 |
| Final survivors in either branch | 0 |

The runs are finite checks of a necessary system. The graph-to-equations reduction and the completeness of the loops are mathematical arguments above. No estimate on the number of exceptional components of larger size follows.
