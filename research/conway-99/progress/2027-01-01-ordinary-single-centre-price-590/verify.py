"""Verify the single-effective-centre tariffs, using the published integer tip table generator."""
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
    domains={5:[0,1,2,3,5,7,99]}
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

assert len(C)==100
assert C[0]==1834825 and min(C[1:])==1850328
assert 4*9640000==964*40000 and 3*9640000==723*40000
assert 13*2399-30223==964
fee=lambda f,h:292*(comb(f,2)-h)-18600*f
assert min(fee(f,5*f//2)for f in range(28))==-419272
assert fee(28,39)==-421812
assert min(C)-421812==589*2399+2
assert min(C)-419272>590*2399
assert min(C[1:])-421812>595*2399
print('PASS: T+13N >= 590; at least 596 with any empty site.')
