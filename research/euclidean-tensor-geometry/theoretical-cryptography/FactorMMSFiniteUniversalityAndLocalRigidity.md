# Finite universality and local rigidity of two benchmark maximin-share counterexamples

We use equal entitlements and nonnegative **additive** values (goods) or costs (chores), with indivisible items and a complete allocation. For goods the maximin share is the greatest minimum bundle value in an \(n\)-partition. For chores its cost version is the least possible maximum bundle cost. The optimal factor for an instance is respectively the maximum, over allocations, of the minimum obtained value divided by the agent's share, or the minimum, over allocations, of the maximum obtained cost divided by the agent's share. Positive shares can be assumed below; the zero-share reductions are given in Section 1.

**Finite universality.** For fixed \(n\) and at most \(q\) valuation or cost types, the worst optimal MMS factor is attained on at most \(n^q\) items with rational valuations or costs, for goods and for chores. A single product of simplices on the item slots \([n]^q\) suffices for any fixed type multiplicities. In particular, combining this reduction with the recent theorems that optimal factors tend to one as \(n\to\infty\) proves that the best universal factors over *all* numbers of agents are each attained by a finite integer-valued or integer-cost instance and are rational. We do not evaluate either universal constant. Four agents with two types need only the 16-slot model for any further exact calculation in that class; three agents with arbitrary types need at most 27 slots.

**Local rigidity for goods.** The [Feige–Sapir–Tauber \(39/40\) example](https://arxiv.org/abs/2104.04977) and the [Ezra–Garbuz \(20/21\) example](https://arxiv.org/abs/2609.15085v2) are local minima of the attainable factor in their normalized all-agent valuation spaces. In the four-agent example the two agents of the first reference type can perturb independently and still cannot improve the counterexample. In fact the normalized valuations of both must be unchanged if the attainable factor stays at \(20/21\). In the three-agent example one particular normalized valuation row is similarly fixed at any nearby instance with factor \(39/40\). The full nearby equality sets are described by explicit rational inequalities. Neither example can be made worse by also adding any number of new goods of small total value per agent. We give positive quantitative gains when the new goods have positive total value to a rigid agent.

These statements concern the *offline*, unrestricted additive feasible-allocation problem. Neither the two numerical counterexamples nor the recent asymptotic results are new here. The 2026 [Feige–Grinberg proof for goods](https://arxiv.org/abs/2611.33051v1) and the concurrent [Lin, Liu, Tao, Wu and Zhang proof for goods and chores](https://arxiv.org/abs/2611.33052v1) give the limiting inputs in the first assertion. Ezra and Garbuz give the global upper obstruction \(20/21\) for goods, \(31/30\) for chores and separate asymptotic impossibility rates. The local results here are not global optimality at \(n=3,4\), nor at an item count. Feige–Sapir–Tauber already prove \(39/40\) is sharp among three-agent nine-good instances, so our additional three-agent assertions are the exact normalized equality geometry near their example and its local obstruction to adding small goods.

## 1. The effective fixed-agent support box

Fix any multiplicities of \(q\) labelled types, allowing two types' valuations to coincide. For each type choose an optimal MMS partition into \(n\) labelled classes, after scaling its MMS to one. In the goods model every class then has value at least one. Reduce the values within each class for that type to sum exactly one, e.g. multiply that type's item values there by the reciprocal of the class sum. No agent's value increases, and its new MMS is exactly one by the chosen partition and total value \(n\). For chores, every class initially has cost at most one. Increase costs within each class to sum one, which does not improve any allocation for that type and again fixes MMS one. Empty classes can be filled with initially zero-cost dummy items; adding \(n\) such items suffices for every type, since the witnessing partitions are chosen independently. For a zero-total-cost class with at least one item simply increase some cost up to the required sum. The transformations retain all declared type multiplicities.

Two items with the same class label in every chosen partition can now be replaced by a single item with their summed values or costs. This leaves each witnessing partition and total intact, so shares remain one. Every allocation after the merging is an allocation before it, giving all merged items to the same recipient. Again this cannot worsen the worst-instance direction: the best goods factor can only decrease, while the best chores factor can only increase. At most \(n^q\) joint class labels exist. Zero filler slots can be reinserted without changing any optimum. Conversely, any nonnegative array \(v\) on all slots \(x\in[n]^q\) with
\[
             \sum_{x:x_i=j}v_{i,x}=1
                    \qquad (1\le i\le q,\ 1\le j\le n)       \tag{1}
\]
has all shares one, as verified by the coordinate partitions and total values or costs. Thus the exact worst factor is the extremum on (1), a product of compact simplices.

If some goods agent has zero share and the total item count is at least \(n\), replace that type's valuation by a positive constant on every good. The original zero-share restriction was vacuous and other rows are unchanged, so the replacement can only decrease the maximum uniformly guaranteed fraction, when agents with zero share are ignored in that fraction. For fewer than \(n\) goods every share is zero and all demands are trivial. A chores agent with zero MMS has all-zero costs, so that restriction can likewise be replaced by any positive cost vector when proving a worst-case *upper* guarantee on the attainable cost factor: the modified optimum is at least the old. The empty item set is trivial. This justifies restricting to positive shares for worst-instance purposes in both cases.

Each feasible allocation has a normalized factor that is a minimum or maximum of finitely many linear forms with 0/1 item incidence. Hence the feasible-instance optimum is continuous piecewise linear on (1), attaining its worst value. More explicitly, for goods choose one designated recipient of least value for each possible allocation, and minimize \(t\) under (1), nonnegativity, \(0\le t\le n\), and \(v_{i}(A_i)\le t\) for each allocation and its designated recipient. Take the minimum over all choices of designation. Every feasible point certifies that each allocation contains a bundle of value at most \(t\), and at the true optimum one can select actual least recipients and attain that \(t\). For chores maximize \(t\) with each allocation's designated recipient satisfying \(v_{i}(A_i)\ge t\), maximizing over designations; the same logic applies. Each fixed designation is a bounded rational linear program. A vertex optimum exists, whose coordinates admit a common denominator at most \(D^{D/2}\) by Cramer's rule and the row-norm determinant bound, where \(D=q n^q+1\) counts valuation and \(t\) variables. Indeed all constraint coefficients are \(0,\pm1\) and right sides are integers. This gives an exact finite, not necessarily practical, calculation at each fixed \(n\). An integer instance is obtained by multiplying by the common denominator. If considering at most \(q\) types, rather than one fixed multiplicity, take the worst of the finitely many declared multiplicities.

Using the published goods obstruction \(20/21<24/25\), the universal worst goods factor occurs among a finite set of \(n\)'s: the recent goods limit theorem supplies \(24/25\) for all sufficiently large \(n\). The costs argument is identical with the obstruction \(31/30>33/32\) and the recent limit theorem for chores. Each fixed-\(n\) extremum is rational and attained by the preceding proof, so the same holds for the finite universal extrema. No explicit upper cutoff on the integer \(n\) used in this deduction is evaluated here.

## 2. An elementary local certificate

The following finite argument will be applied to the two reference goods instances. Work in integer reference units: each reference share is \(s\) and the reference optimum is \(t=s-1\). Normalize all nearby valuations independently to share \(s\). Suppose the reference has \(m\) labelled goods with integer valuations. On the same goods, restrict every coordinate change after normalization to at most \(1/[2(m+1)]\). Then every old subset changes by less than \(1/2\), so an old bundle of reference value at most \(s-1\) cannot enter a nearby MMS partition witnessing value at least \(s\), and an old bundle of value at least \(s\) is still worth more than \(t\).

For a reference allocation whose minimum is \(t\), its **tight clause** is the list of the pairs (recipient, bundle) of reference value \(t\). Any such clause imposes the condition, for the optimum to remain at most \(t\), that at least one listed bundle has new value at most \(t\). All other bundles in the reference allocation are still strictly above \(t\). In particular any singleton tight clause forces its stated inequality. Conversely, if all the tight clauses are covered by their respective inequalities, no allocation is worth more than \(t\) for all agents: allocations with reference minimum \(<t\) still have a bundle below \(t\). The counted clauses use all allocations, not just fixed reference partitions.

Let \(S_1,\ldots,S_k\) be singleton bundles for one particular recipient. For every possible reference optimal partition \(P_1,\ldots,P_n\) of that agent suppose there is an incidence certificate
\[
          \sum_j a_j\mathbf1_{S_j}
          =\sum_\ell b_\ell\mathbf1_{P_\ell},
       \qquad a_j,b_\ell>0,\qquad
                  t\sum_j a_j=s\sum_\ell b_\ell .              \tag{2}
\]
Then the optimum cannot be less than \(t\): sum the singleton values using (2) and the partition's lower bounds \(s\). If the optimum is at most \(t\), all inequalities in that sum are tight, so every \(S_j\) has new value exactly \(t\) and every \(P_\ell\) has new value exactly \(s\). In our applications the stacked incidence rows have full column rank in the item space. Thus the agent's old valuation row is the unique solution of these equalities, which proves rigidity after MMS normalization.

This certificate is also valid against arbitrarily many new goods. Require that their total valuation for each agent is at most \(1/4\) in the normalized integer units, keeping the same bound on old coordinate changes. In any MMS partition of the larger instance, the old portions of its bundles must still have reference value at least \(s\): otherwise their value even with all additional goods is less than \(s-1+1/2+1/4<s\). Hence the old portions form a reference MMS partition. If \(E\) is the value of all new goods to a rigid agent, each singleton allocation gives her \(S_j\) and can also give her all new goods, leaving others still at value greater than \(t+1/2\). The weighted mean of her values in these singleton allocations is at least
\[
              t+\left(1-\frac{\max_\ell b_\ell}{\sum_j a_j}\right)E .
\]
Indeed the right-hand side of (2) evaluated on the old portion of her MMS partition is at least \(s\sum b_\ell-(\max b_\ell)E\), and each left-hand bundle collects \(E\) in its test allocation. Thus some allocation gives every agent at least the displayed quantity, since the gain is at most \(E\le1/4\) and the other recipients remain above \(t+1/2\). This is a local obstruction to improving the numerical bound by inserting small goods, not an obstruction to unrelated larger instances.

## 3. Four agents, eleven goods, and the \(20/21\) example

Use the reference item order \((a,b,c,d,e,f,g,h,i,j,k)\) of Ezra–Garbuz. In integer units there are two agents each with the rows
\[
 A=(1,17,3,10,1,10,7,7,7,3,18),\qquad
 B=(1,14,5,10,1,9,6,7,7,5,19).
\]
The share is \(21\) and the optimum \(20\). Below a bundle is encoded by a mask with the first item at bit zero. The singleton lists, for each of the two agents of the corresponding reference type, are
\[
\begin{split}
 S_A={}&(6,40,76,100,140,164,268,292,514,584,608,648,672,776,800,1041),\\
 S_B={}&(7,22,41,56,389,404,448,515,524,530,897,912,1025,1040).
\end{split}
\]
The reference type \(A\) has exactly the following optimal partitions:
\[
 (7,56,448,1536),\quad(22,41,448,1536),\quad
 (41,448,530,1028),\quad(56,448,515,1028).
\]
All contain the common bundle \(448\). In the displayed order of \(S_A\), multiply its incidence rows by \((6,6,1,1,1,1,1,1,6,1,1,1,1,1,1,12)\). Their sum equals \(12\mathbf1_{\rm all}-8\mathbf1_{448}\); this is exactly the sum of the incidence rows of every listed partition with weight \(4\) on \(448\) and \(12\) on each other bundle. The weight sums \(42\) and \(40\) satisfy \(20\cdot42=21\cdot40\). Each stacked incidence system has rank \(11\).

The attached exact checker lists singleton and all tight clauses using disjoint masks. At reference it may treat each identical-type pair as interchangeable: for a fixed set of goods consumed by type \(A\) enumerate every unordered internal two-way partition with both values at least \(20\), and do the same for type \(B\) on the complement. The resulting \(838\) allocations up to swaps have no minimum above \(20\); counts by tight-clause size \(1,2,3\) are \(158,475,205\). There are \(375\) distinct clauses and every clause contains a singleton bundle for its reference type from the above lists. Any singleton witness at reference can swap its two same-type recipients, so when all four rows perturb **independently** it forces its inequality for either recipient separately. The same swap argument translates the subsumption by singleton clauses to independent rows.

It follows that in the stated neighborhood on eleven items the optimum is \(20/21\) **if and only if** both normalized \(A\) rows equal \(A\) and each normalized \(B\) row is at most \(20\) on every bundle in \(S_B\). Indeed necessity for \(A\) comes from (2), necessity for \(B\) from the singleton allocations, and sufficiency follows from subsumption for every active allocation. Otherwise the optimum is strictly larger. If smaller goods are added under the allowance of Section 2, a rigid agent with extra total \(E\) certifies the lower bound \((20+(5/7)E)/21\) on the attainable factor.

## 4. Three agents, nine goods, and the \(39/40\) example

Use the reference agents \(R,C,U\) and the nine items in row-major matrix order as in Feige–Sapir–Tauber, with rows
\[
 R=(1,16,23,26,4,10,12,19,9),\quad
 C=(1,16,22,26,4,9,13,20,9),\quad
 U=(1,15,23,25,4,10,13,20,9).
\]
Each share is \(40\) and the optimum is \(39\). The exhaustive \(3^9\) allocation check gives \(63\) optimal allocations yielding \(52\) distinct tight clauses. The singleton lists are
\[
 \begin{split}
   S_R&=(6,73,84,146,306,417),\\
   S_C&=(7,56,72,84,280,323,417),\\
   S_U&=(7,56,73,146,416).
 \end{split}
\]
The only reference MMS partition for \(C\) is \((73,146,292)\). The incidence rows \(S_C\) with positive weights \((8,3,13,4,2,1,9)\) equal the three partition incidence rows with weights \((18,9,12)\); both are vectors on the nine items. The fact \(39\cdot40=40\cdot39\) is (2) and the stacked rank is \(9\). Thus the normalized \(C\) row is rigid.

All active clauses are covered by singleton inequalities except \(((R,280),(C,99))\) and \(((R,280),(U,99))\). Once \(C\) is fixed, its value on \(99\) is \(39\), so the first exceptional clause holds. Therefore the attainable factor is \(39/40\) exactly when the normalized \(C\) row is fixed, \(R,U\) assign value at most \(39\) to every bundle in their respective singleton lists, and either \(R(280)\le39\) or \(U(99)\le39\). This describes the equality locus in the neighborhood, without asserting any corresponding classification outside it. With added goods satisfying the local allowance, if \(E\) is their total normalized value to \(C\), the attained factor is at least \((39+(11/20)E)/40\).

The finite reference enumerations and positivity/rank identities in Sections 3–4 can be replayed with normal Python, `python3 verify_factor_mms_local_rigidity.py`. The checker uses integer subset sums and rational row elimination. Its exact acceptance does not depend on the LP scout that suggested the identities.
