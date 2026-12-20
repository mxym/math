# A rejected chart with a negative common-neighbor demand

In the [label search](extension.cpp), a necessary condition for an extension is that the projected rows, including all outstanding pairs of $D$, total 71. The preliminary chart generator can retain extra charts. In particular a low site shared by both exceptional sites may receive a $W$ neighbor that is itself adjacent to both exceptional sites. This is impossible in the sought graph.

Here is one example in the checker's zero-based vertex numbering. With the forward order and signature 230, the first row-count overflow occurs at chart 247, projected cover 67,048. There are 22 selected nonsingleton rows and 34 rows after adding the singleton $T$ rows. Within the 28-site chart the two offending neighborhoods are

$$N_K(27)=\{29,30,32\},\qquad N_K(32)=\{0,9,27,29,30,35\}.$$

These correspond to masks 5905580032 and 36104569345. Vertices 27 and 32 are adjacent and share the two exceptional sites 29 and 30, giving $Q_{27,32}=2-1-2=-1$.

The projection stores only the masks of positive and double demands. If reconstruction gives a wrong row count, the checker recomputes the original demands on $K$, including the correction to the exceptional pair for common high contacts outside $K$. A negative demand rules out the chart. When all demands are nonnegative, a row-count mismatch still raises an exception. This change does not alter any earlier replay that ran to completion with the original row-count checks.

For this example, run the following commands in the directory containing the checker.

~~~sh
python3 signatures.py
c++ -std=c++17 -O3 extension.cpp -o extension
./extension --range 230 230
~~~

The resulting row is

~~~text
id charts projected Hall domains assignments survivors nodes
230 629 72533 34040 24836 0 0 612158
~~~

The first example can be inspected by printing `id`, `stats[8]`, `stats[12]`, `xxn`, `nxt`, `i`, `j`, `x[i] & maskK` and `x[j] & maskK` when `invalid_chart()` first encounters a negative demand.

## Why the expected row count is 71

For $x\in K$ set $c_x=|N_K(x)\cap C|$ and $f_x=|N_K(x)\cap D|$. Write $\alpha$ for the number of edges from $B$ to $H$ and $\epsilon$ for the adjacency indicator of the two members of $B$. The [exterior counts](README.md) give

$$
f_x-c_x=\begin{cases}2&x\in H,\\5&x\in B,\\-1&x\in K\setminus C.\end{cases}
$$

Indeed a signed site has $c_x=k_x+|N(x)\cap B|$ and $f_x=w_x$. At each exceptional site the difference is $w_x+\ell_x-a_x-\epsilon=5$. For $x\in D$ it follows from the number of $W$ neighbors and the number of low contacts.

Put $E=e+\alpha+\epsilon$, the edge count inside $C$. The degrees above give $\sum_{x\in D}c_x=\sum_{x\in C}f_x=2E+18$. Thus the edge count inside $D$ is $E+3$. The total number of contacts from $C$ to the 71 exterior sites is

$$U_C=\sum_{x\in C}(14-|N_K(x)|)=46-2e-3\alpha-4\epsilon.$$

For this identity the contribution of $H$ is $32-2e-2\alpha$ and that of $B$ is $14-\alpha-4\epsilon$.

Using the three values of $f_x-c_x$ gives

$$
\begin{aligned}
\sum_{x\in K}\left(\binom{f_x}2-\binom{c_x}2\right)
&=46-\sum_{x\in K}c_x+3\sum_{x\in H}c_x+6\sum_{x\in B}c_x\\
&=46-(84-U_C)+3(2e+\alpha)+6(\alpha+2\epsilon)\\
&=100-2U_C.
\end{aligned}
$$

Consequently the original demands on unordered pairs satisfy

$$\sum_{\{i,j\}\subset D}Q_{ij}-\sum_{\{i,j\}\subset C}Q_{ij}
=2(66-15)-3-(100-2U_C)=2U_C-1.$$

A projected row with $k$ contacts in $C$ contributes $1-k$ to the same difference for type $T$, and $1+2k$ for either other type. There are 24 contacts from $C$ to rows of type $T$. Hence if $n$ rows fill the prescribed pair counts and the type counts on $C$, then

$$n-24+2(U_C-24)=2U_C-1,\qquad n=71.$$

The identity uses the original demands, including any negative values. Replacing a negative demand by zero can change the difference, as in the example above.
