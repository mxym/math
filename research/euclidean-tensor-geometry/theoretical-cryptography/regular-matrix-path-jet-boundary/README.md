# Finite jets of regular matrix-product languages

Every edge of a finite directed graph carries a rational matrix
that equals the identity at the chosen centre. The observation
is the whole matrix of each accepted path, compared only as a
value, not as a word or route.

There is a finite faithful jet exactly when each live component
has a nilpotent loop group in characteristic zero, or a finite
loop group in positive characteristic. Finding whether a specified
precision is sufficient is a different problem. Over Q it is
decidable at precision 1 or 2 and undecidable at every fixed
precision at least 3, even if the next precision is known to
suffice. Over finite prime fields the general adequacy problem is
coNP-complete, with hardness already on acyclic graphs over F5 at
precision 2.

Run both checkers with Python 3. The transfer checker uses SymPy.
The second checker uses only the standard library. Both outputs
are recorded exactly in RESULTS.txt; these finite examples do not
stand in for the undecidability proof or the general telescoper.
