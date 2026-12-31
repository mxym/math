"""Integer accounting for three-source opposite pairs."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from hashlib import sha256
from math import comb
import sys,os
if not __debug__:raise RuntimeError("Enable assertions.")
here=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'2027-01-01-ordinary-two-way-price-546'
assert sha256((old/'tip.cpp').read_bytes()).hexdigest()=='d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d'
with TemporaryDirectory() as work:
    p=Path(work)
    for d,f in [(old,'tip'),(here,'charge')]:
        run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(d/(f+'.cpp')),'-o',str(p/f)],check=True)
    data=run([p/'tip'],check=True,stdout=-1).stdout
    assert len(data.splitlines())==2523
    prior=Path(sys.argv[2])if len(sys.argv)>2 else here.parent/'2027-01-01-ordinary-diamond-price-576'
    rates=(prior/'weights.txt').read_bytes()
    assert sha256(rates).hexdigest()=='6aa53a27a745b48d57dd18d1773f5570bd521b71793d0bff746100448f245e0a'
    lines=[list(map(int,s.split()))for s in rates.splitlines()]
    assert all(len(row)==84 for row in lines)
    assert [(r[0],r[1]) for r in lines]==[(3,e)for e in (0,1,2,3,4,5,6,99)]+[(4,e)for e in (0,1,2,3,4,99)]
    raw=run([p/'charge'],input=b'2523\n'+data+b'\n'+rates,stdout=-1,check=True).stdout
    records=[list(map(int,r.split()))for r in raw.splitlines()]
    assert len(records)==9
def K(z):return 2354099-((-z)//40000)
assert [r[0]for r in records[:8]]==[0,1,2,3,4,5,6,99]
assert [r[2]for r in records[:8]]==[28394967,28371487,26293368,32729996,29199996,30288181,30288181,33815973]
free=records[-1][3]
assert free==-223690285
B=K(99*free+9*11576667)
assert B==1803071 and 2140000*18==963*40000
def low(n,e):
    i=min(7,e)
    _,q,mu,_=records[i]
    t,p=lines[i][4:6]
    z=(99-e)*q+max(9-e,0)*t+max(17*e-3*e*e,0)*p-18*n*mu
    return K(z)
def old(e):
    # First five are the published all-palette bounds. For e>=5
    # retain the exact number of nonempty sites in the last row.
    if e<5:return [1795907,1805029,1799183,1800264,1800968][e]
    return K((99-e)*(-235638300)+max(9-e,0)*10138104)
for record in records:print(*record[:3],record[-1])
for n,b,target in ((1,1825762,571),(2,1812638,566),(3,1802454,562)):
    x=min(max(low(n,e),old(e))for e in range(100))
    assert x==b and x+964*n-459128>2399*(target-1)
    print('N, K, joint',n,x,target)
assert min(old(e)for e in range(1,100))==1799183
L=min(1799183+964*4,B+4)
assert L-459128>2399*560 and L-454252>2399*562
assert (2399*561+459128-L)//292==6
assert (2399*561+459128-1795907)//964==9
print('PASS: T+13N>=561; equality requires N=4..9, F=32 and h>=24.')

