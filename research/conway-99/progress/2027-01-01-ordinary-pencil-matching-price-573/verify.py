"""Verify the opposite-pencil matching tariffs, using the published integer tip table generator."""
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
    domains={5:[0,7,99]}
    assert [r[:2]for r in lines]==[[m,e]for m in domains for e in domains[m]]
    raw=run([p/'tariff'],input=b'2523\n'+data+b'\n'+rates,stdout=-1,check=True).stdout
    records=[list(map(int,r.split()))for r in raw.splitlines()]
    assert len(records)==len(lines)
result={k:[] for k in domains}
for rate,row in zip(lines,records):
    m,e,_,_,t,p=rate[:6]
    assert row[:2]==[m,e]and len(row)==3 and t>=0 and p>=0
    q=row[2];lo=len(result[m])
    assert lo<=e
    for n in range(lo,e+1):
        B=q*(99-n)+t*max(0,9-n)+p*max(0,n*(17-3*n))
        result[m].append(2354099-((-B)//40000))
    print(m,lo,e,q,min(result[m][lo:]))
C=result[5]
assert len(C)==100 and 8*4820000==964*40000 and 4*4820000==482*40000
print('raw matching minima',C[0],min(C[2:8]),min(C[8:]))
# At exactly one empty site we have K>=1824298, without an exception toll.
# N>=1 and E18<=N give 964N >= 482+482 E18.
assert C[0]==1824629 and min(C[2:])>1824629 and 1824298+482>1824629
assert 13*2399-30223==964
fee=lambda f,h:292*(comb(f,2)-h)-18600*f
assert min(fee(f,5*f//2)for f in range(30))==-441872
assert fee(30,44)==-443828 and fee(31,33)==-450456
for K,f,c,goal in [(1824629,31,33,573),(1824629,30,44,576)]:
    assert (goal-1)*2399<K+fee(f,c)<=goal*2399
slack=573*2399-1824629+450456
assert slack==454 and slack<482 and slack//292==1
assert min(C[2:]+[1824298+964])>1824629+slack
assert (573*2399+450456-1812323)//964==13
print('PASS: T+13N>=573; at equality F=31, e=0, E18=0, h>=32, N in 1..13.')

