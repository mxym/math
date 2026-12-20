# Packing the negative triangles of a 337 field

Zhang, Yongxian · 20 December 2026

Let $A$ be the adjacency matrix of an SRG$(99,14,1,2)$ and take a signed-unit 337 field $b$ with $Ab=-4b-6\mathbf1$. It has positives $p,q$ and 35 negatives. A **negative triangle** has three negative vertices. Write $\theta(b)$ for their number.

**Theorem.** The negative triangles of $b$ are pairwise disjoint. Each is met by exactly one edge from $p$ and exactly one from $q$, so $\theta(b)\le10$. Between any two of these triangles there is at most one edge. An edge between them forces a signed-unit 026 in the same extension. Consequently in the absence of signed-unit 026 the negative triangles are pairwise anticomplete and
$$
 \theta(b)\le7 .
$$

There is also an unconditional population bound. Count 337 fields graph-wide or just those eligible in one fixed maximal determinant-49 extension. Let $B$ be their number, $\Theta=\sum_b\theta(b)$, and $H$ the number of pairs $(b,p)$ where $p$ is a positive lying on a triangle with two zeros. Count the positive once even if there are two choices of this triangle. Then
$$
 2\Theta\le14B+3H.
$$
For the number $U$ of oriented signed-unit 026 fields in the same population, $H\le4U$ by the [two transfers](2026-12-20-unit-26-37-transport.md). The bound couples the full population even when both types occur.

## Reflecting a marked triangle

By the two transfers, $p,q$ are nonadjacent. For a negative triangle $T$ use the [triangle reflection](../unpublished-neighbor-sieve/shared-norm-18/g337-far-paths.md)
$$
 b'=-b-(3I-A)1_T-\mathbf1.
$$
This has charge three and cost 37. Indeed the translation has squared norm 39 and its pairing with $b$ is $-3$. The translated field has sum $-66$ before folding, so its squared norm after folding is $37+39-6-132+99=37$. Thus $b'$ is again a signed unit, and $T$ stays negative. This operation is an involution on marked fields. It preserves eligibility because the centered site translations have zero seven-component, and negation preserves the eligible subgroup.

An exterior site has at most one neighbor in $T$. Both old positives must meet $T$ to avoid a value of $-2$ in $b'$. Both turn negative. The new positives are exactly the exterior negative sites touching $T$. In particular there are exactly two and they are nonadjacent.

Two distinct negative triangles cannot share an edge by the common-neighbor rule. If they shared one vertex, the other two sites of the second triangle would become adjacent positives on reflecting the first. This also shows why two disjoint negative triangles have at most one edge between them. A single edge makes the second triangle have values $1,0,0$ after reflection, giving the claimed 026.

Call a negative site covered if it lies in a negative triangle. The two contacts of the positives with a negative triangle either coincide or are distinct. In the first case the other two vertices are far negatives and form an isolated edge in the [far forest](2026-12-20-337-short-paths.md), since they already have two negative neighbors each. In the second case the third vertex is an isolate of the far forest. If $h$ is the number of common zeros of $p,q$, and $i,j$ count isolates and two-site components of that forest, this gives the further bound
$$
 \theta(b)\le i+\min(j,2-h).
$$

## A local count and a population count

Work at one positive $p$ in one field. Its neighborhood forms seven pairs. Let $t$ be the number of zero-zero pairs. There are four zeros and ten negatives, hence $4-2t$ mixed pairs and $3+t$ negative-negative pairs. Exactly $\theta(b)$ of the ten negative neighbors are covered. Write $n_j$ for the number of negative-negative pairs with exactly $j$ covered endpoints.

When 026 is absent, $t=0$ and $n_2=0$. In fact two covered sites paired at $p$ would belong to different negative triangles, since their common neighbor $p$ already completes their edge. These triangles would then be joined. At most one covered neighbor occurs in each of the seven pairs, proving the pointwise bound.

For the population inequality sum over all marked positives, separating the cases $t=0$ and $t>0$. The key count is
$$
 2\sum_{t=0} n_2\ \le\ \sum_{t>0} n_1.                              \tag{1}
$$
To prove this, take a pair $a,r$ counted by $n_2$ at $p$ with $t=0$. Choose which endpoint to call $a$ and reflect its unique negative triangle $T$. The other endpoint $r$ becomes positive, with a triangle of values $1,0,0$ from its old negative triangle. At this new positive the pair $a,p$ consists of two negatives, and $a$ is covered. But $p$ is uncovered. Its only neighbor in $T$ is $a$, paired at $p$ with the new positive $r$. All other neighbors of $p$ now negative were zeros before reflection, since the other old positive missed $p$. Two such neighbors could not have been paired at $p$ because $t=0$ there. This proves that $a,p$ contributes to the right side of (1).

The image remembers the field, its marked positive $r$, and the unordered pair $a,p$. The covered endpoint identifies $a$ and its unique triangle $T$, so the reflection recovers the whole input including the endpoint choice. This proves injectivity.

Finally, at $t=0$ we have $\theta(b)\le7+n_2$. At $t>0$ we have $\theta(b)\le10-n_1$ since the singly covered pairs already account for $n_1$ uncovered negatives. Each field contributes two marked positives. Adding and using (1) proves
$$
 2\Theta \le 7(2B-H)+10H-\tfrac12\sum_{t>0}n_1 \le14B+3H.
$$
This does not rule out fields with few or no negative triangles.
