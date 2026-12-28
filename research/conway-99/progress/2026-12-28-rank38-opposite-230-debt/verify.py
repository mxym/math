"""Exact opposite-nonedge price; standard library, no optimizer."""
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
    h2=E123+F(21,2)*ar['G014']
    R['sq/e123/angle4/4']=h2+b[4]-80*D+20790*o
    R['sq/e123/e024/4']=h2+E024/2-80*D+20790*o
    R['opp230J/1']=J+F(21,2)*ar['G014']-32*D+8316*o
    cert=json.loads((here/'price.json').read_text());v=F(cert['v'])
    si=cert['i'];se=cert['e'];assert len(si)==len(dict(si))==70 and len(se)==len(dict(se))==52
    total=0*o
    for k,s in si:
        w=F(s);assert w>0
        if k.startswith('cone/'):z=atoms(cone[k])
        elif k.startswith('fan/i:'):z=atoms(fan[k[4:]])
        elif k.startswith('allfourth/'):z=atoms(jrows[k][0])
        else:
            assert k.startswith(('atom',"('triWminusC'")) or k in ('121all','E0','Fano112','FanoCoc','Psi','b4plusg','new/capD433','prism042','sq/e123/angle4/4','sq/e123/e024/4','opp230J/1'),k
            z=R[k]
        total+=w*z
    for k,s in se:
        assert k.startswith("['color'") or k in ('abs18','absT'),k
        w=F(s);assert w;total+=w*K[k]
    assert -19324<v<-19323 and total==-V-v*o and len(total)==221
    print('PASS whole-fourth V<=19323:',len(si),'positive +',len(se),'signed rows;',len(total),'exact entries')
def check_local():
    from itertools import product
    for t in range(435):
        b=t*(t-1)//2-t*t//4
        assert b==(t-1)**2//4
        for k in range(219):
            assert b>=k*t-k*(k+1)
    for q in (0,1,2):
        agree,bad=q+2,q
        for c,d in product(range(3),repeat=2):
            if c+d!=agree or max(c,d)!=2:continue
            z=max(c,d);w=min(c,d)
            # Between the 2-mark shore and the opposite agreement shore.
            root_count=(z==2)+(w==2)
            for bits in product((0,1),repeat=z*w):
                grid=[bits[i*w:(i+1)*w] for i in range(z)]
                if w and min(sum(grid[i][j] for i in range(z)) for j in range(w))<1:continue
                if w==2 and min(map(sum,grid))<1:continue
                missing=bits.count(0)
                assert missing<=root_count
                if missing:
                    assert any(sum(grid[i][j] for i in range(z))==1 for j in range(w))
                    if w==2:assert any(sum(row)==1 for row in grid)
    assert 7*7-7*4==21 and 32*433-8316-21*56==4364
    print('PASS pure, 2+1 and 2+2-row root invoices; Fano slots and all convex tangents on t=0..434')
if __name__=='__main__':check_local();main()

