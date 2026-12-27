from itertools import combinations_with_replacement as cwr
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import json, sys

def local():
    shapes=list(cwr(range(1,5),3)); cells=[]
    for a in shapes:
        for b in shapes:
            m=a.count(1);n=b.count(1)
            if (not m and n!=3) or (not n and m!=3):continue
            if m+n==2 and 4 in a and 4 in b:continue
            cells.append(sum(a+b)-6)
    assert max(cells)==10
    assert max(sum(d-1 for d in (6,6,x,y,z,t)) for x,y,z,t in [(1,1,1,1)])==10
    assert 30+(22-12)+3*2==46 and 60-46==14
    print('local ordinary sorted grid signatures',len(cells),'maximum excess',max(cells),'six-line deficit',14)

def physical():
    best=(99999,);restricted=(99999,)
    for g in range(64):
        for p in range(6*g,840):
            h=3696-p-10*g-2*((p-6*g)//2)
            best=min(best,(h,g,p))
            if p-6*g<=148: restricted=min(restricted,(h,g,p))
    assert best==(1767,63,839) and restricted==(2392,63,526)
    assert 3696-16*63==2688 and 2688-4*74==2392
    print('exact scalar minima',best,restricted,'(relaxed corners, not candidate existence)')

receipts=[[[200,1],"4168792612022403703712827179/7025893738030311714878803",["newNeg16","91219158617926448758023/7025893738030311714878803"]],[[350,25],"941315499723217653696046267462328/974344768543832342615290166097",["newNeg8","10660392093149904779531404344/324781589514610780871763388699"]],[[100,30],"3524679128831465127348508681050228019200/5680094223709735314393328072683900187",["newNeg16","119337146356777910590193363298355200/5680094223709735314393328072683900187"]]]
def cover():
    if len(sys.argv)>1:
        old=json.loads(Path(sys.argv[1]).read_text())
        out=[[p,z['value'],*[r[1:] for r in z['rows'] if r[1].startswith('newNeg')]] for p,z in old];assert out==receipts
    vals=[F(v)+(1767-949)*F(row[1]) for q,v,row in receipts]
    assert list(map(ceil,vals))==[604,993,638]
    assert 4158+1767==5925 and 4158+2688==6846 and 4158+2392==6550
    print('three transferred 221-cone integer prices',list(map(ceil,vals)))
if __name__=='__main__':local();physical();cover()
