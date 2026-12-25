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
    K.update(no16=D,noB=ar['G337'],noG=ar['G121'],No24=L[24])
    for t,v in b.items():K['bzero'+str(t)]=v
    for t,v in x.items():K['xzero'+str(t)]=v
    for (s,k),v in vs.items():
        if isinstance(s,tuple)and set(s)&{16,24}:K['boxzero'+str((s,k))]=v
        if s=='obl':K['mixedzero'+str((s,k))]=v
    K['aZero6']=a[6]
    T=L[26]-4*ar['G121'];H=L[20];C=ar['C028']/2;G=ar['G228']
    pp=json.loads(gzip.decompress(base64.b64decode((loc/'prices.b64').read_text())))
    for cap,k,fl in [(11376,1,10567),(11376,3,10556),(11400,1,9782),(11500,1,1270),(11500,3,351)]:
        nm='c'+str(cap)+'x'+str(k);cc=pp[nm]
        r=R.copy();r['upperT']=cap*o-T
        if cap==11376:r.update(Jhi=ar['C222']-10*o,Shi=ar['C123']-202*o)
        v=T-13*H-C-k*G;obj=G if cap==11500 else v
        f=o*0;seen=set();w=F(0);nn=Counter()
        for rt,l,st in cc['rows']:
            assert(rt,l)not in seen;seen.add((rt,l));nn[rt]+=1;t=F(st)
            if rt=='i':
                assert t>0
                if l=='need':assert cap==11500;w=t
                else:f+=r[l]*t
            else:assert rt=='e';f+=K[l]*t
        val=F(cc['value']);assert fl<val<fl+1 and f==obj-val*o-w*(8428*o-v) and len(f)==221
        print(nm,nn,val,'restored receipt slope',w,'integer',fl+1-(0 if cap==11500 else 8428),flush=True)
    assert len(pp)==5
    assert [s+34-28 for s in (23,22,39)]==[29,28,45]
    assert [s+6+52-60 for s in (23,22,39)]==[21,20,37]
    assert 36+34-56==14 and 50+34-56==36+48-56==28
    assert min(7*(1+t)+3 for t in (-1,0,1))==3
    for b in product(range(2),repeat=4):
        if all(any(b[2*i+j]for j in (0,1))and any(b[2*j+i]for j in (0,1))for i in (0,1)):assert any(all(b[2*i+p[i]]for i in (0,1))for p in permutations((0,1)))
    assert 26*4-4*6==80 and 28+80-2*40==28 and 28-40< -6
    print('PASS five true-stock prices and the joint three-per-228 geometric switches.')
if __name__=='__main__':main()

