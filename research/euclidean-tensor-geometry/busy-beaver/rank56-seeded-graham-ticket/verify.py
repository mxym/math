"""Recheck the new framed local certificate and integration examples. Python 3, no dependencies."""
from pathlib import Path

PRINT = Path(__file__).with_name('machine.txt').read_text().strip()
# Logical letters used by the cited rank-56 proof interchange standard A and F.
sw = dict(zip('ABCDEFGHZ','FBCDEAGHZ'))
def logical(std):
    tab=dict(zip('ABCDEFGH',std.split('_')))
    return {s:tuple((int(t[0]),1 if t[1]=='R' else -1,sw[t[2]]) for t in (tab[sw[s]][:3],tab[sw[s]][3:])) for s in 'ABCDEFGH'}
REC=logical(PRINT)
M3=dict(REC, F=((1,1,'A'),(1,1,'Z')))
# H is never entered by M3 on these inputs.
M3.pop('H')
C='00000001010'; U='01'; V='11'; I='1'; K='011'; T=V*2; D=U*4

def film(table,bits,q,h,t,q_end,h_end,after):
    a=list(map(int,bits)); seen=set()
    for _ in range(t):
        assert 0<=h<len(a),'read outside certificate'
        seen.add(h); a[h],d,q=table[q][a[h]]; h+=d
    assert (q,h,''.join(map(str,a)))==(q_end,h_end,after)
    return min(seen),max(seen)

def init(l,r=''):
    return int('0'+l,2),int('0'+r[::-1],2)

def run(table,q,l,r,dt):
    for _ in range(dt):
        w,d,q=table[q][r&1]
        if d==1: l,r=(l<<1)|w,r>>1
        else: l,r=l>>1,((r>>1)<<2)|(w<<1)|(l&1)
    return q,l,r

def nth_feedback(k,x):
    # Integration-test clock only; the proof does not rely on extrapolating this formula.
    return 96*x*x+416*k*x+1104*x+296*k+967

def main():
    before=C+V*2+U+I+I; after=V+U*5+K+U*2
    assert len(before)==len(after)==19
    for op,time in ((REC,183),(M3,163)):
        assert film(op,before,'D',18,time,'F',15,after)==(0,18)
    count=0
    for k in range(1,7):
        for x in range(5):
            for p in ('','10111',C*2,'10000100011'):
                st=init(p+C+V+U+T*k+D*x+V+K)
                end=init(p+V+U+T+U*(2*k+8)+T*(4*x+1)+V+K)
                assert run(REC,'F',*st,nth_feedback(k,x))==('F',*end)
                count+=1
    # Integrate the whole arbitrary-m reset, with arbitrary material on both boundaries.
    for m in range(1,28):
        for prefix,r in (('',''),('100100111','100011'),(C,'010111001')):
            # Default physical reset is 144+4m (maxilism, PrintedWindows.lean);
            # ticket leaf is 50 native transitions longer, and shorter by four cells.
            st=init(prefix+C+V*2+U+I+V*m+K,'000'+r)
            en=init(prefix+V+U*5+K,U*(m+1)+'000'+U*2+r)
            assert run(REC,'F',*st,194+4*m)==('F',*en)
    print('Exact 19-cell framed leaf: 163 M3 / 183 printed transitions.')
    print('81 framed reset checks; %d full feedback integration checks; OK.'%count)

if __name__=='__main__':main()
