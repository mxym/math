"""Verify three whole-fourth prices on all 221 coordinates; Python standard library."""
import base64,gzip,hashlib,json,runpy,sys
from fractions import Fraction as F
from pathlib import Path
here=Path(__file__).resolve().parent
def files():
    base=here.parent
    if len(sys.argv)==6:
        loader,archive,small,replay,joint=map(Path,sys.argv[1:])
        return loader,archive.read_bytes(),small,replay,joint
    assert len(sys.argv)==1
    dat=base/'2026-12-23-rank38-four-family-overlap-2986'
    archive=base64.b64decode(b''.join((dat/('rank38-four-families.zip.b64.%02d'%i)).read_bytes() for i in range(13)))
    return (base/'2026-12-27-rank38-no230-uniform-15029/verify.py',archive,
            base/'2026-12-24-rank38-global-small-shelf-prices/verify.py',
            base/'2026-12-21-rank38-six-type-convex/replay.tar.gz',
            base/'2026-12-26-rank38-fourth-angle-five/joint.b64')
def main():
    loader,archive,small,replay,joint=files()
    assert hashlib.sha256(loader.read_bytes()).hexdigest()=='654d8e1a92730edb55fcee0f28e639e575069bb0bd07834d5245eb5b6adb6c60'
    R,K,ar,D,vs,L,o,b,fan,old,jrows,atoms=runpy.run_path(str(loader))['verify'](archive,small.read_bytes(),replay.read_bytes(),joint.read_bytes(),{})
    # We use only the source reconstruction, NOT the no-230 branch function check().
    assert len(o)==221
    cone={'cone/'+json.dumps(tag[1],separators=(',',':')):d for proof in old for tag,d,_ in proof['i'] if tag[0]=='cone'}
    U=344*ar['U228'];V=344*ar['U230'];A=344*ar['U125'];g=ar['G121']
    J=693*344*R['atom471'];E123=693*(344*R['atom769']-343*R['atom770']);E024=693*344*R['atom474']
    R['prism042']=R['rawedgebase']-1739*o+4*(ar['C339']-231*o-22*ar['C222'])
    R['b4plusg']=L[24]+1386*o-g-b[4]
    caps={'stock125':5*A/2,'stock022':33*L[22]-F(7,4)*J,'stock230':V-J/2}
    for name,cap in caps.items():
        for k in (2,5):
            R['pair/'+name+'/'+str(k)]=V+cap+U+2*b[4]-56*k*D+4158*(k*(k+1)//2)*o
        R['weighted/'+name]=572913*o+176*U+948*(V+cap)-3792*D
    h2=E123+F(21,2)*ar['G014']
    R['sq/e123/angle4/4']=h2+b[4]-80*D+20790*o
    R['sq/e123/e024/1']=h2+E024/2-20*D+2079*o
    objs={'Vupper':-V,'AVlower':A+V,'min2VminusU':2*V-U}
    expected={'Vupper':(-19677,47,52),'AVlower':(13129,49,51),'min2VminusU':(55,82,55)}
    data=json.loads((here/'prices.json').read_text())
    assert set(data)==set(objs)
    for name,rec in data.items():
        rhs=F(rec['v']);total=0*o;pos=dict(rec['i']);eq=dict(rec['e'])
        integer,na,nb=expected[name]
        assert len(rec['i'])==len(pos)==na and len(rec['e'])==len(eq)==nb
        for k,vs_ in pos.items():
            w=F(vs_);assert w>0
            if k.startswith('cone/'):v=atoms(cone[k])
            elif k.startswith('fan/i:'):v=atoms(fan[k[4:]])
            elif k.startswith('allfourth/'):v=atoms(jrows[k][0])
            else:
                assert k.startswith(('atom',"('triWminusC'","['color'",'sq/e123/','pair/stock','weighted/stock')) or k in ('121all','Fano112','FanoCoc','Psi','b4plusg','new/capD433','prism042'),k
                v=R[k]
            total+=w*v
        for k,vs_ in eq.items():
            assert k.startswith("['color'") or k in ('abs18','absT'),k
            w=F(vs_);assert w; total+=w*K[k]
        assert integer<rhs<integer+1
        assert total==objs[name]-rhs*o
        print('PASS',name,'rational floor',integer,'nonnegative/equality rows',na,nb,'entries',len(total))
    w={str(k):F(v) for k,v in data['Vupper']['i']};assert w['pair/stock125/5']>=F(1,8)
    C=-F(data['Vupper']['v'])
    assert int(16*C)==314816
    assert F(dict(data['AVlower']['i'])['pair/stock022/5'])>=F(1,20)
    assert F(dict(data['AVlower']['i'])['pair/stock125/5'])>=F(1,32)
    for has_u,allows_t,target in ((0,1,48),(1,1,43),(0,0,83),(1,0,77)):
        first=[]
        for v in range(target+1):
            t=v if allows_t else 0
            umax=(1185*v+948*t-64380)//772
            if umax<0:continue
            for u in (range(1,umax+1) if has_u else (0,)):
                if 2*v-u<56:continue
                lo=(2689+4*u-v+15)//16
                hi=min((572913+176*u+948*(v+t))//3792,(2277+5*u+4*(v+t))//16)
                if lo<=hi:first.append((v,u,t,lo))
        assert first and min(first)[0]==target
        print('PASS H=S=0, with228/disjoint allowed:',has_u,allows_t,'minimum V',target,'first relaxed tuple',min(first))
if __name__=='__main__':main()

