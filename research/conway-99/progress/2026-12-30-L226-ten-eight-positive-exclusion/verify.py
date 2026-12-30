from itertools import combinations, product
from math import comb
from collections import Counter
pc=int.bit_count
def test():
    summary={}
    for e,g in [(0,0),(4,0),(8,0),(12,2)]:
        # actual degree multisets on O, for all choices of P
        deg=[4]*g+[2]*(e-2*g)+[0]*(10-e+g)
        assert len(deg)==10 and sum(deg)==2*e
        max_t=-1;dense=set()
        for t in range(11):
            for P in combinations(range(10),t):
                u=sum(deg[i]//2 for i in P)
                for c in range(6-e//4-g):
                    b=7-t-u+e//2+c
                    assert b<=22-2*t-3*e//4
                    if b<4:continue
                    max_t=max(max_t,t)
                    if t==8:dense.add((e,g,u,c,b))
        summary[e]=max_t
        assert not dense or dense=={(0,0,0,5,4)}
    assert summary=={0:8,4:7,8:6,12:4},summary
    assert [i for i in range(15) if (14-i)*2+4*i==32]==[2]
    assert sum(k==8 for k in [sum(v) for v in product(range(3),repeat=4)])==1
    fe=[s for s in range(16)if pc(s)==2];ends=[]
    for r in range(4):
        posbit=1<<r;rr=(r+2)%4;m=15^(1<<rr)
        for f in fe:assert m&f
        for q in range(4):
            n=15^(1<<((q+2)%4))
            if m&n&((1<<r)|(1<<q)):continue
            ends.append((r,q));assert q==rr
            assert m&n==(1<<((r+1)%4))|(1<<((r+3)%4))
            assert [s for s in range(16)if s&~m==0 and s&(m&n)==0 and s&posbit==0]==[0]
    assert len(ends)==4
    # possible I sites with d_I=0: blind, mixed two-hit, balanced four-hit
    assert [(l,k)for l in (0,2,4)for k in range(l+1)if k-l//2==0]==[(0,0),(2,1),(4,2)]
    print('PASS parity/mass',summary,'only dense population (0,0,0,5,4); four possible oriented I-wing edges and four required common neighbors > 2')
if __name__=='__main__':test()
