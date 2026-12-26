"""Replay the full 221-coordinate contradiction using published, hash-pinned source rows."""
import ast,base64,gzip,hashlib,io,json,sys,tarfile,types,zipfile
from fractions import Fraction as F
from pathlib import Path
def verify(zdata,base_data,tdata,receipt):
    assert hashlib.sha256(zdata).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
    assert hashlib.sha256(tdata).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    assert hashlib.sha1(b'blob '+str(len(base_data)).encode()+b'\0'+base_data).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
    arc=zipfile.ZipFile(io.BytesIO(zdata));tab={}
    for fn,h in [('atlas.json.gz','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'),('unres.json.gz','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7')]:
        data=gzip.decompress(arc.read(fn));assert hashlib.sha256(data).hexdigest()==h;tab[fn]=json.loads(data)
    m=types.ModuleType('base');exec(compile(base_data,'pinned_base.py','exec'),m.__dict__)
    m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
    m.read=lambda path,h:tab[path.name]
    R,K,(ar,D,n18,a,b,x,vs,L,o),_=m.cone(Path('.'),0,F(0))
    assert len(o)==221
    S=ar['C123']-99*o;E=693*R['atom770'];U=ar['C028']/2-6*S+E
    theta=693*R['atom3803'];psi=295218*R['atom912']-96*S+10*E
    r=693*R['atom486']-26*S+6*E+2*theta+4*psi;J=ar['C222'];A=ar['C042']/2
    R['Fano112']=112*o-ar['G014'];R['FanoCoc']=ar['G222']-ar['G014']
    R['rawedgebase']=A-5107*o-560*S+132*E-14*theta-27*psi-1155*J-140*U+3*r
    R['new/nonneg0']=b[0];R['new/nonneg1']=b[1]
    # Unlike a homogeneous ratio bound, this tangent needs no division by D.
    # At this point the restriction b_j=0 for j>2 is justified by the declared three absences and angular theorems.
    j=141;R['new/welch141']=44*(256*D+2*b[1]+8*b[2])-256*(2*j*D-j*j*o)
    R['new/G121cap']=1386*o-ar['G121'];K['abs18']=n18;K['absT']=L[26]-4*ar['G121'];K['no024']=L[24]
    def atoms(dr):return sum((int(c)*R['atom'+str(i)] for i,c in dr.items() if c),0*o)
    with tarfile.open(fileobj=io.BytesIO(tdata),mode='r:gz')as tar:
        load=lambda k:json.loads(gzip.decompress(tar.extractfile('./'+k).read()))
        fan=load('physical-rows.json.gz');old=load('certificates.json.gz')
    wanti=dict(receipt['positive']);wante=dict(receipt['equal'])
    assert len(wanti)==len(receipt['positive'])==29 and len(wante)==len(receipt['equal'])==72
    for k in wanti:
        if k.startswith('fan/'):
            assert k.startswith('fan/i:');R[k]=atoms(fan[k[4:]])
        if k.startswith('cone/'):
            rows=[dr for proof in old for lab,dr,_ in proof['i'] if lab[0]=='cone' and k=='cone/'+json.dumps(lab[1],separators=(',',':'))]
            assert rows and all(dr==rows[0]for dr in rows);R[k]=atoms(rows[0])
    allowed_names={'abs18','absT','no024'}
    assert all(k in allowed_names or k.startswith("['color'")for k in wante)
    assert sum(k.startswith("['color'")for k in wante)==69
    total=0*o
    for k,q in wanti.items():
        c=F(q);assert c>0;total+=c*R[k]
    for k,q in wante.items():total+=F(q)*K[k]
    # Use independent explicit typed zeroes only; never let a non-angular raw coordinate disappear.
    residual=total+o; zeroes={}
    for k,v in vs.items():
        ix=next(j for j,w in enumerate(v)if w);assert v[ix]==1 and sum(v)==1
        if not residual[ix]:continue
        assert (k[0] in ('a','x') or (k[0]=='t' and k[1] in (3,4,5,6,8))), k
        zeroes[str(k)]=str(-residual[ix]);total-=residual[ix]*v
    assert all(c==0 for c in (total+o))
    print('PASS 221/221 exact coordinates: 29 positive rows, 69 universal identities, 3 declared absences,',len(zeroes),'explicit forced-zero angle coordinates, sum = -1.')
    print('Zero rows:',','.join(sorted(zeroes)))
    return zeroes
if __name__=='__main__':
    pkg=Path(__file__).resolve().parent
    verify(*[Path(a).read_bytes()for a in sys.argv[1:4]],json.loads((pkg/'certificate.json').read_text()))
