# A blank-start eight-state machine that re-arms its digit evaluator forever

In the exact table below, the standard all-zero run completes the public seven-state evaluation, reuses its *actual* output as a larger digit list, and repeats this process indefinitely. The number of digit positions in the successive completed evaluations grows without bound. **The machine does not halt. This is not a Busy Beaver lower bound, score, or record claim.** Its halt instruction is never used.

This is a different table from the [finite block painter](https://github.com/mxym/math/tree/fd031d874364655bc7ea4922f1494de33af1e827/research/euclidean-tensor-geometry/busy-beaver/champ232-actual-exit-rewrite). It follows the repository owner's suggestion to route the old exit through H, but uses a different H action to re-arm the original evaluator. The initial evaluation and the ordinary digit-clearing rules are from Jeff Ketchersid's [published champ_232 development](https://github.com/jeff87654/busy-beaver/tree/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7), which credits Argon with discovering that machine. We use and cite the original Coq theorems; we do not claim a new Coq certification of them.

## Table and actual return tape

A triplet is write, move, next state. State A starts at coordinate 0 of the all-zero two-way tape.

    A  1RB 0RG
    B  1RC 1RB
    C  0RD 1RH
    D  0LE 0LD
    E  0LF 1LE
    F  1RA 1LF
    G  1LC 0RB
    H  1RZ 1LF

Only the public evaluator's undefined C1 is filled, and H is added. The notation C1 denotes C reading 1. The [original blank-run theorem](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/C232_run.v) reaches `cfin(20,W(20,5))` with the head in C reading 1. Up to that first C1 the tables agree and H is unreachable.

Write `cfin(k,b)` for the [public configuration](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/C232_rules3.v). Relative to its head, the left-hand word **outward**, excluding the scanned cell, is `1001 (10)^(2k)` followed by zeros. The right-hand word, **including** the scanned cell, is `(1100)^(m+1) 1` followed by zeros, where `m=b+1−k`. This right phase is `1100`, not `1001`. Its first block is the initial accumulator; the other `m` blocks represent `m` digits equal to 1. We prove a complete return of the form

    cfin(k,b) → cfin(m,B),    m≥max(4,2k+2),    B≥3^(m−1).

In particular the next right digit count is `B+1−m≥2m+2`, so the premise persists.

## One re-arm action

Let the right-hand word, beginning at C1 at coordinate `h`, be

    1^L 0^(2d) 11 V,    L even,    1≤d≤L/2.

Here `V` is an arbitrary remaining right tail. The left-hand word is `1001 (10)^q` followed by zeros. For positive `q`, one action consumes one left pair, giving a new C1 at `h−2` with left word `1001 (10)^(q−1)` and right word

    (1100)^(d−1) 1^(L+6−2d) 00 V.

It takes `τ(L,d)=4dL+8+24d−4d²` steps. For `q=0`, the same right output is produced, but the head reaches E reading zero at `h−6`, with a virgin left side and an extra `100` prefix before that output. Its clock is `τ+2`. In either case there is exactly one H visit, to H1, and `V` is not read.

Here is a derivation of both branches. The [public forward and backward lemmas](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/C232_rules2.v) describe the same A–G transitions; they are used below only on paths avoiding C1.

* The first seven slots are C1, H1, F1, F1, F0, A1, G1, putting B at `h+1`. For `d=1`, B scans `L−1` ones, and B0,C0,D1,D0 put E at `h+L`. E scans `L` ones, then E0,F0,A0 put B back at `h+1`. This time B scans `L` ones, and B0,C0,D1,D0 put E at `h+L+1`. E scans the full `L+4` bank down to `h−2`, then E0,F1 put F at `h−5`. The first two ones of the right digit were deleted, so the rebuilt bank is followed by two zeros and `V`. This reaches the final left-strip test in `4L+23` steps.
* For `d≥2`, after the first seven slots B scans `L−1` ones, B0,C0,D0,E0 follow, and F scans `L` ones. After `2L+10` steps we have F0 at `h` with right word (excluding the F head) `1^L 0^(2d−1) 11 V`, and left word excluding the head `0101 (10)^q`. Apply `j=2d−3` forward passes FW to that run. A pass on a current run of `r` takes `2r+4` steps, reduces the run and its following gap by one, and adds one left pair. Now the right run has length `L−j≥2`, followed by two zeros and the two scanned ones of the digit. TURN consumes the two marks and takes `4(L−j)+15` steps: its variable scans have lengths `L−j−2, L−j−1, L−j−1, L−j+3`, and there are 16 fixed slots. The resulting right word is `10 1^(L+6−2d) 00 V`; its left-outward word, including F's cell, is `(0101)^(d−1)(10)^q`. Apply `d−1` backward passes BW, ten steps each, to give F at `h−5) and put `(1100)^(d−1)` between the initial `10` and the rebuilt bank. The same left-strip test follows.
* If the strip starts with a remaining pair, the final slots are F1,F0,A1,G1,B0. They restore the interface and move to C1 at `h−2`. With no pair, they are F0,A1,G0,C0,D1,D0,E1, ending at E0 at `h−6` with a new leading 1. Summing the scans gives `τ` or `τ+2`.

## Why enough legal operations always remain

Treat this small action as a virtual digit-list operation, with even bank length `L=2a`. The initial list is `1^m` and `a=1`. Let `j` be the number of initial zero digits, so `d=j+1` when the first nonzero digit is `y+1`. The required condition is `a≥j+1`. If `j=0` the action decrements that digit and changes `a` to `a+2`. Otherwise it sets the accumulator to 1 and replaces the prefix `0^j,y+1` by

    1^(j−1), a+2−j, y.

It never alters any later digit.

For a nonnegative integer `x` define the virtual one-unit clearing functions `L_0(x)=x+2` and

    Z_0(x)=x,             Z_(j+1)(x)=L_j(Z_j(x)),
    L_(j+1)(x)=L_j^[max(0,x+1−j)](Z_j(1)).

The bracketed exponent means iteration, not a power. All functions are nondecreasing, `L_j(x)≥x+2`, and `Z_j(x)≥x+2j). For the induction, `Z_j(1)≥1+2j`, and each of the indicated iterations increases the value by at least 2. This yields the bound whether or not the truncated exponent vanishes.

If the first nonzero digit is at depth `j` and `a≥j+1`, clearing one unit there and restoring the earlier zeros gives exactly `L_j(a)`. At depth 0 this is the single action. At depth `j+1`, the first borrow creates `j` ones and a refilled depth-`j) digit of size `a+1−j`. Clear those `j` ones starting from accumulator 1, then clear the refilled digit a unit at a time using the induction. The bound on `Z_i(1)` supplies all intermediate preconditions. Repeating proves a legal virtual computation that clears the entire initial list `1^m`.

In particular its first `2k+1` actions exist and are legal. A single action can touch at most one original digit position not yet touched: it sees the first positive digit, and all still-untouched positions carry their original unit. Since `m≥2k+2`, the last original digit stays 1 during all these actions. The physical left strip selects exactly `2k` ordinary actions and one final action, producing the ordinary public `K(a; digits)` configuration at E0. Its right list is exactly the virtual intermediate list, with the same original `m` entries. This also shows why the physical re-arm starts the *same* evaluator at a larger genuine depth rather than merely moving a marker.

For the first public output `k=20`, the re-arm takes exactly 5,126 steps, ending at E0 at relative coordinate −86 with `K(33;6,6,0,1^(m−3))`. It reads only coordinates −85 through 13. This particular clock and whole fixed prefix can also be checked on a small finite tape, with the unread tail copied verbatim.

## Closing the infinite induction

The [ordinary clearing proof](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/C232_clear.v) first turns the public `K(a; digits)` into its counter form with value `3a`, then uses `U_j` to clear one unit at depth `j` when the counter is at least `j`. Its [counter recursion](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/Clr.v) is

    U_0(x)=3x+9,          W_0(x)=x,
    W_(j+1)(x)=U_j(W_j(x)),
    U_(j+1)(x)=U_j^[max(0,x+2−j)](W_j(3)).

Induction using monotonicity gives `U_j(3x)≥3L_j(x)` and `W_j(3)≥3Z_j(1)`: the starting values and numbers of iterates on the ordinary side are no smaller. Group the rest of the virtual legal computation into whole units cleared at the first nonzero depth. The ordinary rules clear the same units while restoring the same earlier zeros and maintaining a counter at least three times the virtual one. This guarantees all ordinary preconditions even though the input list is not just `1^m`.

The last original digit is intact after re-arm and is cleared at depth `m−1`. Thus the ordinary final counter `B` is at least `W_(m−2)(3)`. In fact `U_j(x)≥3x+9` for all `j,x`: inductively `W_j(3)≥3+3j` and every `U_j` iteration adds at least 3. Substitution in the recursion gives the inequality, including the case of a zero truncated exponent. Consequently `B≥3^(m−1)≥3m+1` for `m≥4`. The ordinary exit lemma applies (`m≤B`) and reaches `cfin(m,B)`. The new digit count is at least `2m+2`, as claimed. The initial counter `W(20,5)` satisfies the initial premise by the same growth inequality.

No normal clearing step can enter H before its designated C1 arrival because the public machine has an undefined C1 in all those proofs. Every re-arm action, including the left-exhaustion action, uses H1 and not H0. Thus the table has an infinite sequence of completed higher-depth evaluations but no halting event. In particular these in-run values are **not terminal scores**.

## Replay

Run `python3 verify.py`. It independently checks the ordinary blank prefix through tick 3,959, the full fixed 5,126-step first re-arm and its light cone, local actions over many run lengths and arbitrary appended word patterns, and 90 entire re-arm phases against the abstract counter update. The unbounded conclusion follows from the literal macros and induction, not from a simulation cutoff. The public prerequisite can be checked independently in the linked Coq development.
