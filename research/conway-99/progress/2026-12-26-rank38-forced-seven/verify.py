"""Conditional dense H0 corner from original 137 + 236; exact arithmetic; no numerical solver/dependencies."""
import base64,gzip,hashlib,io,json,sys,tarfile,zlib
from fractions import Fraction as F
from pathlib import Path

def verify(zdata,base_data,tdata,joint,old,oldcert,rec):
    assert hashlib.sha256(old).hexdigest()=='4cc4baaa93d0761fff5cf26ff58046fd37703b4427ac21034a166eb52e8f1c43'
    assert hashlib.sha256(oldcert).hexdigest()=='ececf5d1ff7c3aa3616dc3adb86fcde5dc55a1b6320263b84da94206e5e0694b'
    src=old.decode()
    key='def main(records,args):';assert src.count(key)==1
    src=src.replace(key,'    return R,K,ar,o,certs\n'+key)
    key='    verify(*args,co)';assert src.count(key)==1
    ns={'__name__':'price','__file__':'-'}
    exec(compile(src.replace(key,'    return verify(*args,co)'),'pinned-H0','exec'),ns)
    R,K,ar,o,certs=ns['main'](json.loads(oldcert),[zdata,base_data,tdata,joint])
    assert len(o)==221
    with tarfile.open(fileobj=io.BytesIO(tdata),mode='r:gz')as t:
        ix=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
        assert [ix[i]for i in (3084,3660,3715)]==[['T2','C',[-5,57,1,2,1]],['T3','C',[-7,91,0,2,2]],['T3','C',[-6,72,1,1,2]]]
    so=set(k for p in certs.values()for k,t in p['i']);eq=set(k for p in certs.values()for k,t in p['e'])
    so|={k for k in R if k.startswith(('atom','nonneg','compat','mark',"('comp"))}
    N=ar['C123']-99*o;I=98406*R['atom1023'];J=49896*R['atom1823'];E=693*R['atom770']
    U=ar['C028']/2-6*N+E;L=ar['C339']-231*o;Q0=8316*R['atom3084']
    XA=693*R['atom3660'];ZA=693*R['atom3715']
    extra={'N':N,'I':I,'J':J,'n11':11*o-N,'n74':74*o-N-I-J,'j20':20*o-J,'l73':73*o-L,
           'l':L,'u303':U-303*o,'g1960':ar['G121']-1960*o,'d432':432*o-ar['G016']/2}
    R.update(extra);so.update(extra)
    K['Q0ledger']=Q0-L+I+N+E;eq.add('Q0ledger')
    assert ix[910]==['T0','C',[-7,91,2,2,2]]
    T=98406*R['atom910'];V=2*I+Q0
    Rraw=693*R['atom486']
    assert ix[486]==[1,'C',[-7,91,2,2]]
    def one(k):return R['nonneg'+str(('C',k))]
    C236=sum((one(k)for k in [(-3,39,-1),(-2,36,1),(-2,36,0),(-2,36,-1),(-1,23,1)]),0*o)
    C137=sum((one(k)for k in [(-2,22,0),(-2,36,-1),(-1,37,1),(-1,37,0),(-1,37,-1),(0,28,-1),(0,14,0)]),0*o)
    Sg=C236-693*o-17*N-3*I-J-2*Q0;Y=C137-28*U-129*N+27*E
    W=3*I+Q0;D=ar['G016']/2;Fneg=3*I+J+2*Q0
    M0=35*Sg+20*Fneg-4*Rraw+71*N-3*E-T;Mmax=M0+4*E
    Tu=T-62*N+14*E-8*Fneg+9*N-5*E
    need=4*(U-5*N)-ZA-Tu/10-2*W
    up=7*Sg+9*N+3*E+18*I+6*J+12*Q0-2*Rraw
    rows={'no0':XA+ZA-4*(U-5*N),'Ylo':Y-Sg,'upperIso':up-Sg,
          'no0R':Rraw-4*U,'Ylo2':Y-7*Sg+2*Mmax,'upperIso2':up-7*Sg+2*Mmax,
          'satpos':Sg-need,'sat3cap':Mmax-3*need,'oldedge':3*(C236-693*o)-21*N-8*E-J-Rraw}
    rows['holes']=27720*o-64*D-28*ar['G014']
    def tr(q,d,w):
        c=F(256,q)-4
        return (2*d*D-d*d*o)*c-252*D-12*ar['G024']-w*(D-d*o)
    qs={'span34':(tr(33,418,3500),F(1008880,363)),'s35c':(tr(34,429,3250),F(314982,2057)),
        'D9':(D,F(502585,1192)), 'U9':(U,F(6845655,21952)), 'e29':(6*U-XA-ZA,F(16089975,8918)),
        'e09':(2*U-XA-ZA,F(4845219,8918)),'g9':(ar['G121'],F(752713,276))}
    seen=set()
    for tag,blob in rec:
        assert tag in qs and tag not in seen
        so2=so.copy();eq2=eq.copy()
        for k in ('Ylo','upperIso','holes'):R['t/'+k]=rows[k];so2.add('t/'+k)
        if tag not in ('span34','s35c'):
            K['Nnine']=N-9*o;eq2.add('Nnine')
        seen.add(tag);pf=json.loads(zlib.decompress(base64.b64decode(blob)));y,want=qs[tag];tot=0*o
        pos,sg=pf['i'],pf['e'];assert len(dict(pos))==len(pos) and len(dict(sg))==len(sg)
        for k,s in pos:
            assert k in so2;w=F(s);assert w>0;tot+=w*R[k]
        for k,s in sg:
            assert k in eq2;tot+=F(s)*K[k]
        val=F(pf['v']);assert val==want and y-tot==val*o
        print('PASS',tag,'lower price',val,'integer ceiling',val.__ceil__(),'positive/signed',len(pos),len(sg),'columns',len(y))
    assert seen==set(qs)
    from math import comb
    # Expansion of F(x)=x^2(x^2-1/16)(x^2-1/4) in normalized zonal kernels.
    def cap(n):
        pol=[[F(1)],[F(0),F(1)]]
        for k in range(2,7):
            p=[0]+[(2*k+n-4)*v for v in pol[-1]];q=pol[-2]
            for j,v in enumerate(q):p[j]-=(k-1)*v
            pol.append([F(v,k+n-3) for v in p])
        r=[F(0),F(0),F(1,64),F(0),F(-5,16),F(0),F(1)]
        p=[]
        for k in range(6,-1,-1):
            c=r[k]/pol[k][-1];p.insert(0,c)
            for j,v in enumerate(pol[k]):r[j]-=c*v
        assert not any(r) and min(p)>=0 and p[0]>0
        return F(45,64)//p[0]
    caps=[cap(k)for k in (7,8,9,10)];assert caps==[78,120,179,262]
    def worst(d):
        t=16*d
        ymax=F(t*t,33)-F(1008880,363)-3500*(d-418)
        if d>=429:ymax=min(ymax,F(t*t,34)-F(314982,2057)-3250*(d-429))
        opts=[]
        for k in range(45):
            for h in range(45-k):
                if 44-k-h==0:
                    if t!=14*h:continue
                    lower=196*h
                else:lower=196*h+F((t-14*h)**2,44-k-h)
                if lower>ymax:continue
                assert k<=10
                z=([0,1]+[caps[0]]*6+[caps[1],caps[2],caps[3]])[k]
                opts.append(z+comb(h+1,2))
        return max(opts)
    vals={d:worst(d)for d in range(418,433)}
    print('bounded no-seven capacities',vals)
    assert max(vals.values())<=263 and max(vals[d]for d in vals if d>=419)<=262 and max(vals[d]for d in vals if d>=429)<=180
    assert (qs['e29'][1]/6).__ceil__()-36==265 and (qs['e09'][1]/2).__ceil__()-36==236
if __name__=='__main__':
    olddir=Path(sys.argv[5]);here=Path(__file__).resolve().parent
    verify(*[Path(x).read_bytes()for x in sys.argv[1:5]],(olddir/'verify_prices.py').read_bytes(),(olddir/'certificates.json').read_bytes(),json.loads((here/'certificates.b64.json').read_text()))
