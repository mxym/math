import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from empty import *
from regression import count as independent_count
from collections import Counter
from hashlib import sha256
import sys
assert __debug__
def physical(n,h):
    r=rows(n,h); e,w,c=shapes(n,h); L2=comb(n,2)+11*e-2*w+3*c
    Z=sum(12*b-comb(b,2)+t+ns[0] for a in range(n) for b,t,ns in [signature(n,h,r[a],a)])
    assert Z==2*(comb(n,2)+11*e)-3*w+4*c
    assert L2>=0 and Z>=0
    signatures=[signature(n,h,R) if legal(n,h,R) else None for R in range(1<<n)]
    for cnt in census(n,h):
        assert sum(cnt)==99-n
        assert all(sum(v for R,v in enumerate(cnt) if (R>>a)&1)==14-r[a].bit_count() for a in range(n))
        assert all(sum(v for R,v in enumerate(cnt) if (R>>a)&(R>>b)&1)==p for (a,b),p in zip(edges(n),pairbud(n,h)))
        # Each forbidden square contributes one occurrence at each of its
        # four vertices, empty ones included.
        K=Z
        for u,v in enumerate(cnt):
            if not v:continue
            b,t,ns=signatures[u]
            K+=(comb(b,2)-t+ns[1])*v
        assert K==4*L2,(n,h,K,L2)
        yield cnt
if __name__=='__main__':
    for n in range(6):
        nh=nn=0;d=sha256()
        for h in hosts(n):
            nh+=1; first=nn
            for cnt in physical(n,h):
                nn+=1;d.update((str(h)+':'+','.join(map(str,cnt))+'\n').encode())
            assert nn-first==independent_count(n,h)
        assert (nh,nn)==[(1,1),(1,1),(2,2),(4,7),(9,69),(21,2415)][n]
        print(n,nh,nn,d.hexdigest(),flush=True)
