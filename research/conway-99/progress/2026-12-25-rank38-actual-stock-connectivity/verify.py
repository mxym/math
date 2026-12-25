from itertools import product
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import sys,json,gzip,base64,hashlib,importlib.util

def main():
    here=Path(__file__).resolve().parent
    atlas,src=map(Path,sys.argv[1:])
    z=src.read_bytes()
    assert hashlib.sha1(b'blob '+str(len(z)).encode()+b'\0'+z).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
    spec=importlib.util.spec_from_file_location('atlas_rows',src)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
    R,K,(ar,D,N,a,b,x,vs,L,o),_=m.cone(atlas,0,F(0))
    T=L[26]-4*ar['G121'];M=L[26]+ar['G337'];C=ar['C028']/2;H=L[20]
    face=K.copy()
    face.update(no16=D,noB=ar['G337'],noG=ar['G121'],No24=L[24])
    for t,y in b.items():face['bzero'+str(t)]=y
    for t,y in x.items():face['xzero'+str(t)]=y
    for (tr,k),y in vs.items():
        if isinstance(tr,tuple)and set(tr)&{16,24}:face['boxzero'+str((tr,k))]=y
        if tr=='obl':face['mixedzero'+str((tr,k))]=y
    face['aZero6']=a[6]
    cases=[('T-L20',T-H,11338,face,0),
           ('T-L20-C28',T-H-C,10832,face,0),
           ('T-L20-5C28',T-H-5*C,8548,face,0),
           ('cap11363-L20',-H,-2,face,11363),('cap11363-C28',-C,-499,face,11363),
           ('cap12000-L20',-H,-354,face,12000),('cap12000-C28',-C,-675,face,12000),
           ('univ3',M-H-5*C+300*D+1000*L[24],8445,K,0),
           ('univ4',M-H-5*C+1000*D+4000*L[24],8546,K,0)]
    dd=json.loads(gzip.decompress(base64.b64decode((here/'duals.b64').read_text())))
    assert set(dd)=={x[0] for x in cases}
    for name,obj,n,kk,cap in cases:
        d=dd[name];s=set();counts=Counter();form=o*0;sign=F(0)
        for typ,key,co in d['rows']:
            assert (typ,key) not in s;s.add((typ,key));counts[typ]+=1
            w=F(co)
            if typ=='i':
                assert w>0
                if key=='upperT':
                    assert cap;sign=w
                else:form+=w*R[key]
            else:
                assert typ=='e';form+=w*kk[key]
        value=F(d['value'])
        assert n<value<n+1
        assert len(form)==221 and form==obj+sign*T-(value+sign*cap)*o
        print(name,dict(counts),value,'restored cap coefficient',sign,flush=True)
    for r,want in [(28,{(14,14)}),(35,{(14,21)}),(42,{(14,28),(21,21)})]:
        assert {(i,j)for i,j in product(range(14,43,7),repeat=2)if i<=j and i+j==r}==want
    assert [n-8428 for n in [11339,10833,8549]]==[2911,2405,121]
    print('PASS nine exact physical inventory prices and all ordinary-sum switch cases')
if __name__=='__main__':main()

