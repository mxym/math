"""Verify the new empty-site cases, using the published integer tip table generator."""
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
    for d,f in [(old,'tip'),(here,'charges')]:
        run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(d/(f+'.cpp')),'-o',str(p/f)],check=True)
    data=run([p/'tip'],check=True,stdout=-1).stdout
    assert len(data.splitlines())==2523
    q=run([p/'charges'],input=data,stdout=-1,check=True).stdout
    a,b=map(int,q.split())
    assert (a,b)==(-405510,-241777218)
def price(cost,scale):
    return 2354099-((-cost)//(4*scale))
J=[1775675,price(98*a+24273*8+204359*14,16)]
for e in range(2,100):
    singleton=22 if e==2 else 0
    J.append(price((99-e)*b+31259811*max(0,9-e)+6749416*singleton,10000))
assert J[:4]==[1775675,1780900,1776972,1778523] and min(J[3:])==J[3]
def fee(f,h):return 292*(comb(f,2)-h)-18600*f
assert min(fee(f,min(comb(f,2),46 if f==31 else 5*f//2)) for f in range(32))==-454252
assert fee(32,30)==-459128
assert all(a-459128>2399*b for a,b in zip(J,[548,550]+[549]*98))
assert J[0]-454252>2399*549
assert 2399*549-(J[0]-459128)==504<584
print("PASS: without 018, T >= 549, and T >= 550 with an empty station.")

