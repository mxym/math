"""Exact three original-221 prices and Fano incidence arithmetic; Python standard library."""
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
    E228=693*344*R['atom468']
    N=ar['G123']-99*o-7*ar['G014'];fc=ar['G014']/2
    R['true123edge']=N-E123;R['E022bound']=4*L[22]-J
    orig={'Dmax':-D,'Vmax':-V,'AVmin':A+V}
    for fname,z,floors,counts in [('original21-prices.json',21,[-418,-16630,14630],[(47,53),(47,50),(47,47)]),
             ('prices.json',3,[-340,-11537,15356],[(47,39),(47,50),(52,50)])]:
        tab=json.loads((here/fname).read_text());assert set(orig)==set(tab)
        mf=z*fc;debt=32*D-8316*o
        R['opp230J/1']=J+mf-debt
        # A square angle-two pair has two root flags and no missing agreement cross.
        R['123MH/Y123/b4/0/1']=2*N+3*mf-debt
        hs=60*D-12474*o-(L[24]+1386*o-g)
        R['123MH/Y123/cap/3/1']=2*N+3*mf-debt-2*hs
        for k in [4,5]:
            cap=V+mf-debt
            R['pair/opp230/1/'+str(k)]=V+cap+U+2*b[4]-56*k*D+4158*(k*(k+1)//2)*o
        R['pair/stock022/3']=V+33*L[22]-F(7,4)*J+U+2*b[4]-168*D+24948*o
        for (name,obj),i,ct in zip(orig.items(),floors,counts):
            cc=tab[name];rhs=F(cc['v']);si=cc['i'];se=cc['e']
            assert len(si)==len(dict(si))==ct[0] and len(se)==len(dict(se))==ct[1]
            tot=0*o
            for k,s in si:
                w=F(s);assert w>0
                if k.startswith('cone/'):v=atoms(cone[k])
                elif k.startswith('fan/i:'):v=atoms(fan[k[4:]])
                elif k.startswith('allfourth/'):v=atoms(jrows[k][0])
                else:
                    assert k.startswith(('atom',"('triWminusC'","['color'",'pair/opp230/','123MH/Y123/')) or k in ('121all','123price','E0','Fano112','FanoCoc','Psi','b4plusg','E022bound','true123edge','prism042','opp230J/1','pair/stock022/3'),k
                    v=R[k]
                tot+=w*v
            for k,s in se:
                assert k.startswith("['color'") or k in ('abs18','absT'),k
                w=F(s);assert w;tot+=w*K[k]
            assert i<rhs<i+1 and tot==obj-rhs*o and len(tot)==221
            print('PASS Fano tariff',z,name,'rational floor',i,'rows',*ct, 'all 221 coordinates')
def local():
    from itertools import product,combinations,permutations
    sp={0,1,2,4,-1,-2,-4};sums={x+y for x in sp for y in sp}
    assert not {7,14,-7,-14}&sums
    assert not {42,56}&({0,64}|{32+2*j for j in sp})
    # Points are the nonzero triples in F2^3. Lines are kernels of the seven nonzero forms.
    pts=range(1,8);lines=[{a for a in pts if (a&i).bit_count()%2==0} for i in pts]
    assert set(map(len,lines))=={3}
    assert all(len(a&b)==1 for a,b in combinations(lines,2))
    assert all(sum({a,b}<=L for L in lines)==1 for a,b in combinations(pts,2))
    profile=[]
    for m in range(1,8):
        n=0
        for pp in combinations(pts,m):
            for ll in permutations(lines,m):
                if all({*pp}&x=={a} for x,a in zip(ll,pp)):n+=1
        profile.append(n)
    assert max(i for i,v in enumerate(profile,1) if v)==3
    print('PASS distinct-end matching branches, Fano induced matching counts:',profile)
if __name__=='__main__':local();main()

