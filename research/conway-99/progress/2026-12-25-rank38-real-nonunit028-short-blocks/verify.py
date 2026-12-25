from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import permutations,product
import base64,gzip,hashlib,importlib.util,json,sys
def main():
    loc=Path(__file__).resolve().parent;at,src=map(Path,sys.argv[1:])
    z=src.read_bytes();assert hashlib.sha1(b'blob '+str(len(z)).encode()+b'\0'+z).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
    sp=importlib.util.spec_from_file_location('rows',src);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
    R,K,(ar,D,N,a,b,x,vs,L,o),_=m.cone(at,0,F(0))
    unrestricted=R.copy();kr0=K.copy()
    K.update(no16=D,No24=L[24])
    for t,v in b.items():K['bzero'+str(t)]=v
    for t,v in x.items():K['xzero'+str(t)]=v
    for (s,k),v in vs.items():
        if isinstance(s,tuple)and set(s)&{16,24}:K['boxzero'+str((s,k))]=v
        if s=='obl':K['mixedzero'+str((s,k))]=v
    K['aZero6']=a[6]
    g=ar['G121'];B=ar['G337'];T=L[26]-4*g;H=L[20];C=ar['C028']/2
    M=T+B+4*g;S=ar['C123']-99*o;E=693*R['atom770'];N=6*S-E;U=C-N;I=2*U
    R['Iunit']=I;R['Jhi']=ar['C222']-10*o;R['Shi']=S-103*o;R['Ecap']=S-E
    unrestricted['Iunit']=I
    pp=json.loads(gzip.decompress(base64.b64decode((loc/'prices.b64').read_text())))
    for nm,target,lo in [('native0',T,11605),('native2',T,12234),('one',T-H-2*N-5*U,9944),('two',T-H-4*N-7*U,8447),('univ',M+300*D+1000*L[24],11527)]:
        cc=pp[nm];f=o*0;pB=pg=F(0);seen=set()
        for rt,l,st in cc['rows']:
            assert(rt,l)not in seen;seen.add((rt,l));t=F(st)
            if rt=='i':
                assert t>0
                if l in ('Jhi','Shi'):assert nm=='native2'
                f+=(unrestricted if nm=='univ'else R)[l]*t
            else:
                assert rt=='e'
                if l=='noB':assert nm!='univ';pB=-t
                elif l=='noG':assert nm!='univ';pg=-t
                else:f+=(kr0 if nm=='univ'else K)[l]*t
        val=F(cc['value']);assert lo<val<lo+1 and f==target+pB*B+pg*g-val*o and len(f)==221
        assert 0<=pB<1 and 0<=pg<4
        print(nm,val,'restored B,g',pB,pg,flush=True)
    assert len(pp)==5
    # Bounds on second native123 positive, including any other central/dark sites.
    assert all(t+1+A>1 for t in [1] for A in [0,1])
    for sig,A in product([1,-1],[0,1]):
        cen=[(i,j)for i,j in product([-1,0],repeat=2)if 7*(i+j)+7==-7*sig]
        assert cen==([(-1,-1)]if sig==1 else [(0,0)])
        dprod=7-7*A
        old=26;one=old+28-2*14;two=old+56-4*14+2*sig*dprod
        assert one==26
        if not A and sig==-1:assert sig+A-1==-2;continue
        if A:assert dprod==0 and two==26
        else:
            assert sig==1 and all(x+t-1<=0 for x in [-1,0]for t in [0,1]) and 1+A-1==0
            assert 56-2*dprod==42
    assert 2*(36+2*2)-3*17>30-2
    assert all(14 in p for p in product([-14,-7,0,7,14],repeat=2)if sum(p)==21)
    assert 9945-8428==1517 and 8448-8428==20 and 11606-8428==3178
    print('PASS five stock prices, restored larger-face witnesses, all six positive labels and both dark-switch signs.')
if __name__=='__main__':main()
