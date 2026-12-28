"""Independent original-221 proof of the integer gap on the S4/E0/Z6 slice."""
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
    R['prism042']=R['rawedgebase']-1917*o+4*(ar['C339']-231*o-22*ar['C222'])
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
    S=ar['C123']-99*o;E=693*R['atom770'];Lnat=ar['C339']-231*o-22*ar['C222'];Wnat=ar['C028']/2-6*S+E
    K['C222zero']=ar['C222']
    I=98406*R['atom1023']; J1=49896*R['atom1823']; th=693*R['atom3803']; Z=Lnat-S-E
    R['nativeLeft']=Z; R['nativeIndP']=Z-I; K['nativePosEdgeIdentity']=J1-S-E+th
    R['prismPhysical339']=R['prism042']-4*Lnat+4*I+S+E-th
    R['dt/9edge']=6*(R['prism042']-4*Lnat)-324*o+9*(2772*o-g)+24*I+12*E
    R['dt/9one']=6*(R['prism042']-4*Lnat)-324*o+9*(2772*o-g)+24*I+6*J1
    K['nativeNonadjDouble']=8316*R['atom3084']-Z+I
    R['GlobalS4']=4*o-S
    wf=Wnat-ar['G014']/2
    targets={'cost37':(-(37*S+6*Z+5*E),-182,87,49),'cost6':(-(6*S+Z+E),-31,84,52)}
    lookup={(4,4,2):(326,-327,80,56,79,57),(3,2,10):(331,-332,79,57,79,57),(2,2,16):(338,-340,76,60,80,56),(1,0,24):(343,-345,78,58,81,55),(0,0,30):(351,-352,84,52,80,56)}
    for (s0,e0,z0),(fl,fh,il,el,ih,eh) in lookup.items():
        prefix='S%dE%dZ%d'%(s0,e0,z0)
        targets[prefix+'lo']=(wf,fl,il,el);targets[prefix+'hi']=(-wf,fh,ih,eh)
    import re
    from itertools import chain
    data=json.loads(gzip.decompress(base64.b64decode(b''.join((here/('prices.%d.b64'%i)).read_bytes()for i in (0,1,2)))))
    assert set(targets)==set(data)
    bank={}
    for name,(obj,fl,ni,ne) in targets.items():
        R['stationCap']=141*o-D
        mm=re.match(r'^S([0-9]+)E([0-9]+)Z([0-9]+)',name)
        for key in ('sliceS','sliceE','sliceZ'):K.pop(key,None)
        if mm:
            sx,ex,zx=map(int,mm.groups());K.update(sliceS=S-sx*o,sliceE=E-ex*o,sliceZ=Z-zx*o)
        cc=data[name];si=cc['i'];se=cc['e'];rhs=F(cc['v']);tot=0*o
        assert len(si)==len(dict(si))==ni and len(se)==len(dict(se))==ne
        for k,s in si:
            w=F(s);assert w>0
            assert k!='fivegate'
            if k.startswith('cone/'):v=atoms(cone[k])
            elif k.startswith('fan/i:'):v=atoms(fan[k[4:]])
            elif k.startswith('allfourth/'):v=atoms(jrows[k][0])
            else:
                assert k.startswith(('atom',"('triWminusC'","['color'","new10/","bpos/","bcap/","zeroPay/")) or k in ('121all','123price','FanoCoc','Psi','prism042','U','E228bound','E022bound','b4plusg',"nonneg('W', (0, 22, -1))",'tenFano','true123edge','V','E0','ecorr','branch312','stationCap','s14','psicap','thcap','edgeMax','edgeMin','units','lc','nativeLeft','nativeIndP','prismPhysical339','dt/9edge','dt/9one','GlobalS4'),k
                v=R[k]
            tot+=w*v
        for k,s in se:
            assert k.startswith("['color'") or k in ('abs18','absT','eqpsi','C222zero','nativePosEdgeIdentity','sliceS','sliceE','sliceZ','nativeNonadjDouble'),k
            w=F(s);assert w;tot+=w*K[k]
        assert (rhs==0 if name=="psi" else fl<rhs<fl+1) and tot==obj-rhs*o and len(tot)==221
        bank[name]=(rhs,F(dict(si).get('stationCap','0')),F(dict(si).get('U','0')),F(dict(si).get('tenFano','0')))
        print('PASS',name,'rational price',rhs,ni,ne,'terms; all 221 entries exact')
    remain=[]
    for sx in range(5):
        for ex in range(0,sx+1,2):
            zz=30-6*sx-ex
            if 37*sx+6*zz+5*ex>181:continue
            base='S%dE%dZ%d'%(sx,ex,zz)
            lo=bank[base+'lo'][0];hi=-bank[base+'hi'][0]
            assert lo<=hi
            vals=list(range(-(-lo//1),hi//1+1))
            if vals:remain.append((sx,ex,zz,vals))
    assert remain==[(1,0,24,[344]),(2,2,16,[339])]
    print('PASS both supports, top plane 6S+E+Z=30:',remain,'only')
if __name__=='__main__':main()

