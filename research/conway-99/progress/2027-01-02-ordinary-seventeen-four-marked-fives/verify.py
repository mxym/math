"""Zhang, Yongxian. Coherent 17: the marked positive five-sites of (5,23)."""
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import sys

src = (Path(sys.argv[1]) if len(sys.argv) > 1 else
       Path(__file__).resolve().parent.parent / "2027-01-02-ordinary-seventeen-triply-covered")
def read(name, digest):
    data = (src / name).read_bytes()
    assert sha256(data).hexdigest() == digest
    return data

read("geometry.py", "365ab5a63c6ea23b2f1c2ae0f3be4e7b159f94152276857c0eb319544b1014c3")
sys.path.insert(0, str(src.resolve()))
from geometry import data, total, glob, row, tar, dot
receipt = json.loads(read("marks.json", "566791e5287c6791ff37165c52124b8dbaa736a47d4fed9dc3501902f84f7b35"))
cut = (5, 23)
rounds, = [z[1] for z in receipt if tuple(z[0]) == cut]
domain, flags = data(cut)
domain = set(domain)
tests = 0
for batch in rounds:
    remove = set()
    for x, price in batch:
        x = tuple(x)
        assert x in domain and x not in remove and all(type(t) is int for t in price)
        goal = tuple(a-b for a,b in zip(total(cut), glob(x), strict=True)) + tar(cut, x)
        assert dot(price, goal) < 0
        for y in domain:
            for h,l in flags(x,y):
                assert dot(price, glob(y) + row(x,y,h,l)) >= 0
                tests += 1
        remove.add(x)
    domain -= remove

assert len(domain) == 20
assert {m for m,d,e in domain if e == 1 and m+6-d == 1} == {0,1,2,5}
assert 6*5 == 75+(5**2-5*23)//2 == 30
pos, neg = (30+23-25)//2, (30-23+25)//2
assert (pos,neg) == (14,16)
assert 5-3+3-5 == 0
print("rooted flags", tests, "surviving marked-side loads 0,1,2,5")

mass = 17*8
sq = mass + 2*comb(17,2)
pc, nc = [(sq-5*mass+6*n)//2 for n in (52,47)]
lo = mass-3*(47-neg)-nc
assert (mass,sq,pc,nc,lo) == (136,408,20,5,38)
assert [a for a in range(pos+1) if 3*a <= pc and 28+3*a >= lo] == [4,5,6]
assert 3*4-3*2+3 > 8 and 2*4-2+2 == 8
def balance(n,a):
    q,r = divmod(n,a)
    return a*comb(q,2)+q*r
survive = []
for a in (4,5,6):
    for u in range(5*a-17, comb(a,2)+1):
        cap = 38+comb(u,2)-balance(2*u,a)
        if a > 4:
            print("a,u,required,cap",a,u,6*u,cap)
        if 6*u <= cap:
            survive.append((a,u))
assert survive == [(4,3),(4,4),(4,5),(4,6),(5,8)]
assert 38+comb(8,2)-balance(16,5) == 48
assert [r for r in range(9) if r == 1+comb(r,2)] == [1,2]
assert 8*(8+16-10) == 112 < mass-(28+3*5)+2*(48-38) == 113
for k in (38,39,40):
    assert nc-(mass-k-3*(47-neg)) == k-38
    assert (40-k)+(k-38) == 2
assert (10+6,2*10+3*6,26+5,3*26+4*5) == (16,38,31,98)
print("PASS exactly four marked positive five-sites; repeated labels 3..6; marked mass 38..40")
