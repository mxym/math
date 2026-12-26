"""Replay the full 221-coordinate contradiction using published, hash-pinned source rows."""
import ast,base64,gzip,hashlib,io,json,sys,tarfile,types,zipfile
from fractions import Fraction as F
from pathlib import Path
def verify(zdata,base_data,tdata,joint_data,certs):
    assert hashlib.sha256(zdata).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
    assert hashlib.sha256(tdata).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    assert hashlib.sha1(b'blob '+str(len(base_data)).encode()+b'\0'+base_data).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
    arc=zipfile.ZipFile(io.BytesIO(zdata));tab={}
    for fn,h in [('atlas.json.gz','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'),('unres.json.gz','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7')]:
        data=gzip.decompress(arc.read(fn));assert hashlib.sha256(data).hexdigest()==h;tab[fn]=json.loads(data)
    m=types.ModuleType('base');exec(compile(base_data,'pinned_base.py','exec'),m.__dict__)
    m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
    m.read=lambda path,h:tab[path.name]
    R,K,(ar,D,n18,a,b,x,vs,L,o),_=m.cone(Path('.'),0,F(0))
    assert len(o)==221
    B=ar['G337'];g=ar['G121'];L24=L[24];T=L[26]-4*g;S=ar['C123']-99*o;E=693*R['atom770'];U=ar['C028']/2-6*S+E;J=ar['C222'];A=ar['C042']/2;H=L[20]
    th=693*R['atom3803'];ps=295218*R['atom912']-96*S+10*E;r=693*R['atom486']-26*S+6*E+2*th+4*ps
    R['Fano112']=112*o-ar['G014'];R['121all']=2772*o-g;R['FanoCoc']=ar['G222']-ar['G014']
    R['rawedgebase']=A-5107*o-560*S+132*E-14*th-27*ps-1155*J-140*U+3*r
    # These inventory rows all have the whole fourth entry as their domain.
    R['s14']=S-E;R['9cover']=U-2*J+9*o
    R['123price']=16*(16*D+18*n18+2*T+B)-934812*o-40*D-20*T-B-21*(2772*o-g)-24*H-(54*ar['G222']+36*ar['G226']+9*ar['G335']+6*ar['G333']+9*ar['G444'])-F(30,7)*(ar['G123']-99*o)
    R.update(psicap=E-ps,thcap=S+E-2*ps,Psi=ps,edgeMax=10*U-r,edgeMin=r+2*E-2*ps,rawlin=10*U-r-10*(2*J-9*o))
    qq=A-5107*o-560*S+132*E-14*th-27*ps-1155*J
    for k in range(47):
        sq=(2*k+1)*J-k*(k+1)*o;nv=F(5,18)*sq-F(3,2)*J
        R['8phy'+str(k)]=R['mat8'+str(k)]=U-nv
        old=A-5107*o-560*S+187*E-1155*J-110*U-(sq-J)/2-29*nv
        R['newNeg'+str(k)]=old;R['newTheta'+str(k)]=old-14*th+28*E;R['strong'+str(k)]=qq-110*U-(sq-J)/2-29*nv;R['rawh8'+str(k)]=10*U-r-10*nv;R['rawnet'+str(k)]=qq-139*U+F(29,10)*r-(sq-J)/2
    R['ecorr']=4*T-(238392*R['atom478']-12*g)/2;R['esum']=(238392*R['atom478']-12*g)/2
    R['fprice']=R['123price']+F(30,7)*(ar['G123']-99*o)-30*ar['G014'];R['jointF16']=6930*o-6*D-7*ar['G014'];R['E0']=E;R['lc']=S;R['units']=U
    K['abs18']=n18;K['absT']=T;K['eqpsi']=ps-8316*R['atom3090'];K['no018']=n18;K['no026']=T
    R['new/capD433']=433*o-D;R['new/G121cap']=R['cap121']=R['121x24']=1386*o+L24-g;R['new/sid4g']=L24-b[4]
    R['new/wings']=g-618*o;R['positive20']=H-92*o;R['new/DplusL24']=D+L24-112*o
    for j in [0,1,2,4]:R['new/nonneg'+str(j)]=b[j]
    for j in range(55,150,2):
        pair=2*sum(b[i]for i in [0,1,2,4])
        R['new/card'+str(j)]=pair-(2*j-1)*D+j*j*o
        R['new/cardInt'+str(j)]=pair-2*j*D+j*(j+1)*o
        R['new/welch'+str(j)]=44*(256*D+2*b[1]+8*b[2]+32*b[4])-256*(2*j*D-j*j*o)
    R['new/r']=10*U-r;R['new/true/U125']=ar['U125']
    k=[F(v)for v in '1 3/175 -1/42 -1/300 3/175'.split()];R['nativeNo5/3']=D/2+sum((b[j]*k[1+min(j%7,(-j)%7)] for j in b),0*o)+(1-k[3])*ar['C028']/2
    tg={'230':ar['G230'],'D':D,'Dmax':-D,'L24':L24,'L24max':-L24,'226':344*ar['U226'],'125+230':344*(ar['U125']+ar['U230']),'Bmin':B,'Bmax':-B,'g':g}
    I=98406*R['atom1023'];E1=49896*R['atom1823'];N=ar['C123']-99*o
    tg.update(H=-ar['C222'],L=231*o+22*ar['C222']-ar['C339'],nE339=-E1)
    sh=ar['C339']-231*o-22*ar['C222']
    K['Hone']=ar['C222']-o
    K['Hzero']=ar['C222'];R['allcap432']=432*o-D
    tg.update(H0U=ar['C028']/2-6*N+693*R['atom770'],H0B=B,H0g=g,H0L=-sh)
    R.update(H1=o-ar['C222'],L74=74*o-sh,E20=20*o-E1,nativeN11=11*o-N,nativeall74=74*o-(N+I+E1),singles123=N-693*R['atom770'],nativeE1=E1)
    R['nativeI']=I;R['evenE10']=10*o-693*R['atom770']
    K['123 neg matching']=8316*R['atom3090']
    K['339 edge inverse']=N+693*R['atom770']-693*R['atom3803']-E1
    def atoms(dr):return sum((int(c)*R['atom'+str(i)]for i,c in dr.items()if c),0*o)
    with tarfile.open(fileobj=io.BytesIO(tdata),mode='r:gz')as tar:
        load=lambda k:json.loads(gzip.decompress(tar.extractfile('./'+k).read()))
        fan=load('physical-rows.json.gz');old=load('certificates.json.gz')
        raw=load('shells.json.gz')['raw'];assert raw[1023]==['T0','C',[-6,72,2,2,2]] and raw[1823]==['T1','C',[-6,72,2,2,2]]
    assert hashlib.sha1(b'blob '+str(len(joint_data)).encode()+b'\0'+joint_data).hexdigest()=='51aeac8e2ef4ed1591231b8e444a04b2642c9104'
    jrows=json.loads(gzip.decompress(base64.b64decode(joint_data)))
    for fullkey,pf in certs.items():
        face,key=fullkey.split(':');assert face in ('125','230')
        assert face=='230';absence='no125' # legacy price key; no assumption of missing 228
        K[absence]=ar['U230' if face=='125' else 'U125']
        assert key in tg;pos=dict(pf['i']);eq=dict(pf['e']);assert len(pos)==len(pf['i'])and len(eq)==len(pf['e'])
        assert face=='230' and all(not k.startswith('no121whole/') for k in pos)
        for k in pos:
            if k.startswith('q1cap/'):
                assert face=='230' and k=='q1cap/1.2.4'
                E123=693*(344*R['atom769']-343*R['atom770']);E024=693*344*R['atom474']
                R[k]=2*E123+21*ar['G014']+E024/2-140*D+45738*o
            if k.startswith('p230/'):
                assert face=='230' and k=='p230/2/1/4'
                # Twice the maximum supply minus twice the linearized pair demand.
                E123=693*(344*R['atom769']-343*R['atom770'])
                E024=693*344*R['atom474']
                R[k]=2*E123+21*ar['G014']+E024-160*D+41580*o
            if k.startswith('new/occ/all'):
                ke,kn=map(int,k[len('new/occ/all'):].split('.')); assert face=='125' and ke>=0 and kn>=0
                R[k]=6*b[0]+3*b[1]+b[2]+6*b[4]-(32*ke+88*kn)*D+(693*ke*(ke+1)//2+4158*kn*(kn+1)//2)*o
            if k.startswith('new/shore'):
                ks=int(k[len('new/shore'):]);assert ks>=0
                R[k]=ar['G226']+3*ar['G228']+6*ar['G230']+2*b[4]-56*ks*D+(4158*ks*(ks+1)//2)*o
            if k.startswith('fan/'):
                assert k.startswith('fan/i:');R[k]=atoms(fan[k[4:]])
            if k.startswith('cone/'):
                rows=[dr for proof in old for lab,dr,_ in proof['i'] if lab[0]=='cone'and k=='cone/'+json.dumps(lab[1],separators=(',',':'))]
                assert rows and all(dr==rows[0]for dr in rows);R[k]=atoms(rows[0])
            if k.startswith('allfourth/'):R[k]=atoms(jrows[k][0])
            if k.startswith('new/integralTrace/'):
                n,e,s=map(int,k.rsplit('/',1)[1].split(','));c=16*(2*n+1)+64*(2*e+1)+48*(2*s+1);u=99*n*(n+1)+1386*e*(e+1)+8316*s*(s+1)
                R[k]=256*D+2*b[1]+8*b[2]+32*b[4]-c*D+u*o
        for k in eq:
            if k.startswith('fan/'):
                assert k.startswith('fan/e:');K[k]=atoms(fan[k[4:]])
            assert k in ('abs18','absT','no018','no026','eqpsi','123 neg matching','339 edge inverse','Hzero',absence)or k.startswith(("['color'",'fan/e:')),k
        val=F(pf['value']);total=0*o
        for k,w in pos.items():
            c=F(w);assert c>0;total+=c*R[k]
        for k,w in eq.items():total+=F(w)*K[k]
        err=total-tg[key]+val*o
        residual=[]
        for k,v in vs.items():
            ix=next(j for j,w in enumerate(v)if w);assert v[ix]==1 and sum(v)==1
            if not err[ix]:continue
            assert k[0]in('a','x','c','cx','obl')or isinstance(k[0],tuple)or (k[0]=='t' and k[1]in(3,5,6,8))or k==('b',5),k
            residual.append(k);total-=err[ix]*v
        assert not residual
        assert total==tg[key]-val*o
        print('PASS',face,key,'ceiling',-((-val.numerator)//val.denominator),'original columns',len(total),'positive',len(pos),'signed',len(eq),'zero angles',len(residual))
def main(records,args):
    co={}
    for key,cut in [('H0U',302),('H0B',79280),('H0g',1959),('H0L',-74)]:
        cert=json.loads(gzip.decompress(base64.b64decode(records[key])))
        assert F(cert['value'])>cut
        allowed={'allcap432','Fano112','121all','FanoCoc','rawedgebase','new/capD433','nativeI','evenE10','H1','L74','E20','nativeN11','nativeall74','singles123','nativeE1'}
        assert all(k in allowed or k.startswith(('atom','nonneg','compat','mark','(', '[', 'cone/', 'fan/i:', 'allfourth/')) for k,_ in cert['i'])
        assert all(k in {'Hzero','abs18','absT','no125','123 neg matching','339 edge inverse'} or k.startswith(("['color'",'fan/e:')) for k,_ in cert['e'])
        co['230:'+key]=cert
    verify(*args,co)
if __name__=='__main__':
    q=Path(__file__).resolve().parent
    records=json.loads((q/'certificates.json').read_text())
    main(records,[Path(v).read_bytes() for v in sys.argv[1:5]])
