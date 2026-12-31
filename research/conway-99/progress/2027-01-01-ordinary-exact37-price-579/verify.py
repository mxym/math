"""Verify the exact-37 price tables, using the published integer tip table generator."""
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
    domains={3:[0,1,2,3,5,99],4:[0,1,2,3,6,7,99],5:[0]}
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
assert len(result[3])==len(result[4])==100
strict=min(result[3])
plain=min(result[4])
assert 18*2140000==963*40000 and len(result[5])==1
joint=min(result[5][0]+1,min(result[4][1:])+964)
print("uniform constants",strict,plain,joint)
assert (strict,plain,joint)==(1845815,1812323,1817903)
fee=lambda f,h:292*(comb(f,2)-h)-18600*f
assert min(fee(f,min(comb(f,2),46 if f==31 else 5*f//2))for f in range(32))==-454252
assert fee(32,30)==-459128
assert strict-459128>578*2399 and strict-454252>580*2399
assert (579*2399-strict+459128)//292==7
assert joint-459128>566*2399 and joint-454252>568*2399
assert (567*2399-joint+459128)//292==4
assert (567*2399-plain+459128)//964==7
assert min(result[4][1:])+1928-459128>567*2399
assert plain+min(fee(f,0)for f in range(9))>55*30223
assert plain+min(fee(f,0)for f in range(7))>56*30223
assert [(56*30223-plain-fee(i,0))//292 for i in (7,8)]==[14,71]
print('PASS: T>=579 if N=0; N>=56 if T=0; T+13N>=567.')
