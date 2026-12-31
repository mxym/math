"""Verify the global diagonal price, using the published integer tip table generator."""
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
    r=run([p/'charge'],input=data,stdout=-1,check=True)
    q=list(map(int,r.stdout.split()))
    assert q==[-233837557,-300390711,-340520722,-391635294,-250162126]
def K(t):return 2354099-((-t)//40000)
regs=[(0,8,17503671,949435,0),(9,18,35488593,8307574,800000000),
      (19,48,2257600,12249802,800000000),(49,99,58347353,14582647,0)]
for a in range(100):
    assert sum(l<=a<=r for l,r,*_ in regs)==1
    for l,r,*_ in regs:
        if l<=a<=r:assert a*(a-1)<=(l+r-1)*a-l*r
noempty=[K(99*c+9*t+l*r*u+l*v)for c,(l,r,t,u,v)in zip(q,regs)]
assert noempty==[1779290,1832263,2171114,3166441]
twice=K(97*q[-1]+7*13408850+22*88771339)
assert twice==1798627
larger=[K((99-e)*(-241777218)+31259811*max(0,9-e)+6749416*(24 if e==3 else 0))for e in range(3,100)]
print('no empty',noempty,'two',twice,'three or more',min(larger))
assert min(larger)>1780900
assert 1779290-459128>550*2399 and 1779290-454252>551*2399
assert 2399*551-1779290+459128==1687<292*6
assert 2399*551-1780900+459128==77<292
assert min(twice,*larger)-459128>551*2399
print('PASS: T>=551 without 018; T=551 forces F=32 and h>=25.')

