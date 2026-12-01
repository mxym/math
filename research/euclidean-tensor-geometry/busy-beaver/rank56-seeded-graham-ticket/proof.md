# Proof: a counted family of genuinely halting, seeded computations

## 1. Conventions and imported results

Use the [pinned maxilism formalization](https://github.com/maxilism/busy-beaver-research/tree/a959a4ac70e2e5a3ae3f95cc622eee4dbe74a5a2/support/verification/bb-8-2/rank56/lean) (CC-BY-4.0). In its logical labels, F is standard A, and A is standard F (all other letters unchanged). The physical table in `machine.txt` is precisely its `Record.printed_standard`. Write F(L;R) with L left-to-right and the first bit of R under the head; absent exterior is zero. The head at F(L;empty) reads zero. Define U=01, V=11, T=VV, D=UUUU, I=1, K=011; powers denote concatenation. Let
```
C = 00000001010
E(k,x) = V U T^k D^x V K .
```
We shall prove a theorem for seed F(C^t E(k,x);empty), with k positive and even and x≥4. This is *not* the standard blank start.

The upstream files used are `Windows.lean` (window interfaces), `ResetWindow.lean` (the entry and sweep for arbitrary m), `Feedback.lean` (composition), `Recursion.lean` (blocks and its hyper identity), and `Record.lean` (guarded transfer). For any external prefix P, the *Tail* lemmas can be framed on the left by P: they may pad zeros only on the right. The *Seg* lemmas can be framed on both sides. The standard reset cannot itself be framed on the left when its seven virtual zeros are not present. This is just the place where we replace it.

The logical table M3 and printed table execute the same computation at different clocks on the indicated seeds: F initially has two ones immediately to its left (the end of K), and no other guard is imposed in state F. Use `Record.guards_step` and `Record.from_guard`, then `Record.swap_step` to relabel. In particular we need not assume that arbitrary inputs to an unguarded cold F have this property.

## 2. New exact ticket window

Immediately after the entry and pair sweep of the old reset, the left-looking D head scans the last bit of
```
C V V U I 1  = 0000000101011110111       (19 cells, head 18)
```
On this word the exact final tape and position are
```
V U^5 K U^2  = 1101010101010110101       (19 cells, state F, head 15)
```
after 163 M3 ticks, or 183 printed-table ticks. Direct verification in `verify.py` reads and writes only positions 0 through 18. Hence the displayed film is a theorem for **arbitrary** material outside the window, not an assumption based on small m. In particular the two U's at the right of the new head are genuine freshly placed symbols, not zeros attributed to infinite padding.

The old entry (11 M3 ticks) and the 4-tick sweep of each of m−1 pairs need only the repeated pairs immediately to the right, not C or the arbitrary outside tapes. Precompose them with the new film, exactly as in upstream `resetWin_steps`. The combined, framed rule, for every m≥1, is
```
F(C V² U I V^m K ; 000)
  → F(V U^5 K ; U^(m+1) 000 U²).
```
Indeed the sweep has already placed U^(m−1) 000 U² on the right; our new leaf prepends U². The old leaf instead required seven zeros and prepended no U's. 

## 3. One ticket and any number of tickets

For every k≥1 and x≥0, perform the left-framable peel and preparation of the upstream feedback rule. Before its old reset, the site reached is
```
F(P C V² U I V^m K ; 000 U^(2k−2)),    m=8x+4.
```
After the new reset, shift the m+1 right U's across the head with `shiftMany`. The site is F(P V U^5 V^(m+1) K ; 000 U^(2k)). Now apply precisely the upstream `prep` and `finish` with a=5, d=m+1=2(4x+1)+3, j=0, s=2k. This proves, without access to P,
```
F(P C E(k,x);empty)
   → F(P V U T U^(2k+8) T^(4x+1) V K;empty).
```
For k even, put p=k/2+2, so U^(2k+8)=D^p. Use `Recursion.blocks` on these p blocks, retaining the outer V U T untouched. The abstract proof of blocks uses only its left-framable increment and raise, not its unframed feedback or finish axioms. Equivalently induct directly on (rank,p) with `RaiseRule`, retaining arbitrary left bits. This yields the following exact return:
```
F(P C E(k,x);empty) → F(P E(4x+2,y);empty),
      y = f_(4x+1) iterated p times from 0.
```
Here f_0(n)=n+1 and f_(k+1)(n) is f_k iterated 2n+2 times from 0. The new rank 4x+2 is positive even. Thus t tickets give **exactly t successive uses of this rule**, by induction, with no access to the unconsumed prefix. The number of tickets is the well-founded counter; ranks and registers increase.

## 4. No-ticket exit really halts

After the t returns there is nothing to the left of E(k,x), where k is even, x≥4. Apply the ordinary blank-padded feedback of maxilism. It gives V U T D^(k/2+2) T^(4x) V K; evaluating the D blocks gives E(4x+1,b), with b=f_(4x) iterated k/2+2 times from 0. This time the new rank is odd. Another **ordinary** feedback gives
```
V U T U² D^(2x+2) T^(4b) V K .
```
Evaluate these D blocks to obtain V U T U² T^(4b) D^c V K, where c=f_(4b) iterated 2x+2 times from 0. Apply `HaltRule` (4b≥1). The physical prehalt site is
```
F(V² U I V^(8c+8) K ; 1 U^(2(4b)−1)).
```
Its scanned bit is 1. Logical F1, i.e. standard A1, executes **1RZ**. The final symbol was already one; taking the count on both sides gives exactly 16c+8b+24 final ones. Since f_j(n)>n and f_j(0)≥j+1 (induction as in `Record.lean`), b>x and c>b; in particular that count is >16x. All register iterations in this proof are finite.

## 5. Comparison to the *actual* Graham number

Write H_r(a)=2↑^r a, B_r(a)=3↑^r a for r≥1, with the usual iteration convention. Let G(x)=B_x(3). The upstream identity for all r≥1 is
```
2 f_(r+1)(n)+4 = H_r(2n+4).
```
Here are explicit base and rank comparisons, so the number of required tickets is not a hierarchy-label heuristic.

1. For r,b≥1, **H_r(2b+2) ≥ 2 B_r(b)+2**. Base r=1 is 4·4^b≥2·3^b+2. For the step, two H_r iterates of 1 give 4, since H_r(1)=2 and H_r(2)=4. Starting there, b more iterates dominate 2 B_r^b(1)+2 by the inductive inequality and monotonicity in the argument. As 2b+2≥b+2, the claim follows for r+1.
2. Each H_r is strictly increasing in positive arguments, and H_(r+1)(n)≥H_r(n) for n≥1. For the latter compare H_r iterated n−1 times from 1 to n, using H_r(u)≥u+1, then apply the last H_r. H_r(u)≥u+1 follows by ordinary rank induction. Thus for x≥4,
```
H_(4x)(4) ≥ H_(x+1)(4) = H_x(H_x(4)) ≥ H_x(16)
          ≥ H_x(8)+8 ≥ 2 G(x)+10 .
```
The penultimate inequality is strict integer growth at eight successive arguments; H_x(4)≥H_1(4)=16. Consequently f_(4x+1)(0)>G(x). With at least one block applied, each ticket sends x to y>G(x).
3. G is nondecreasing: the same rank-monotonicity argument works at base 3. From x_0=4 and the standard g_1=G(4), g_(j+1)=G(g_j), induction gives x_64>g_64. Take t=64, k_0=2, x_0=4. The specified input has 159 ones (2 per ticket; the remaining seven fixed ones, 4k_0 rank ones, and 4x_0 register ones). The exit score exceeds 16x_64. A binary tape can gain at most one one per tick, so actual runtime is at least final score minus 159, strictly greater than g_64. For this last numerical margin one only needs g_64≥g_1>159, immediate for example from 3↑↑3=3^27.

The proof supplies no simulation of this input by a blank eight-state start. The machine already has a *different*, proven blank behavior. A new initializer or a genuinely different table is necessary for the standard BB(8) target.
