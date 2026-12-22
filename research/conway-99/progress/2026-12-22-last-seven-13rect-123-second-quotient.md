# Opposite sides of a high-13 parallelogram, original 123 eligibility, and a second quotient
Scope: last rank38 seven-palette. This supplements the four-line prices of 634ea566b994788bf697e9a64678fe1b31dc59e0, single-pair marked tickets 78088236c19576416b7b5151012cfb925413bb22 and the ordinary 448 cap in fe72c1f2b83db70b335e1752039ba1b877e8fc6e. Select for every Γ edge one official high witness pair as there. Call it a 13-rectangle only if this pair has product 13. In fact the possibilities 7 vs non7 are invariant under taking other crosses (the complementary crossed products are a and 14−a).

For Γ_w with four distinct actual fields h+k=g+l=w at its double t, h,g aligned at product 13, k,l have product 13 also: all four dot w=14 and ||w||²=28. They differ by −v where v=h−g is the first pair's Fano. The published 13-overlap Fano geometry holds for EVERY absolute-product13 pair (not just a pair initially known to share a square), source 2026-12-22-min020-angle13-and-Y24-prism-stock.md with the all-angle scope clarification, and alternatively: its common 6+7 subgraph has 21 edges; the three degree-three and three degree-four vertices on the 6-shore induce (3·3+3·6)=27 pair incidence on only 21 pairs from the 7-shore. Hence it has ≥6 actual alternating squares. So BOTH parallel pairs count in M13, regardless of on which pair a witnessing key rooted at t exists. For SINGLE or ADJACENT opposite doubles, y=d_t−w bills each parallel pair, because all four y-products are −7 with unique common agreeing site t. For adjacent s the distinct second y'=d_s+w also bills both after simultaneous reversal. Thus a singleton 13-rectangle consumes two distinct (actual 13 pair,y) slots; an adjacent consumes four. The unique-root inverse ensures that no such physical slot can pay two rectangles. Different Fano v lines are distinguished by the 13 pair's difference. This factor two cannot be carried across blindly to other angular types where the second high pair might have no common square.

Let y be a genuine 123 and v an actual Fano line. Only y·v=0 can pay these slots. Represent its charge-one residual by the rational neutral y0=y+1/9; this lies in E(−4) and is 7-integral. It has squared norm 23−11/9=196/9, hence isotropic mod 7; low charge station vectors have zero class, and its products with neutral fields are their uncentered physical products. The residual v is nonzero isotropic by original C014=0. Every source at angle13 with a y ticket has both fields orthogonal to v and y0 modulo7: their mutual physical station products are ±7, and normalization via either endpoint or a simultaneous sign change preserves orthogonality. If, and ONLY IF, the two original residue vectors span a two-dimensional isotropic plane, quotient its perpendicular by this plane. This yields an anisotropic F7 plane of Gram diag(1,1) up to isometry. Norm and pair product for the standard canonical f_i in one physical Fano split still descend: norm6, pair products only 2,3,5, by fe72c1f2.... The eight norm6 vectors in this plane have four allowed neighbors per vertex and clique number **two**. See exact replay below. Thus, for fixed independent (v,y), at most 2 ticket-eligible 13 sources per split, ≤56 total. For dependent (v,y) (including native y), use only the four-space cap 8 per split, ≤224 total; do not silently shrink these cases. One can further restrict by the actual Fano-support sign evaluations of y, since on the private sites of either 020 there can be no like-signed y overlap (the unique like-signed site is common to the two 020 and outside supp(v)).

For concise aggregate accounting let A(v,y) count all actual 13 pairs with a y-ticket, and A_E(v,y) those for which the recovered common positive site is an endpoint of y's positive edge. Then 2 P1,13+4 P_adj,13≤Σ A, 4 P_adj,13≤Σ A_E, and 9P1,13+28P_adj,13≤(9/2)Σ A+(5/2)Σ A_E. The sums include each physical Fano line and genuine charge-one y once. A=0 for nonorthogonal physical y and v; when orthogonal the per-(v,y) upper is 56 or 224 as proved, not an unconditional 56. Nonadjacent double rectangles are a separate item and do not spend these 123 tickets. If nonadjacent with Fano q=w−d_t+d_s, then q·v=0 (all four carriers share fixed signs at t and s so v(t)=v(s)=0), and q≠±v because q(t)=−1 while v(t)=0. Thus any such rectangle needs TWO DIFFERENT physical Fano lines; it is impossible when d≤1. None of this bounds the y-dependent population of an original ray without another justified input.

```python
from itertools import product
from collections import Counter
def solve(n,delta,tag):
 d=[1]*(n-1)+[delta]
 dot=lambda a,b:sum(x*y*z for x,y,z in zip(a,b,d))%7
 V=[a for a in product(range(7),repeat=n)if dot(a,a)==6]
 x=V[0];L=[a for a in V if dot(a,x)in (2,3,5)];print(n,delta,len(V),x,len(L),flush=True)
 E=[sum(1<<j for j,b in enumerate(L)if dot(a,b)in (2,3,5))for a in L]
 best=1;calls=0;w=[]
 def expand(P,sel):
  nonlocal best,calls,w
  calls+=1
  if not P:
   if len(sel)+1>best:best=1+len(sel);w=sel.copy()
   return
  order=[];color=[];rem=P;k=0
  while rem:
   k+=1;av=rem
   while av:
    b=av&-av;i=b.bit_length()-1;order.append(i);color.append(k);rem^=b;av&=~(b|E[i])
  for i,c in zip(order[::-1],color[::-1]):
   if len(sel)+1+c<=best:return
   expand(P&E[i],sel+[i]);P^=1<<i
 expand((1<<len(L))-1,[])
 assert len(V)==8 and len(L)==4 and calls==2 and best==2
 print('RESULT',n,delta,best,calls,[x]+[L[i]for i in w],flush=True)
solve(2,1,'2minus')

```
Independent exhaustive subset enumeration of the eight anisotropic-plane norm-6 vectors checked degree four and maximum clique two. The distinction between independent, dependent, and native charge-one residuals is essential; only independent two-ray pairs get the 56-ticket bound.
