"""Exact three original-221 prices and Fano incidence arithmetic; Python standard library."""
import base64,gzip,hashlib,json,runpy,sys
from fractions import Fraction as F
from pathlib import Path
here=Path(__file__).resolve().parent
def files():
    base=here.parent
    if len(sys.argv)==6:
        loader,archive,small,replay,joint=map(Path,sys.argv[1:])
        return loader,archive.read_bytes(),small,replay,joint
    assert len(sys.argv)==1
    dat=base/'2026-12-23-rank38-four-family-overlap-2986'
    archive=base64.b64decode(b''.join((dat/('rank38-four-families.zip.b64.%02d'%i)).read_bytes() for i in range(13)))
    return (base/'2026-12-27-rank38-no230-uniform-15029/verify.py',archive,
            base/'2026-12-24-rank38-global-small-shelf-prices/verify.py',
            base/'2026-12-21-rank38-six-type-convex/replay.tar.gz',
            base/'2026-12-26-rank38-fourth-angle-five/joint.b64')
def main():
    loader,archive,small,replay,joint=files()
    assert hashlib.sha256(loader.read_bytes()).hexdigest()=='654d8e1a92730edb55fcee0f28e639e575069bb0bd07834d5245eb5b6adb6c60'
    R,K,ar,D,vs,L,o,b,fan,old,jrows,atoms=runpy.run_path(str(loader))['verify'](archive,small.read_bytes(),replay.read_bytes(),joint.read_bytes(),{})
    # We use only the source reconstruction, NOT the no-230 branch function check().
    assert len(o)==221
    cone={'cone/'+json.dumps(tag[1],separators=(',',':')):d for proof in old for tag,d,_ in proof['i'] if tag[0]=='cone'}
    U=344*ar['U228'];V=344*ar['U230'];A=344*ar['U125'];g=ar['G121']
    J=693*344*R['atom471'];E123=693*(344*R['atom769']-343*R['atom770']);E024=693*344*R['atom474']
    R['prism042']=R['rawedgebase']-1739*o+4*(ar['C339']-231*o-22*ar['C222'])
    R['b4plusg']=L[24]+1386*o-g-b[4]
    N=ar['G123']-99*o-7*ar['G014']
    R['true123edge']=N-E123
    # These two previously valid rows apply without assuming the absence of 230.
    R['U']=U
    R['E228bound']=U-693*344*R['atom468']
    R['E022bound']=4*L[22]-J
    R['pair/stock022/3']=V+33*L[22]-F(7,4)*J+U+2*b[4]-168*D+24948*o
    R['stable/U-D']=2220471*o-10000*D+202*N+42*ar['G014']/2+202*U+24*J+14*b[4]
    R['stable/AminusV']=2289388*o-10000*D+720*N+E123+360*U
    # Recompute, rather than assume, the two physical cuts just used.
    module=runpy.run_path(str(here/'slots.py'))
    payments=json.loads((here/'payments.json').read_text())
    assert {k:len(module[k])for k in ('pi','ns','ee')}=={'pi':19,'ns':48,'ee':18645}
    val={'o':o,'D':D,'U':U,'V':V,'N':N,'E':E123,'F':ar['G014']/2,'J':J,'L22':L[22],**{'b'+str(k):b[k]for k in (0,1,2,4)}}
    for k,w in payments.items():
        co=module['stable'](module['price'](w),k)
        assert sum((v*val[tag]for tag,v in co.items()),0*o)==R['stable/'+k]
    assert len(payments)==2
    table=json.loads((here/'prices.json').read_text())
    targets={'Dmax':(-D,-252,45,53),'Vmax':(-V,-8900,50,50),'Amin':(A,9405,44,54),'AVmin':(A+V,16287,49,43),'AminusV':(A-V,770,41,57)}
    assert set(targets)==set(table)
    for name,(obj,fl,ni,ne)in targets.items():
        cc=table[name];si=cc['i'];se=cc['e'];rhs=F(cc['v']);tot=0*o
        assert len(si)==len(dict(si))==ni and len(se)==len(dict(se))==ne
        for k,s in si:
            w=F(s);assert w>0
            if k.startswith('cone/'):v=atoms(cone[k])
            elif k.startswith('fan/i:'):v=atoms(fan[k[4:]])
            elif k.startswith('allfourth/'):v=atoms(jrows[k][0])
            else:
                assert k.startswith(('atom',"('triWminusC'","['color'")) or k in ('121all','123price','Fano112','FanoCoc','Psi','prism042','true123edge','U','E228bound','E022bound','pair/stock022/3','b4plusg',"nonneg('C', (-4, 46, 1))",'stable/U-D','stable/AminusV'),k
                v=R[k]
            tot+=w*v
        for k,s in se:
            assert k.startswith("['color'") or k in ('abs18','absT','eqpsi'),k
            w=F(s);assert w;tot+=w*K[k]
        assert fl<rhs<fl+1 and tot==obj-rhs*o and len(tot)==221
        print('PASS',name,float(rhs),ni,ne,'terms, all original 221 coefficients exact')
if __name__=='__main__':main()

