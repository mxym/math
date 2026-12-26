from pathlib import Path
import sys,hashlib
def main(pl,pa,p0,*paths):
    # Recheck all 17 general integer shell bounds on the original coordinates.
    src=(pl/'phase.py').read_bytes()
    assert hashlib.sha256(src).hexdigest()=='51839d2a38894a7ec878b47530cc7cb482e726e9aa2d62c35b4885c788db891d'
    scope={'__name__':'published_phase'};exec(compile(src,'L5-phase','exec'),scope)
    ns,cut=scope['new_cuts'](paths,pa,p0)
    # Inspectable transformation of the frozen, full bounded-integer loop.
    s=(pa/'verify.py').read_text()
    assert hashlib.sha256(s.rstrip('\n').encode()).hexdigest()=='6d5d59fc1a5f07840a1deee1f708e39810004bfda15edc7969f6a1ab6ee70f84'
    f=s[s.index('def boolcheck('):s.index('def scan(cut')]
    p=' for I,q,h0 in product';assert f.count(p)==1
    f=f.replace(p," ext2=ext|{'Dfield':d-388,'LF':l-2,'rawC':C-358,'Ule5':5-u}\n ubc=fd(-val(cap['339u'],ext2));lbc=cd(val(cap['339l'],ext2))\n"+p)
    p='  ext.update(noI=I,noQ=q,noH=h0)';assert f.count(p)==1
    f=f.replace(p,'  if not lbc<=I+q+n+E<=ubc:continue\n'+p)
    p='    if min(e,z,b)>=0:';assert f.count(p)==1
    f=f.replace(p,'    if min(e,z,b)>=0 and (1-u+4*g+3*h0+b+2*e+z)%7==0:')
    exec(compile(f,'all-integer-lifts-with-two-site-phase','exec'),ns)
    assert '121all' not in ns['spec']['g'] and ns['spec']['g']['16paid']>0
    coarse=ns['scan_l'](4,387,7,0,0);hi=[t for t in coarse if t[0]>=27]
    assert len(coarse)==42 and hi==[(27,2772,364),(27,2772,365),(27,2770,364),(28,2772,364),(28,2772,365)]+[(u,2772,364)for u in range(29,35)]
    for u,g,c in hi:
        assert not ns['boolcheck'](cut,4,387,7,0,u,g,c),(u,g,c)
    print('PASS all 42 coarse shells; all 11 with U>=27 have zero integer lifts. D387 L7 N4 => U<=26 independently of m.')
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
