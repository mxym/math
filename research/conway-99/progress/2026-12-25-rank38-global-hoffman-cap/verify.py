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
    o0=ar['_o'];assert o==o0
    J=ar['C222'];S=ar['C123']-99*o;E=693*R['atom770'];U=ar['C028']/2-6*S+E;AA=ar['C042']/2
    R.update(Ecap=S-E,Fano112=112*o-ar['G014'])
    for k in (37,48,53):
        sq=(2*k+1)*J-k*(k+1)*o
        R['H8tan'+str(k)]=U-F(5,18)*sq+F(3,2)*J
        R['H42v3'+str(k)]=AA-5107*o-142*S+53*E-1155*J-110*U-(sq-J)/2-29*(F(5,18)*sq-F(3,2)*J)
    pp=json.loads(gzip.decompress(base64.b64decode((loc/'prices.b64').read_text())))
    terms={'no16':D,'No24':L[24],'noB':ar['G337']}
    for nm,fl in [('all',48),('weak',48),('three',33)]:
        cc=pp[nm];f=o*0;moved=o*0;seen=set();w={}
        for rt,l,st in cc['rows']:
            assert(rt,l)not in seen;seen.add((rt,l));t=F(st)
            if rt=='i':
                assert t>0
                if nm=='weak':assert l!='Fano112'
                f+=R[l]*t
            elif l in terms:
                assert rt=='e' and nm=='three'and t<0;w[l]=-t;moved+=terms[l]*(-t)
            else:assert rt=='e';f+=K[l]*t
        val=F(cc['value']);assert fl < -val < fl+1 and f==-J+moved-val*o and len(f)==221
        if nm=='three':assert set(w)==set(terms)
        print(nm,'J <=',-val,'plus stocks',w,flush=True)
    assert len(pp)==3 and 22*7==154 and 385-154==231 and 770+154==924 and 385+770==1155
    assert 14*(14-4)==140 and 42+39-2*21==39
    from math import comb,ceil
    def low(j):
        a,b=divmod(22*j,99)
        return max(0,ceil(F((99-b)*comb(a,2)+b*comb(a+1,2)-comb(j,2),7)))
    assert low(5)==1 and low(10)==14
    v=F(11758039121301425177610,1013147579736689939);i=F(1127634284367483060,1013147579736689939)
    assert v+2*i*low(16)>11700 and v+2*i*low(29)>12000
    assert ceil(F(611539323763937280+28*192666231290880,49984557757537))==12343
    for u,vv in product(range(11),repeat=2):
        assert not(4*(6-u)<=21-3*u-vv and 4*(6-vv)<=21-u-3*vv)
    assert 15+15-28>1 and (22+26-14,36+26-28)==(34,34)
    assert (22+22-16,36+22-16)==(28,42)
    print('PASS three exact cap witnesses, 140-per-pair accounting, active mixed shelves and the two real 234 readings.')
if __name__=='__main__':main()
