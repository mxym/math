"""Exact paired Ackermann call on a two-symbol Turing machine (Python 3)."""
from itertools import product
from functools import lru_cache
TABLE = '1LH1RB_0LC0RB_0LD1RI_1LD1LA_1LB0RF_0RE1RZ_0LE0RG_1RI1RF_1RH1RG'
rows = [ [r[0:3],r[3:6]] for r in TABLE.split('_') ]
def advance(tape,h,q,limit,wall=None):
    for _ in range(limit):
        assert wall is None or h <= wall
        b=h in tape
        w,d,z=rows[q][b]
        if w=='1': tape.add(h)
        else: tape.discard(h)
        h+=1 if d=='R' else -1
        q=ord(z)-65
        if q==25: assert _+1==limit
    return h,q
def bank(h,p,m): return set(range(h-p-2*m,h-p))
def suffix(h,bits): return {h+i for i,b in enumerate(bits) if b=='1'}
def rawtests():
    n=0
    for m,r in product(range(1,25),range(1,15)):
        p=2*r+1
        for tail in ('','01','101101'):
            keep=suffix(2,tail)
            t=bank(0,p,m)|keep
            h,q=advance(t,0,4,2*m*(2*p+1)+4,wall=0)
            assert h==-2*m-2 and q==4
            assert t==bank(h,p-2,1)|{0}|keep
            n+=1
    return n
@lru_cache(None)
def result(r,m):
    if not r:return m+1,6
    p=2*r+1
    v=1;s=2*m*(2*p+1)+4+2
    for _ in range(m+1):
        v,t=result(r-1,v);s+=t
    return v,s
def fulltests():
    n=0
    for r,ms in [(0,range(1,21)),(1,range(1,16)),(2,range(1,9)),(3,range(1,4))]:
        for m in ms:
            p=2*r+1;v,clock=result(r,m)
            for tail in ('','10','11','0101','00101'):
                keep=suffix(2,tail)
                tape=bank(0,p,m)|keep
                h,q=advance(tape,0,4,clock,wall=1)
                assert (h,q)==(2,4) and tape==bank(2,p,v)|keep
                if tail=='11':
                    h,q=advance(tape,h,q,2)
                    assert q==25 and h==4 and tape==bank(2,p,v)|{3}
                n+=1
    return n
if __name__=='__main__':
    print('raw induction rewrites:',rawtests())
    print('full warm calls:',fulltests())
    print('rank 3, input 3:',result(3,3))
