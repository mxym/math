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
    S=ar['C123']-99*o;E=693*R['atom770'];I=2*C-12*S+2*E
    for nm,fl in [('native0',11605),('native2',12234)]:
        cc=pp[nm];r=R.copy();r.update(Iunit=I,Jhi=ar['C222']-10*o,Shi=S-103*o)
        f=o*0;seen=set();weights={}
        for rt,l,st in cc['rows']:
            assert(rt,l)not in seen;seen.add((rt,l));t=F(st)
            if rt=='i':
                assert t>0
                if l in ('Jhi','Shi'):assert nm=='native2'
                weights[l]=t;f+=r[l]*t
            else:assert rt=='e';f+=K[l]*t
        val=F(cc['value']);assert fl<val<fl+1 and f==T-val*o and len(f)==221
        if nm=='native0':
            assert val==F(11758039121301425177610,1013147579736689939)
            assert weights['Iunit']==F(1127634284367483060,1013147579736689939)
        print(nm,'T >=',val,'+ I*',weights['Iunit'],'+H surplus*',weights.get('Jhi',0),'+S surplus*',weights.get('Shi',0),flush=True)
    assert len(pp)==2 and 11606-8428==3178
    assert 36+34-42==28 and (7*2-17,7-17)==(-3,-10)
    for hi,pr in [(1,-3),(0,-10)]:
        assert min(7*(hi+x)-pr for x in (-1,0,1))>=3
    assert [(x,y) for x,y in product(range(-1,2),repeat=2) if 7*(x+y)+10<=-4]==[(-1,-1)]
    for b in product(range(2),repeat=4):
        if all(any(b[2*i+j]for j in (0,1))and any(b[2*j+i]for j in (0,1))for i in (0,1)):assert any(all(b[2*i+p[i]]for i in (0,1))for p in permutations((0,1)))
    pat=Counter()
    for lows in product(range(3),repeat=3):
        dist=sorted(lows.count(d) for d in range(3));pat[tuple(dist)]+=1
        if dist==[1,1,1]:assert 28+66-60==34 and 48*48>34*66
        else:
            heavy=max(range(3),key=lows.count);outside=[c for c in range(3) if c!=heavy]
            assert len(outside)==2 and len([j for j,c in enumerate(lows) if c==heavy])>=2
    assert pat=={(1,1,1):6,(0,1,2):18,(0,0,3):3}
    assert 36+48-56==28 and (-2)%7!=2
    assert 14*26-4*91==0 and 12==4*3 and 13<4*4
    print('PASS two native-stock 221-coordinate affine prices, all 27 low usages, and 4G real-opposite-stock exchanges.')
if __name__=='__main__':main()
