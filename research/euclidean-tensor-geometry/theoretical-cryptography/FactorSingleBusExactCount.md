# Exact one-qubit readout is hard with two contacts and classical leaf controls

The [two-contact exact-precision separation](FactorTwoVisitBusPrecision.md) used a final Pauli string and a bounded-degree phase trajectory. A different construction eliminates the wide readout: one \(X\) measurement on the bus suffices for exact counting, using only interactions that are diagonal on the leaves. In particular, this example is classically sampleable to additive accuracy and does not give bounded-error quantum hardness.

## 1. Statement and conditional Bloch transfer

A single bus qubit starts in \(|+\rangle\); all leaves start in \(|+\rangle\). Every gate is a fixed two-qubit primitive of the form
\[
     |0\rangle\!\langle0|_{\ell}\otimes U_0
          +|1\rangle\!\langle1|_{\ell}\otimes U_1,
\]
where \(U_0,U_1\) act on the bus. A given leaf is used in at most two listed primitives. There are no other quantum interactions, no intermediate measurements, and the only final measurement is \(X\) on the bus.

**Theorem.** Computing the exact final \(+\) probability is \(\#\mathrm P\)-hard under one exact query and deterministic polynomial-time arithmetic, with a fixed finite algebraic gate set. The hard outputs are dyadic rationals. Relative to the one-visit exact algorithm, this is a two-visit lower bound for a **single terminal qubit**, not just a parity.

Throughout the circuit the computational label of every leaf is conserved. Hence, to obtain the bus density matrix, its leaf labels may be treated as independent uniform classical bits: conditioned on them, the bus evolves by a known sequence of one-qubit unitaries; the leaf trace averages these evolutions. This statement includes reused labels, which are the same bit at both occurrences.

Partition the interactions into blocks. Between blocks, use a fresh extra leaf to choose \(I\) or \(X\) on the bus, each equally likely in the above conditional expansion; this leaf is never reused. Averaging it implements \(\rho\mapsto(\rho+X\rho X)/2\), preserving the bus \(X\) coordinate and deleting its \(Y,Z\) coordinates. This is a unitary-with-unused-leaf implementation, not a reset conditioned on an observed result.

For a fixed assignment of all non-dephasing leaf bits, a block whose bus rotations multiply to \(R\in{\rm SO}(3)\) contributes the scalar
\(\mathbf e_X^{\mathsf T}R\mathbf e_X\) to the bus \(X\) coordinate. The following dephaser makes that coordinate the entire Bloch vector for purposes of the next block. The initial \(X\) coordinate is one. Count \(L\) data leaves separately from the fresh dephaser leaves; the final expectation is exactly
\[
        \langle X_{\rm bus}\rangle
                  =2^{-L}\sum_{a\in\{0,1\}^L}\prod_b f_b(a|_b),         \tag{1}
\]
where \(f_b\) is the scalar of block \(b\). An optional final dephaser has no effect on this observable.

## 2. A ternary equality block with one read per input

Take \(\mathbf e_0=\mathbf e_X\) and \(\mathbf e_1=\mathbf e_Z\). Let \(E_0=I\) and let \(E_1\) be a quarter turn taking \(\mathbf e_X\) to \(\mathbf e_Z\). For a bit \(b\), let \(Q_b\) be a quarter turn about the axis \(\mathbf e_b\). All these rotations have fixed one-qubit Clifford lifts. Read three bits \(a,b,c\) in order and apply \(E_a,Q_b,E_c^{-1}\) respectively. Its scalar is
\[
            \mathbf e_c^{\mathsf T}Q_b\mathbf e_a
              =\mathbf 1[a=b=c].
\]
If \(a=b\), the axis stays fixed; otherwise that axis is sent to a signed vector perpendicular to both \(\mathbf e_0,\mathbf e_1\). Binary equality uses only \(E_a,E_c^{-1}\). Thus large equality constraints can be built as trees of ternary blocks, with every occurrence bit read once by each incident block.

For a binary weight block put \(s_a=(-1)^a,s_b=(-1)^b\). Apply two conditional \(Z\)-axis Bloch rotations, with angles \((\pi/6)s_a\) and \(\pm(\pi/6)s_b\). Its scalar is
\(\cos(\frac{\pi}{6}(s_a\pm s_b))\). For the plus choice the value is \(1/2\) on equality and 1 on inequality. For the minus choice the roles reverse. These are fixed algebraic controlled lifts. No angle depends on the size of the counting instance.

## 3. Encode the count into one exact scalar

Use the counting construction of the [two-contact parity result, Section 2](FactorTwoVisitBusPrecision.md): for a Boolean circuit, assign one bit to each wire and use nonnegative quadratic penalties for AND, NOT and the output condition. If their sum is \(E\), its zero assignments are exactly the accepting inputs with their unique internal labels. Introduce a reference sign to express \(4E=C+\sum J_{ij}s_is_j\). Writing \(B=\sum |J_{ij}|\), the pairwise cost \(H\) using \(|J_{ij}|\) equality penalties for positive \(J_{ij}\) and inequality penalties for negative \(J_{ij}\) satisfies \(H=(B-C)/2+2E\), and \(H\in[0,B]\). Each wire assignment has two sign lifts.

Let \(t\) be the number of logical signs and \(R=2^{t+1}\). For each unit cost use \(t+1\) identical weighted blocks on separate occurrence copies, so an active cost ultimately contributes \(2^{-(t+1)}=1/R\).

For each logical sign, connect all its occurrence copies by a connected tree of ternary equalities. More explicitly, for \(m\ge3\) occurrences use a chain of \(m-2\) equality vertices: its \(m-3\) internal edges are fresh shared bit labels and its \(m\) external ports are the occurrence bits. For \(m=2\) use one binary equality, for \(m=1\) the port can be left alone, and for \(m=0\) include an unused leaf as the free bit. A data leaf on an equality-tree edge is read at two equality blocks. A port is read at its weighted block and optionally its equality block. No data leaf exceeds two visits, regardless of block order. Dephaser leaves are used once.

The equality blocks vanish unless each tree carries its one logical sign, and each logical sign assignment has exactly one consistent assignment of all ports and internal edges. Therefore (1) equals \(2^{-L}F(1/R)\), where
\[
          F(z)=\sum_{\boldsymbol s\in\{\pm1\}^t}z^{H(\boldsymbol s)} .
\]
From a single exact \(+\) probability recover this expectation and multiply by \(2^L\). The integer \(R^B F(1/R)\) has coefficients of \(F\) as base-\(R\) digits, because they are all at most \(2^t<R\). Extract the digit for exponent \((B-C)/2\) and divide by two; if that exponent is outside \([0,B]\), there were no satisfying inputs. All sizes and intermediate bit lengths are polynomial. The shift by \(1/2\) between the expectation and the probability does not lose any exact information.

## Scope and prior work

The partition-function form is a read-twice counting constraint network, as in [Holant](https://drops.dagstuhl.de/storage/00lipics/lipics-vol080-icalp2017/LIPIcs.ICALP.2017.29/LIPIcs.ICALP.2017.29.pdf). The circuit ingredient here is the exact implementation of ternary equality and the two pair weights in a single qubit's Bloch transfer, with fresh dephasing leaves and one read per incident bit. [Width-two quantum branching programs](https://arxiv.org/abs/quant-ph/0201139) address the complexity of deciding from a supplied input string and do not give this exact average over twice-used uniform inputs. The known [single-emitter delayed cluster construction](https://arxiv.org/abs/1702.02119) gives universal resources for adaptive final measurements, a different readout.

For the present restricted class, sampling all fixed leaf bits and simulating the one-qubit conditioned dynamics gives a classical randomized additive estimator in time polynomial in the circuit and the inverse tolerance. In the hardness construction the \(2^{-L}\) normalization is essential: the exact rational digits do not imply any constant-gap hardness. No inference about pure two-contact circuits with gates that mix the leaf computational labels, or about unrestricted \(P\) versus \(BQP\), is made.

[Exact regression](verify_factor_single_bus_exact_count.py) checks the block truth tables, direct averaged Bloch dynamics, leaf incidence bound, and digit recovery.
