# Exact finite jets for normalized rational matrix words

At a point where every generator specializes to the identity,
can finitely many Taylor coefficients distinguish every pair
of different matrix values represented by words of any length?
For characteristic zero the answer is exactly group nilpotence.
In positive characteristic it is exactly finiteness, and the
group is then a finite p-group. The answers and exact least
precision are unchanged if only positive words are compared.

The proof gives a polynomial degree bound for every normalized
rational embedding and deterministic polynomial bit algorithms
over the two prime-field types. They test the structural criterion,
recover the exact least faithful jet and compare compressed words
when the jet exists. This concerns whole matrix values and not
arbitrary scalar observables.

Run the two checkers with Python 3. The rational example checker
requires SymPy; the prime-field enumeration checker uses only the
standard library. Their exact stdout is in RESULTS.txt.
