"""Exact original neutral 028 raw population bound; no numerical solver/dependencies."""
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
    pf=json.loads(zlib.decompress(base64.b64decode(rec))); y=-ar['C028']/2;tot=0*o
    pos,sg=pf['i'],pf['e'];assert len(dict(pos))==len(pos) and len(dict(sg))==len(sg)
    for k,a in pos:
        assert k in so;w=F(a);assert w>0;tot+=w*R[k]
    for k,a in sg:
        assert k in eq;tot+=F(a)*K[k]
    val=F(pf['v']);assert y-tot==val*o
    assert (-val).__floor__()==460
    print('PASS',-val,'raw original neutral 028 unoriented total <= 460; positive/signed',len(pos),len(sg),'original coordinates',len(y))
if __name__=='__main__':
    olddir=Path(sys.argv[5]);here=Path(__file__).resolve().parent
    verify(*[Path(x).read_bytes()for x in sys.argv[1:5]],(olddir/'verify_prices.py').read_bytes(),(olddir/'certificates.json').read_bytes(),json.loads((here/'certificates.b64.json').read_text()))
