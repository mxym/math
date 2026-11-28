# Prior work and scope

- Peter Borwein and Michael J. Mossinghoff,
  [*Polynomials with height 1 and prescribed vanishing at 1*](https://doi.org/10.1080/10586458.2000.10504419),
  Experimental Mathematics **9** (2000), 425–433,
  [authors' PDF](https://www.cecm.sfu.ca/~pborwein/PAPERS/P153.pdf),
  §1 and equation (2). Their \(d(k)\) is precisely our
  \(d_1((T-1)^k)\); the classical bounds \(k^2\ll d(k)\ll k^2\log k\)
  are recorded there with attribution to the earlier lower-bound
  and pigeonhole proofs. The present identity transfers, rather
  than improves, this benchmark. Related work includes Francesco
  Amoroso, [*Polynomials with prescribed vanishing at roots of unity*](https://hdl.handle.net/2318/1944843),
  1995, §§1 and 5, on extremal logarithmic height at fixed degree.
- Michael J. Mossinghoff,
  [*Polynomials with restricted coefficients and prescribed noncyclotomic factors*](https://doi.org/10.1112/S1461157000000474),
  LMS J. Comput. Math. **6** (2003), 314–325. Restricted-coefficient
  multiple searches and mixed root constraints are classical.
  Jonas Jankauskas, *Heights of polynomials*, Vilnius University
  doctoral dissertation (2012), chapter 3, §3.1, records the
  unrestricted least coefficient height of an integer multiple
  as an existing problem before studying the distinct real-monic
  reduced height; see the [university thesis summary](https://epublications.vu.lt/object/elaba%3A2089038/).
- Mark Giesbrecht, Daniel S. Roche and Hrushikesh Tilak,
  [*Computing sparse multiples of polynomials*](https://arxiv.org/pdf/1009.3214),
  Theorem 4.5 and §4.3 (Algorithm 4.1 and Theorem 4.6) in the full
  preprint. They already exploit gaps and disjoint shifts of
  bounded-height multiples in sparsity minimization, including
  multiplication by a binomial for a squarefree cyclotomic part.
  Our upper bound uses that standard disjoint-block device.
  The lower bound instead comes from every nonzero residue column
  requiring its own minimum degree under the quotient alphabet;
  we minimize degree at a fixed height without assuming a
  sparsity bound. The dilated factor \(C\) need not be cyclotomic,
  squarefree or primitive.
- The [forced-orbit companion](https://github.com/mxym/math/tree/09c3fb23840d450d696118af05f0fc137efe1e40/research/euclidean-tensor-geometry/theoretical-cryptography/forced-orbit-coercive-box-inversion)
  gives the linear-factor division estimate, the oriented and
  skew coefficient bounds, and the unrestricted height invariance
  on multiplying by a product of cyclotomic factors. The present
  result is the degree-threshold transfer and shortest-witness
  matrix, not a second assertion of those height bounds.
  Classical bounded-division methods are credited there to
  Frougny and height-reducing automata to Akiyama, Thuswaldner and
  Zaïmi.

This bounded prior comparison found no matching exact least-degree
transfer for \(Q(X)C(X^m)\) with the coefficient-cap condition
and the witness description. It does not claim novelty for
residue decomposition, block separation, or prescribed vanishing
at 1 itself. Only own proof and exact finite checkers are supplied.
