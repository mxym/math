"""Verify the degree-split prices, using the published integer tip table generator."""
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
    for d,f in [(old,'tip'),(here,'tariff')]:
        run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(d/(f+'.cpp')),'-o',str(p/f)],check=True)
    data=run([p/'tip'],check=True,stdout=-1).stdout
    assert len(data.splitlines())==2523
    rates=(here/'weights.txt').read_bytes()
    lines=[list(map(int,s.split()))for s in rates.splitlines()]
    assert all(len(row)==84 for row in lines)
    assert [(r[0],r[1]) for r in lines]==[(3,e)for e in (0,1,2,3,4,5,6,99)]+[(4,e)for e in (0,1,2,3,4,99)]
    raw=run([p/'tariff'],input=b'2523\n'+data+b'\n'+rates,stdout=-1,check=True).stdout
    records=[list(map(int,r.split()))for r in raw.splitlines()]
    assert len(records)==len(lines)
def chargefloor(q):return 2354099-((-q)//40000)
result={3:[],4:[]}
for line,rec in zip(lines,records):
    g,e,_,_,t,b=line[:6]
    assert rec[:3]==[g,e,0] and len(rec)==26 and min(t,b)>=0
    val=min(rec[3:])
    pop=[e]if e<99 else list(range(7 if g==3 else 5,100))
    lo=min((99-n)*val+max(9-n,0)*t+max(17*n-3*n*n,0)*b for n in pop)
    result[g].append(chargefloor(lo))
    print(g,e,val,chargefloor(lo))
assert result[3]==[1840787,1838529,1848923,1852934,1844959,1855395,1860695,1841585]
assert result[4]==[1795907,1805029,1799183,1800264,1800968,1801363]
strict,general=map(lambda g:min(result[g]),(3,4))
fee=lambda f,h:292*(comb(f,2)-h)-18600*f
assert min(fee(f,min(comb(f,2),46 if f==31 else 5*f//2))for f in range(32))==-454252
assert fee(32,30)==-459128
assert strict-459128>574*2399 and strict-454252>575*2399
assert 575*2399-strict+459128==24
assert min(result[3][:1]+result[3][2:])-459128>575*2399
assert general-459128+964>557*2399 and general-454252+964>558*2399
assert 558*2399-general+459128-964==899<964
assert general+min(fee(f,0)for f in range(9))>54*30223
assert general+min(fee(f,0)for f in range(8))>55*30223
assert 55*30223-general-fee(8,0)==6982 and 6982//292==23
# At T=575 the single empty vertex forces the ten-pattern case.
assert (575*2399+459128-2354099)*40000 - (98*(-213964330)+7180216*8+20589231*14)==973378
assert 973378<7180216
assert (8*2+90*3)%4==2
assert 2*(23+36)>2*(comb(12,2)-5)-(10-3)
print('PASS: T>=576 if N=0; T+13N>=558; N=55,T=0 requires F=8 and M3+A4<=23.')

