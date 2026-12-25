from pathlib import Path
from fractions import Fraction as F
import base64,gzip,hashlib,importlib.util,json,sys
from math import comb,ceil
def main():
    p=Path(__file__).resolve().parent; at,src=map(Path,sys.argv[1:])
    b=src.read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
    sp=importlib.util.spec_from_file_location('atlas_rows',src);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
    R,K,(ar,D,n18,a,b,x,vs,L,o),_=m.cone(at,0,F(0))
    S=ar['C123']-99*o;E=693*R['atom770'];U=ar['C028']/2-6*S+E;N=6*S-E;J=ar['C222'];A42=ar['C042']/2
    M=L[26]+ar['G337'];H=L[20] # T=L26−4g
    R.update(Fano112=112*o-ar['G014'],s14=S-E)
    R['9cover']=U-2*J+9*o
    for k in [0,3,4,5,8,16,30,40,46]:
        sq=(2*k+1)*J-k*(k+1)*o; n8=F(5,18)*sq-F(3,2)*J
        R['mat8'+str(k)]=U-n8
        R['newNeg'+str(k)]=A42-5107*o-560*S+187*E-1155*J-110*U-(sq-J)/2-29*n8
    costs={'allJ':(-J,-43),'allS':(-S,-290),'allM':(M+300*D+1000*L[24],11609),'faceM':(M,11678),'faceS':(-S,-157),'faceInv':(M-H-2*N-5*U,10409)}
    pp=json.loads(gzip.decompress(base64.b64decode((p/'prices.b64').read_text())))
    assert set(pp)==set(costs)
    for nm,(v,fl) in costs.items():
        cc=pp[nm];r=0*o;seen=set()
        for ty,k,st in cc['rows']:
            assert (ty,k)not in seen;seen.add((ty,k));a=F(st)
            if ty=='i':assert a>0;r+=a*R[k]
            elif k in ('no16','No24'):
                assert ty=='e' and nm.startswith('face');r+=a*({'no16':D,'No24':L[24]}[k])
            else:assert ty=='e';r+=a*K[k]
        val=F(cc['value']);assert fl<val<fl+1 and len(v)==221 and r==v-val*o
        print(nm,'>=',val,flush=True)
    assert 6*(11*6+1)==402 and 66+4*67+54==388
    assert 4*66-20==244 and 4*(12-4)//2==16
    assert 15*5+15+2*3==96 and 6*5+24-17==37
    assert (388+96,244+16+37)==(484,297) and 484-297==187 and 484+76==560
    for j,k,f,minn in [(5,1,23,1),(6,1,39,3),(7,2,44,5),(8,2,22,7)]:
        assert ceil(F(f-j*j-21*j+44*k*j-99*k*k,14))==minn==2*j-9
    assert 6*16+2*15*2+4*23-4*6*9==32
    # All n=98,K=0 witnesses P<199 fail the two integer inequalities.
    n=98
    for P in range(199):
        q=max(0,ceil((F(4*n*n,9)-2*n-P)/2))
        assert q>F(7*n,9) and 36*q*q-56*n*q>14*n*(n+358)*P
    print('PASS six original 221-dimensional prices; single/two-double stocks and exact n=98 pressure.')
if __name__=='__main__':main()
