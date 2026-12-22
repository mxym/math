#!/usr/bin/env python3
"""Exact upper stock dual and cross-skeleton cardinality; no optimizer."""
import hashlib, io, json, sys, tarfile
from fractions import Fraction as F
from math import ceil, isqrt
from pathlib import Path

payload = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(payload).hexdigest() == '106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5'
with tarfile.open(fileobj=io.BytesIO(payload)) as archive:
    chart = json.load(archive.extractfile('stable38.json'))
v = {k: tuple(map(F, xs)) for k, xs in chart['v'].items()}
def add(a, b, s=1):
    return tuple(x+s*y for x,y in zip(a,b))
one = v['_o']
B = v['G337']
# At charge zero, cost 22, the station angle inequality is 189*k^2 <= 84*22.
# Check the complete orbit filter; ±1 identify, not cancel, by sign.
def valid(k):
    for n in range(-4,5):
        a=n; t=22+23*n*n+14*n*k; j=(a+4)//9
        a,t = a-9*j,t-22*a*j+99*j*j
        if t < 11*abs(a) or (t-a)%2 or (a==0 and 0<t<14) or (abs(a)==1 and t<=19) or (abs(a)==2 and t==24):
            return False
    return True
ks=[k for k in range(-isqrt(22),isqrt(22)+1) if 189*k*k<=84*22 and valid(k)]
assert ks==[-1,0,1] and (9*22)%7!=0
# The unique minimum over each signed translation orbit occurs at n=0
# up to sign: the centered norm difference is (196*n*n+126*n*k)/9.
assert 196-126*max(map(abs,ks))>0
g22=add(v["nonneg('W', (0, 22, 0))"],v["nonneg('W', (0, 22, -1))"],2)
goal=add(v['G020'],g22,21*344)
rows={
 'compat(-4, 46, 2)': '7549080/61', 'compat(-1, 23, 1)': '9815190/1037',
 'compat(0, 14, -1)': '202594425/1037', 'mark((2, 36), -2)': '1470/61',
 "nonneg('W', (-3, 33, 0))": '363264/61', "nonneg('W', (-3, 35, 1))": '80985168/5185',
 "nonneg('W', (-2, 32, -1))": '1736856/305', "nonneg('W', (-1, 23, -1))": '1679865/61',
 "nonneg('C', (-4, 46, -1))": '2135925/122', "nonneg('C', (-4, 46, 1))": '87285/122',
}
bound=F(3533431,61)
bmax=100154
total=add(goal,add(tuple(bmax*x for x in one),B,-1),F(1275,122))
for k,w in rows.items():
    assert k in chart['i'] and F(w)>0
    total=add(total,v[k],F(w))
absent={'U018','U024','U026','U121','U228','U230','C014'}
assert total[0]==bound
assert all(not x or k in absent for k,x in zip(chart['basis'][1:],total[1:]))
assert F(11)-F(1275,122)>0
# Keep the B-slack term in the exact stock dual instead of dropping it.
bmin=99404
stock_at_bmin=bound-F(1275,122)*(bmax-bmin)
pairs=ceil((11*bmin-839916-stock_at_bmin)/4)
assert pairs==50861
print(f'Exact stock cap {bound}; at least {pairs} cross-skeleton pairs.')
