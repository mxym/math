# Nonlinear moving-sector obstruction on the frozen 15/16 word

The 18/10 memory-saving construction used four moving computational
sectors, with its exceptional gates contained in three physical banks.
The comparable structure fails in the known h=6758 chart of the actual
15/16 word. The screen below allows **arbitrary nonlinear** labels,
not just coordinate bits or linear combinations, and may choose any
three exceptional banks. It does not run the full 15-wire readout.

## A support condition independent of a formula for the label

In the fixed mixed chart, each true bank contains disjoint Toffoli
permutations and guarded two-axis reflections. Factor out the
Toffolis throughout the suffix. At a given cut, the moving
computational coordinate is obtained by applying the remaining
Toffoli permutations to a basis label there, in their true order.
The conjugated reflection in these shared coordinates has the same
matrix support, relabeled by that permutation. Every enabled
four-entry block has all entries nonzero, so all four labels belong
to the same connected component of its support graph.

For a fixed partition of these shared labels into sectors, preserving
a sector at a bank requires both endpoints of every nonzero matrix
entry to be in the same sector. The partition can be completely
nonlinear. Since each bank consists of disjoint gates, its mixed
matrix support is the product of those blocks and their nonzero
diagonals. Connectedness within a block, or along a single local
factor with the other factors unchanged, is therefore not a
spurious per-gate restriction. It is forced by matrix support of the
whole bank in the factored coordinates.

For any choice of exceptional banks, join the support components
of every remaining bank. Any admitted sector assignment is constant
on each component of that union. It is sufficient to test the
actual input support at the first cut: if such a component contains
a nonzero seed label, it cannot be declared initially empty. This
bounds the width of a **whole coordinate-sector** representation,
not the true numerical support inside one sector.

## Actual comparison

The 15/16 chart h=6758 is the one from the exact signed-permutation
detector result. In this chart the first nine gates leave exactly
3,584 nonzero seed coordinates; the next gate takes the exact support
to 4,652. So the nine-gate cut fits the analogous 4,096-record early
seed budget, while advancing the same sparse constructor another gate
does not. This does not assert that an unrelated late source
preparation could never fit that budget.

To favor the proposed decomposition, impose **no terminal
detector edges** and allow the rest of the partial seed bank for
free. Test only complete prefix banks 2 through 12, numbered from
zero. Also allow **any three** of these 11 banks to be exceptional.
The checker enumerates their 165 triples and continues to treat
all their Toffolis as relabelings, while omitting their reflection
support edges. Omitting fewer cannot help, since deleting edges
can only refine components.

For each omission, record the largest union component reached by
a true nonzero seed coordinate at the nine-gate cut. The *smallest*
such maximum is **30,155**, for omitted banks 4, 7, and 10.
The largest is 32,704. Every result therefore exceeds even half
the 32,768-coordinate dense frame, and by far exceeds the
8,192-coordinate sector width of the four-sector model.
Adding the true terminal detector back cannot reduce the
required components.

For a control, use the known 18/10 chart h=53186 and its actual
two-bank seed of 21,440 records. Keeping only the nonexceptional
complete banks of the published plan (omit 2, 3, and 5) gives a
largest seed-connected support component of just 2,048. The
known nonlinear label rule, numerical coherences, and panel
then produce the independent positive 18-wire result; this graph
screen by itself is only a necessary structural check.

This rules out a direct transplant at the selected 15-wire
source cut and chart of the *whole coordinate-sector*
construction with that exception budget. It does not rule out
more exceptional banks, changing the partition itself at a
seam, labels in another quantum basis, or cancellation/compression
inside a component. No memory or speed result for a full
15-wire simulator is claimed.

~~~sh
node verify_factor_nonlinear_sector_screen.js
~~~

The checker includes 48 smaller programs and compares 192
whole-bank component partitions against literal exact mixed
Hadamard--sign--Hadamard matrices in the independently
computed shared coordinates. No final bias enters any check.
