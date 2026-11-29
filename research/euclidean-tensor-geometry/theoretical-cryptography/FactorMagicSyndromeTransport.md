# Moving a chosen syndrome by local magic symmetries

The deterministic [aligned-syndrome readout](FactorAlignedSyndrome.md) used a gap at a constructively chosen branch, whereas a supplied circuit often guarantees a gap only at its original postselection. There is an exact, polynomially testable way to transport some such original branches to an aligned one, without an all-syndrome promise: use a subgroup of local input-preserving Clifford symmetries. The transport preserves both the actual selection mass and the conditional expectation. This is not a proof that arbitrary BQP can be compiled into transportable descriptions.

## A signed orbit calculation for a general Pauli check group

Use m identical magic qubits with Bloch means (0,1/√2,1/√2). The single-site Hermitian Clifford

    C = (Y+Z)/√2

fixes the input ray and conjugates X→−X, Y→Z, Z→Y. For e∈F₂^m let C_e apply C on the indicated sites. Write the label of a Pauli as (x,z) and use actual signed operators H(h) of a commuting Pauli subgroup with binary label space L (no −I). Let U be the subspace of x labels for which (x,0)∈L, and let η(u) denote the actual sign of H(u,0)=(-1)^η(u) X^u. On U this is linear.

The masks e for which C_e preserves the unsigned label subgroup are exactly the linear subspace

    E = { e : e ⊙ z_h ∈ U for all h ∈ L }.

Indeed the label map is (x,z)↦(x+e⊙z,z). The membership constraints need only be tested on a basis of L and are homogeneous linear in e. The map is an involution on the label space, so inclusion suffices. Here ⊙ is coordinatewise multiplication.

Represent syndromes as linear functions b:L→F₂ relative to the given signed group H. If b_e is the syndrome of C_e applied to the original branch, put u_h=e⊙z_h. Then exactly

    b_e(h) = b(h) + b(u_h,0) + η(u_h)
             + e·x_h + |e∧z_h|/2                       mod 2.

The last expression is an integer half-weight. Its evenness follows because (u_h,0)∈L commutes with h, giving z_h·u_h=0. To derive the sign, the local conjugation table gives

    C_e H(h) C_e = i^[2|e∧x_h|−|e∧z_h|] H(h) X^u_h.

On a Z site the exponent contributes −1 in powers of i, on a Y site +1, and on an X site +2; these are precisely the factors for exchanging Y and Z or negating X. Replace X^u_h by its known signed H member and evaluate the resulting group element at the original syndrome. Since C_e fixes the source, the syndrome masses of b and b_e coincide and the normalized state at b_e is exactly C_e applied to the normalized state at b, up to global phase. Transport any Pauli O by the same conjugation and the true readout is unchanged.

Despite the half-weights, orbit membership between any two specified syndromes is a polynomial-time exact linear-algebra task. First restrict the requested equality to U: those equations are b_e(u,0)=b(u,0)+e·u, so they either have no solution in E or give an affine coset e_0+E_0 of E_0=E∩U^⊥. The polar of the half-weight function for h on E is

    (e,e') ↦ (e⊙z_h)·e'.

This follows from the integer weight of an XOR, and vanishes whenever either input is in E_0, since e⊙z_h lies in U. Therefore on e_0+E_0 every remaining syndrome equation is affine linear. Compute its coefficients by evaluation at e_0 and its translates by basis directions and solve. One can simultaneously demand a specified target Pauli label and sign for the observable: its z label is unchanged, its x label changes by e⊙z_O, and in the conventional Hermitian I/X/Y/Z naming its sign changes by e·(x_O⊙(1+z_O)); all these constraints are linear. This is an orbit algorithm for the stated local subgroup, not for arbitrary Cliffords or arbitrary arrangements of magic atoms.

## Direct single-branch deterministic readout for Bell-paired checks

Suppose the signed group is given in a Bell-pair basis as in [FactorAlignedSyndrome.md](FactorAlignedSyndrome.md), absorbing generator signs into the specified syndrome b. As an unsigned group each physical pair's restriction uses products of XX and ZZ. Equivalently, the physical x and z masks are pairwise duplicated. For e∈E, whenever the local check subgroup has any nonzero z on a pair, the two entries of e on that pair must agree: otherwise e⊙z gives a nonduplicated x label while (e⊙z,0) would have to lie in L. This implies that the polar (e⊙z_h)·e' vanishes on all of E, not only E_0, by cancellation of the two identical products on each pair. Thus for a given original syndrome the entire b_e is affine linear in e.

In one Bell pair write the two Bell-coordinate X bits of the transported observable as f_a,f_b. They distinguish the three flips as before: f_a=1 is heavy–light, (f_a,f_b)=(0,1) light–light, and (0,0) unflipped. The physical-to-Bell map sends

    f_a = z_1+z_2,     f_b = x_1+x_2.

For example the Bell X generators are ZI and IX physically, and the Bell Z generators XX and ZZ. Under C_e, f_a is fixed and f_b varies linearly with e. Choose the reference Bell coordinate c=10 for no flip or a heavy–light flip, and c=00 for a light–light flip. The first bit of this reference is 1+(1+f_a) f_b, the second zero. Since f_a is already fixed, the whole reference point c(e) is affine linear in e for the transported observable. It is always a permitted reference in the preceding aligned-syndrome theorem.

One may therefore solve the criterion

    e∈E and b_e = A c(e)

by a single affine binary solve. If it succeeds, transport the Pauli exactly and evaluate its known aligned sign at b_e. If the original readout was promised nonzero, the transported one is nonzero and this is the original readout sign. This test requires no knowledge of the answer, no all-syndrome byproduct correction, and no uniformity assumption. All operation counts are polynomial in the supplied representation. Failure of the linear system says only that this canonical-reference route using C_e did not succeed; other choices of local reference or other compiler transformations are not excluded.

For a strict instance, use two independent XX checks in two Bell pairs, and read Z_a on the first Bell label and Z_b on the second Bell label. Choose the original syndrome a=(0,1). The first label contributes +1 and the second is the heavy point, so the genuine conditional expectation is +1. Its identity-transport alignment instead has a=(1,1). A C on one physical qubit of the first pair changes the first syndrome bit and negates the corresponding Z_a observable, with the same final answer. At a=(0,0) the second light labels cancel and the bias is zero. Thus no condition that every attainable branch has nonzero corrected bias is being used. The example scales with untouched check pairs, so the same single-branch reasoning is valid even at exponentially small success mass.

The existence of magic-state Clifford symmetries is standard; see [Heinrich and Gross](https://arxiv.org/abs/1807.10296). The additional result here is the explicit signed transporter and the cancellation of its apparent quadratic equations in the paired setting, where even the target reference depends on the transported Pauli. Standard adaptive-syndrome injection, e.g. [Syndrome measurements enable deterministic fault-tolerant T gates](https://arxiv.org/abs/2609.29890), uses branch-dependent downstream corrections; it does not show that arbitrary such circuits admit a single Bell-paired projector satisfying this orbit equation. The unrestricted source-to-description compiler remains missing.

Exact replay: normal `python3 verify_factor_magic_syndrome_transport.py` compares the half-weight formula with direct signed Clifford conjugation on 508 preserving masks from general groups, checks every target's affine fiber there, and independently compares mass and exact Pauli numerator across 903 Bell transports. It includes a strict single-branch instance where alignment needs transport and another attainable branch has zero bias.
