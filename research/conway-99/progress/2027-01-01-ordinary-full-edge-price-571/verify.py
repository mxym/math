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
    assert [(r[0],r[1]) for r in lines]==[(g,e)for g in (3,4)for e in (0,1,2,3,4,99)]
    raw=run([p/'tariff'],input=b'2523\n'+data+b'\n'+rates,stdout=-1,check=True).stdout
    records=[list(map(int,r.split()))for r in raw.splitlines()]
    assert len(records)==len(lines)
def chargefloor(q):return 2354099-((-q)//40000)
result={3:[],4:[]}
for line,rec in zip(lines,records):
    g,e,_,_,t,b=line[:6]
    assert rec[:3]==[g,e,0] and len(rec)==26 and min(t,b)>=0
    val=min(rec[3:])
    pop=[e]if e<99 else list(range(5,100))
    lo=min((99-n)*val+max(9-n,0)*t+max(17*n-3*n*n,0)*b for n in pop)
    result[g].append(chargefloor(lo))
    print(g,e,val,chargefloor(lo))
assert result[3]==[1828169,1833823,1832895,1837206,1844959,1830228]
assert result[4]==[1786206,1796523,1793522,1794125,1800968,1801363]
strict,general=map(lambda g:min(result[g]),(3,4))
fee=lambda f,h:292*(comb(f,2)-h)-18600*f
assert min(fee(f,min(comb(f,2),46 if f==31 else 5*f//2))for f in range(32))==-454252
assert fee(32,30)==-459128
assert strict-459128>570*2399 and strict-454252>571*2399
assert (571*2399-strict+459128)//292==2
assert min(result[3][1:])-459128>571*2399
assert general-459128+964>553*2399 and general-454252+964>554*2399
assert 554*2399-general+459128-2*964==40
assert general+min(fee(f,0)for f in range(9))>54*30223
assert general+min(fee(f,0)for f in range(7))>55*30223
assert [55*30223-general-fee(f,0) for f in (7,8)]==[127,16683]
print('PASS: N>=55 without 026; T>=571 without 018; T+13N>=554.')

