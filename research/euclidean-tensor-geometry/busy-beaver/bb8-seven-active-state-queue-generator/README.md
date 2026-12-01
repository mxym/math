# A seven-active-state blank-tape rank generator, with both queue exits

**Research intermediate by mxym, December 2026. Not a halting Busy Beaver result.** Standard state A on the all-zero, two-way tape produces a first native Ackermann list of **6,354,664,570,820 entries**, then produces successively larger lists. The construction needs only seven active states; the eighth is entirely unused. This leaves more freedom for designing a real late stop than the [eight-active-state modulo-81 generator](../bb8-blank-mod81-odometer), but does not supply one. Indeed, the seven active rows of [this table](machine.txt) only target those seven states, so its H0 halting instruction is unreachable.

The relevant mechanism is physical: a finite queue produced on the tape by one clearing is consumed two tokens at a time. Either kind of queue termination really makes a fresh ordinary list, with register seed 5 or 6. The blank run does not alternate between them: its queue length is always 2 mod 4 after the first full list. Testing oddness of that length therefore cannot provide the desired late stop.

```text
1RC1RA_1RA0RG_0RD1RE_0LE0LD_0LF1LE_1RB1LF_0LD0RA_1RZ1RH
```

Run `python3 verify.py` here. This zero-dependency checker reads the table; checks two literal standard blank milestones, seven framed microcode leaves, thirty finite consistency checks, and the four-class arithmetic. The universal argument is below, not an extrapolation from the examples. No new Lean certificate for this particular table is claimed.

## Conventions and core

Nearest cells are written first on each side. `pair=1100`; exponents denote repetition. At a raw word `[p,q,...]`, E scans the 0 immediately before `1^p 00 1^q 00 ...`; the remaining exterior is zero. A numeric 0 in a list is an empty unary run, so `[p,0,0,1]` has six interface zeros before its final sentinel. A subscript “repeat” is implicit where a sequence of identical list entries is indicated. We write `K(ds,a,b)` for the raw form with runs `2b+1,2a,2d₁,...,2dₖ,1`. It also has an arbitrary-tail form if the final sentinel is replaced by an arbitrary stream. In `E(k,N)` the machine state is C, left side `1001 (1010)^k` then zeros and right side `pair^(N+1) 1` then zeros. In wall/lane formulas, the C of this table is physical A in the four-clearing Lean base (its A and C were interchanged). The word called `port j` there has left `1001(10)^(2j)`; its right stream is given explicitly.

The 13 A–G transitions other than C1 are those of the [P6_G64 seven-state evaluator, Teruhashisama / Gemini-neon](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9). As in the [fixed-SHA core transfer](https://github.com/mxym/math/tree/f6ffff025f6420bf1763bc7df2f70615dea96aed/research/euclidean-tensor-geometry/busy-beaver/bb8-blank-mod81-odometer), the three monotone A/E/F sweeps, six primitive windows, other elementary core actions, and the induced `MCS, R1ITER, CDP, R4x` use only the retained entries up to their stated endpoints. We also use the [fixed derived core identities](https://github.com/mxym/math/tree/4af2498dc1ebac0478076208b726665a14e0c9ee/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean/BB8) `raw23one, lane_units, laneTwo, laneFour, preTurn, EAT_1`: their relevant proofs unfold into the same primitive sweeps/turns, not the four-clearing controller. Endpoints on C1 are **not** executed using a borrowed rule. All subsequent C1 leaves below use the new table. `U₀(x)=3x+9` and `U₀^v(3)=(15·3^v−9)/2` (iteration, not powering).

## 1. The blank start is a real queue

A blank reaches `E(0,4)` at tick 449, then raw `[1,15,0,2,2,1]` at tick 622. In the notation of the next section, p=1, q=15, m=2. One two-token transformation gives p=7 and q=15·3²⁴−4. The even exit gives

```text
K([1]^k, 0, 5),  k=(7+3q)/2=(45·3²⁴−5)/2=6,354,664,570,820.
```

The two small ticks are directly simulated, while the huge list is inferred by an arbitrary-parameter native proof. It was not materialized or furnished as input.

## 2. The two kinds of queue termination

Define `Q(p,q,m)` as raw `[p,q,0, 2 repeated m times, 1]`, with p,q positive odd. Put P=p+3q and v=(P+2)/2. `MCS(q,p)` first coalesces the leading two runs into P, with six interface zeros before the following token or sentinel.

* **m≥2.** `raw23one(P)` takes the first 2, leaving a `KWith` with empty list, a=1,b=0, tail `1^(P+3) 0000 pair^(m−1)1`. `R1ITER` leaves b=3, then `lane_units(v,0,3)` produces b=U₀^v(3) and protected tail `1 0000 pair^(m−1)1`. By `laneFour(0,b)` the machine reaches the C wall with left `1001` and right `1100 1^(2b+6) 0000 pair^(m−2)1`. The 21-tick C leaf (the same short zero-left leaf used in §3) now gives
  `Q(7,2b+5,m−2) = Q(7,15·3^v−4,m−2)`.
* **m=0.** Write P=2u, u≥2. The raw tape after coalescing is `1^(2u) 0^6 1` after the head. Apply `preTurn(g=3)`, `TURN4(P−2)`, `FWZS(P+2)`, `END2`, and `BWS(u)`, in that order. To check the last split, just before BWS the F configuration has scanned-left stream `(01)^(P+1) 1 (01)^2` then zeros and right `101` then zeros. Afterwards its scanned-left prefix is `01 1(01)^2` followed by zeros and right `10 pair^u 1`. The 15-tick primitive yields raw `[2,3,2 repeated u times,1]`; `MCS(3,2)` gives **K([1]^u,0,5)**.
* **m=1.** The same `raw23one, R1ITER, lane_units` now give `lane 0 b` with tail `1 0000 1`, b=U₀^v(3). Apply `preTurn(g=1), EAT_1(2b+1), FWS(3), TURN4(2b+1), FWZS(2b+5), END2, BWS(b+2)`. The last BWS strips `(01)^(2b+4)` off the left, leaving scanned-left `1(01)^2 1` followed by zeros and right `10 pair^(b+2)1`. Thus `FIN` with the remaining left suffix `1011` produces C with nearest-first left `10011011` and right `pair^(b+2)1`. The fixed 62-tick primitive gives **K([1]^b,0,6)**.

Here `cfgL F` in the cited core counts the scanned bit as the first bit of its *left* stream. The checker converts each fixed leaf into ordinary single-cell (state,head,tape) steps and rejects any read outside its frame. The arbitrary lengths above are handled by the cited sweeps.

## 3. A full list generates the next queue

Take a wall E(k,N) with k≥2, N≥k+2. In exactly 8k+21 native steps its right becomes the raw list

```text
[1, 2 repeated (k−1) times, 8, 1, 2 repeated (N−1) times, 1].
```

Indeed, the 24-tick leaf ends in F, with k−1 complete `0101` blocks available on its scanned-left side and a right prefix `10 1^8 00 1`. Use `BWS(k−1)` (eight ticks per block) and the five-tick left-boundary leaf. At k=0 instead the checked 21-tick leaf gives `[7,1,2 repeated (N−1) times,1]` when N≥1.

For k≥2 the first raw word is an ordinary K with b=0,a=1, list `[1]^(k−2) ++ [4]`, protected tail `1 00 pair^(N−1)1`. First apply `R1ITER` (b=3), then clear all k−1 entries using the arbitrary-tail core. Call the result c and put j=k−1. Each clearing step adds at least one to the register; `c≥j` as required. Applying `laneTwo(j,c)` reaches C with left `1001 (10)^(2j)` and right `1^w 0000 pair^(N−2)1`, w=2c+8−2j≥8.

For a left word `1001(10)^d`, d≥2, the first parameterized C film removes two `10`s from the left and one `pair` from the right, while increasing w by 8. At d=0 the second film returns E with raw leading runs `1,w+7,0`, consuming one last right pair. The costs are respectively 122+8(w−6) and 115+8(w−6). These are universal native films: on compressed input `111 X 111 000011` each X is crossed by the real 1-preserving self-loops `AR FL AR FL AR EL AR EL` in that order. Hence X can be any number of ones, including zero. Applying the first film j times and the second once yields precisely

```text
Q(1,q,m),  q=2c+6k+9,  m=N−k−2.
```

No fake sentinel or initialized token is needed.

## 4. Growth and the real phase on blank

From `K([1]^k,0,s)`, s=5 or 6, clear all k entries and let B be the outgoing register. The final depth is j=k−1. Before it, x≥s+k−1, so the [upstream U_lower theorem](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/Bound.lean) gives `B ≥ 3 ↑^(k−1) (s+3)`. The exhaustion wall has N=B+1−k. With the actual enormous initial k and all k≥40, this bound gives B≥4k+10 (already 3 ↑^(k−1) 3 ≥ 3^(k−1)). In particular m=B−2k−1>B/2. Each two-token sweep increases q by at least 8. After floor(m/2) sweeps q≥3+8 floor(m/2); each terminal rank k′ is strictly larger than that outgoing q. Therefore k′>B+1, and in particular

```text
k′−1 > 3 ↑^(k−1) 3.
```

This supplies indefinitely many full diagonal stages on the physical blank orbit, but no finite stopping stage.

For a sharper control invariant, the auxiliary c in §3 has parity `3+(k−2)+4` by the core's unit toggle, so q starts 3 mod 4. The first pair consumption (p=1) preserves this residue; subsequent consumptions with p=7 toggle q by 2 mod 4. After u=floor(m/2)≥1 pair steps, q≡1+2u mod 4. Both terminal functions give k′≡1−u mod 2. The next seed is s′=5+(m mod 2). The cleared B′ has parity s′+k′; moreover B′≡2 mod 4 if even, 3 if odd, by the last positive-depth expression `2B′+9=15·3^e` evaluated mod 8. Thus m′=B′−2k′−1 mod 4 follows

```text
m:    0  1  2  3
m′:   3  0  2  1
```

The cold k is even and s=5, so B is odd and the first full-size m is 2 mod 4; it stays there. The alternative odd terminal is real for its stated tapes, but is never triggered by this standard blank run. An external test of rank or queue parity is not a machine transition. The open part is to make a finite number of large genuine diagonals and an actual halt under a *single* standard eight-state table.
