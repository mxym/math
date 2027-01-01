'''Zhang, Yongxian. Mixed Fano/ordinary same-shore receipts.'''
from itertools import product,combinations
from math import comb

def check():
    if not __debug__: raise RuntimeError('enable assertions')
    full=(1<<8)-1
    rows=(43,86,89,101,149,172,178,202)
    cols=tuple(sum(1<<i for i,m in enumerate(rows)if m>>j&1)for j in range(8))
    for shore in (rows,cols):
        assert all(m.bit_count()==4 for m in shore)
        assert set((u&v).bit_count()for u,v in combinations(shore,2))=={1,2}
    # Here the sign cells are a=P∩A,b=Q∩B,c=P∩B,d=Q∩A. For every cell with
    # o vertices, outside its diagonally opposite cell each vertex contributes at most one neighbour.
    # Additionally its own Fano shore lying on the other ordinary shore is unavailable.
    def bound(o,opp,avoid):
        return not o or 4*o <= 8-avoid+(o-1)*opp
    fail=[s for s in product(range(4),repeat=4) if sum(s[:2])==3 and sum(s[2:])==2 and all(bound(o,e,w)for o,e,w in ((s[0],s[1],s[2]),(s[1],s[0],s[3]),(s[2],s[3],s[0]),(s[3],s[2],s[1])))]
    assert fail==[(1,2,1,1),(2,1,1,1)]
    # p and y avoid x and may only meet at w; their union misses only x.
    x,w=1,2;four=[n for n in range(256)if n.bit_count()==4 and not n&x]
    pairs=[(a,b)for a,b in combinations(four,2)if a&b&~w==0]
    assert pairs and all((a|b)==full^x and a&b==w for a,b in pairs)
    # z needs four Fano P-neighbours; w sees at most two of them and x is one site.
    assert 4-2-1>0
    for j in range(5):
        kinds=set()
        for a,b,c,d in product(range(5),repeat=4):
            if a+b-c-d!=j:continue
            if j==0 and max(a,b,c,d)>1 or j==1 and c+d>1 or j>=2 and c+d>0:continue
            if any(o>=2 and not e for o,e in ((a,b),(b,a),(c,d),(d,c))):continue
            if not all(bound(o,e,w)for o,e,w in ((a,b,c),(b,a,d),(c,d,a),(d,c,b))):continue
            kinds.add(sum(comb(t,2)for t in (a,b,c,d)))
        assert kinds==[{0},{0},{0},{1},{2}][j]
    print('PASS: both ordinary shores have common multiplicity 1/2; 2 opposed cell profiles, both impossible; mixed diagonal receipts at 0..4 = 0,0,0,1,2')
if __name__=='__main__':check()
