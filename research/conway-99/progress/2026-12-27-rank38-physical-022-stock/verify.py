"""Zhang, Yongxian. Rank-38 genuine 022 stock on both fourth/no125 supports."""
import base64, hashlib, json, sys
from pathlib import Path
from fractions import Fraction as F
from math import floor
BASE = '2026-12-26-rank38-'
def stock(R,K,so,eq,n,D,o,ar,E,J,L,C,U,g,I,Q,records):
    r22=(8*ar['G018']/2-28294*o-(7*ar['G014']+7*ar['G020']+ar['G024'])/4-
         ar['G333']-ar['G335']/2+D+ar['G026']/4+ar['G337']/2)
    assert len(r22)==221
    good=so-{'fourFields','physicalW'};signed=eq-{'Dfield','Nfield','LF','Edata','saturated'}
    R=R.copy();K=K.copy()
    R['w_min']=R['physicalW']+112*E;good.add('w_min')
    # No per-layer U cap and no assumption of a saturated g, luminous site, or fixed w.
    assert 'ucap' not in good and 'truepay' in good
    prices=[]
    for tag,rec in records.items():
        d,l=map(int,tag.split(','))
        K.update(N=n-2*o,E=E-2*o,D=D-d*o,L=L-l*o)
        s=0*o
        for i,row,access in [('i',R,good),('e',K,signed|{'N','E','D','L'})]:
            assert len(dict(rec[i]))==len(rec[i])
            for k,raw in rec[i]:
                a=F(raw);assert k in access and (i=='e' or a>0),(tag,k)
                s+=a*row[k]
        val=F(rec['v']);assert -r22-s==val*o
        co=dict((k,F(a)) for k,a in rec['e'] if k in ('N','E','D','L'))
        assert set(co)=={'N','E','D','L'}
        prices.append((d,l,val,co))
        print('PASS',tag,'bound',-val,'221 coordinates;',len(rec['i']),'nonnegative and',len(rec['e']),'signed')
    assert len(prices)==3
    def upper(n,e,d,l):
        return min(-val-c['D']*(d-d0)-c['L']*(l-l0)-c['E']*(e-2)-c['N']*(n-2) for d0,l0,val,c in prices)
    faces=[(366,l) for l in (7,8)]+[(367,l) for l in range(4,9)]
    vals=[floor(upper(2,2,d,l)) for d,l in faces]
    assert vals==[13,18,8,17,26,32,36]
    print('PASS N=E=2, (D,L)=',faces,'all raw axes at most',vals)
    return upper
class BFile:
    def __init__(self,data):self.data=data
    def read_bytes(self):return self.data
class Folder:
    def __init__(self,d):self.d=d
    def __truediv__(self,k):return self.d[k]
def exacttext(file,sha):
    data=file.read_bytes()
    # Public transport has sometimes omitted a terminal LF. Accept only the exact pinned original bytes.
    for x in (data,data+b'\n'):
        if hashlib.sha256(x).hexdigest()==sha:return BFile(x)
    raise ValueError('input hash does not match: '+str(file))
def inputs(root):
    p=lambda k:root/(BASE+k)
    zdir=root/'2026-12-23-rank38-four-family-overlap-2986'
    z=base64.b64decode(b''.join((zdir/('rank38-four-families.zip.b64.%02d'%i)).read_bytes() for i in range(13)))
    h=p('fourth-Hzero-inventories')
    six=p('n4-six-layer-inventory')
    def src(q,sha):return Folder({'verify.py':exacttext(q/'verify.py',sha)})
    raw=Folder({'source.zip':BFile(z),'base.py':root/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py','replay.tar.gz':root/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'})
    paths=[raw,p('fourth-angle-five'),Folder({'verify_prices.py':exacttext(h/'verify_prices.py','4cc4baaa93d0761fff5cf26ff58046fd37703b4427ac21034a166eb52e8f1c43'),'certificates.json':exacttext(h/'certificates.json','ececf5d1ff7c3aa3616dc3adb86fcde5dc55a1b6320263b84da94206e5e0694b')}),
           src(p('native123-at-most-nine'),'b8d558157885cbe330a2bee27a038225ba89b2d723faf1cb927169b9b6660901'),
           src(six,'e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3'),
           src(p('ordinary123-complete-triples'),'d2f2cd38014959a6522aa04a6cad8e98681c271c0ad08023b9382c5f4fddadfe'),
           src(p('native123-colored-triples'),'19418cce526cef772b4fff5d4435a0c002d6a85f06c2e80da62c09fbc6f397c0')]
    ph=exacttext(p('global-phase-four-layers')/'verify.py','2053de83cbe6417a21587d3c98060fd6c678312b94bcc9166778fe8582e97798').read_bytes()
    ns={'__name__':'pinned_global_phase'};exec(compile(ph,'global-phase','exec'),ns)
    return ns['run'](paths,{})
if __name__=='__main__':
    root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
    stock(*inputs(root),json.loads(Path(__file__).with_name('prices.json').read_text()))
