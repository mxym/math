# Factoring reduces to one-bit counts in fixed-dimensional clipped ellipsoids

There is a deterministic reduction from complete integer factorization to the parity of the ordinary integer lattice-point count in a particular five-dimensional family. Each queried body is a **rational ellipsoid clipped by an axis-parallel integer box**. The queries come in pairs of concentric ellipsoids with the same positive-definite form and the same box. The reduction uses only the integer \(N\) to construct its queries; no divisor, promise on its prime factors, or auxiliary number-theoretic data are needed.

The parity oracle remains a hypothesis. This is a precise bridge from general factorization to a fixed-dimensional geometric counting problem, not an unconditional factoring algorithm or a procedure on any external target.

## 1. A small exact shell in a positive-definite form

Here is an elementary counting identity. Let \(P\subset\mathbb R^d\) be a bounded rational box with integer endpoints, and \(F\) an integer quadratic polynomial of \(d\) variables. Suppose a positive integer \(U\) bounds both \(\sup_{x\in P}|F(x)|+1\) and the absolute row sums of the symmetric Hessian of \(F\). Choose an integer \(T\) such that \(T\ge1+\sup_{x\in P}\|x\|^2\). Put
\[
  \varepsilon=\frac1{8U},\qquad
  \delta=\frac{\varepsilon}{8(T+1)^2},\qquad
  G(x,t)=\|x\|^2-t+\varepsilon F(x)+\delta t^2 .
\]
Consider the two clipped sublevel sets in dimension \(d+1\)
\[
      K_-=\{(x,t)\in P\times[0,T]: G(x,t)\le-\varepsilon/2\},
      \qquad
      K_+=\{(x,t)\in P\times[0,T]: G(x,t)\le \varepsilon/2\}.
\]
Their quadratic part is positive definite: the \(x\)-block Hessian is \(2I+\varepsilon\nabla^2 F\), whose lowest eigenvalue is at least \(2-1/8\), and the last diagonal Hessian entry is \(2\delta>0\). There are no mixed terms with \(t\). Thus the underlying nonempty sublevel sets are ellipsoids with a common rational center and form, and differ only in the threshold. For the application's explicit coefficients both sublevel ellipsoids exist before clipping; the argument also gives the counting identity in vacuous cases.

For integral \(x,t\), the number \(\|x\|^2-t\) is an integer. On the box, \(|\varepsilon F(x)+\delta t^2|<1/4\). As long as \(\|x\|^2-t\ne0\), the point cannot be in \(K_+\setminus K_-\). At \(t=\|x\|^2\), the perturbation lies in the interval \((-\varepsilon/2,\varepsilon/2]\) if and only if \(F(x)=0\), because \(F(x)\) is integral and \(0\le\delta t^2<\varepsilon/8\). The one needed fiber position \(t=\|x\|^2\) is in \([0,T]\). We have proved the exact identity
\[
       |K_+\cap\mathbb Z^{d+1}|-|K_-\cap\mathbb Z^{d+1}|
                  =|\{x\in P\cap\mathbb Z^d:F(x)=0\}|.              \tag{1}
\]
Consequently *one-bit counts of the two bodies* suffice for parity of the equation count. The fine shell is essential: neither feasibility nor approximate volume is claimed to give (1).

One may also apply (1) to a fixed finite system of quadratic equations on the same box. Combine their integer left sides \(F_0,\ldots,F_j\) into \(\sum_i B^iF_i\) for a positive integer \(B>\max_i\sup_P|F_i|\). If the combination is zero at an integer point, reduction modulo \(B\) makes \(F_0=0\), and division by \(B\) proves every other equality in turn. Thus the degree remains at most two. The fixed number of equations, variables and integer-exponent coefficients keeps the input length polynomial under ordinary rational encoding.

## 2. Why there is an odd set of useful divisors

Strip the powers of 2 from the input by repeated exact division, and let \(N>1\) now denote the odd remainder. A divisor \(x\) of \(N\) is *unitary* if \(\gcd(x,N/x)=1\). For each prime power \(p^a\parallel N\), a unitary divisor includes all of \(p^a\) or none. This gives exactly \(2^{\omega(N)}\) unitary divisors, where \(\omega(N)\) counts the distinct primes. Complementation \(x\mapsto N/x\) pairs them without fixed points: if \(x=N/x\), their gcd is \(x>1\). In each pair exactly one member is \(\le\lfloor\sqrt N\rfloor\). Therefore
\[
     \big|\{x:2\le x\le\lfloor\sqrt N\rfloor,\ x\mid N,\
                       \gcd(x,N/x)=1\}\big|
                              =2^{\omega(N)-1}-1 .                 \tag{2}
\]
The right side is zero for prime powers and odd for every other odd \(N>1\). This handles repeated prime factors with no squarefree promise or higher power-divisor queries.

For \(2\le R\le\lfloor\sqrt N\rfloor\), write \(D_N(R)\) for the *parity* of the set in (2) restricted to \(x\le R\), with \(D_N(R)=0\) if \(R<2\). When the full half has odd count, an interval initially containing it can be refined by parity. An interval \([a,b]\) of odd count is split at an integer \(c\); one obtains the left subinterval parity as \(D_N(c)-D_N(a-1)\pmod2\). Retain the odd child. After \(O(\log N)\) calls the interval is a single unitary divisor \(x\) with \(1<x<N\). It need not be the least unitary divisor. Both children \(x,N/x\) of this integer split can be processed recursively. If the full half returns zero, (2) certifies the integer is a prime power, for which testing all integer root degrees up to the bit length gives its prime and exact exponent; take the largest degree with an integral root. No factorization oracle is used for that test.

## 3. The geometry for a prefix parity

Use the four ordinary integer coordinates \(w=(x,y,u,v)\) in the axis-parallel box
\[
             2\le x\le R,\qquad 2\le y\le N,\qquad
             0\le u,v\le N-1 .
\]
Let
\[
            B=2N^2+1,\qquad
          F(w)= (xy-N)+B(xu-yv-1).
\]
There is no lattice condition beyond integral coordinates. Since \(|xy-N|<B\) on the box, the integer equation \(F(w)=0\) is equivalent to
\[
                       xy=N,\qquad xu-yv=1.                        \tag{3}
\]
In particular \(x\le y\) follows automatically from \(x\le R\). The second equation has integer solutions only when \(\gcd(x,y)=1\). For such a pair there is a unique \(u_0\in[0,y-1]\) solving \(x u_0\equiv 1\bmod y\), and \(v_0=(x u_0-1)/y\) belongs to \([0,x-1]\) (here \(x,y\ge2\)). All solutions are
\[
                        (u,v)=(u_0+jy,v_0+jx),\qquad j\in\mathbb Z.
\]
The bound \(0\le u\le N-1=xy-1\) selects precisely \(j=0,\ldots,x-1\). For each, \(0\le v\le x^2-1\le xy-1=N-1\), so the other box condition deletes none. Thus the multiplicity over this pair is exactly \(x\), which is **odd** because \(N\) is odd. Consequently the parity of the solutions of (3) in the whole box is exactly \(D_N(R)\). This multiplicity is why the construction can use an axis-parallel box rather than bounds like \(u<y\) in the actual count.

For entirely explicit query coefficients set \(T=4N^2+1\) and \(U=10(N+1)^4\) in §1. They bound the required quantities: \(\|w\|^2\le4N^2\), \(|F|+1\le 2N^2+B(2N^2+1)+1\), and the absolute Hessian row sums are at most \(B+1\). The quadratic form in the four base variables differs from the identity in only the three off-diagonal terms \(xy,xu,yv\). Its center before clipping is \(w=0,\ t=1/(2\delta)\), with value \(\varepsilon F(0)-1/(4\delta)<-\varepsilon/2\). Both underlying ellipsoids are therefore nonempty, with the same public center. All rational query coefficients have \(O(\log N)\) bits, including after completing the square. Equation (1) now reads, in the five-dimensional standard integer lattice,
\[
                D_N(R)=|K_+\cap\mathbb Z^5|
                           -|K_-\cap\mathbb Z^5|\pmod2 .            \tag{4}
\]
This proves the deterministic reduction. At most \(O(L^2)\) parity queries suffice for input bit length \(L\): each successful split reduces the integer, the tree has \(O(L)\) nodes, and a node needs only \(O(L)\) prefix queries, each implemented by two counts of bodies of polynomial description length.

For odd squarefree inputs alone, one does not need the two Bézout variables: every divisor is unitary, so \(F=xy-N\) and the same shell on the two-variable box give three-dimensional clipped ellipsoid parity counts. The all-input statement uses five dimensions, without a squarefree restriction.

## 4. Limits and prior relationships

* All counted sets are convex, but the hard task asked of the oracle is their **exact count modulo 2**, not linear optimization, separation, or nonemptiness. Indeed whenever the base box is nonempty, its integer points at the top \(t=T\) satisfy both queries, regardless of (3). The informative bits come solely from the thin shell. Also the center of the uncut explicit ellipsoid is a lattice point (the denominator convention for \(\delta\) gives \(1/(2\delta)\in\mathbb Z\)); each full ellipsoid has odd parity by the central involution. Removing the box from this construction makes its parity difference zero. No conclusion for unclipped ellipsoid parity, nor for counting only up to a relative error, follows.
* [Barvinok, §6](https://sites.lsa.umich.edu/barvinok/wp-content/uploads/sites/1434/2025/05/lecture.pdf) records a different fixed-dimensional link: **exact** counts in standard four-balls, via Jacobi's formula and [Bach–Miller–Shallit](https://www.cs.cmu.edu/~glmiller/Publications/Papers/BMS86.pdf). The point here is deterministic reduction with only one low bit from each of a fixed clipped quadratic family; it neither strengthens the shape restrictions of that older exact-count example nor replaces its method. Barvinok's rational-polytope algorithms do not cover clipped ellipsoids just because dimension is fixed.
* The public [parity-power-divisor proof](https://github.com/1337isnot1337/integer-factoring/blob/main/research/parity-power-divisor-recovery.md) already uses parity-guided extraction and obtains an odd set using power-divisor queries or squarefreeness. We do not claim parity-guided search or multiplication-system counting as new. The difference is obtaining an odd set uniformly for a single constant-degree **ordinary geometric** counting primitive, with no variable-sized multiplication system, changing polynomial degree, visibility predicate, or higher power-divisor equation.
* [Alcántara–Blanco–Criado–Santos](https://arxiv.org/abs/2501.19193) study integer-hull vertex enumeration above the hyperbola, a distinct geometric factoring route. Their vertex bounds do not compute (4), and conversely (4) does not give an efficient hyperbolic hull enumeration. The reduction here is a mathematical interface only; no efficient oracle implementation, claim of novelty for all geometric factoring reductions, deployment use, or attack is asserted.

The companion checker verifies only fixed small integer boxes, shell equalities, and witness multiplicities; it accepts no external input and does not implement a factoring routine or a fast ellipsoid counting oracle.
