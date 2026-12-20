# Each nonsingleton V-line costs at least four units per occurrence: n≥1620

Research progress, 2026-12-20. Zhang, Yongxian.

Extend the strict root–line support bound with the exact local cost on lines carrying two V sides. No symmetry assumption is made. The [preceding crossing bound](2026-12-20-crossing-bound-1617.md) is n≥1617. Here we exclude equality, giving n≥1620, at most 846 triangular prisms, and at least 210906 induced hexagons. The existence problem remains open.

Retain δ,U,V,w,y,t,ℓ,D_V,S of the [strict-support note](2026-12-20-crossing-bound-1617.md). For one V-line T let k be the number of incident V sides, r the number of its vertices on such sides, R_T=2k−r, M_T the number of U-side occurrences on T, and H_T the number of unmatched U corner–axis incidences at those r vertices on the axis T. Each such single incidence uses one of the corner's two axes, so D_V≥(sum H_T)/2. With B=sum_x (#different V-axes at x)≥2w+t and R=sum R_T=8V−B, we get
    y≤w+δ+ℓ/2−D_V/4
     ≤4V+δ+ℓ/2−t/2−sum_T(4R_T+H_T)/8.

We claim 4R_T+H_T≥4k for k≥2 and ≥2 for k=1. For k≥3, r≤3 implies R_T≥2k−3≥k. For k=2 with both sides on the same edge, r=2 and R_T=2. For k=1 the singleton-line result is H_T≥2. The one outstanding case has two distinct sides: label their V multiplicities v=(1,1,0); r=3 and R_T=1. Let m_i be the U multiplicity on side i. By switching at the incident ends of the two V sides all three m_i≥1. Also m_i+v_i all have equal parity: at any common endpoint of sides i,j the unmatched counts on them are m_i−v_j and m_j−v_i. Pairs of unmatched corners in the same cell at the root either contribute two incidences to one of these side counts, one incidence to each, or none, so these counts have the same parity (the zero-flip, one-flip and double-switch cells are as in the triangle-line allocation). Hence m=(1,1,1) is impossible since v=(1,1,0); M_T≥4. Since all three vertices participate, H_T=2(M_T−k)≥4: each selected U side has two endpoints, and every V side gives exactly two switched angles on this line. It follows that 4R_T+H_T≥8, completing the claim. All helper bounds refer to actually marked incidences before summing.

As sum k=4V and there are S singleton lines, the sum on the last display is at least 16V−2S. Combining with 7ℓ+3S≤4δ gives the unconditional bound
    y≤2V+δ+ℓ/2+S/4−t/2≤2V+4δ/3−ℓ/12−t/2.
Even the simple bound y≤2V+floor(4δ/3) suffices for the following conclusion.

Substitute this last bound, along with the already proved support bounds, in the two inequalities (1) and (3) of the [covered-root packing theorem](2026-12-20-covered-root-packing/README.md), using X=99−y and the full nonnegative integer domain as in the preceding note. At n=1617 there are zero candidates. The square-direction identity n+3P=4158 and 3|n now give the counts in the heading. No assertion is made that 1620 is feasible. The next endpoint, n=1620, leaves 73 outer (g,V) pairs when retaining the t term with t≥1 for 3V>δ. The script below lists them with no external packages.


## `check_nonsingleton_lines.py`

```python
def b(g):
    return max(i for i in range(100) if 3*i-2*(i//2) <= g)

def rows(n, strict):
    out = []
    for g in range(2079//9+1):
        delta = n+9*g-2079
        cap = 9*(2*n-2772-8*g)
        if delta < 0 or cap < 0:
            continue
        for v in range(cap//12+1):
            tlo = int(3*v > delta) if strict else 0
            y = min(99, 2*delta+4*v, (14*delta+4*v)//3,
                    (24*v+16*delta-6*tlo)//12)
            x = 99-y
            h = 2*x+5*max(0,x-b(g))+6*max(0,x-2*g//3)
            if h+12*v <= cap:
                out.append((g,v,y,h))
    return out

if __name__ == '__main__':
    assert not rows(1617,False)
    survivors = rows(1620,True)
    assert len(survivors) == 73
    print('No g,V at n=1617; outer pairs at n=1620:', [(g,v) for g,v,_,_ in survivors])
```
