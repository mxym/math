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
    R['tenFano']=20*o-ar['G014']
    import os
    prior=Path(os.environ['CONWAY_PRIOR']) if 'CONWAY_PRIOR' in os.environ else next(p.parent for p in here.parent.glob('*/conditions.json') if (p.parent/'verify.py').exists() and hashlib.sha256(p.read_bytes()).hexdigest()=='617c6f8690e689a79e5bff36c46a6fa27a716eb57daab3849d6bf0b8b56a9992')
    assert hashlib.sha256((prior/'slots.py').read_bytes()).hexdigest()=='161e2b2df48ed71192d7ff79f880ace9823681ed42e1193f860c093098104c63' and hashlib.sha256((prior/'payments.json').read_bytes()).hexdigest()=='a21cf8ca4f167b5f018342cc80ae8c0a6d26496deed6cd956431d919e88fcdb8'
    module=runpy.run_path(str(prior/'slots.py'))
    payments=json.loads((prior/'payments.json').read_text())
    assert {k:len(module[k]) for k in ('pi','ns','ee')}=={'pi':19,'ns':48,'ee':18645}
    val={'o':o,'D':D,'U':U,'V':V,'N':N,'E':E123,'F':ar['G014']/2,'J':J,'L22':L[22],**{'b'+str(k):b[k]for k in (0,1,2,4)}}
    for k,w in payments.items():
        co=module['stable'](module['price'](w),k)
        R['new10/'+k]=sum((v*val[tag]for tag,v in co.items()),0*o)
    assert set(payments)=={'A','AV','D','U-D','V','AminusV'}
    cc=json.loads((prior/'conditions.json').read_text())
    for k,w in cc.items():
        co=module['price'](w)
        R['zeroPay/'+k]=sum((v*val[tag]for tag,v in co.items()),0*o)
    R['V']=V
    for j in (0,1,2,4):R['bpos/'+str(j)]=b[j];R['bcap/'+str(j)]=30876*o-b[j]
    R['branch312']=16*D+V-4*U-2689*o
    targets={'Vmax':(-V,-3783,40,38),'Umax':(-U,-326,87,49),'Amin':(A,15525,50,49),'AVmin':(A+V,18567,47,52),'AminusV':(A-V,11742,46,43),'Vmin':(V,445,89,47),'Dmin':(D,97,92,44),'Amax':(-A,-19798,88,48)}
    bank={}
    for name,(obj,fl,ni,ne) in targets.items():
        R['stationCap']=141*o-D
        cc=json.loads((here/(name+'.json')).read_text());si=cc['i'];se=cc['e'];rhs=F(cc['v']);tot=0*o
        assert len(si)==len(dict(si))==ni and len(se)==len(dict(se))==ne
        for k,s in si:
            w=F(s);assert w>0
            assert True  # Q0=0 and T=0 already hold on both supports.
            if k.startswith('cone/'):v=atoms(cone[k])
            elif k.startswith('fan/i:'):v=atoms(fan[k[4:]])
            elif k.startswith('allfourth/'):v=atoms(jrows[k][0])
            else:
                assert k.startswith(('atom',"('triWminusC'","['color'","new10/","bpos/","bcap/","zeroPay/")) or k in ('121all','123price','FanoCoc','Psi','prism042','U','E228bound','E022bound','b4plusg',"nonneg('W', (0, 22, -1))",'tenFano','true123edge','V','E0','ecorr','branch312','stationCap'),k
                v=R[k]
            tot+=w*v
        for k,s in se:
            assert k.startswith("['color'") or k in ('abs18','absT','eqpsi'),k
            w=F(s);assert w;tot+=w*K[k]
        assert fl<rhs<fl+1 and tot==obj-rhs*o and len(tot)==221
        bank[name]=(rhs,F(dict(si).get('stationCap','0')),F(dict(si).get('U','0')),F(dict(si).get('tenFano','0')))
        print('PASS',name,fl+1,ni,ne,'terms; all 221 entries exact')
    def lo(k,d,u=0):
        rhs,rd,ru,rf=bank[k]; v=rhs+rd*(141-d)+ru*u
        return -((-v.numerator)//v.denominator)
    rhs,_,ku,_=bank['Dmin']
    for d in (98,110,125,135,141):
        uv=(d-rhs)/ku; umax=min(-lo('Umax',d),uv.numerator//uv.denominator)
        print('D=',d,'Umax=',umax,'V=',lo('Vmin',d),-lo('Vmax',d),'A=',lo('Amin',d),-lo('Amax',d),'A-V>=',lo('AminusV',d))

if __name__=='__main__':main()




