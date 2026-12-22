# The twelve possible signed inventories at the new M51 endpoint

Zhang, Yongxian

Assume the rank-42 terminal selected palette is contained in {026,125,230} with no eligible Fano. By 4056c855, 48≤M≤51; do not assume 335 absent. In the M=51 case the aggregate 232 and 335 population is 56 rather than eight. Let Xξ denote all raw charge-two norm-32 fields and Yξ all genuine charge-three norm-35 fields in the same one of the eight signed residues. A field with a double at its unique negative double station z is a raw232 obtained from one genuine335 by subtracting D_z from the latter at its unique positive station z. Thus genuine 232 count is Xξ−Yξ and is nonnegative. Assumptions about integer floors, absence of positive doubles, and inverse uniqueness are precisely the inventory transport of 8b56d4ef; that argument is independent of the cardinality eight.

The signed 14-by-8 rational matrix of 8b56d4ef is included unchanged. Its generating derivation uses the ten explicit absent shells 014,016,018,020,024,121,127,226,228,337 in this case, but does not omit 335 and does not use M or a prescribed combined stock. The eight-field assertion was a later application of that matrix. The seven signed differences of X followed by the seven differences of Y lie in its rational column space, since the vector on the right counts eight potentially longer 458 classes. Enlarging the allowed 458 numbers to all rationals gives necessary conditions only.

Exact reduction of the left kernel yields eight independent homogeneous equations on (X,Y). One is signed axial-minus-diagonal balance of X, and the same balance for Y is in their span. In particular both totals are even, throughout this palette. At M51 append the single equation Σ(X+Y)=56. The first eight X and first Y columns pivot; the remaining seven Y slots suffice, with a common denominator 23 for the eight affine X values. Enumerate Y by splitting its total 2m into two compositions of m in the four axes and four diagonals, m≤14, since X≥Y. `verify.py` groups the two compositions by the exact eight congruences modulo 23, reconstructs X and selects the componentwise ≥Y test. This is exhaustive; it does not require a user program, numerical solver or bounds on the 458 variables.

Precisely twelve inventories pass, in the following explicit forms.

1. For j=0,1,2,3, every class has Xξ=7−j and Yξ=j.
2. For j=0,1, choose one antipodal pair of axial residues and one antipodal pair of diagonal residues. With Eξ the indicator of their union, Xξ=3−j+7Eξ and Yξ=j+Eξ.

Consequently the genuine 232 count Xξ−Yξ is odd for every signed residue in every M51 candidate. Opposite residues have identical counts. Total Y can be 0,4,8,12,16,24; their numbers of labeled inventories are respectively 1,4,1,4,1,1. This classifies necessary counts, not realizable graphs, and is not an exclusion of M51.

## Physical parity survives with a modified ledger

Use the same actual-signed, traceless quadratic forms T on the 44-dimensional graph eigenspace as in the M52 exclusion 4056c855 but **retain raw335**. The rank-48 graph quadratic harmonic only needs the same two signed projection rows. The squared-norm-two rows vanish. At norm four, the unshifted row has 4T026+8T335, and the (−2,0,0,0) row has 4T026+4T232+4T335+8T444. Hence T232−T335+2T444=0 under the terminal assumptions whether or not M=51. Exact signed scalar balance just proved makes the signed traces of the 232 and 335 terms separately zero. The remaining trace correction is (10/9)(Σχ444)Π as before, with only odd denominators in Π. Reducing modulo two, a raw232 contributes its **odd-coordinate support** (ignoring any −2), while a 335 contributes the **complement** of its support, because charge three gives the centered offset 3/9≡1 mod 2. These combined columns form a self-orthogonal physical row code: BBᵀ=0. At M51 its length is 56, not eight. For a 335 and its corresponding non-unit raw232 the two columns differ by Πe_z modulo two, z being the unique positive station. No smaller block's self-orthogonality is asserted.

Run `python verify.py` and `python parity.py` (standard library). The matrix can be regenerated independently using the prior signed-inventory source in 8b56d4ef.
