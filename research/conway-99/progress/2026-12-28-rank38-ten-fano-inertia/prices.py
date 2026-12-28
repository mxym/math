"""Exact finite-dimensional and original-221 certificate; Zhang, Yongxian."""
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
    R['tenFano']=20*o-ar['G014']
    module=runpy.run_path(str(here/'slots.py'))
    payments=json.loads((here/'payments.json').read_text())
    assert {k:len(module[k]) for k in ('pi','ns','ee')}=={'pi':19,'ns':48,'ee':18645}
    val={'o':o,'D':D,'U':U,'V':V,'N':N,'E':E123,'F':ar['G014']/2,'J':J,'L22':L[22],**{'b'+str(k):b[k]for k in (0,1,2,4)}}
    for k,w in payments.items():
        co=module['price'](w)
        R['fit/'+k]=sum((v*val[tag]for tag,v in co.items()),0*o)
    assert set(payments)=={'Dmax154','Vmax154'}
    R['capquad']=258*D-2*sum(b[i]for i in (0,1,2,4))
    R["degree2/(10, 4, 'K2')"]=6*b[0]+3*b[1]+7*U+b[2]+6*b[4]+5*N+9*E123+21*ar['G014']-32*10*D+693*55*o-88*4*D+4158*10*o
    S=256*D+2*b[1]+8*b[2]+32*b[4]
    targets={'Dmax172':(-D,-236,144,172),'Vmax154':(-V,-8157,136,154),'Amin154':(A,10179,136,154)}
    for name,(obj,fl,t,q) in targets.items():
        R['inertia'+str(t)]=S-32*t*D+44*t*t*o-(t-14)**2*(D-(44+q)*o)
        cc=json.loads((here/(name+'.json')).read_text());si=cc['i'];se=cc['e'];rhs=F(cc['v']);tot=0*o
        assert len(si)==len(dict(si)) and len(se)==len(dict(se))
        for k,s in si:
            w=F(s);assert w>0
            if k.startswith('cone/'):v=atoms(cone[k])
            elif k.startswith('fan/i:'):v=atoms(fan[k[4:]])
            elif k.startswith('allfourth/'):v=atoms(jrows[k][0])
            else:
                assert k.startswith(('atom',"('triWminusC'","['color'","fit/","inertia")) or k in ('121all','123price','FanoCoc','Psi','prism042','U','E228bound','E022bound','b4plusg','capquad','true123edge','new/nonneg0','new/nonneg1',"degree2/(10, 4, 'K2')",'tenFano'),k
                v=R[k]
            tot+=w*v
        for k,s in se:
            assert k.startswith("['color'") or k in ('abs18','absT','eqpsi'),k
            w=F(s);assert w;tot+=w*K[k]
        assert fl<rhs<fl+1 and tot==obj-rhs*o and len(tot)==221
        print('PASS',name,float(rhs),len(si),len(se),'all 221 entries exact')
if __name__=='__main__':main()
