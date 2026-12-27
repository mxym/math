"""Universal original-coordinate upper price for genuine 228 in the no230 fourth row."""
import base64,gzip,hashlib,json,runpy,sys
from fractions import Fraction as F
from pathlib import Path

def check(loader,data,prices):
    assert hashlib.sha256(loader.read_bytes()).hexdigest()=='654d8e1a92730edb55fcee0f28e639e575069bb0bd07834d5245eb5b6adb6c60'
    R,K,ar,D,vs,L,o,b,fan,old,jrows,atoms=runpy.run_path(str(loader))['verify'](*data,{})
    K['no230']=ar['U230'];R['uniform/D259']=259*o-D
    assert R['atom772']==R['atom4029']
    R['A2cap']=2*344*ar['U125']-344*693*R['atom772']
    co={'cone/'+json.dumps(lab[1],separators=(',',':')):dr for pr in old for lab,dr,_ in pr['i'] if lab[0]=='cone'}
    assert set(prices)=={'4','47/10','5'}
    for label,price in prices.items():
        replay(label,price,R,K,ar,o,co,fan,jrows,atoms)

def replay(label,price,R,K,ar,o,co,fan,jrows,atoms):
    counts={'4':(47,56),'47/10':(45,49),'5':(84,52)}
    assert (len(price['i']),len(price['e']))==counts[label]
    s=0*o
    for k,v in price['i']:
        x=F(v);assert x>0 and isinstance(k,str)
        if k.startswith('cone/'):u=atoms(co[k])
        elif k.startswith('allfourth/'):u=atoms(jrows[k][0])
        elif k.startswith('fan/i:'):u=atoms(fan[k[4:]])
        else:
            assert k.startswith(('atom',"('triWminusC'","['color'")) or k in {'A2cap','Fano112','121all','FanoCoc','rawedgebase','uniform/D259'},k
            u=R[k]
        s+=x*u
    for k,v in price['e']:
        assert k.startswith("['color'") or k in ('abs18','absT','no230'),k
        s+=F(v)*K[k]
    C=F(price['v'])
    k=F(label);A=344*ar['U125'];U=344*ar['U228'];assert len(s)==221 and s==C*o+A-k*U
    lb=-((C*k.denominator).numerator//(C*k.denominator).denominator)
    assert lb=={'4':15029,'47/10':150198,'5':14894}[label]
    print('PASS',k.denominator,'A -',k.numerator,'U >=',lb,'; positive/signed',counts[label],'; original coordinates',len(s))
if __name__=='__main__':
    loader=Path(sys.argv[1]);data=[Path(t).read_bytes()for t in sys.argv[2:6]]
    rec=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('prices.b64').read_bytes())))
    check(loader,data,rec)
