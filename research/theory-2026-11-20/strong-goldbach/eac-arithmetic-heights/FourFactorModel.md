# Four factors suffice in the model with all marks of total below one half

**Proposition 118.** The rank threshold in [Proposition 117](MissingWindows.md) is exact for the following information. There exist symmetric densities $1+D_k$ on the factor simplices such that

* $D_1=-1$, $|D_k|\le1$ and $D_k=0$ for $k\ge5$.
* The signed measure $\mathcal D=\sum_{k\ge1} D_k\,d\lambda_k$ has total mass zero. All its projections obtained by choosing any positive number of distinct ordered entries of total below $1/2$ vanish, with the sum over all choices of positions.
* $\mathcal D$ is supported where every entry is at least $1/72$. Its action on the tests of [Theorem 116](ProductVariance.md) is bounded in the seminorm $\sqrt{\mathcal Q}$.

Thus a population and its complement, with densities $1+D_k$ and $1-D_k$, can match the indicated divisor and marked projections even though one population lacks primes. These are measures on the simplices. We do not construct primes or intervals satisfying (1) of Proposition 117.

## 1. A signed construction

Treat each list as unordered, using a uniform permutation when a labeled symmetric measure is required. Let $P$ be a positive measure of mass $1/2$ on triples all of whose entries are below $1/2$. Let $Q$ be a positive measure on quadruples with one entry $a$ above $1/3$ but below $1/2$ and three smaller entries $b,c,d$ below $1/3$. Require $a+\min(b,c,d)>1/2$. Then any two small entries have sum below $1/2$. All lists have total 1.

Write $[u]$ for the list $(u,1-u)$ when $u<1/2$, and $[u,v]$ for $(u,v,1-u-v)$ when $u+v<1/2$. We use lists inside a linear combination to denote their unit point measures. Form $\mathcal D$ from a negative unit atom at $(1)$ and the following contributions.

1. For each triple $(u,v,w)$ in $P$ add
   $$
                 -(u,v,w)+[u]+[v]+[w].
   $$
2. For each quadruple $(a,b,c,d)$ in $Q$ add
   $$
       (a,b,c,d)-[b,c]-[b,d]-[c,d]+[b]+[c]+[d]-[a].
   $$

The total mass is $-1+2P(\text{all})=0$. In each display the projection on a single entry below $1/2$ cancels. In the second display each of the three pairs of total below $1/2$ cancels as well. No triple can have total below $1/2$ in a contributing quadruple. This proves all the projection identities, including ordered versions.

In particular for any number of marked entries followed by a divisor test on the remaining entries with total support (marks plus chosen divisor) below $1/2$, the change is zero. Expand the alternating subset sum. Each term selects just such a sublist, with the constant term covered by total mass. What remains is to meet the pointwise bound on the density relative to $\lambda_k$.

## 2. Interpolating an integer grid on the simplex

Let $n=72$. For each $k$ we need an interpolation function $\Phi_k$ on $\sum v_i=0$, measured in the first $k-1$ coordinates. It is nonnegative, symmetric and supported on $|v_i|\le1$. For real $z$ with $\sum z_i=n$ it satisfies
$$
  \sum_{\mathbf i}\Phi_k(z-\mathbf i)=1,\qquad
  \sum_{\mathbf i} i_j\Phi_k(z-\mathbf i)=z_j,                         \tag{1}
$$
where the sums are over **all** integer tuples of sum $n$.

Here is a construction. Start at $z$. Choose two nonintegral coordinates and change them by opposite amounts, moving in either direction up to the first integer hit by one of them. Randomize between those endpoints so the conditional expectation remains the current vector. Choose the pair uniformly among eligible pairs. Repeat, fixing integral coordinates forever. Termination takes at most $k$ steps, since the total is integral. All final coordinates are floors or ceilings of the originals. The procedure is invariant under integer translations and permutations. Thus the probability of rounding $z$ to $\mathbf i$ is a function $\Phi_k(z-\mathbf i)$ obtained by rounding the difference to zero. This proves (1).

The integral of $\Phi_k$ is 1 by integrating the partition of unity over a fundamental cell. Its one-coordinate marginal density is $(1-|v|)_+$. Indeed in (1) the summed weight on a specified value $i_j$ must be $(1-|z_j-i_j|)_+$ by the floor or ceiling restriction and the prescribed expectation. Integrate the remaining free coordinates over a fundamental cell. We also use the two-coordinate marginal $\Psi_4(v,w)$ of $\Phi_4$. Although its shape need not be computed, one has
$$
                 \sum_{b,c\in\mathbb Z}\Psi_4(z-b,w-c)=1              \tag{2}
$$
by integrating (1) over one unit of the remaining free coordinate. Statements on boundary values of densities are used only almost everywhere.

For each sorted grid list $\mathbf i$ of sum $n$ with assigned mass $p_{\mathbf i}$, permute uniformly and replace that center by a continuous list $(\mathbf i+v)/n$ with $v$ of density $\Phi_k$. We use $k=3$ for $P$ and $k=4$ for $Q$. All our indices are at least 2 and at most 35. For the four-entry rows $i_a>24>\max(i_b,i_c,i_d)$ and $i_a+\min(i_b,i_c,i_d)\ge38$. These strict support requirements on the continuous lists hold almost everywhere by the interpolation radius.

## 3. Integer verification of the density bounds

The rows of [obstruction72.txt](obstruction72.txt) give the sorted indices followed by an integer numerator. Divide every numerator by $1006967114$, twice the sum of the triple numerators. The [integer verifier](check_obstruction72.py) checks the following inequalities on all 397 rows and their induced projections. No linear programming solver or floating point rounding is needed for the verification.

Let $M(I)$ denote the product of the factorials of the multiplicities in a list of indices $I$. For each row the certificate checks
$$
                    p_I M(I)\prod_{i\in I}(i+1)<n .                  \tag{3}
$$
Indeed, at a labeled center of dimension $k-1$ the mass coefficient is $p_I M(I)/k!$. Converting to a density relative to $\lambda_k$ multiplies by $k!n^{k-1}\prod t_i$ before the interpolation function. This is bounded using $t_i\le(i+1)/n$ at each contributing center. Summing with (1) proves the desired bound on $P,Q$ themselves.

For each single index $i$, form $U_i$ by summing the signed masses of occurrences of $[i/n]$ in the two displays of Section 1. The certificate checks
$$
                   |U_i|(i+1)(n-i+1)<n.                              \tag{4}
$$
In the smaller coordinate $u$ of an unordered pair the reference density is $1/(u(1-u))$. Both grid families give exactly the same tent marginal at each specified index. Hence (4) and the tent partition of unity bound the absolute density of the signed pair contribution by 1.

For each sorted pair $b,c$ of small indices form $V_{bc}$ by summing the masses with which that pair occurs in the three negative terms of the second display. The certificate checks
$$
            V_{bc} M((b,c))(b+1)(c+1)(n-b-c+2)<n.                    \tag{5}
$$
Use the two small coordinates $u,v$ in random order. On triples whose third entry exceeds $1/2$, the reference density in this convention is $1/(2uv(1-u-v))$. The coefficient at an ordered pair of centers before interpolation is $n^2 V_{bc} M((b,c))/2$. Apply (2) and the bounds on $u,v,1-u-v$ from the support to get the claim. This part is disjoint from the triples in $P$.

Equations (3)–(5) give a strict uniform margin below 1 off rank 1, since the number of index inequalities is finite.

## 4. Boundedness in the joint variance estimate

For a test family of Theorem 116, identify an unordered list with its evaluation after selecting the distinguished entry with probability equal to its size. The pairing with $\mathcal D$ is then
$$
                \sum_{j=0}^3\int D_{j+1}\,s_j\,d\sigma_j .
$$
As the total mass is zero we may replace $s_j$ by $s_j-s_0$ in this formula. On the support all entries are at least $\delta=1/72$. Telescope
$$
      s_j-s_0=\sum_{i=1}^j
         (s_i(t_1,\ldots,t_i)-s_{i-1}(t_1,\ldots,t_{i-1})).
$$
The integral of the square of the $i$-th summand on this support against $d\sigma_j$ is at most
$$
 \frac{(i-1)!}{j!}\,\delta^{-1}
                   \log(1/\delta)^{j-i}\mathcal Q(s).
$$
Integrate out the last $j-i$ variables by enlarging their ranges to $[\delta,1]$, and use $dt_i/t_i\le dt_i/\delta$ in (2) of Theorem 116. The support has finite $\sigma_j$ measure. Cauchy–Schwarz now bounds the pairing by $C\sqrt{\mathcal Q(s)}$ with an absolute finite $C$.

This shows why a finite bound in that seminorm alone need not remove the obstruction. We make no assertion that these densities meet a specified numerical bound at a specified value of $H/\log^2 x$, or that the conditional distributions at different window starts can be chosen independently.
