# Exact finite replay records

Run the two Python files from the package root. Both use only the
Python standard library. The recorded output is:

    $ python3 -B verify_marked_skeleton.py
    typed skeletons: 144 5618 3358 686 184 5952
    guarded conic: 234 visible-span-dimension 3

The first line gives typed grammar instances, raw distinct tuples
summed across instances, retained raw tuples, guarded visible
tuples, truly excluded visible tuples, and grammar variables. The
checker independently evaluates the full typed grammar and expands
its active spines. It checks exact equality before basis replacement,
genuine-word basis menus, and exact guarded visible equality after
replacement. The finite hidden guard can have degree two in each
hidden phase. The conic samples also check that a false surviving
direction would break symmetry, and that the true span has dimension
three.

    $ python3 -B verify_rank_one_cofactors.py
    rank-one panels: (2, 9, 486, 172) (3, 32, 6144, 2092)
    cofactors and stable powers: [1, 49, 294, 168] 2304 365 147
    equality-guard encoding: 127 16129

The two panel tuples give field size, number of nonzero rank-one
endpoint matrices, number of products checked, and number of middle
menu samples removed by exact linear span. The cofactor check
enumerates every 3-by-3 matrix over F2, tests 2304 multiplicative
identities and separates the stable and unstable finite power
cycles. The last line checks the encoding and concatenation on
every pair of the 127 binary strings of length at most six. None
of these finite checks is used as a proof of the characteristic-zero
closure algorithm or of the equality-guard undecidability.
