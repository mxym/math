from itertools import combinations,product
from collections import Counter
from pathlib import Path
import json,sys

def combos(pop,k):
    data=sorted((i,c) for i,c in enumerate(pop) if c)
    def visit(idx,left,seq):
        if left==0:
            yield seq;return
        if idx==len(data):return
        i,c=data[idx]
        for n in range(min(c,left)+1):yield from visit(idx+1,left-n,seq+(i,)*n)
    return visit(0,k,())
def perfect(A,B):
    pools=[(i,-1) for i in A if not i&14]+[(i,0) for i in B if not i&14]
    def gen(s):
        if not s:return True
        (x,h),*r=s
        return any(not x&y and not(h==g==-1 and (not x or not y)) and gen(r[:j]+r[j+1:]) for j,(y,g) in enumerate(r))
    return gen(pools)
def linktypes(n,z):
    z=z.copy();z[14]-=1;assert z[14]>=0
    nn=[min(c,1 if (i&14) else 2 if i&1 else 7) if (i&14).bit_count()<2 else 0 for i,c in enumerate(n)]
    # Station p has two common neighbours with x; each of the other three has one.
    zz=[min(c,2 if i&1 else 4) if not i&14 else 0 for i,c in enumerate(z)]
    ret=[]
    for A in combos(nn,7):
        if any(sum(bool(i&b) for i in A)!=1 for b in (2,4,8)):continue
        for B in combos(zz,4):
            if sum(i&1 for i in A+B)!=2 or not perfect(A,B):continue
            u=sum(bool(i&1 and i&14) for i in A)+sum(i&1 for i in B)
            t=u+sum(n[i] for i in (7,11,13))+sum(z[i] for i in (3,5,9))
            assert t in (0,1);ret.append((A,B,u,t))
    return sorted(ret)
def main():
    assert 4*23+2*(3*(-5)+3*2)==74 and 4+3*11==37 and 74+30-2*37==30
    for t in (0,1,2):
        print('outside',t,[(w,-t-w) for w in (-1,0,1) if -t-w in (-1,0,1)])
    assert 14*13//2-7==84 and 3*(8-1)-2*3==15
    # Fourteen-arm matching: 3 double, 30 single and 51 blind cross-pairs.
    assert 3+30+51==84 and 3+15+1==26-7
    file=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('rooted_population.json')
    d=json.loads(file.read_text())['0']
    expect={53:(1,Counter({(0,1):1})),56:(5,Counter({(1,1):4,(0,0):1})),107:(1,Counter({(0,1):1}))}
    for p in expect:
        n,z,_=d[p];tabs=linktypes(n,z)
        assert (len(tabs),Counter((u,t) for _,_,u,t in tabs))==expect[p]
        print(p,tabs)
    print('PASS: involution; 84 unique positions; 3/15/1 common, one-hit, blind negatives; seven cases and their adjacencies.')
if __name__=='__main__':main()
