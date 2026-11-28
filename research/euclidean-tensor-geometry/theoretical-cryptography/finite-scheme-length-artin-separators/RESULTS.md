# Exact verification transcript

`verify_monogenic_messages.py` compares the local primary-type dynamic program with a full ambient tensor ideal-rank calculation, not with point counts. It tests repeated scopes, different overlapping scopes, empty separators, a zero quotient and nonsplit ramification. A separate long-path check compares an arbitrary-size integer result to the Fibonacci recurrence.

```text
monogenic: 24 random tree comparisons; 4 targeted full tensor comparisons
nonsplit degree=12; multiscope grouped degree=33
200-variable nilpotent path: F_202=734544867157818093234908902110449296423351
```

`verify_nonprincipal_barrier.py` independently uses exact rank of all monomial multiples of the specialized relations and rational transition words. Its nonsplit comparison calculates the scheme degree both with and without identification of adjacent coefficient fields.

```text
direct full ideal-rank branch checks: 78; fixed-template branch checks: 10
exact rational signed word checks: 280; compiled assignment checks: 848
different prefix slope annihilators: 4096
nonsplit coefficient-field alignment: 8 full ideal-rank comparisons
```

These checks are finite. The full upper and lower bounds are proved in PROOF.md.
