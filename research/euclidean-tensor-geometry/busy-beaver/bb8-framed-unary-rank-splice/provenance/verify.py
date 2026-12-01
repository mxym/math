#!/usr/bin/env python3
"""Finite local obligations in the provenance proof; the E1/A1 lengths are arbitrary in the text."""
from pathlib import Path
rows=(Path(__file__).resolve().parent.parent/'terminal'/'machine.txt').read_text().strip().split('_')
T={q+str(b):r[3*b:3*b+3] for q,r in zip('ABCDEFGH',rows) for b in (0,1)}
def incoming(q):return {k+':'+v[:2] for k,v in T.items() if v[2]==q}
assert incoming('A')=={'A1:1R','B0:1R','H1:1R'}
assert incoming('B')=={'F0:1R'}
assert incoming('C')=={'A0:1R'}
assert incoming('D')=={'C0:0R','D1:0L','G0:0L'}
assert incoming('E')=={'D0:0L','E1:1L'}
assert incoming('F')=={'E0:0L','F1:1L'}
assert incoming('G')=={'B1:0R','C1:1R'}
assert incoming('H')=={'G1:0R'}
def step(q,h,ones):
    w,d,z=T[q+str(int(h in ones))]
    if w=='1':ones.add(h)
    else:ones.discard(h)
    return z,h+(1 if d=='R' else -1)
def go(q,h,a,n):
    for _ in range(n):q,h=step(q,h,a)
    return q,h,a
def identity():
    # Arbitrary tail can be glued just beyond the right/left frames:
    # the two paths only touch cells -2,-1,0.
    for L in [set(),{-20},{-4,-6,-7}]:
        for R in [set(),{1},{1,2,4,8}]:
            a=go('E',0,L|R|{-2},3)
            b=go('E',-1,L|R|{0},4)
            assert a==b==('A',1,L|R|{-2,-1,0})
def full(b,j):
    L='100'+'1'*(2*b-1);R='1'*(2*j+2)+'01011001'
    o={i-len(L) for i,v in enumerate(L+R) if v=='1'}
    q,h='C',0
    for t in range(1000000):
        if q=='Z':return t,len(o)
        q,h=step(q,h,o)
    raise AssertionError('no small test termination')
if __name__=='__main__':
    identity();assert full(1,1)[1]==403
    print('All incoming edge/write/direction obligations verified.')
    print('Residual 01: 3 versus 4 ticks to identical full configurations, arbitrary exterior.')
    print('Warm single-residue (b,j)=(1,1), native (steps,ones):',full(1,1))
