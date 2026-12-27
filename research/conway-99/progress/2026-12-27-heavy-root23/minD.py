"""Exact lower price for D on both true-125, no230 fourth supports."""
import base64,gzip,hashlib,json,runpy,sys
from fractions import Fraction as F
from pathlib import Path
def check(loader,data,price,prior):
    assert hashlib.sha256(loader.read_bytes()).hexdigest()=='654d8e1a92730edb55fcee0f28e639e575069bb0bd07834d5245eb5b6adb6c60'
    R,K,ar,D,vs,L,o,b,fan,old,jrows,atoms=runpy.run_path(str(loader))['verify'](*data,{})
    # Do NOT impose U228=0. Move the physical population to the objective.
    K['no230']=ar['U230']
    co={'cone/'+json.dumps(lab[1],separators=(',',':')):dr for pr in old for lab,dr,_ in pr['i'] if lab[0]=='cone'}
    assert len(price['i'])==82 and len(price['e'])==54 and len(o)==221
    tot=0*o
    for k,v in price['i']:
        x=F(v);assert x>0
        if k.startswith('cone/'): u=atoms(co[k])
        elif k.startswith('allfourth/'):u=atoms(jrows[k][0])
        elif k.startswith('fan/i:'):u=atoms(fan[k[4:]])
        else:
            assert k.startswith('atom') or k in ('121all','FanoCoc','rawedgebase'),k
            u=R[k]
        tot+=x*u
    beta=None
    for k,v in price['e']:
        if k=='no228':
            assert beta is None
            beta=F(v)/344
        else:
            assert k.startswith("['color'") or k in ('abs18','absT','no230'),k
            tot+=F(v)*K[k]
    alpha=F(price['v']);assert beta>0 and alpha>107
    assert tot==D-alpha*o-beta*(344*ar['U228'])
    assert (158-alpha)//beta==161
    # Old published price on U, written in equivalent lower-D form.
    assert hashlib.sha256(prior).hexdigest()=='a7587cfbf22e987199d208f840062e695a3d38101713679a875b7e29aae11e2e'
    oldprice=json.loads(gzip.decompress(base64.b64decode(prior)))
    c0=F(oldprice['v']);q0=F(dict(oldprice['i'])['uniform/D259'])
    assert q0>0
    olda,oldb=259-c0/q0,1/q0
    from math import ceil
    changed=[(u,ceil(olda+u*oldb),ceil(alpha+u*beta))for u in range(162)if ceil(olda+u*oldb)<ceil(alpha+u*beta)]
    assert changed==[(14,112,113),(30,117,118),(46,122,123)]
    assert ceil(olda)==108 and c0-101*q0<162 and 20*108-2079==81
    for s in range(6):
        for k in range(11-s):
            for l in range(11-s):
                j=k*(k-1)//2+l*(l-1)//2+s*(k+l)
                lhs=k+l+(s>0)-1+(s==k==l==0)
                assert lhs<=(s==0 and min(k,l)>0)+j
                assert lhs<=(s==0 and k==l==1)+2*j
    dd=[max(ceil(olda+u*oldb),ceil(alpha+u*beta))for u in range(162)]
    assert min(20*d-2079-2*u for u,d in enumerate(dd))==79
    assert min(20*d-2079-u for u,d in enumerate(dd))==80
    assert 20*dd[0]-2079==81
    print('PASS 221/221: 82 positive, 53 signed equations, 1 positive physical 228 coefficient.')
    print('D >=',alpha,'+',beta,'U; integer improvements',changed,'; U<=161, no228 T>=81.')
if __name__=='__main__':
    loader=Path(sys.argv[1]);data=[Path(t).read_bytes() for t in sys.argv[2:6]]
    rec=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('minD-price.b64').read_bytes())))
    check(loader,data,rec,Path(sys.argv[6]).read_bytes())
