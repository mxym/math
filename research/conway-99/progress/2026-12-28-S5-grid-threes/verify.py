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
    table=[(61,'maxK',-82186184074),(62,'high',8234936455),(62,'four',4132540618),(63,'high',8701863030),(63,'four',5400000000)]
    for G,label,expect in table:
        b,sg,C=ag.model(G); ix=b.index(-G);assert sg[ix] and b.count(-G)==1
        b[ix]=G;sg[ix]=False
        for c in C:
            if ix in c:c[ix]=-c[ix]
        jb=len(b);b += [0,0 if G==61 else -822];sg +=[True,True]
        if G==63:
            b += [0,0,423,12,420];sg += [False,True,True,True,True]
        sc,Y,wmin,wrhs=json.loads((here/(str(G)+label+'.json')).read_text())
        assert sc==100000000 and all(type(k)is int for k in Y) and len(Y)==len(b)
        assert all(x<=0 for x,m in zip(Y,sg)if m)
        lo=None
        for i in keep:
            z,c=ag.universe[i];a=z[1];row=C[i]
            t=sum(a)+sum(z[2]) if z[0]=='g' else 0
            j=a.count(6)+z[2].count(6) if z[0]=='g' else 0
            row[jb]=6*(t-16)+14*j if j else 0;row[jb+1]=-t
            if G==63:
                row[jb+2]=a.count(6)if z[0]=='p'else 0
                row[jb+3]=j*(j-1)
                row[jb+4]=a.count(1)+3*a.count(0)if z[0]=='p'else 0
                row[jb+5]=a.count(0)if z[0]=='p'else 0
                row[jb+6]=a.count(0)+a.count(1)if z[0]=='p'else 0
            if label=='maxK':target=-t
            else:target=sum(h>=(3 if label=='high'else 4) for h in a) if z[0]=='p'else 0
            surplus=sc*target-sum(Y[q]*v for q,v in row.items());lo=surplus if lo is None else min(lo,surplus)
        assert lo==wmin
        # Each represented point/grid/line/matrix/slot object is counted with its physical multiplicity, not its number of dual columns.
        mu=99+G+2*231+6*G
        rhs=sum(x*y for x,y in zip(b,Y))+min(0,lo)*mu
        assert rhs==wrhs==expect
        if label=='maxK':assert 2*((-rhs)//(2*sc))==820
        else:
            n=-(-rhs//(3*sc));assert n=={(62,'high'):28,(62,'four'):14,(63,'high'):30,(63,'four'):18}[G,label]
        print('PASS',G,label,'allowable columns',len(keep),'worst signed error',lo,'exact lower price',F(rhs,sc))
    print('PASS on saturated S5: only 62 or 63 grids; high degree triangles at least 28/14 or 30/18')
if __name__=='__main__':main()

