# Observable-only physical pivot contraction without solving the hidden state

In a signed physical path integral, the phase and final checks may read only part of the unique solution of \(A(z)x=b(z)\). One can find the exact affine readouts needed by the written ANFs, construct their smallest coefficient-invariant quotient, and search for a bounded-degree polynomial **solution on that quotient**, without a bounded-degree inverse on either the full space or the quotient. This pays the entire full-rank normalization term. An independent structural proof of pointwise invertibility is needed, and the bounded-degree test may fail.

A physical example has arbitrarily high degree both of the full solution and of the unique coefficient vector expressing its measured linear readout as a combination of the original equations. Nevertheless the measured-invariant quotient solution is linear, yielding exact physical gap probabilities \(1\) and \(1/4\). A separate last-reset decomposition handles some cases even when the observable itself has unbounded degree globally.

## 1. Extract all needed constant readouts and close them under the coefficients

Suppose the remaining signed phase \(P(z,x)\), and any residual Boolean consistency polynomials, are given by fixed-degree ANFs. A common period \(v\) in the \(x\) coordinates is a vector such that all these functions are unchanged under \(x\mapsto x+v\), as identities for **every** \(z,x\). Their common periods form a linear subspace. To compute it, start with all \(x\)-directions and descend through the degrees of \(\Delta_v P\). On a current subspace for which \(\deg\Delta_v P\le j\) holds for every \(v\), the degree-\(j\) coefficients are linear in \(v\), because
\[
        \Delta_{v+w}P=\Delta_vP+\Delta_wP+\Delta_v\Delta_wP
\]
and the last degree is at most \(j-1\). Evaluate those coefficients on a basis and take their common linear kernel, for each supplied polynomial. Repeat to degree zero. The initial degree bound is the written degree minus one; translation is on \(x\) but coefficient degree is measured jointly with \(z\). This gives the whole period space \(V\), not merely a collection of tested coordinate directions. Let \(L\) have rows spanning \(V^\perp\). Each of the supplied functions factors through \(Lx\) because it is constant on every corresponding fibre. Use a constant linear right inverse of \(L\) to construct the factor ANFs. All these operations have polynomial bit cost for fixed written degree.

Now suppose \(A(z)\) is square and invertible at every parameter value, with an independent verification of this fact (for example a simultaneous triangular form with unit diagonal). Write \(A(z)=\sum_S A_S z^S\). With the written common coordinate identification of equation and input spaces, build the smallest covector space \(W\) that contains the rows of \(L\) and is stable under right multiplication by every \(A_S\). This is the finite linear span of the rows and their subsequent coefficient-matrix products. It can be computed by Gaussian elimination, iterating spans until no new vector is added. In particular it is minimal *among invariant covector spaces in the stated chart*, not among all possible nonlinear observation methods.

Let \(Q\) have a row basis of \(W\). Then \(Q A(z)=A_W(z)Q\) for a smaller, explicitly computable matrix, and \(A_W(z)\) is pointwise invertible: the restriction of the invertible dual map to the invariant row space is injective, hence bijective. Therefore the needed observable projection \(y=Qx\) is the unique solution of
\[
                             A_W(z)y(z)=Qb(z).                  \tag{1}
\]
Search for this polynomial solution at a chosen fixed degree by equating Boolean coefficients. The system is linear in the unknown coefficients of \(y\), and exact. This tests the solution for the **actual right-hand side**, not the inverse of \(A_W\) on other right-hand sides. If it succeeds, the needed observable \(Lx\) is a fixed linear image of that solution. The same argument permits a supplied low-degree \(L(z)\): include the row coefficients of all its monomials in the initial invariant span.

Pointwise invertibility of \(A\) pays exactly \(2^{-n}\) when averaging over its \(n\) pivot coordinates, irrespective of the difficulty of writing the unique root. The signed phase and consistency bits, now substituted with their observable projection, have bounded degree. For polynomial effective numerical scale \(|\Gamma|2^{-n}\), the [fixed-degree generator](https://eccc.weizmann.ac.il/report/2007/132/download/) gives physical additive error by deterministic seed enumeration at the scaled tolerance. The Fourier expansion of joint consistency only proves the error, so there is no enumeration of all its characters. If the observable test fails, no low-degree or approximation guarantee follows.

## 2. Actual normalized gap with a high-degree unseen solution

Use \(2M\) modules of two data wires, and uniform spectator bits \(z_1,\ldots,z_{M-1},\tau,s\) not changed by the middle Hadamards. In each module the two local diagonal signs are \(a_1a_2\) and \(b_1b_2\); their middle Hadamard sign is \(a\cdot b\). Write the combined polynomial as
\[
             (a_1+b_2)(a_2+b_1)=u_i p_i .
\]
Along with the other raw coordinates use \(d_{1i}=a_1,d_{2i}=a_2\); this is a uniform invertible path change. The initial-side physical phase may additionally contain the marker \(\vartheta s d_{2,1}\), with \(\vartheta=0,1\). These actual circuits are uniform Clifford circuits with a clean return measurement, and the physical signed mean has multiplier \(2^{2M}\) from the middle data Hadamards. The spectator bits carry no such multiplier.

Let \(T(z)\) be the \(M\times M\) unit lower triangular matrix with \(T_{i+1,i}=z_i\) and all other strict lower entries zero, and let \(A(z)=\operatorname{diag}(T(z),T(z))\). Set
\[
 b(z,\tau)=(e_1,\ e_1+\tau e_M),\qquad
       p=A(z)x+b,\qquad d_{2,1}=w+\ell x,
 \qquad \ell=(e_M^\mathsf T,e_M^\mathsf T).
\]
The new \(x,w\) are a measure-preserving affine reparametrization for each exposed word. They are not new quantum ancillas or a postselection. The actual phase in the reparametrized paths is
\[
             u^\mathsf T(A(z)x+b)+\vartheta s(w+\ell x).
\]
Integrating \(u\) enforces the pivot system, which has exactly one root by unit triangularity. Averaging \(x\) pays \(2^{-2M}\), exactly canceling the physical factor. Thus the one genuine residual readout is the difference (binary sum) of the two terminal coordinates.

Each of the two terminal coordinates of the full root contains the monomial \(z_1z_2\cdots z_{M-1}\) (the second adds \(\tau\)). This is also the \((M,1)\) entry of \(T^{-1}\). Consequently both the full inverse and the full solution have algebraic degree at least \(M-1\). Even trying to obtain the measured row by a **bounded-degree dual multiplier** is insufficient: the unique row solution of \(\lambda A(z)=\ell\) is \(\ell A(z)^{-1}\), with that same monomial in its head coefficients. In contrast, the invariant span generated by \(\ell\) is precisely the space of pairwise coordinate differences of the two copies, since multiplying by successive subdiagonal coefficient matrices reaches every preceding difference. On its quotient the equation is \(T y=\tau e_M\), whose solution is simply \(\tau e_M\). This solution has degree one even though the quotient inverse has degree \(M-1\).

The normalized physical sign is therefore \((-1)^{\vartheta s(w+\tau)}\). Its two means are 1 and \(1/2\) by the actual uniform bits, giving all-zero probabilities 1 and \(1/4\) without postselection. The original circuit has a much easier representation; the point of the example is the precise separation between a written pivot inverse, its adjoint equation, and a low-degree solution for the invariant measured combination.

## 3. Last-reset cells for terminal-only affine-controlled chains

A different output-only certificate works even if the observed terminal does not have bounded degree as a *global* polynomial. Suppose full paid pivots are determined by
\[
 x_{i+1}=a_i(z)x_i+b_i(z),\quad i=0,\ldots,M-1,
\]
with \(a_i\) affine in the exposed word, \(b_i\) and \(x_0\) of fixed degree, and the remaining phase checking only the terminal \(x_M\) rather than the unobserved internal values. Partition the exposed word into the case of no zero \(a_i\) and the \(M\) cases naming the **last** index \(j\) with \(a_j=0\). The latter imposes one affine equality \(a_j=0\) and all \(a_i=1\) after it; no condition is imposed before it. All cells are affine, and the nonempty cells and their exact masses follow by binary elimination. Correlations between the \(a_i\)'s are allowed, including redundant conditions and empty cells.

On a last-reset cell the terminal is \(\sum_{i\ge j}b_i(z)\); on the no-reset cell it is \(x_0(z)+\sum_i b_i(z)\). Thus the terminal phase and checks on each cell have bounded degree, with an affine parametrization of uniform exposed words within the cell. Physical accuracy follows from summing the cell estimates with their actual masses: they sum to one, not to \(M+1\). This works for a polynomial number of chains **sharing the sequence** of affine controls while having different additions and initial states. For a fixed number of distinct control sequences, take intersections of their last-reset partitions, still with polynomial total cells. There is no claim that many unrelated control sequences admit a polynomial refinement, or that arbitrary dense phase dependence on all internal pivot states is handled.

## Replay and scope

Run `python3 verify_factor_observable_physical_quotients.py` in normal mode. It cross-checks the full period space against independent truth-table shifts on 81 phases, verifies the chain quotient and the exact minimum degree exclusions on small instances, compares 179 affine last-reset cells from 84 correlated fixtures, and checks the original physical return probabilities. The invariant-span operation is classical observable closure in the sense of [Kalman’s linear-system decomposition](https://people.duke.edu/~hpgavin/SystemID/References/Kalman-JSIAM-1963.pdf) and [switched-system realization theory](https://www.numdam.org/item/COCV_2011__17_2_410_0.pdf). Here it is applied to static signed physical pivot integrals, with exact normalization and a right-hand-side-specific degree certificate. The needed representation, rank verification and observable structure are not known for arbitrary BQP.
