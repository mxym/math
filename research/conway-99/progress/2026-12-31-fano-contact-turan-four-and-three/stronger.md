# Strengthening the contact bound: an almost three-part estimate

Zhang, Yongxian

Under the hypotheses of [the four-part estimate](README.md), for every selected set of n genuine Fano axes at station rank 38,
~~~
 m₁ + m₂ ≥ T(n) := floor((n²+3)/6) − n.
~~~
Use the preceding elementary bound as well. This new inequality is strictly stronger for every n≥14. For example at n=30 we get 120 in place of the four-part 98 and the six-part 60. It does not assert a three- or four-clique bound on the absolute-four contact graph.

## A neighborhood of a four-clique

Work in a K₅-free induced subgraph. Choose a four-clique. Sign it positively as in the preceding proof. A vertex with three neighbors on it (a satellite here) may be oriented to have all three corresponding products +4, by positive orientation of that four-clique too. Its product vector p has three 4s and one exceptional product d∈{−2,−1,1,2} at the missed slot i.

The four-clique Gram H₄=3I+4J has determinant 2 modulo 7 and inverse 5I+3J. The perpendicular plane also has square determinant, so use orthonormal coordinates (x,y) there, fixed once for all satellites. Indeed diagonalization and square rescaling give either I or 3I, and 3I admits the orthonormal basis (1,2),(−2,1) over this field. A tuple (i,d,x,y) is retained exactly when its represented vector is isotropic. There are 100 possibilities. For two such tuples with data (i,d,x,y),(j,e,u,v) the product modulo 7 is
~~~
5(32 + 4d + 4e + [i=j](d−4)(e−4)) + 3(12+d)(12+e) + xu + yv.
~~~
No tuple can occur twice, as distinct Fanos cannot have product zero modulo seven. Product 3 means a negative four-contact, impossible: the two satellites already share at least two positive contacts in the four-clique and would give an incoherent four-clique. Product 4 means an edge. It is forbidden in the same slot, since the three common neighbors would then complete a K₅. No other condition is imposed.

The program satellites.cpp enumerates **all** subsets obeying these pairwise conditions. It assigns an index to every tuple and appends any compatible next vertex in strictly increasing order, intersecting the remaining indices with its compatibility set. Each new edge to an already selected vertex is counted once. The empty set is included. On the 38,843,336 subsets, the maximum size is 20, and at every size t≥3 the number of edges is at most 3t−6. Hence at least binom(max(0,t−3),2) edges are missing inside t satellites. The enumeration is a necessary relaxation, not a realization claim.

## Induction

Use τ as in the preceding paper. Let c,d,e be lower bounds on missing edges in the K₅-free, K₆-free and unrestricted cases. In each line take the minimum of the no-clique alternative and every permitted term with a clique. Omit terms with negative r.
~~~
c(n): τ(n,3) or 2r−t + max(c(r), binom(max(0,t−3),2)),   r=n−4, 0≤t≤min(20,r);
d(n): c(n)   or 2r−t + max(d(r), τ(t,2)),                r=n−5, 0≤t≤min(5,r);
e(n): d(n)   or 2r + e(r),                               r=n−6.
~~~
For the first line, removing a four-clique loses at least one missing edge per satellite and two per nonsatellite. The satellite bound is internal to the remaining vertices, so we use a maximum, not a sum. If no four-clique is present use Turán with three parts. The last two lines use the proved five- and six-clique tests.

The exact recurrence yields e(n)≥T(n) through n=34. For n≥35 use induction in this same order. We have τ(n,3)≥n²/6−n/2≥T(n). Upon removing k=4,5,6 vertices, the required increment T(r+k)−T(r) is at most
~~~
ceil((2kr + k² − 6k)/6).
~~~
For r≥29 this is bounded respectively by 2r−20, 2r−5 and 2r. Thus the cut alone suffices for each induction. The improvement over τ(n,4) holds at 14 through 17 and persists on adding four since τ(n+4,4)−τ(n,4)=n whereas T(n+4)−T(n)≥floor((4n−4)/3).

**Replay** (GCC or Clang with unsigned 128-bit arithmetic, Python standard library):
~~~sh
g++ -std=c++17 -O3 satellites.cpp -o /tmp/conway-four-satellites
/tmp/conway-four-satellites
python3 -IB stronger.py
~~~
No approximation or graph sampling is used.
