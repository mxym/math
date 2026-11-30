# Gate height and output information in Brown's straight-line model

D. R. L. Brown, [ePrint 2010/047](https://eprint.iacr.org/2010/047), [May 31 version](https://www.eprint.mirror.cypherpunks.su/2010/047/1275337928.pdf), §§1.1, 4 and 5, studies an input-independent straight-line program over integers, interpreted modulo the input integer, with a test involving an output value. The arithmetic gate sequence is common to a family of inputs; it cannot be chosen after reading an individual modulus. The source's basic lower bound is for one output and an average over independently drawn primes, not a lower bound on ordinary integer factoring for each input.

The additions here are the exact diagonal correction to the one-output averaging statement, a multiple-output entropy lower bound retaining the position of every gate, and a separate bound in a model that explicitly writes the binary residues. Nothing here designs a program, prepares output values for use on new inputs, or gives a method to obtain factors.

## 1. Quantifiers and the exact one-output law

Fix a finite set $S$ of $K\ge2$ distinct primes. Let $p,q$ be independent and uniform in $S$, unless the pair is expressly conditioned on $p\ne q$. For a nonzero **fixed** integer $z$, define
$$
k=|\{p\in S:p\mid z\}|,\qquad h=|\{p\in S:v_p(z)=1\}|.
$$
For distinct $p,q$, the condition $1<\gcd(pq,z)<pq$ holds precisely when one of the two primes divides $z$. On the diagonal $p=q$, it instead holds precisely when $v_p(z)=1$. It follows that
$$
\Pr_{\rm iid}(1<\gcd(pq,z)<pq)=\frac{2k(K-k)+h}{K^2},\qquad
\Pr_{p\ne q}(1<\gcd(pq,z)<pq)=\frac{2k(K-k)}{K(K-1)}. \tag{1}
$$
For $z=0$ both probabilities are zero.

In the iid interpretation used by Brown §5.2, half of the primes dividing $z$ is sufficient but not necessary for probability at least $1/2$. When $K$ is even, (1) requires precisely $h\ge 2(k-K/2)^2$. For example, the mathematical toy $S=\{17,19,23,29\}$ and $z=17\cdot19\cdot23$ gives $k=h=3$ and probability $9/16$. The source's order-level height argument is not lost: the necessary condition with $h\le K$ still gives $k\ge K/2-\sqrt{K/2}$. This discrepancy concerns the exact characterisation of the source's averaging set, not the main asymptotic scale of its single-output lower bound.

## 2. Several outputs of the same straight-line program

Let $s\ge1$ be an integer and suppose all primes in $S$ are at least $2^s$. Use a fixed program of length $L$ with only the initial constant $1$, with each gate applying $+$, $-$ or multiplication to earlier values. Write $z_j$ for its integral value at gate $j$. Allow an arbitrary subset of the gates to be designated outputs, and define success as a proper gcd at **some** designated gate. For either pair distribution in (1), if that success probability is at least $1-\delta$ with $0\le\delta\le2/3$, then
$$
L\ \ge\ \left\lceil\log_2(Ks)\right\rceil
      +\log_2\frac1{\delta+1/K}-9. \tag{2}
$$
In particular, to cover every distinct pair in the same prime support, length at least $2\log_2 K+\log_2 s-O(1)$ is necessary, regardless of how many gates are designated. For the full dyadic support used in the source, $K=\Theta(2^s/s)$ by the prime number theorem, so this last condition is $2s-\log_2 s-O(1)$. It is a high-coverage conclusion, not twice the source's lower bound at the same fixed success probability. There is no upper-bound or optimality statement for (2).

**Height by gate position.** For $j\ge1$, $|z_j|\le 2^{2^{j-1}}$. At $j=1$ the only constant available is $1$; afterwards if all previous absolute values are at most $H\ge2$, the next is at most $\max(2H,H^2)=H^2$. Reduction of the integral value gives the ring value for every modulus by the homomorphism property. For each designated nonzero output, form the bit $1_{p\mid z_j}$ at each $p\in S$. For a zero output or an undesignated gate assign the constant bit zero, since neither contributes a successful comparison. Denote the resulting vector by $Y(p)$, its $j$-th one probability by $a_j$, and set $A_0=Ks$. The product of all distinct primes in the one set divides a nonzero $z_j$, so
$$
a_j\le \min\!\left(1,\frac{2^{j-1}}{A_0}\right). \tag{3}
$$
This bound is for the actual position of each output, even if most outputs reuse the same earlier chain.

**Information demand.** For distinct pairs, failure is exactly equality of the two vectors by (1). If the unconditional collision probability of $Y(p)$ and an independent copy is $q_0$, conditional collision on distinct pairs is $(q_0-1/K)/(1-1/K)$. Thus a failure probability at most $\delta$ on distinct pairs gives $q_0\le\delta+(1-\delta)/K$. Under iid sampling the collision probability can exceed the failure probability only on the diagonal, so $q_0\le\delta+1/K$ there too. With Shannon entropy in bits,
$$
H(Y)\ge -\log_2 q_0\ge \log_2(1/(\delta+1/K)),
$$
by Jensen's inequality applied to the probability of a drawn vector. This step does not require coordinates of $Y$ to be independent.

**Information budget.** Put $b=\lceil\log_2 A_0\rceil$. For $j<b$, (3) gives $a_j\le 2^{j-b}\le1/2$, so monotonicity of binary entropy $h_2$ up to $1/2$ and entropy subadditivity yield
$$
H(Y)\le (L-b+1)_+ + \sum_{r\ge1}h_2(2^{-r})
 \le (L-b+1)_+ + 2+\frac1{\ln2}. \tag{4}
$$
The last bound follows from $h_2(u)\le u\log_2(1/u)+u/\ln2$, then summing the geometric series and its first moment. To eliminate the positive part uniformly even for moderate coverage, the union bound using (1) also gives success probability at most $4\sum_{j=1}^L a_j\le 4(2^L-1)/A_0$. Indeed the distinct-pair contribution of any one gate is $2a_j(1-a_j)K/(K-1)$, and the iid diagonal contribution is at most $a_j/K$. Since the required coverage is at least $1/3$, $L\ge\log_2 A_0-\log_2 12$. Thus $(L-b+1)_+\le L-b+1+\log_2 12$. Inserting this in (4) and using $1+\log_2 12+2+1/\ln2<9$ proves (2).

The model permits a program to depend on the support $S$, but not on the realized pair or modulus except that ring operations take place in that modulus. It permits neither additional freely supplied constants nor input-dependent branches, divisions, bit tests, or a modulus-dependent choice of program. A lower bound for this strengthened multi-output version is not a statement about any of those other models, or about an individual modulus with specialized advice.

## 3. A distinct bit-cost conclusion, with an explicit writing premise

Brown's §6 discusses a quadratic bit cost from a linear gate count. It is important not to infer a per-gate lower bound merely from an upper bound on operand **length**. For example a gate involving tiny residues need not touch all bits of the modulus. Here is a separate bit estimate based on an explicit trace requirement.

Suppose a simulation writes a fresh complete binary field for the canonical residue of each gate (variable length, with at least one bit even for zero). This is a model hypothesis about writes, **not** a claim about Turing simulations that may share an encoding, avoid materializing a value, or modify it in place. On distinct pairs, a gate where the two bits differ has a nonzero residue divisible by one of the primes, and hence that residue is at least $2^s$. Write $u_j=\min(a_j,1-a_j)$ and $U=\sum_j u_j$. The expected number of bits written by this trace is at least
$$
L+sU, \tag{5}
$$
since the probability of different bits at position $j$ is $2a_j(1-a_j)K/(K-1)\ge u_j$. Even when some values are not designated, omitting their bit-difference contribution only makes this lower bound weaker.

If every distinct pair is covered, $H(Y)=\log_2 K$. Concavity of $h_2$ and subadditivity imply
$$
\log_2 K\le Lh_2(U/L)\le U\log_2(eL/U). \tag{6}
$$
For $K=\Theta(2^s/s)$, (5)–(6) give an expected written-bit lower bound $\Omega(s^2/\log s)$ without a bound on $L$: if $L\ge s^2/\log_2 s$ then (5) already suffices; otherwise (6) first gives $L\ge\log_2 K$, so if $U$ were at most $s/(10\log_2 s)<L$, monotonicity of $U\log_2(eL/U)$ on $0<U\le L$ would bound its value by at most $(s/(10\log_2 s))\log_2(10es)$, contradicting $\log_2 K=s-O(\log s)$. For $L=O(s)$, (6) gives $h_2(U/L)=\Omega(1)$, then $U=\Omega(s)$ and (5) yields $\Omega(s^2)$ written bits. These are expected bounds over distinct pairs in a specified model requiring trace materialization, and therefore also apply to the worst pair within that model. They do not amount to an unconditional lower bound in a general bit model. No oracle for factoring, prime supports, or generating programs is provided.

## 4. Fixed arithmetic checks

These tests independently count the outcomes of (1) on four small supplied primes and all two-column valuation toys with entries $0,1,2$, and check the elementary height inequality through four gates. They do not take any input modulus or compute any proposed program for a modulus.

~~~~python
from itertools import product
from math import gcd, prod

S=(17,19,23,29)
K=len(S)
I=list(range(K))
assert sum(1 < gcd(S[i]*S[j], prod(S[:3])) < S[i]*S[j]
           for i,j in product(I,repeat=2)) == 9

cases=0
for exponent_table in product(range(3), repeat=2*K):
    rows=(exponent_table[:K], exponent_table[K:])
    values=[prod(p**a for p,a in zip(S,r)) for r in rows]
    signatures=[tuple(r[i]>0 for r in rows) for i in I]
    d=sum(any(r[i]==1 for r in rows) for i in I)
    offdiag=0
    iid=0
    for i,j in product(I,repeat=2):
        n=S[i]*S[j]
        success=any(1<gcd(n,v)<n for v in values)
        if i!=j:
            assert success==(signatures[i]!=signatures[j])
            offdiag+=success
        iid+=success
    agree=sum(signatures[i]==signatures[j] for i,j in product(I,repeat=2))
    assert iid==K*K-agree+d
    assert offdiag==K*K-agree
    cases+=1

levels=[(1,)]
height_checks=0
for j in range(1,5):
    nxt=[]
    for path in levels:
        for a,b in product(path,repeat=2):
            for z in (a+b,a-b,a*b):
                assert abs(z)<=2**(2**(j-1))
                nxt.append((*path,z))
                height_checks+=1
    levels=nxt
print("PASS:",cases,"fixed valuation matrices;",height_checks,
      "synthetic gate heights; single-output repeated-pair fixture 9/16")
~~~~
