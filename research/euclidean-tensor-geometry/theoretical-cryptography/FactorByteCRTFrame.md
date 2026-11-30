# Exact bias from one live byte-residue state

A lower-memory point on the same two real alternating-frame circuits, for when the [narrow exact integer words](FactorNarrowDyadicFrame.md) are still too large. This route holds **one byte per amplitude** in its persistent state and processes only one modulus at a time. It computes the exact same rational physical bias, at the cost of repeating the circuit and increasing wall time. It does not reduce the number of state entries.

## 1. An independent bound on the exact dyadic answer

Let \(n\) be the wire count, \(m=n/3\) the triples per complete bank, and \(r\) the number of rank-one reflections in the alternating frame. In the unnormalized-one coordinate scale every raw reflection has denominator at most four. If there is a first odd bank, the [first-pair signed stencil](FactorNarrowDyadicFrame.md) already proves its output lies on the lattice of denominator \(2^m\). Every *later* reflection can add at most two dyadic bits. Therefore a valid final amplitude-grid exponent is
\[
             h\le 2r-m \quad (r>0),\qquad h=0 \quad(r=0).
\]
This bound is from the complete bank structure, not the previously observed 35- and 24-bit exact exponents for the two cases. The unnormalized-one state has physical factor \(2^{-n/2}\). The final single-target readout uses the difference of two squared norms and an optional half-weight two-control projected difference, as in the alternating-frame proof. Thus the true bias \(\beta\) lies in \([-1,1]\), and
\[
                           D\beta\in\mathbb Z,\qquad D=2^{n+2h+1}.
\]
For the two cases the safe \(D\) exponents are 146 and 103.

Select pairwise coprime odd moduli \(p_i\le255\) with product \(P>2D\). Compute each exact residue of \(\beta\) over \(\mathbb Z/p_i\mathbb Z\); all binary powers in the circuit and readout are invertible. Then \(D\beta\bmod p_i\) determines the integer \(D\beta\) uniquely in \([-D,D]\). A modular run accumulates one residue and discards its state before the next starts. Coprimality, range and centered reconstruction are checked; no probabilistic alias or reference answer is involved.

## 2. Byte-state transport

At even banks, use strided views of exactly the affected three-one coordinate pattern and a one-byte negation table. At odd banks compute each eight-cell signed sum in int16 scratch (the magnitude is at most \(4(p-1)\)), and replace a signed quarter by an exact residue table look-up. Update those byte slices in place. No full float64 phase vector, wider-state record, or bank history is stored. The non-residue terminal dots are carried out only in bounded tiles, and then reduced to the requested modulus. Forty small exact controls cover both readout parities against the wider dyadic verifier.

## 3. Full end-to-end comparison on the two fixed inputs

Seven timing rounds rotating the two methods. Timings include regeneration of the matching tables, modulus/lookup construction, all chronological gate sweeps, terminal dots and the exact CRT or wide-word reconstruction. Peak is Python/NumPy-tracked allocation during the function, not process RSS. The comparator is the earlier lower-memory **exact** dyadic method, not the faster floating-point route.

| Wires / banks | Coprime byte passes | Byte-residue peak | Prior narrow peak | Byte-residue median | Prior narrow median |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 19 | **0.09868 MiB** | 0.21962 MiB | 287.99 ms | 140.19 ms |
| 18 / 10 | 14 | **0.45935 MiB** | 1.38369 MiB | 735.31 ms | 157.67 ms |

Both rational biases exactly agree with the independently obtained frozen values. The state itself is 32,768 and 262,144 bytes, respectively; scratch and tracked runtime allocations account for the rest. This is a further \(2.2\times\) and \(3.0\times\) peak reduction relative to the exact phased narrow-word implementation, with roughly \(2.1\times\) and \(4.7\times\) time overhead against that same exact route. It increases array passes rather than claiming to remove them. No end-to-end speedup or generic subexponential simulation follows.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_byte_crt_frame.py**. Add **--benchmark** for controls and footprint comparisons.
