"""No solver: replay all-grid arithmetic and transfer eight old rational certificates."""
import hashlib,io,itertools,json,sys,tarfile,types
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
def main():
    here=Path(__file__).resolve().parent
    base=Path(sys.argv[1])if len(sys.argv)>1 else here.parents[2]/'theory-2026-12-13/conway-99/endpoint63-at-most-one-six-line/conway99-six-v1.tar.gz'
    data=base.read_bytes();assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()=='595d1828c4e9d6c3641ac2096b2680a753a2c0b7'
    source=tarfile.open(fileobj=io.BytesIO(data)).extractfile('conway99-six/pairs.py').read()
    assert hashlib.sha256(source.replace(b'\r\n',b'\n')).hexdigest()=='c6e47bb2c9b8aedbc28cad1563f2c8bbcfc236c90255138ca792c0ca1e90466b'
    ag=types.ModuleType('prior_two_family');exec(compile(source,'pinned_pairs.py','exec'),ag.__dict__)
    Q=((0,2),(0,3),(0,4),(1,2),(1,3),(1,4))
    shapes=[Q+((0,5),(1,6)),Q+((2,5),(3,5),(4,5)),Q+((0,5),(1,6),(5,6))]
    bad={frozenset(tuple(sorted((p[i],p[j])))for i,j in E)for p in itertools.permutations(range(7))for E in shapes}
    keep=[]
    for i,(z,c) in enumerate(ag.universe):
        if c.get('KF'):continue
        if z[0]=='p' and frozenset(z[2])in bad:continue
        if z[0]=='g'and z[1].count(1)+z[2].count(1)==2 and z[3]:continue
        keep.append(i)
    assert len(ag.universe)==27750 and len(keep)==24594 and all(c.get('nh',0)>=0 for z,c in ag.universe)
    both=[]
    for G in (63,62):
        b,sg,C=ag.model(G); ix=b.index(-G); assert sg[ix] and b.count(-G)==1
        b[ix]=G
        if G==63:sg[ix]=False
        for c in C:
            if ix in c:c[ix]=-c[ix]
        jb=len(b);b+=[0];sg+=[True]
        if G==63:
            b +=[0,0,423,12,420];sg +=[False,True,True,True,True]
        y=json.loads((here/('G%d.json'%G)).read_text());sc,Y,wmin,wrhs=y
        assert len(Y)==len(b) and all(type(k)is int for k in Y) and all(k>=0 for k,m in zip(Y,sg)if m)
        assert 0<sc and type(sc)is int
        lo=None
        for i in keep:
            z,c=ag.universe[i];row=C[i]; a=z[1]
            t=sum(a)+sum(z[2]) if z[0]=='g'else 0
            j=a.count(6)+z[2].count(6) if z[0]=='g'else 0
            row[jb]=6*(t-16)+14*j if j else 0
            if G==63:
                row[jb+1]=a.count(6)if z[0]=='p'else 0
                row[jb+2]=j*(j-1)
                row[jb+3]=a.count(1)+3*a.count(0)if z[0]=='p'else 0
                row[jb+4]=a.count(0)if z[0]=='p'else 0
                row[jb+5]=a.count(0)+a.count(1)if z[0]=='p'else 0
            cost=sum(Y[j]*v for j,v in row.items())-sc*(t-12*(z[0]=="g"))
            lo=cost if lo is None else min(lo,cost)
        assert lo==wmin>=0
        rhs=sum(d*v for d,v in zip(b,Y));assert rhs==wrhs
        even=2*(rhs//(2*sc));print('PASS G',G,'rows',len(b),'columns',len(keep),'min surplus',lo,'RHS',rhs,'scale',sc,'even bound',even)
        both.append(even)
    assert both==[74,98]
    # l = 3696-P-2Dg-2b2+H3, P-6G=b1+2b2 and b1>=2v.
    # Thus b1>=2v + (P mod 2). Check the maximal P contribution exactly.
    assert max(2*p-p%2 for p in range(840))==1677
    assert [3696-1677-i for i in both]==[1945,1921]
    ref=Path(sys.argv[2]) if len(sys.argv)>2 else here.parent/'2026-12-26-rank38-global-024-026-337-prices'/'certificates.json'
    receipts=[[[200,1],"4168792612022403703712827179/7025893738030311714878803",["newNeg16","91219158617926448758023/7025893738030311714878803"]],[[350,25],"941315499723217653696046267462328/974344768543832342615290166097",["newNeg8","10660392093149904779531404344/324781589514610780871763388699"]],[[100,30],"3524679128831465127348508681050228019200/5680094223709735314393328072683900187",["newNeg16","119337146356777910590193363298355200/5680094223709735314393328072683900187"]]]
    src=json.loads(ref.read_text())
    assert [[p,z['value'],*[r[1:] for r in z['rows']if r[1].startswith('newNeg')]] for p,z in src]==receipts
    out=[]
    for q,v,row in receipts:
        s=F(v)+(1921-949)*F(row[1]);out.append(-(-s//1))
    print('PASS universal literal042 >=1921, >=1945 at G=63; three unconditional-rank38 prices',out)
if __name__=='__main__':main()

