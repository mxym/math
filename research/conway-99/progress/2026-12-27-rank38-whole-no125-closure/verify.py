#!/usr/bin/env python3
"""Zhang, Yongxian. Original 221-coordinate contradiction on both rank-38 no125 supports."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util, json, sys

def check(R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q,receipt=None):
    root=Path(__file__).resolve().parent if receipt is None else None
    c=json.loads((root/'price.json').read_text()) if receipt is None else receipt
    assert F(c['v'])==F(10014281,2137) and len(c['i'])==39 and len(c['e'])==58
    # Only two additional nonnegative rows and one additional zero row are used.
    # No fixed N, D, L nor saturated ordinary 121 stock; E=0 is native.
    r=R.copy();k=K.copy()
    r['L8']=8*o-2*N-L
    r['tangent6']=ar['G024']+2772*o-2*g+2*U-(224*D-49896*o)
    k['Ezero']=E
    ine=(set(so)-{'physicalW','fourFields','L22','L24'})|{'L8','tangent6'}
    equ=(set(eq)-{'Dfield','Nfield','LF','Edata','saturated'})|{'Ezero'}
    p=0*o
    for tag,bank,allow in [('i',r,ine),('e',k,equ)]:
        assert len(dict(c[tag]))==len(c[tag])
        for label,x in c[tag]:
            v=F(x)
            assert label in allow and (v>0 if tag=='i' else v!=0),(tag,label,v)
            p+=v*bank[label]
    # 48D <= 15939 + 17O/6 + 2Z/5, Z<=171 and O<=2U-N.
    assert 30*15939+12*171==480222
    T=480222*o+170*U-85*N-1440*D
    assert len(o)==len(p)==221 and -T-p==F(c['v'])*o
    print('PASS original 221 entries; 39 positive and 58 signed prices; T <= -10014281/2137 < 0.')
    print('Both rank-38 fourth-branch no125 supports are impossible. No statement closing a support with true125.')
if __name__=='__main__':
    progress=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
    spec=importlib.util.spec_from_file_location('physical022',progress/'2026-12-27-rank38-physical-022-stock'/'verify.py')
    p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
    check(*p.inputs(progress))
