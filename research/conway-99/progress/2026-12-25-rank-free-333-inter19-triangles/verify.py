"""Exact Farkas and signed-switch checks. Python 3 standard library."""
from pathlib import Path
from itertools import permutations,product
import json
from math import comb
R=Path(__file__).parent
duals=[json.loads(s) for s in (R/'dual.jsonl').read_text().splitlines()]
assert [r['t'] for r in duals]==[5,6,7,8,9,18,19]
V=[(1,1,1),(0,0,0),*[(1,0,0),(0,1,0),(0,0,1)],*[(0,1,1),(1,0,1),(1,1,0)]]
P=[[0,1,*[2+x for x in p],*[5+x for x in p]] for p in permutations(range(3))]
def neighbors(w,n):
    u=[6-4*c for c in V[w]]
    for h0,*b in product(range(7), repeat=4):
        a=[u[i]-h0-sum(b)+b[i] for i in range(3)]
        h=[h0,14-h0-sum(a)-sum(b),*a,*b]
        if all(0<=x<=s-(j==w) for j,(x,s) in enumerate(zip(h,n))):yield h
def orbit(typ,i,j):
    S=set()
    for p in P:
        z=(p[i],p[j]);S.add(tuple(sorted(z))if typ=='A2' else z)
    return sorted(S)
def column(terms,w,h):
    z=0
    for typ,i,j,c in terms:
        if typ=='sym':y=(w==i)*h[j]-(w==j)*h[i]
        else:
            assert typ=='A2' and i<=j
            y=h[i]*h[j]+(w==i)*h[j]
        z+=c*y
    return z
for D in duals:
    t=D['t'];n=[t,57-t,*([t-5]*3),*([19-t]*3)]
    terms=[(typ,ii,jj,c)for typ,i,j,c in D['rows'] for ii,jj in orbit(typ,i,j)]
    rhs=sum(c*(12*n[i]*(i==j)+2*n[i]*n[j])for typ,i,j,c in terms if typ=='A2')
    vals=[column(terms,w,h)for w in range(8)if n[w] for h in neighbors(w,n)]
    assert rhs==D['rhs']<0 and min(vals)==D['mincol']==0
    print('t',t,'cells/neighbour histograms',len(vals),'minimum',min(vals),'negative total',rhs)
# For m neighbours U of T at overlap 19, L=sum(r_U-r_T)+s*r_T.
# L=0 only at 11s=7m with 3|s. Bound the integer excess X=E19-E5.
def cdiv(x,y):return -((-x)//y)
def lower(m,s):
    price=(28,22,32,30,30,32,22)[s%7]
    if 11*s==7*m and s%3==0:price=0
    return cdiv(price-28*m-14*comb(m,2)+28*m*s-22*s*s,14)
for m in range(79):
    z=max(lower(m,s)for s in range(55))
    assert 2*z>=7*m-88
print('all m=0..78 checked; for J19=3882, triangle demand',cdiv(7*3882-44*412,3))
assert cdiv(7*3882-44*412,3)==3016
print('PASS: seven common-intersection layers forbidden unconditionally; selected face true triangle demand.')
