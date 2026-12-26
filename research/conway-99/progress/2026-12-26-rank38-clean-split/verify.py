"""Conditional dense H0 corner from original 137 + 236; exact arithmetic; no numerical solver/dependencies."""
import base64,gzip,hashlib,io,json,sys,tarfile,zlib
from fractions import Fraction as F
from pathlib import Path

def verify(zdata,base_data,tdata,joint,old,oldcert,rec):
    assert hashlib.sha256(old).hexdigest()=='4cc4baaa93d0761fff5cf26ff58046fd37703b4427ac21034a166eb52e8f1c43'
    assert hashlib.sha256(oldcert).hexdigest()=='ececf5d1ff7c3aa3616dc3adb86fcde5dc55a1b6320263b84da94206e5e0694b'
    src=old.decode()
    key='def main(records,args):';assert src.count(key)==1
    src=src.replace(key,'    return R,K,ar,o,certs\n'+key)
    key='    verify(*args,co)';assert src.count(key)==1
    ns={'__name__':'price','__file__':'-'}
    exec(compile(src.replace(key,'    return verify(*args,co)'),'pinned-H0','exec'),ns)
    R,K,ar,o,certs=ns['main'](json.loads(oldcert),[zdata,base_data,tdata,joint])
    assert len(o)==221
    with tarfile.open(fileobj=io.BytesIO(tdata),mode='r:gz')as t:
        ix=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
        assert [ix[i]for i in (3084,3660,3715)]==[['T2','C',[-5,57,1,2,1]],['T3','C',[-7,91,0,2,2]],['T3','C',[-6,72,1,1,2]]]
    so=set(k for p in certs.values()for k,t in p['i']);eq=set(k for p in certs.values()for k,t in p['e'])
    so|={k for k in R if k.startswith(('atom','nonneg','compat','mark',"('comp"))}
    N=ar['C123']-99*o;I=98406*R['atom1023'];J=49896*R['atom1823'];E=693*R['atom770']
    U=ar['C028']/2-6*N+E;L=ar['C339']-231*o;Q0=8316*R['atom3084']
    XA=693*R['atom3660'];ZA=693*R['atom3715']
    extra={'N':N,'I':I,'J':J,'n11':11*o-N,'n74':74*o-N-I-J,'j20':20*o-J,'l73':73*o-L,
           'l':L,'u303':U-303*o,'g1960':ar['G121']-1960*o,'d432':432*o-ar['G016']/2}
    R.update(extra);so.update(extra)
    K['Q0ledger']=Q0-L+I+N+E;eq.add('Q0ledger')
    assert ix[910]==['T0','C',[-7,91,2,2,2]]
    T=98406*R['atom910'];V=2*I+Q0
    Rraw=693*R['atom486']
    assert ix[486]==[1,'C',[-7,91,2,2]]
    def one(k):return R['nonneg'+str(('C',k))]
    C236=sum((one(k)for k in [(-3,39,-1),(-2,36,1),(-2,36,0),(-2,36,-1),(-1,23,1)]),0*o)
    C137=sum((one(k)for k in [(-2,22,0),(-2,36,-1),(-1,37,1),(-1,37,0),(-1,37,-1),(0,28,-1),(0,14,0)]),0*o)
    Sg=C236-693*o-17*N-3*I-J-2*Q0;Y=C137-28*U-129*N+27*E
    W=3*I+Q0;D=ar['G016']/2;Fneg=3*I+J+2*Q0
    M0=35*Sg+20*Fneg-4*Rraw+71*N-3*E-T;Mmax=M0+4*E
    Tu=T-62*N+14*E-8*Fneg+9*N-5*E
    need=4*(U-5*N)-ZA-Tu/10-2*W
    up=7*Sg+9*N+3*E+18*I+6*J+12*Q0-2*Rraw
    rows={'no0':XA+ZA-4*(U-5*N),'Ylo':Y-Sg,'upperIso':up-Sg,
          'no0R':Rraw-4*U,'Ylo2':Y-7*Sg+2*Mmax,'upperIso2':up-7*Sg+2*Mmax,
          'satpos':Sg-need,'sat3cap':Mmax-3*need,'oldedge':3*(C236-693*o)-21*N-8*E-J-Rraw}
    qs={'N0':(-N,F(-799688,963759)),'gmin':(ar['G121'],F(6114863,2242)),'dmin':(D,F(7774535,18228)),
        'nonmax':(M0-3*Sg,F(-399844,12495)),'sat':(M0-2*Sg,F(1052244,2261)),
        'joint':(ar['G121']+16*D,F(43730144,4557)),'imax':(-I,F(-399844,24745))}
    qs['octads']=((U-(Rraw-4*U)/2-(2*I+Q0)-ZA/2-(3*Sg-M0))/3,F(8187364,74235))
    a=qs['octads'][0];qs.update(pure=(3*a-Sg/2,F(327226,4459)),double=((4*U-Rraw)/4,F(-99961,4459)),nozero=(-N,F(-7925152,1096035)))
    rows['no00']=XA+ZA-2*(U-5*N)
    assert rec[0][0]=='N0';seen=set()
    for tag,blob in rec:
        assert tag in qs and tag not in seen
        so2=so.copy();eq2=eq.copy()
        if tag in ('N0','nozero'):use=('no0' if tag=='N0' else 'no00','Ylo','upperIso')
        else:
            assert 'N0'in seen
            use=('Ylo','no0R','Ylo2','upperIso2','satpos','sat3cap','oldedge')
            K['t/N=0']=N;K['t/E=0']=E;eq2.update(('t/N=0','t/E=0'))
        for k in use:R['t/'+k]=rows[k];so2.add('t/'+k)
        seen.add(tag);pf=json.loads(zlib.decompress(base64.b64decode(blob)));y,want=qs[tag];tot=0*o
        pos,sg=pf['i'],pf['e'];assert len(dict(pos))==len(pos) and len(dict(sg))==len(sg)
        for k,s in pos:
            assert k in so2;w=F(s);assert w>0;tot+=w*R[k]
        for k,s in sg:
            assert k in eq2;tot+=F(s)*K[k]
        val=F(pf['v']);assert val==want and y-tot==val*o
        if tag in ('N0','nozero'):
            r,den,w=(4,963759,'t/no0') if tag=='N0' else (2,1096035,'t/no00')
            assert F(dict(pos)[w])==F(8918,den)
            print('all-support clean low-edge demands by N=0..11', [max(0,((n+val)/(r*F(8918,den))).__ceil__()+5*n-n*(n-1)//2) for n in range(12)])
        print('PASS',tag,'lower price',val,'integer ceiling',val.__ceil__(),'positive/signed',len(pos),len(sg),'columns',len(y))
    assert seen==set(qs)
if __name__=='__main__':
    olddir=Path(sys.argv[5]);here=Path(__file__).resolve().parent
    verify(*[Path(x).read_bytes()for x in sys.argv[1:5]],(olddir/'verify_prices.py').read_bytes(),(olddir/'certificates.json').read_bytes(),json.loads((here/'certificates.b64.json').read_text()))
