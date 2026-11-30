# Local kernel cancellation of signed cubic readouts

**Scope.** A sign-reversing affine-kernel rule for a fixed output Pauli of the [uniform aligned compiler](FactorUniformAlignedCompilation.md). A bounded number of touched cubic sites makes directions discoverable by binary linear algebra and finite local tables. The rule contracts both unit-bias barrier families without counting vertex covers or listing the implied keys. Independent Gaussian elimination removes common-radical path variables, retaining affine constraints, signs, and physical normalization. No general polynomial contraction is claimed.

## 1. Local cubic sign and a projection of the polar kernel

In the all-plus record the target coset fixes \(b\) on all sites and \(a\) on output sites. Write \(f=c+Q\) with disjoint cubic triples and let \(B\) be the polar of \(Q\). Put \(w=b+Ba\). Any overall phase from the output Pauli is a constant. Each shift has signed weight
\[
 (-1)^{Q(a)+Q(0)} \prod_e L(a_e,w_e),\qquad
 L(s,t)=2^{-3}\sum_{u\in\mathbb F_2^3}
 (-1)^{u_1u_2u_3+(u+s)_1(u+s)_2(u+s)_3+t\cdot u},
\]
and also requires \(w=0\) outside the triples. For \(s=0\), \(L=1_{t=0}\). If \(s_i=1\) and \(j,k\) are the other two coordinates,
\[
 L(s,t)=\tfrac12\,1_{s\cdot t=0}(-1)^{t_jt_k+t_i}. \tag{1}
\]
Indeed translation by \(s\) preserves the derivative and cancels a violated parity. On allowed parity, sum over representatives having \(u_i=0\); the derivative there is \((u_j+s_j)(u_k+s_k)\). Shifting the two variables and evaluating the quadratic gives (1).

Let \(E\) be any affine cell of candidate shifts satisfying the output coordinates and the equations \(w=0\) outside the triples, and possibly further affine constraints. It need not contain any nonzero term. For a set \(J\) of triples and the union \(V_J\) of their sites, define
\[
 L_J=\{\ell\in\operatorname{Dir}E:(B\ell)_{V\setminus V_J}=0,\quad
                     \ell_{V_{\rm cubic}\setminus V_J}=0\}.
\]
These directions are in the kernel of all unmonitored rows of \(B\); for \(J=\varnothing\) this is an ordinary polar-kernel condition. For \(\ell\in L_J\), translation preserves \(E\) and every local factor outside \(J\). Its effect on the quadratic sign is
\[
 Q(a+\ell)+Q(a)=Q(\ell)+Q(0)+(B\ell)\cdot a. \tag{2}
\]
The monitored descriptor \(z=(a_J,w_J)\) translates by \(d=(\ell_J,(B\ell)_J)\). On a union of descriptor orbits under \(z\mapsto z+d\), check
\[
 \prod_{e\in J}L(a_e+\ell_e,w_e+(B\ell)_e)
  =-(-1)^{Q(\ell)+Q(0)+(B\ell)_J\cdot a_J}
      \prod_{e\in J}L(a_e,w_e). \tag{3}
\]
Whenever (3) holds throughout and \(\ell\ne0\), **the entire union contributes zero**, by pairing the full shifts \(a,a+\ell\). One need not check feasibility or count any keys outside \(J\). Two zero local weights satisfy (3) as well. Every descriptor orbit is an affine point or line; its preimage is an affine cell. Often a single coarse invariant linear condition specifies the whole cancellation locus.

### Efficient discovery for a bounded touched set

For fixed \(J\), find \(L_J\) by linear algebra and enumerate the at most \(2^{6|J|}\) values of the direction projection \(d\). For each \(d\) find a representative by linear solving. Any other representative differs by the kernel of that projection within \(L_J\), which lies in \(\ker B\). The value \(Q(\ell)+Q(0)\) changes by a linear character on this difference space: \(Q(\ell+v)+Q(\ell)=Q(v)+Q(0)\) there. Thus both possible signs, if present, can be obtained by testing a basis. When the projection is zero and the sign even, any nonzero representative, if one exists, can likewise be found by a kernel solve; if the sign is odd, the representative is automatically nonzero. Projecting \(E\) gives the entire descriptor image. Test (3) on at most \(2^{6|J|}\) labels. Enumerating all \(|J|\le d\) costs \(n^{O(d)}2^{O(d)}\) times polynomial-size binary linear algebra, hence polynomial time for fixed \(d\). This is a test for these local cancellations, not for arbitrary global zero sums.

## 2. Multiple directions: signed Gaussian aggregates

Fix an affine guard where each triple is inactive or a specified anchor is one, and include \(w=0\) on inactive triples. Such a guard may be supplied or proved by the linear constraints; in general there may be too many guards. For \(r\) active triples all nonzero terms have magnitude \(2^{-r}\). The remaining support constraints on the affine coordinate \(x\) are quadratics \(P_i(x)=a_i\cdot w_i=0\). Equation (1) gives a single quadratic phase \(R(x)\) for the sign.

The joint space \(K\) of translations preserving all \(P_i\) on the whole guard is computable: intersect their polar kernels and then the kernels of the constant derivatives on that intersection, which are linear there. Every feasible fibre modulo \(K\) is a full affine \(K\)-coset. The polar of the sign on \(K\) is the same on every fibre. Summing the restricted quadratic sign, using the identity in §4, cancels a fibre with nontrivial radical character, imposes affine equations on the quotient, and updates its signed phase by a quadratic. If the support was already affine, one such Gauss sum evaluates it in full. This does not require listing each key or checking cancellation by absolute magnitudes.

## 3. Regressions that do not enumerate the hard keys

**Padded vertex-cover family.** In the predecessor's §4 padding, fresh \(p,q\) start in plus and zero, followed by \(CCZ(p,t,q),H_p\), and \(Z_p\) readout. In the static compiler the main and helper current sites are output sites, so \(a_t=a_q=0\). The noncubic equation on the final \(p\)-site forces \(a_p=1\) at the padding triple. Let \(\ell\) flip the earlier site on \(q\) just before its preparation Hadamard. Then \(B\ell\) flips only \(w_q\) at this one cubic triple and (2) is zero because \(a_q=0\). Support \(w_p=0\) is preserved, and the sign changes exactly at \(w_t=1\). Thus that whole affine cell, including all \(2C(J)\) of its nonzero keys, vanishes by (3); the direction is discoverable by the one-triple search. No cover is counted or sampled. For \(w_t=0\) every original output port receives identity. The unknown original circuit contracts immediately since unitary conjugation preserves identity. The two helper terms each contribute \(+1/2\), giving bias one.

**Distinct-control star.** In §3 of the predecessor, every control output shift is zero. The noncubic constraints propagate the fixed target anchor one through the inserted \(HH\) interfaces, starting from the final \(Z_t\). At each triple the support imposes \(w_t=0\); the two control increments are independent free coordinates from the two preparation Hadamards. They are independent across all control pairs because their sites are disjoint, and the target-line equations leave no other degrees of freedom. The sign (1) is \(uv\) on each pair and the quadratic wire phase vanishes (on the target line the opposite parity sites are zero and the controls have no adjacent nonzero shift). The entire contribution of each pair is
\[
              \tfrac12\sum_{u,v\in\mathbb F_2}(-1)^{uv}=1.
\]
One affine quadratic Gauss sum therefore gives bias one without listing any of the \(4^r\) original keys.

## 4. Exact Clifford elimination of the common cubic radical

This works directly with an explicit path polynomial. Suppose the physical quantity is \(\beta=\gamma\mathbb E_{v\in V}(-1)^{f(v)}\) with its true path normalizer \(\gamma\). For example, \(\gamma=2^{h/2}\) with interior Hadamard count \(h\) in Montanaro's convention. Compute the common radical \(S=\{y:T(y,\cdot,\cdot)=0\}\) of the third polarization. In coordinates \(x\) on \(V/S\) and \(y\in S\), no cubic monomial uses a \(y\). In particular, all nontriple coordinates of a separated cubic path polynomial can be eliminated jointly, including linearly hidden quadratic directions. Split the polar of the quadratic restricted to \(S\) into \(r_S\) standard pairs and its radical. Mixed terms give each pair affine coefficients in \(x\). A pair sums by
\[
       \sum_{p,q}(-1)^{pq+pL_p(x)+qL_q(x)}=2(-1)^{L_p(x)L_q(x)}.
\]
Radical directions impose affine equations \(L_y(x)=0\). If inconsistent return zero; otherwise restrict \(x\) to their affine solution space, of codimension \(s\), and add the signed correction \(\sum L_p L_q\) to the residual polynomial. The residual normalized expectation is multiplied by
\[
                               \gamma\,2^{-r_S-s}.
\]
These signs, zero fibres, and magnitudes are canonical on cosets of \(S\): each unnormalized common-radical fibre has magnitude zero or \(2^{\dim S-r_S}\), independent of complement and pair basis, so the surviving phase is canonical up to affine coordinates. Iterating on the residual cubic costs polynomial bit time for the elimination, since each nontrivial quotient strictly decreases dimension. It is not just taking a principal submatrix. If subsequently approximating any residual, the observable error must include the retained scale \(\gamma\,2^{-r_S-s}\) and any later factors, not just a fixed error in the unscaled ordinary bias.

The Gaussian identities and individual path-variable elimination rules are standard; compare [Amy's path-sum rewrites](https://arxiv.org/abs/1805.06908) and [Montanaro's cubic correspondence and hitting-set algorithm](https://arxiv.org/abs/1607.08473). The results here identify the local polar-kernel certificate, its bounded-touch discovery cost, and the exact cancellation replays in the aligned readout representation; the common-radical quotient does not assert a small residual on general circuits.

## Replay

Run `python3 verify_factor_local_kernel_cancellation.py` in ordinary mode with the neighboring aligned-inventory and compiler exact helpers. The replay checks 1,175 zero/nonzero radical fibres in random affinely reparametrized Boolean cubics, checks the anchor signs against the local Walsh table, discovers one-triple cancellations for 74 small padded covers and a 731-site padded cover without traversing the graph circuit, and contracts a 64-gate star with \(2^{128}\) implicit keys as one affine quadratic. Small cases are also compared with uncontracted exact calculations.
