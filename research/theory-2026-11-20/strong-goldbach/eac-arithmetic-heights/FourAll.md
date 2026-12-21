# Four labels with unrestricted multiplicities and supports through $10^{16}$

**Computational Theorem 11.** No even center $4\le N\le10^{16}$ has a four-vertex exceptional autonomous component (EAC) of [Bożek's graph](https://arxiv.org/pdf/1909.09900). Pure prime powers and mixed rows are both allowed. The proof uses elementary arithmetic and the finite search below. The [all-mixed computation](FourAllMixed.md) reaches $10^{27}$ under its additional hypothesis.

For a formal system on four distinct pairwise coprime odd integer labels greater than 1, with unit labels modulo $N$, composite rows using at least two factors counted with multiplicity, and a strongly connected support graph, the same finite range therefore implies $S\ge1$ by [Theorem 6](PrimeTensor.md). This last interpretation uses the local tensor functional rules. The exclusion of the prime case itself does not.

## 1. The two possibilities for the small rows

Let $X=10^{16}$ and write $p<q<r<s$ for the four distinct odd primes. Let $U_x=N-x$. Every row is a monomial of degree at least two in the other labels, and every label occurs. Thus $x<N/3$ for all labels, and $q^2\le U_p<N$, so $p,q\le B=\lfloor\sqrt X\rfloor$. The search uses a sieve through $B$.

First consider a row from $p$ or $q$ using only $p,q$. It must be a pure power of the other label. Sections 2 and 3 handle this case. If neither small row is of this kind, each contains a label in $\{r,s\}$. Each outside label occurs in at most one small row since its presence in both would force it to divide $q-p$. Consequently the two small rows use distinct outside labels, each exactly one kind. Section 4 treats this second case. No upper bound on the multiplicities is imposed apart from the integer size bounds.

## 2. A small pure row, one outside label in the next row

Write $\{u,v\}=\{p,q\}$ and $U_u=v^e=K$, $e\ge2$. Then
$$
            N=K+u,\qquad U_v=K+u-v.
$$
The row at $v$ must use an outside label, since otherwise $\{u,v\}$ would be closed. Suppose it uses just one outside label $R$.

**Branch 0, `single_u`.** If $u\mid U_v$, then $u\mid v^{e-1}-1$. Enumerate all such odd prime divisors $u\le B$, remove the full power of $u$ from $U_v$, then enumerate all exact power representations of the remainder $R^h$ with $R>\max(u,v)$.

**Branch 1, `single_pure`.** Otherwise $U_v=R^h$ with $h\ge2$ and $R\le B$. Then $0<|R^h-K|=|u-v|<R$. We have $h<e$, as $R>v$ and $R^e-v^e>R$ for $e\ge2$. The gaps to the neighboring $h$th powers are at least $R$, so $R$ is $\lfloor K^{1/h}\rfloor$ or its successor. Recover $u=R^h+v-K$.

In both branches the one remaining label must occur in $U_R$, since it has not yet been used and cannot occur in its own row. Strip all powers of $u,v$ from $U_R$ and try every exact power representation of what remains. This allows $R$ to be either $r$ or $s$.

## 3. Both outside labels in the next row

**Branch 2, `two_outside`.** Now $rs\mid U_v$. We have $e\ge3$ since $K=rs\cdot m+v-u>r^2$ for an integer $m\ge1$, using $s\ge r+2$ and $u<r$. The largest label $s$ cannot occur in $U_r$ because $s$ already divides $U_v$ and $s>r-v$. We get
$$
 U_r=u^\alpha v^\beta,\qquad \alpha\ge1,\quad
 0\le\beta<e,\quad \alpha+\beta\ge2.
$$
In fact $U_r<K$ and two distinct powers of $v\ge3$ cannot both lie in $(2N/3,N)$. The decisive bound is
$$
 \boxed{u=\lfloor (v^{e-\beta})^{1/\alpha}\rfloor}.
$$
To prove it, $K-U_r=r-u$ and $U_r\ge rs+v-r>r^2$. The gap from $u^\alpha v^\beta$ to $(u+1)^\alpha v^\beta$ is at least $U_r/u>r$. Thus $K$ lies strictly between the two values. Enumerate $v,e,\beta,\alpha$ and recover $u$ by this root. For each $\beta$, stop when the root is below 3. Compute $r=K+u-u^\alpha v^\beta$. It must be a prime in $(\max(u,v),B]$ dividing $U_v$. Remove all powers of $u,r$ from $U_v$ and try every exact power representation $s^h$ of the remainder with $s>r$.

## 4. The two small rows use distinct outside labels

Name the two small labels $a,b$ so that $s=d$ occurs in $U_a$ and $r=c$ occurs in $U_b$. As $d$ has only one incoming row, $U_c$ uses only $a,b$. We have
$$
 N=a+b^e d^f=b+a^g c^h=c+a^i b^j,\qquad \max(a,b)<c<d,
$$
with $f,h\ge1$, $e,g,i,j\ge0$ and each row degree at least two. In all branches where $N,a,b,c$ have been determined, one can recover $d$ by removing the full power of $b$ from $N-a$ and testing all exact power representations. We still check the remaining row and connectivity.

### Branch 3, `divisor`

Suppose $j>0$ and either $e>0$ or $h=1$. Put $t=g+h\ge2$. In both cases
$$
                      b\mid a^{t-1}-1.
$$
Indeed $N\equiv c\equiv a^g c^h\bmod b$. For $e>0$ we also have $N\equiv a\bmod b$, giving the claim. For $h=1$ simply cancel $c$.

Enumerate $a,t$ with $a^t<X$, the possible prime divisors $b\le B$, and $1\le h\le t$, with $g=t-h$. Write $V=a^i b^j$, $i\ge0,j\ge1,V>b$. The required equation
$$
                V=a^g c^h-c+b
$$
has a strictly increasing right side. Its smallest possible input for a lower estimate is $\max(a,b)+1$ for $h=1$. For $h>1$ this branch requires $e>0$, so $c\equiv a\bmod b$ and oddness gives $c\ge a+2b$. For $h=1$, $c=(V-b)/(a^g-1)$ must be integral. For $h\ge2$, $c=1+\lfloor\lfloor (V-b)/a^g\rfloor^{1/h}\rfloor$, as in [Theorem 10](FourAllMixed.md). Check the equation exactly. The $h=1$ code may retain some extra candidates before the last row.

### Branch 4, `no_b`

Suppose $j=0$, so $V=a^i$ with $i\ge2$. In this case $h=1$ is impossible. In fact put $M=a^g$, where $g\ge1$ if $h=1$. Then
$$
 b\le b^e d^{f-1}=(Mc+b-a)/d<M+1
$$
by $e+f\ge2$ and $d>c>b$. As $b\ne M$, $1<b<M$. But $(M-1)c=a^i-b$ gives $b\equiv a^{i\bmod g}\pmod{M-1}$. The right side is a positive representative at most $M-1$, and is either 1 or a power of $a$. Neither can equal $b$.

For $h\ge2$ we have
$$
        (c-1)^h<a^{i-g}=c^h-(c-b)/a^g<c^h.
$$
The first inequality follows from $c^h-(c-1)^h\ge c$. Since $c-1\ge a$ we have $i-g>h$, and $h$ cannot divide $i-g$. Enumerate $a,i,g,h$, recover $c$ by the preceding strict bracketing, and take $b=a^i+c-a^g c^h$.

### Branch 5, `close`

It remains to take $e=0$, $h\ge2$, $j>0$. Here $f\ge2$, so $c<d\le B$. Write $W=a^g c^h$. Then
$$
       d^f-W=b-a,\qquad 0<|d^f-W|<c<d .
$$
For each $f\ge2$ it suffices to try the integer $f$th root of $W$ and its successor. Stop when $(c+1)^f\ge W+c$. For $g>0$ enumerate $a,g,c,h$ with $a<c$ and $W<X$ and put $b=d^f-W+a$. For $g=0$ one has $h>f$, since $d>c$ and $d^f-c^f\ge d$ for $f\ge2$. Enumerate $c,h$ starting at $h=3$. Since $b\mid N-c$, we have $b\mid c^{h-1}-1$. Enumerate its possible prime divisors $b<c$ and put $a=W+b-d^f$. In both cases require $N-c$ to be supported on $a,b$ with $b$ used.

## 5. Final checks and controls

[The search](four_all.cpp) sorts each candidate, checks coprimality, unit conditions and the size bound $3s<N$, and divides every complementary row by the proposed labels. It requires at least two factors with multiplicity in every row and verifies strong connectivity by transitive closure. Labels at most $B$ are required to be prime by a sieve. Larger odd labels are provisionally accepted, which can only increase the survivor set.

The sieve also lists all needed odd prime divisors up to $B$ of integers at most $X$, by trial primes through their square roots and a final residue. Exact powers are checked by integral comparisons. Floating point root seeds are corrected in both directions with integer arithmetic. The saturated power routine uses a 128-bit intermediate and returns a sentinel $4\cdot10^{16}$ above all decision cutoffs. Products in loops that generate $V,K,a^t,W$ use quotient bounds. Direct squares of sieve primes have bases at most $10^8$. The first sieve multiple $p^2$ is stored in 32 bits only after a wider comparison with $B$. The product $u^\alpha v^\beta$ in Section 3 is at most $K$ by construction. The full run has also been repeated with checks for undefined behavior and unsigned integer overflow.

| Branch | Inner attempts | Calls to the final check | Surviving tuples |
| --- | ---: | ---: | ---: |
| 0 | 16,499,581 | 16,246,021 | 0 |
| 1 | 48,500 | 133 | 0 |
| 2 | 533,195 | 0 | 0 |
| 3 | 65,653,140 | 17,963 | 3 |
| 4 | 32,214 | 89 | 0 |
| 5 | 1,212,474,480 | 0 | 0 |

The attempt counters record different operations in different branches. Calls and attempts are not counts of distinct centers. The [saved output](four_all_16.txt) lists exactly three formal tuples, with centers $7741299108910$, $33392941126600$ and $144044106989890$. Each has $a=3,b=13$ and fails primality on **both** larger labels. The [certificate checker](check_four_all.py) verifies all six proper divisors using [the previous square test](check_four_mixed.py). It also checks that these tuples are exactly the ones from the all-mixed list through $10^{16}$ whose smaller outside label exceeds $10^8$. A composite label below this sieve limit has already been rejected.

For a differential test through $10^6$, the search records intermediate tuples *before* the final conditions. Independent Python loops enumerate small prime inputs directly in branches 0–2, using a table of prime powers or testing the integer inequalities without inverting them. For branches 3–5 they scan $c$ and the monomial $W=a^g c^h$ before choosing $b$, or enumerate the larger prime $d$ before testing the power gap. The six multisets, with multiplicities, agree in all $372+1+362+87+2+2=826$ entries. These tests cover all branches at that bound. They are not an independent full-range enumeration.

## Reproduction

Run in this directory with Python 3 and a C++17 compiler supporting unsigned 128-bit integers.

```sh
work=$(mktemp -d)
clang++ -std=c++17 -O3 four_all.cpp -o "$work/four_all"
"$work/four_all" 16 > "$work/full"
cmp "$work/full" four_all_16.txt
"$work/four_all" 6 --trace > "$work/prefixes"
python3 -B -O check_four_all.py --full "$work/full" --trace "$work/prefixes"
```

The statement is finite, and the search has not been formally verified. A component of another size may exist at a center in this range. In particular the computation is not an exhaustive Goldbach verification.
