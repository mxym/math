"""Exact reuse on the full fourth/no125 palette; never assume N=4 or E=0."""
import sys,hashlib,base64,gzip,json
from pathlib import Path
from fractions import Fraction as F
def run(files,h0,nine,six):
    six=Path(six);h0=Path(h0)
    a=(six/'verify.py').read_bytes();z=(six/'certificates.b64.json').read_bytes()
    assert hashlib.sha256(a).hexdigest()=='e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3'
    assert hashlib.sha256(z).hexdigest()=='285bace951de01166c220bec94817f214e07cba469f8cb4775685d873e0b4846'
    a=a.decode();key=' cd=lambda n,d:';assert a.count(key)==1
    ns={'__name__':'pinned-six'}
    exec(compile(a.replace(key,' return R,K,so,eq,N,D,o,ell,U,E,J,W\n'+key),'pinned-six','exec'),ns)
    R,K,good,eq,N,D,o,ell,U,E,J,W=ns['stock'](Path(nine).read_bytes(),[Path(g).read_bytes()for g in files],(h0/'verify_prices.py').read_bytes(),(h0/'certificates.json').read_bytes(),{})
    pf=json.loads(gzip.decompress(base64.b64decode(json.loads(z)['upperAcross'])))
    used=dict(pf['i']); signed=dict(pf['e'])
    assert len(used)==len(pf['i']) and len(signed)==len(pf['e'])
    assert F(used['physicalW'])==F(637,72) and F(signed.pop('Nfield'))==F(65807,4) and F(signed.pop('Edata'))==F(15533,36)
    assert not (set(used)&{'fourFields','paid'}) and 'Dfield' not in signed and 'LF' not in signed
    # Each surviving inequality/equality is a true parent-wide row; replace precisely the row that previously required E=0.
    R['physicalW']=W-264*N-20*J+159*E
    v=0*o
    for k,x in used.items():
        assert k in good and F(x)>0
        v+=F(x)*R[k]
    for k,x in signed.items():
        assert k in eq
        v+=F(x)*K[k]
    diff=1694*D+700*ell-82*U-F(65807,4)*N+F(70217,72)*E-v
    assert len(o)==221 and diff==591834*o
    print('PASS price; 221 original columns,',len(used),'inequality rows +',len(signed),'identities.')
    for n in range(4):
        print('N',n,[F(82*n+591834+F(65807,4)*n-700*l-F(70217,72)*(2*(n//2)),1694).__ceil__() for l in range(11)])
if __name__=='__main__':
    if len(sys.argv)!=8:raise SystemExit('verify.py zip base.py replay.tar.gz joint.b64 H0-dir nine-verify.py six-D-dir')
    run(sys.argv[1:5],*sys.argv[5:])
