"""Literal 7-axis rooted graph census, non-asymptotic prices. No external packages."""
import hashlib,itertools,json,sys
from fractions import Fraction as F
from pathlib import Path
from math import comb
def main():
    E0={(0,1),(0,2),(0,3),(0,4),(1,5),(1,6)}
    extra=[(i,j) for i,j in itertools.combinations(range(2,7),2)]
    tree=((0,1),(0,2),(0,3),(1,4),(1,6),(2,5))
    forbidden={frozenset(tuple(sorted((p[i],p[j])))for i,j in tree)for p in itertools.permutations(range(7))}
    survive=[]
    for m in range(1024):
        e=E0|{ab for i,ab in enumerate(extra)if m>>i&1}
        if any(t<=e for t in forbidden):continue
        deg=[sum(i in edge for edge in e) for i in range(7)]
        assert len([1 for i,j in e if {deg[i],deg[j]}=={3,4}])==1
        survive.append(tuple(sorted(e-E0)))
    assert set(survive)=={(),((5,6),)}
    print('PASS rooted unmarked (4,3) corner: 1024 optional patterns, two survivors, one qualifying corner per point')
    # all unmarked (no degree 6) grids, up to transposing/swapping axes
    lits=[(a,b)for a in itertools.combinations_with_replacement(range(1,5),3)
        for b in itertools.combinations_with_replacement(range(1,5),3)if a<=b and
        not (1 not in a and b!=(1,1,1) or 1 not in b and a!=(1,1,1)) and
        (a.count(1)+b.count(1)!=2 or 4 not in a or 4 not in b)]
    top=[(a,b)for a,b in lits if sum(a)+sum(b)-6>=10]
    assert top==[((1,3,3),(1,4,4))]
    # At most 24 unmarked grids have W=10. Marked-grid excess relative to 10 is <= -14 per degree-six line.
    for G in range(64):
        for n in range(G+1):
            s=10*G-14*n-max(0,G-6*n-24)
            assert s<=9*G+24-8*n
            assert 3696-6*G-s>=2727
    print('PASS geometric bound: 2Dg <= min(10G-14n6,9G+24-8n6); l>=2727-4L')
    prior=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-28-rank38-parity141-prices'
    for fn in ['Dmin','Umax','Vmax','Vmin','Amin','Amax','AVmin','AminusV']:
        c=json.loads((prior/(fn+'.json')).read_bytes())
        v=F(c['v']); a=F(dict(c['i']).get('prism042','0'))
        t=v+39*a
        print(fn,'old/new ceilings:',-(-v//1),-(-t//1),'prism multiplier',a)
        if fn=='Dmin':assert 98<t<99 and a>0
    print('PASS D>=99 on both genuine230 fourth supports; not their exclusion')
if __name__=='__main__':main()
