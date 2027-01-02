"""Integer certificates for the grid degree-square sum. No LP solver."""
import hashlib
import io
from itertools import combinations, permutations
import json
from pathlib import Path
import sys
import tarfile
import types

if not __debug__:
    raise RuntimeError("assertions required")
here = Path(__file__).resolve().parent
prior = (here.parents[2] / "theory-2026-12-13/conway-99" /
         "endpoint63-at-most-one-six-line/conway99-six-v1.tar.gz")
data = (Path(sys.argv[1]) if len(sys.argv) > 1 else prior).read_bytes()
assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == '595d1828c4e9d6c3641ac2096b2680a753a2c0b7'
with tarfile.open(fileobj=io.BytesIO(data)) as a:
    src = a.extractfile("conway99-six/pairs.py").read().replace(b'\r\n', b'\n')
assert hashlib.sha256(src).hexdigest() == 'c6e47bb2c9b8aedbc28cad1563f2c8bbcfc236c90255138ca792c0ca1e90466b'

core = tuple((i,j) for i in (0,1) for j in (2,3,4))
shapes = [core+t for t in (((0,5),(1,6)), ((2,5),(3,5),(4,5)), ((0,5),(1,6),(5,6)))]
bad = {frozenset(tuple(sorted((p[i],p[j]))) for i,j in E)
       for p in permutations(range(7)) for E in shapes}

def make(heavy):
    code = src
    if heavy:
        # Only change target membership, including the two marker letters.
        for old,new,n in [(b"high=(3,4,6)", b"high=(4,6)", 1),
                          (b"e==2 else 5", b"e not in high else 5", 1),
                          (b"e>=3", b"e in high", 2),
                          (b"d>=3", b"d in high", 3)]:
            assert code.count(old) == n
            code = code.replace(old, new)
    m = types.ModuleType("pinned")
    exec(compile(code, "pinned_pairs.py", "exec"), m.__dict__)
    assert len(m.universe) == (13919 if heavy else 27750)
    return m

def eligible(z,c):
    if c.get('KF'): return False
    if z[0]=='p': return frozenset(z[2]) not in bad
    if z[0]=='g': return not (z[1].count(1)+z[2].count(1)==2 and z[3])
    return True

def price(m,G,Y):
    b,sg,C=m.model(G)
    assert len(b)==len(Y) and b[:4]==[0,0,-G,99] and sg[:4]==[True,True,True,False]
    assert all(v>=0 for v,upper in zip(Y,sg) if upper)
    b[2]=G   # at most G, in both runs
    common=[];other=[]
    for (z,c),a in zip(m.universe,C):
        if not eligible(z,c): continue
        assert a.get(2,0)==-int(z[0]=='g') and c.get('nh',0)>=0
        assert a.get(1,0)==c.get('all',0)-2*G*c.get('nh',0)
        a[2]=-a.get(2,0)
        if z[0]=='p':
            E=set(z[2]); hits={e:0 for e in E}
            for T in combinations(range(7),3):
                es=list(combinations(T,2))
                if all(e in E for e in es):
                    for e in es: hits[e]+=1
            tau=sum(hits.values())//3
            over=sum(max(0,v-1) for v in hits.values())
            # Replace 3*tau by 2*tau + over; the marked-grid term is below.
            a[1]=a.get(1,0)+2*(tau-over)
        if z[0]=='g':
            h=sum(x in m.high for x in z[1]+z[2])
            assert not z[3] or h<=3
            a[1]=a.get(1,0)-2*len(z[3])*int(h==3)
        cost=sum(Y[i]*v for i,v in a.items())
        if z[0] in ('p','g'): common.append((z,cost))
        else: other.append(cost)
    return common,other,sum(x*y for x,y in zip(b,Y))

A=make(False); B=make(True)
for G in (62,63):
    scale,y,want_min,want_rhs=json.loads((here/('dual%d.json'%G)).read_bytes())
    assert len(y)==2156 and type(scale) is int and scale>0 and all(type(t) is int for t in y)
    qa,ra,ca=price(A,G,y[:1090]); qb,rb,cb=price(B,G,y[1090:2153])
    assert len(qa)+len(ra)==24594
    assert len(qa)==len(qb) and len(qa)+len(ra)+len(rb)==32721
    tariff,six,priv=y[-3:]
    assert tariff>=0 and priv>=0 and (G==63 or six==priv==0)
    scores=ra+rb
    for (z,x),(w,t) in zip(qa,qb):
        assert z==w
        deg=z[1]
        if z[0]=='p':
            x+=six*deg.count(6)+priv*(deg.count(1)+2*deg.count(0))
        else:
            deg=deg+z[2]
            if 6 in deg: x+=tariff*(6*(sum(deg)-16)+14*deg.count(6))
            x-=scale*sum(deg)
        scores.append(x+t)
    lo=min(scores); rhs=ca+cb+420*priv
    assert lo==want_min and rhs==want_rhs
    bound=rhs-min(0,lo)*(99+G+2*(2*231+6*G))
    even=2*(bound//(2*scale))
    print('G cap', G,'columns',len(scores),'minimum',lo,'RHS',rhs,'padded',bound,'scale',scale,'even',even)
    assert even==(826 if G==62 else 828)
print('PASS: sum of squared grid degrees <= 828; <= 826 below 63 grids')
