from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import base64,gzip,hashlib,importlib.util,json,sys

def main():
    here=Path(__file__).resolve().parent; atlas,src=map(Path,sys.argv[1:])
    z=src.read_bytes();assert hashlib.sha1(b'blob '+str(len(z)).encode()+b'\0'+z).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
    sp=importlib.util.spec_from_file_location('atlas_rows',src);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
    R,K,(ar,D,N,a,b,x,vs,L,o),_=m.cone(atlas,0,F(0))
    T=L[26]-4*ar['G121'];H=ar['C222'];S=ar['C123']
    K.update(no16=D,noB=ar['G337'],noG=ar['G121'],No24=L[24])
    for t,y in b.items():K['bzero'+str(t)]=y
    for t,y in x.items():K['xzero'+str(t)]=y
    for (tr,k),y in vs.items():
        if isinstance(tr,tuple)and set(tr)&{16,24}:K['boxzero'+str((tr,k))]=y
        if tr=='obl':K['mixedzero'+str((tr,k))]=y
    K['aZero6']=a[6]
    dd=json.loads(gzip.decompress(base64.b64decode((here/'split.b64').read_text())))
    assert set(dd)=={'HF00','HF01','HF10','HF11'}
    for hi,si,low in [(0,0,11401),(0,1,11388),(1,0,11376),(1,1,11374)]:
        r=R.copy()
        r['Hcut']=H-10*o if hi else 9*o-H
        r['Fcut']=S-202*o if si else 201*o-S
        d=dd['HF'+str(hi)+str(si)]; seen=set();n=Counter();form=o*0
        for t,k,v in d['rows']:
            assert (t,k)not in seen;seen.add((t,k));n[t]+=1;v=F(v)
            if t=='i':assert v>0;form+=v*r[k]
            else:assert t=='e';form+=v*K[k]
        val=F(d['value']);assert low<val<low+1 and len(form)==221 and T==form+val*o
        print(hi,si,n,val,'integer T >=',low+1,flush=True)
    assert 11375-8428==2947
    print('PASS: 11363 through 11374 all excluded; at least 2947 pure same-bin pairs.')
if __name__=='__main__':main()

