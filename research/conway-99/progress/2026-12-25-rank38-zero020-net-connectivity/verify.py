from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import Counter
import sys,hashlib,importlib.util,json,gzip,base64

def main():
    loc=Path(__file__).resolve().parent;at,src=map(Path,sys.argv[1:])
    z=src.read_bytes();assert hashlib.sha1(b'blob '+str(len(z)).encode()+b'\0'+z).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
    sp=importlib.util.spec_from_file_location('rows',src);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
    R,K,(ar,D,N,a,b,x,vs,L,o),_=m.cone(at,0,F(0))
    K.update(no16=D,noB=ar['G337'],noG=ar['G121'],No24=L[24])
    for t,v in b.items():K['bzero'+str(t)]=v
    for t,v in x.items():K['xzero'+str(t)]=v
    for (s,k),v in vs.items():
        if isinstance(s,tuple)and set(s)&{16,24}:K['boxzero'+str((s,k))]=v
        if s=='obl':K['mixedzero'+str((s,k))]=v
    K['aZero6']=a[6]
    T=L[26]-4*ar['G121'];H=L[20];C=ar['C028']/2
    ps=json.loads(gzip.decompress(base64.b64decode((loc/'prices.b64').read_text())))
    for j,cap,floor in [(0,11400,10609),(1,11400,10105),(0,11500,9912),(1,11500,9401),(0,0,257),(1,0,209),(5,0,15)]:
        v=T-13*H-j*C
        name='cap'+str(cap)+'j'+str(j) if cap else 'minH-j'+str(j)
        obj=v if cap else H
        form=o*0;seen=set();w=0;counts=Counter()
        for rt,k,st in ps[name]['rows']:
            assert (rt,k)not in seen;seen.add((rt,k));counts[rt]+=1;t=F(st)
            if rt=='i':
                assert t>0
                if k==('upperT'if cap else'allpaid'):w=t
                else:form+=t*R[k]
            else:assert rt=='e';form+=t*K[k]
        val=F(ps[name]['value']);assert w>0 and floor<val<floor+1
        assert len(form)==221 and form==obj-val*o-w*((cap*o-T)if cap else (8428*o-v))
        print(name,counts,val,'restored slope',w,'integer bound',floor+1-(8428 if cap else 0),flush=True)
    assert len(ps)==7
    assert 2*11*3-14 < F(33**2,20)
    assert 2*10*4-14-2*30+20==26 and (26-18)-3==5
    assert [2*n*(14-n) for n in [12,13,14]]==[48,26,0]
    assert 2*12*2-14==34 and 2*12*2-28==20
    assert -(12-9-20)==17 and 60-2*17==26 and 3+2==-4+9==5
    print('PASS: all seven prices, whole-bin 13, fixed-q 8, and 12-component zero-020 switch.')
if __name__=='__main__':main()

