"""Verify the uncovered-diagonal cut, using the published integer tip table generator."""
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
    for d,f in [(old,'tip'),(here,'front')]:
        run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(d/(f+'.cpp')),'-o',str(p/f)],check=True)
    data=run([p/'tip'],check=True,stdout=-1).stdout
    assert len(data.splitlines())==2523
    raw=run([p/'front'],input=data,stdout=-1,check=True).stdout
    rows=[tuple(map(int,s.split()))for s in raw.splitlines()]
    assert all(len(r)==4 and r[-1]>=0 for r in rows)
    def ranges(m):
        r=[(u,z,w)for i,u,z,w in rows if i==m]
        return max(u for u,z,w in r),min(z for u,z,w in r),max(z for u,z,w in r),min(w for u,z,w in r)
    table={m:ranges(m)for m in sorted({t[0]for t in rows})}
    print(len(rows), table)
    assert set(table)=={1,18,19,22,23}
    assert table[1][:3]==(77,32,36)
    assert table[22][:3]==(7,7,14) and table[23][:3]==(4,0,9)
    assert table[18][3]==10292353 and table[19][3]==13223344
    assert all(table[i][0]<=17 and table[i][2]<=17 for i in (18,19))
limit=40000*(2399*549+459128-2354099)+90*236155305+9*209223530
assert 2*10292353>limit==20189220 and 26931775>limit
for a in range(91):
    for c in (0,1):
        if (2268-22*a-4*c)%16:continue
        if 63*a-23*(90-a)-22*9>0:continue
        if 71*a-5*(90-a)+6*9+12*c<0:continue
        assert a*(78-a)>4*90+7*9+17
print("PASS: the uncovered-diagonal cut excludes T=549 without 018.")

